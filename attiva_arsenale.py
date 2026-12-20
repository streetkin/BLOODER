"""
attiva_arsenale.py — Monta in locale (.agents/vendor_skills/) le vere skill operative
selezionate nella libreria di Blooder, così Antigravity, Claude Code, Codex e Cursor
le hanno attive e pronte all'uso in ogni decisione di progetto.
Zero dipendenze esterne (solo libreria standard Python).
"""

import io
import re
import shutil
import urllib.request
import zipfile
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
VENDOR_DIR = BASE_DIR / ".agents" / "vendor_skills"

# Mappa chirurgica: (owner/repo, commit SHA fissato, [(sottocartella_nel_repo, nome_cartella_destinazione), ...])
# Gli SHA bloccano la versione scaricata: un push futuro (anche malevolo) sul ramo main non entra da solo.
# Per aggiornare una skill: rileggi il diff sul repo, poi sostituisci lo SHA
# (git ls-remote https://github.com/<owner>/<repo>.git refs/heads/main).
ARSENAL_SOURCES: list[tuple[str, str, list[tuple[str, str]]]] = [
    (
        "multica-ai/andrej-karpathy-skills",
        "2c606141936f1eeef17fa3043a72095b4765b9c2",
        [("skills/karpathy-guidelines", "karpathy-guidelines")],
    ),
    (
        "Nanako0129/sepia",
        "c2d7c3d47bd5e4ab6bde0bcf78edd8a02526ef37",
        [("skills/sepia", "sepia")],
    ),
    (
        "Jakeschincariol/founder-skill",
        "fd9385b0cfe1b96bebce3898fbd506d73eff5a9d",
        [
            ("skills/founder-board", "founder-board"),
            ("skills/founder-cfo", "founder-cfo"),
            ("skills/founder-pricing", "founder-pricing"),
            ("skills/founder-consumer", "founder-consumer"),
            ("skills/founder-offer", "founder-offer"),
        ],
    ),
    (
        "mattpocock/skills",
        "6634aff3416b6cd9cc6ac825ab68349096ff35eb",
        [("skills/productivity/teach", "teach")],
    ),
    (
        "wheresryan22/anatomy",
        "1482e8469b0a9e0d8cc18ea2740a01423d29ae80",
        [("", "anatomy")],
    ),
    (
        "coreyhaines31/marketingskills",
        "90606af73c0848bc7d86e011a2e305c83961e0b3",
        [
            ("skills/marketing-psychology", "marketing-psychology"),
            ("skills/cro", "cro"),
        ],
    ),
    (
        "Egonex-AI/Understand-Anything",
        "a8e7295a024648a918c4b6da1e3baed26c7d1a77",
        [
            ("understand-anything-plugin/skills/understand", "understand"),
            ("understand-anything-plugin/skills/understand-diff", "understand-diff"),
        ],
    ),
    (
        "usestrix/strix",
        "352d8da049f565b261fb0d9c90e52542358e51be",
        [
            ("skills/find-security-vulnerabilities-in-code", "find-security-vulnerabilities-in-code"),
            ("skills/penetration-testing-with-strix", "penetration-testing-with-strix"),
        ],
    ),
    (
        "bradautomates/claude-video",
        "03ceb42f7fa2c4439aca01752118044baabffb8f",
        [("skills/watch", "watch")],
    ),
    (
        "kalil0321/reverse-api-engineer",
        "562e11efdb6d468d4d105b661ffe4ef4332bae2b",
        [("skills/reverse-api-engineer", "reverse-api-engineer")],
    ),
    (
        "Panniantong/agent-reach",
        "3bf3f00078d32d023b3ee150906e7cd006312e8a",
        [("agent_reach/skill", "agent-reach")],
    ),
    (
        "Tejashmakwana/motionmaxxing",
        "8c8ec0f2a6f6c9a0da15cd24f7b1298ab298368c",
        [("", "motionmaxxing")],
    ),
    (
        "ayghri/i-have-adhd",
        "658a9d0ff51e087300d864d8fa3569426337f997",
        [("skills/i-have-adhd", "i-have-adhd")],
    ),
    (
        "NVIDIA/SkillSpector",
        "c41a67a6e4a1832d0af964e4880f3f930863f602",
        [("skills/skill-inspector", "skill-inspector")],
    ),
    (
        "Jakeschincariol/linkedin-agent-skill",
        "add2c23882fe79180737d242ff80a5da205eda6a",
        [
            ("skills/li-profile", "li-profile"),
            ("skills/li-audit", "li-audit"),
            ("skills/li-plan", "li-plan"),
            ("skills/li-post", "li-post"),
            ("skills/li-comment", "li-comment"),
            ("skills/li-reply", "li-reply"),
            ("skills/li-carousel", "li-carousel"),
            ("skills/li-dm", "li-dm"),
            ("skills/li-inbox", "li-inbox"),
            ("skills/li-repurpose", "li-repurpose"),
            ("skills/li-human", "li-human"),
        ],
    ),
    (
        "career-ops-hq/career-ops",
        "808d8b2dd9fa0f717178221cb2146ba57b85fae1",
        [(".agents/skills/career-ops", "career-ops")],
    ),
]

SKIP_ROOT_DIRS_FOR_FULL_REPO = {".github", "tests", "evals", "docs"}


def download_zip(repo: str, commit_sha: str) -> bytes:
    if not re.fullmatch(r"[0-9a-f]{40}", commit_sha):
        raise ValueError(f"SHA non valido per {repo}: serve un commit completo di 40 caratteri")
    url = f"https://codeload.github.com/{repo}/zip/{commit_sha}"
    req = urllib.request.Request(url, headers={"User-Agent": "Blooder-Arsenal-Installer/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def extract_skill_from_zip(zf: zipfile.ZipFile, root_prefix: str, src_subpath: str, dest_dir: Path) -> int:
    if dest_dir.exists():
        shutil.rmtree(dest_dir)
    dest_dir.mkdir(parents=True, exist_ok=True)

    full_prefix = f"{root_prefix}/{src_subpath}".rstrip("/") + "/"
    count = 0
    for info in zf.infolist():
        if info.is_dir():
            continue
        if not info.filename.startswith(full_prefix):
            continue
        rel = info.filename[len(full_prefix):]
        if not rel:
            continue
        if src_subpath == "":
            top = rel.split("/", 1)[0]
            if top in SKIP_ROOT_DIRS_FOR_FULL_REPO or top.startswith(".git"):
                continue
        target_path = (dest_dir / rel).resolve()
        if not target_path.is_relative_to(dest_dir.resolve()):
            continue  # zip-slip: voce che uscirebbe dalla cartella di destinazione
        target_path.parent.mkdir(parents=True, exist_ok=True)
        target_path.write_bytes(zf.read(info.filename))
        count += 1
    return count


def verify_skill_md(dest_dir: Path) -> bool:
    md = dest_dir / "SKILL.md"
    if not md.is_file():
        return False
    txt = md.read_text(encoding="utf-8", errors="ignore").lstrip()
    return txt.startswith("---") and "name:" in txt[:600] and "description:" in txt[:1200]


def main() -> None:
    VENDOR_DIR.mkdir(parents=True, exist_ok=True)
    installed = []
    failed = []

    print("[Blooder] Scaricamento e attivazione skill operative in .agents/vendor_skills/ ...")
    for repo, commit_sha, mappings in ARSENAL_SOURCES:
        try:
            raw = download_zip(repo, commit_sha)
            with zipfile.ZipFile(io.BytesIO(raw)) as zf:
                names = zf.namelist()
                if not names:
                    raise RuntimeError("Archivio ZIP vuoto")
                root_prefix = names[0].split("/", 1)[0]
                for src_subpath, dest_name in mappings:
                    dest_dir = VENDOR_DIR / dest_name
                    n_files = extract_skill_from_zip(zf, root_prefix, src_subpath, dest_dir)
                    if verify_skill_md(dest_dir):
                        installed.append((dest_name, repo, n_files))
                        print(f"  [OK] {dest_name:<38} <- {repo} ({n_files} file)")
                    else:
                        failed.append((dest_name, repo, "SKILL.md mancante o frontmatter non valido"))
                        print(f"  [ERR] {dest_name}: SKILL.md mancante o non valido")
        except Exception as exc:
            for _, dest_name in mappings:
                failed.append((dest_name, repo, str(exc)))
            print(f"  [ERR] {repo}: {exc}")

    print("-" * 72)
    print(f"[Blooder] Skill operative attive: {len(installed)} | Errori: {len(failed)}")
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
