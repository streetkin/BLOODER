"""Test di sicurezza BLOODER (solo libreria standard).

Avvio:  python -m unittest discover -s tests -v
Usano un database e cartelle temporanee: blooder.db e skills/ reali non vengono toccati.
"""

import html
import http.client
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
import zipfile
from http.server import ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import blooder_db  # noqa: E402

_TMP = Path(tempfile.mkdtemp(prefix="blooder_test_"))
_ORIG = (blooder_db.DB_PATH, blooder_db.SKILLS_EXPORT_DIR)


def setUpModule() -> None:
    blooder_db.DB_PATH = _TMP / "test.db"
    blooder_db.SKILLS_EXPORT_DIR = _TMP / "skills"
    blooder_db.init_db()


def tearDownModule() -> None:
    blooder_db.DB_PATH, blooder_db.SKILLS_EXPORT_DIR = _ORIG
    shutil.rmtree(_TMP, ignore_errors=True)


def _count_skills() -> int:
    return len(blooder_db.list_skills())


class ServerSecurityTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        from app import BlooderHandler

        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), BlooderHandler)
        cls.port = cls.server.server_address[1]
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls) -> None:
        cls.server.shutdown()
        cls.server.server_close()

    def request(self, method, path, headers=None, body=b"", host=None):
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        conn.putrequest(method, path, skip_host=True, skip_accept_encoding=True)
        conn.putheader("Host", f"127.0.0.1:{self.port}" if host is None else host)
        headers = dict(headers or {})
        if method in ("POST", "DELETE") and "Content-Length" not in headers:
            headers["Content-Length"] = str(len(body))
        for name, value in headers.items():
            conn.putheader(name, value)
        conn.endheaders(body or None)
        resp = conn.getresponse()
        data = resp.read()
        conn.close()
        return resp.status, {k.lower(): v for k, v in resp.getheaders()}, data

    def post_json(self, path, payload, extra=None):
        headers = {"Content-Type": "application/json", "Origin": f"http://127.0.0.1:{self.port}"}
        headers.update(extra or {})
        return self.request("POST", path, headers, json.dumps(payload).encode())

    # --- Host / Origin (DNS rebinding e richieste da altri siti) ---
    def test_index_ok_with_security_headers(self):
        status, headers, _ = self.request("GET", "/")
        self.assertEqual(status, 200)
        self.assertEqual(headers["x-frame-options"], "DENY")
        self.assertIn("frame-ancestors 'none'", headers["content-security-policy"])
        self.assertEqual(headers["x-content-type-options"], "nosniff")

    def test_localhost_host_ok(self):
        status, _, _ = self.request("GET", "/api/skills", host=f"localhost:{self.port}")
        self.assertEqual(status, 200)

    def test_rebinding_host_rejected(self):
        for host in (f"evil.example:{self.port}", "127.0.0.1", f"127.0.0.1:{self.port + 1}", ""):
            status, _, _ = self.request("GET", "/api/skills", host=host)
            self.assertEqual(status, 403, host)

    def test_foreign_origin_rejected(self):
        before = _count_skills()
        status, _, _ = self.post_json(
            "/api/skills", {"name": "x", "repo_url": "https://github.com/a/b"}, {"Origin": "http://evil.example"}
        )
        self.assertEqual(status, 403)
        status, _, _ = self.request("DELETE", "/api/skills/1", {"Origin": "null"})
        self.assertEqual(status, 403)
        self.assertEqual(_count_skills(), before)

    # --- CSRF via Content-Type "semplice" e limiti sul corpo ---
    def test_text_plain_post_rejected(self):
        before = _count_skills()
        body = json.dumps({"name": "csrf", "repo_url": "https://github.com/a/b"}).encode()
        for ctype in ("text/plain", "application/x-www-form-urlencoded", "multipart/form-data; boundary=x"):
            status, _, _ = self.request("POST", "/api/skills", {"Content-Type": ctype}, body)
            self.assertEqual(status, 415, ctype)
        self.assertEqual(_count_skills(), before)

    def test_content_length_limits(self):
        json_ct = {"Content-Type": "application/json"}
        self.assertEqual(self.request("POST", "/api/skills", {**json_ct, "Content-Length": "-1"})[0], 400)
        self.assertEqual(self.request("POST", "/api/skills", {**json_ct, "Content-Length": "abc"})[0], 400)
        self.assertEqual(self.request("POST", "/api/skills", {**json_ct, "Content-Length": "999999999"})[0], 413)
        self.assertEqual(self.request("POST", "/api/skills", json_ct, b"[1, 2]")[0], 400)
        self.assertEqual(self.request("POST", "/api/skills", json_ct, b"{rotto")[0], 400)

    def test_valid_post_and_repo_url_validation(self):
        status, _, data = self.post_json("/api/skills", {"name": "Test OK", "repo_url": "https://github.com/a/b"})
        self.assertEqual(status, 201, data)
        for bad in ("javascript:alert(1)", "http://github.com/a/b", "data:text/html,x", "https://", "https://a b"):
            status, _, _ = self.post_json("/api/skills", {"name": "Test KO", "repo_url": bad})
            self.assertEqual(status, 400, bad)
        self.assertIsNone(blooder_db.get_skill_by_id_or_slug("test-ko"))

    def test_delete_bad_id(self):
        for path in ("/api/skills/abc", "/api/skills/1.5", "/api/blooderskills/%C2%B2", "/api/skills/"):
            status, _, _ = self.request("DELETE", path)
            self.assertEqual(status, 400, path)

    # --- Traversal sui file statici ---
    def test_static_traversal_blocked(self):
        for path in ("/../app.py", "/..%2fapp.py", "/..\\app.py", "/../blooder.db", "/fonts/../../app.py"):
            status, _, data = self.request("GET", path)
            self.assertEqual(status, 404, path)
            self.assertNotIn(b"BlooderHandler", data)

    def test_static_file_served(self):
        status, headers, _ = self.request("GET", "/app.js")
        self.assertEqual(status, 200)
        self.assertIn("javascript", headers["content-type"])


class FrontendEscapeTest(unittest.TestCase):
    APP_JS = (ROOT / "static" / "app.js").read_text(encoding="utf-8")

    def test_no_raw_string_args_in_inline_handlers(self):
        self.assertNotRegex(self.APP_JS, r"""on\w+="[^"]*'\$\{esc\(""")
        self.assertNotRegex(self.APP_JS, r'href="\$\{esc\([^)]*repo_url')
        for line in self.APP_JS.splitlines():
            if 'target="_blank"' in line:
                self.assertIn('rel="noopener noreferrer"', line)

    @unittest.skipUnless(shutil.which("node"), "node non installato")
    def test_esc_jsarg_safeurl_in_node(self):
        funcs = re.findall(r"^function (?:esc|jsArg|safeUrl)\([\s\S]*?^}$", self.APP_JS, re.M)
        self.assertEqual(len(funcs), 3)
        payloads = ["x');alert(1);//", 'a"b', "c\\'d", "</button><img src=x onerror=alert(1)>", "Qualità & Co"]
        script = "\n".join(funcs) + f"""
const p = {json.dumps(payloads)};
console.log(JSON.stringify({{
  esc: esc("'\\"<>&"),
  args: p.map(jsArg),
  urls: ["javascript:alert(1)", " JavaScript:x", "data:text/html,x", "https://github.com/a/b?x='y'"].map(safeUrl)
}}));"""
        out = json.loads(subprocess.check_output(["node", "-e", script], text=True, encoding="utf-8"))
        self.assertEqual(out["esc"], "&#39;&quot;&lt;&gt;&amp;")
        for original, attr in zip(payloads, out["args"]):
            self.assertNotRegex(attr, r"['\"<>]")  # nulla esce dall'attributo HTML
            # Il browser decodifica le entità e il JS vede un letterale stringa che vale esattamente l'originale.
            self.assertEqual(json.loads(html.unescape(attr)), original)
        self.assertEqual(out["urls"][:3], ["#", "#", "#"])
        self.assertEqual(out["urls"][3], "https://github.com/a/b?x=&#39;y&#39;")


class McpTest(unittest.TestCase):
    def setUp(self):
        import blooder_mcp

        self.mcp = blooder_mcp

    def test_non_object_json(self):
        for line in ("[]", "1", '"x"', "null", "[{}]"):
            resp = self.mcp.process_line(line)
            self.assertEqual(resp["error"]["code"], -32600, line)
            self.assertIsNone(resp["id"])

    def test_parse_error(self):
        self.assertEqual(self.mcp.process_line("{rotto")["error"]["code"], -32700)

    def test_notifications_get_no_reply(self):
        self.assertIsNone(self.mcp.process_line('{"jsonrpc":"2.0","method":"notifications/initialized"}'))
        self.assertIsNone(self.mcp.process_line('{"jsonrpc":"2.0","method":"notifications/cancelled","params":{}}'))
        self.assertIsNone(self.mcp.process_line('{"jsonrpc":"2.0","method":"tools/list"}'))

    def test_bad_params_and_tool_name(self):
        self.assertEqual(self.mcp.process_line('{"jsonrpc":"2.0","id":1,"method":"tools/call","params":[1]}')["error"]["code"], -32602)
        resp = self.mcp.process_line('{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":["x"]}}')
        self.assertEqual(resp["error"]["code"], -32601)
        resp = self.mcp.process_line(
            '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"blooder_list","arguments":"x"}}'
        )
        self.assertEqual(resp["error"]["code"], -32602)

    def test_slug_traversal(self):
        for slug in ("../app", "..\\..\\AGENTS", "/etc/passwd", "C:/Windows", "a/../../x", "", "x" * 200):
            self.assertIsNone(self.mcp._find_skill_file(slug), slug)
            self.assertFalse(self.mcp.tool_get_skill({"slug": slug})["found"])

    def test_no_ghost_routes(self):
        slugs = {s for _, ss, _ in self.mcp.ROUTES for s in ss}
        self.assertNotIn("token-economizer", slugs)
        self.assertNotIn("harness2", slugs)


class ArsenalTest(unittest.TestCase):
    def test_zip_slip_blocked(self):
        import attiva_arsenale

        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as zf:
            zf.writestr("repo-sha/skills/understand/SKILL.md", "ok")
            zf.writestr("repo-sha/skills/understand/../understand-diff/SKILL.md", "attacco")
            zf.writestr("repo-sha/skills/understand/../../../evil.txt", "attacco")
        base = Path(tempfile.mkdtemp(prefix="blooder_zip_"))
        try:
            with zipfile.ZipFile(buf) as zf:
                n = attiva_arsenale.extract_skill_from_zip(zf, "repo-sha", "skills/understand", base / "understand")
            self.assertEqual(n, 1)
            self.assertTrue((base / "understand" / "SKILL.md").is_file())
            self.assertFalse((base / "understand-diff").exists())
            self.assertFalse((base.parent / "evil.txt").exists())
        finally:
            shutil.rmtree(base, ignore_errors=True)

    def test_sources_are_pinned(self):
        import attiva_arsenale

        for repo, sha, _ in attiva_arsenale.ARSENAL_SOURCES:
            self.assertRegex(sha, r"^[0-9a-f]{40}$", repo)
        with self.assertRaises(ValueError):
            attiva_arsenale.download_zip("owner/repo", "main")


class SyncDiskTest(unittest.TestCase):
    def test_no_rmtree_when_db_has_no_blooderskills(self):
        self.assertEqual(blooder_db.list_blooderskills(), [])
        keep = blooder_db.SKILLS_EXPORT_DIR / "skill-preziosa"
        keep.mkdir(parents=True, exist_ok=True)
        (keep / "SKILL.md").write_text("contenuto", encoding="utf-8")
        blooder_db.sync_blooderskills_disk()
        self.assertTrue((keep / "SKILL.md").is_file())

        # Con almeno una Blooderskill nel DB la pulizia delle cartelle orfane resta attiva.
        saved = blooder_db.add_or_update_blooderskill({"name": "Modulo Prova"})
        blooder_db.sync_blooderskills_disk()
        self.assertFalse(keep.exists())
        self.assertTrue((blooder_db.SKILLS_EXPORT_DIR / saved["slug"] / "SKILL.md").is_file())
        blooder_db.delete_blooderskill(saved["id"])


class ScannerTest(unittest.TestCase):
    def setUp(self):
        import sync_libreria

        self.sync = sync_libreria

    def labels(self, text):
        return [label for label, _ in self.sync.scan_text(text)]

    def test_detects_private_data_and_new_tokens(self):
        self.assertTrue(self.labels("vedi C:" + "\\Users\\" + "mario\\Desktop"))
        self.assertTrue(self.labels("file:///c:" + "/Users/" + "mario/x.png"))
        self.assertTrue(self.labels("scrivi a mario.rossi@" + "azienda.it"))
        self.assertTrue(self.labels("hf_" + "a1B2" * 9))
        self.assertTrue(self.labels("sk_" + "live_" + "Z9" * 12))

    def test_allows_placeholders_and_noreply(self):
        self.assertEqual(self.labels(r"C:\Users\<utente>\.gemini e file:///<HOME>/.gemini"), [])
        self.assertEqual(self.labels("123+bot@users.noreply.github.com git@github.com"), [])

    def test_stage_controlled_skips_unlisted_new_files(self):
        repo = Path(tempfile.mkdtemp(prefix="blooder_git_"))
        orig = self.sync.BASE_DIR
        try:
            git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "-C", str(repo)]
            subprocess.run([*git, "init", "-q"], check=True)
            (repo / "app.py").write_text("v1", encoding="utf-8")
            subprocess.run([*git, "add", "app.py"], check=True)
            subprocess.run([*git, "commit", "-q", "-m", "init"], check=True)
            (repo / "app.py").write_text("v2", encoding="utf-8")
            (repo / "skills" / "nuova").mkdir(parents=True)
            (repo / "skills" / "nuova" / "SKILL.md").write_text("x", encoding="utf-8")
            (repo / "appunti_privati.md").write_text("x", encoding="utf-8")
            self.sync.BASE_DIR = repo
            skipped = self.sync.stage_controlled()
            staged = subprocess.check_output([*git, "diff", "--cached", "--name-only"], text=True).split()
            self.assertEqual(sorted(staged), ["app.py", "skills/nuova/SKILL.md"])
            self.assertEqual(skipped, ["appunti_privati.md"])
        finally:
            self.sync.BASE_DIR = orig
            shutil.rmtree(repo, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
