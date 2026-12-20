"""Blooder Local MCP Server (JSON-RPC 2.0 over stdio, stdlib-only).

Espone la libreria Blooder (Skill, Strumenti e Blooderskills) a qualsiasi agente AI
compatibile con MCP (Claude Code, Antigravity, Cursor, Windsurf, Codex) usando
solo 4 tool leggeri a bassissimo consumo di token:
  1. blooder_recommend(task)       -> seleziona le skill esatte per un compito
  2. blooder_list(kind, query)     -> elenca skill, strumenti e Blooderskills dal DB
  3. blooder_get_skill(slug)       -> legge on-demand il SKILL.md richiesto
  4. blooder_status()              -> verifica integrità SQLite e conteggi attivi
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

from blooder_db import (
    BASE_DIR,
    get_connection,
    init_db,
    list_blooderskills,
    list_skills,
)

SERVER_INFO = {"name": "blooder-mcp", "version": "0.1.0"}
PROTOCOL_VERSION = "2024-11-05"

SKILL_ROOTS = [
    BASE_DIR / "skills",
    BASE_DIR / ".agents" / "skills",
    BASE_DIR / ".agents" / "vendor_skills",
]

# Mappa deterministica leggera per blooder_recommend (parole chiave -> slug + motivo)
ROUTES: list[tuple[list[str], list[str], str]] = [
    (
        ["10%", "original", "scontat", "clich", "verbalized", "sampling", "bias", "fuori dagli schem", "creativ", "format"],
        ["verbalized-sampling-10", "sepia", "li-post"],
        "Motore anti-cliché sotto la soglia del 10% (Verbalized Sampling) per rompere il Typicality Bias.",
    ),
    (
        ["video", "explainer", "reel", "motion", "animat", "spot", "promo"],
        ["editorial-motion-2d", "blooder-reel-kit", "motionmaxxing", "sound-design"],
        "Regia video 2D ferma zero tremolio, Reel 9:16 e audio/micro-SFX sincronizzati.",
    ),
    (
        ["linkedin", "post", "comment", "carosell", "dm", "profilo", "hook", "noir"],
        ["verbalized-sampling-10", "noir-hook-studio", "li-post", "li-comment", "li-human", "sepia"],
        "Contenuti ad alta ritenzione sotto soglia 10%, commenti autorevoli e prosa naturale senza tono AI.",
    ),
    (
        ["meta", "ads", "campagn", "utm", "inserzion", "landing", "conversion", "cro"],
        ["meta-creative-studio", "cro", "marketing-psychology", "scroll-cinema-web"],
        "Brief creativo, landing ad alta conversione e setup campagne Meta Ads.",
    ),
    (
        ["fattur", "xml", "p7m", "sdi", "iva", "forfettari", "rincar"],
        ["fatturapa-xray"],
        "Analisi deterministica al centesimo e controllo anti-scarto su Fatture Elettroniche IT.",
    ),
    (
        ["prezz", "business", "saas", "servizi", "monetizz", "margin", "idea", "startup", "pmi"],
        ["service-as-software-it", "founder-board", "founder-cfo", "founder-pricing"],
        "Validazione economica reale, confronto SaaS vs Servizio AI Italia e pricing.",
    ),
    (
        ["sicurezz", "audit", "vulnerabil", "pentest", "sql", "xss", "auth", "rls"],
        ["find-security-vulnerabilities-in-code", "karpathy-guidelines"],
        "Audit sicurezza white-box con PoC e patch chirurgiche.",
    ),
    (
        ["codic", "refactor", "bug", "test", "git", "diff", "architettur", "mcp", "skill"],
        ["karpathy-guidelines", "understand-diff", "blooder-regia"],
        "Disciplina chirurgica sul codice, analisi impatto modifiche e regia libreria.",
    ),
    (
        ["3d", "blender", "render", "sprite", "pixel", "gioc"],
        ["blender-officina", "pixelfx", "sound-design"],
        "Produzione 3D guidata in Blender e VFX pixel-art.",
    ),
    (
        ["scrap", "api", "sito", "estrai", "youtube", "instagram", "guarda"],
        ["watch", "scrapling", "reverse-api-engineer", "agent-reach"],
        "Analisi video, scraping resistente e reverse engineering API HTTP.",
    ),
    (
        ["scriv", "umanizz", "testo", "articolo", "email", "guida", "diagramm", "svg"],
        ["sepia", "anatomy", "teach"],
        "Prosa naturale zero AI-slop, guide chiare e diagrammi isometrici SVG.",
    ),
]

TOOLS_SCHEMA = [
    {
        "name": "blooder_recommend",
        "description": (
            "Seleziona in modo deterministico le 2-4 skill / Blooderskills migliori della libreria "
            "Blooder per il compito richiesto, senza sprecare token di contesto."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "task": {
                    "type": "string",
                    "description": "Descrizione breve del compito (es. 'fare un video explainer 2D', 'analizzare fatture XML', 'scrivere post LinkedIn').",
                }
            },
            "required": ["task"],
        },
    },
    {
        "name": "blooder_list",
        "description": "Elenca in formato compatto le skill, gli strumenti e le Blooderskills originali registrati in blooder.db.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "kind": {
                    "type": "string",
                    "enum": ["all", "skills", "tools", "blooderskills"],
                    "description": "Categoria da elencare (default: all).",
                },
                "query": {
                    "type": "string",
                    "description": "Filtro testuale opzionale.",
                },
            },
        },
    },
    {
        "name": "blooder_get_skill",
        "description": "Legge on-demand il file SKILL.md completo di una specifica skill o Blooderskill dato il suo slug.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "slug": {
                    "type": "string",
                    "description": "Slug della skill (es. 'editorial-motion-2d', 'fatturapa-xray', 'karpathy-guidelines', 'blooder-regia').",
                }
            },
            "required": ["slug"],
        },
    },
    {
        "name": "blooder_status",
        "description": "Verifica l'integrità di blooder.db e restituisce il conteggio live di skill, strumenti e Blooderskills.",
        "inputSchema": {
            "type": "object",
            "properties": {},
        },
    },
]


def _safe_slug(raw: str) -> str:
    slug = (raw or "").strip().lower()
    if not re.fullmatch(r"[a-z0-9][a-z0-9._-]{0,80}", slug):
        return ""
    return slug


def _find_skill_file(slug: str) -> Path | None:
    clean = _safe_slug(slug)
    if not clean:
        return None
    for root in SKILL_ROOTS:
        cand = (root / clean / "SKILL.md").resolve()
        if cand.is_relative_to(root.resolve()) and cand.is_file():
            return cand
    return None


def tool_recommend(args: dict[str, Any]) -> dict[str, Any]:
    task = (args.get("task") or "").strip().lower()
    if not task:
        return {"error": "Parametro 'task' obbligatorio."}

    recommended: list[str] = []
    reasons: list[str] = []
    for keywords, slugs, reason in ROUTES:
        if any(k in task for k in keywords):
            for s in slugs:
                if s not in recommended:
                    recommended.append(s)
            reasons.append(reason)

    if not recommended:
        recommended = ["blooder-regia", "karpathy-guidelines", "sepia"]
        reasons = ["Regia base Blooder: semplicità chirurgica e chiarezza operativa."]

    available = [
        {"slug": s, "available_on_disk": _find_skill_file(s) is not None}
        for s in recommended[:6]
    ]
    return {
        "task": args.get("task"),
        "recommended_skills": available,
        "rationale": reasons,
        "next_step": "Chiama blooder_get_skill(slug) solo sulle 1-2 skill che ti servono davvero.",
    }


def tool_list(args: dict[str, Any]) -> dict[str, Any]:
    kind = (args.get("kind") or "all").strip().lower()
    query = (args.get("query") or "").strip()
    out: dict[str, Any] = {}

    if kind in ("all", "blooderskills"):
        bs = list_blooderskills(query=query)
        out["blooderskills"] = [
            {"slug": b["slug"], "name": b["name"], "sector": b["sector"], "status": b["status"], "tagline": b["tagline"]}
            for b in bs
        ]
    if kind in ("all", "skills"):
        sk = list_skills(query=query, kind="skill")
        out["skills"] = [
            {"name": s["name"], "category": s["category"], "summary": s["summary"]}
            for s in sk
        ]
    if kind in ("all", "tools"):
        tl = list_skills(query=query, kind="tool")
        out["tools"] = [
            {"name": t["name"], "category": t["category"], "summary": t["summary"]}
            for t in tl
        ]
    return out


def tool_get_skill(args: dict[str, Any]) -> dict[str, Any]:
    slug = (args.get("slug") or "").strip()
    path = _find_skill_file(slug)
    if not path:
        return {"found": False, "slug": slug, "error": f"Skill '{slug}' non trovata in skills/ o .agents/."}
    content = path.read_text(encoding="utf-8", errors="replace")
    return {
        "found": True,
        "slug": _safe_slug(slug),
        "source": str(path.relative_to(BASE_DIR)).replace("\\", "/"),
        "content": content,
    }


def tool_status(_args: dict[str, Any]) -> dict[str, Any]:
    conn = get_connection()
    integrity = conn.execute("PRAGMA integrity_check").fetchone()[0]
    conn.close()
    sk = list_skills(kind="skill")
    tl = list_skills(kind="tool")
    bs = list_blooderskills()
    return {
        "db_integrity": integrity,
        "skills_count": len(sk),
        "tools_count": len(tl),
        "blooderskills_count": len(bs),
        "blooderskills": [b["slug"] for b in bs],
    }


DISPATCH = {
    "blooder_recommend": tool_recommend,
    "blooder_list": tool_list,
    "blooder_get_skill": tool_get_skill,
    "blooder_status": tool_status,
}


def _error(req_id: Any, code: int, message: str) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}}


def handle_request(req: Any) -> dict[str, Any] | None:
    if not isinstance(req, dict):
        return _error(None, -32600, "Richiesta non valida: atteso un oggetto JSON-RPC.")
    # Notifica JSON-RPC (nessun id, o metodo notifications/*): mai rispondere.
    if "id" not in req or str(req.get("method") or "").startswith("notifications/"):
        return None

    req_id = req.get("id")
    method = req.get("method")
    params = req.get("params") or {}
    if not isinstance(params, dict):
        return _error(req_id, -32602, "Parametri non validi: atteso un oggetto.")
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {}},
                "serverInfo": SERVER_INFO,
            },
        }
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS_SCHEMA}}
    if method == "tools/call":
        name = params.get("name")
        arguments = params.get("arguments") or {}
        if not isinstance(arguments, dict):
            return _error(req_id, -32602, "Argomenti non validi: atteso un oggetto.")
        fn = DISPATCH.get(name) if isinstance(name, str) else None
        if not fn:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32601, "message": f"Tool sconosciuto: {name}"},
            }
        try:
            payload = fn(arguments)
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps(payload, ensure_ascii=False, indent=2)}],
                    "isError": False,
                },
            }
        except Exception as exc:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps({"error": str(exc)}, ensure_ascii=False)}],
                    "isError": True,
                },
            }

    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {"code": -32601, "message": f"Metodo non supportato: {method}"},
    }


def process_line(line: str) -> dict[str, Any] | None:
    """Una riga stdin -> risposta JSON-RPC (None = nessuna risposta)."""
    line = line.strip()
    if not line:
        return None
    try:
        req = json.loads(line)
    except json.JSONDecodeError as exc:
        return _error(None, -32700, str(exc))
    return handle_request(req)


def main() -> None:
    init_db()
    for raw_line in sys.stdin:
        resp = process_line(raw_line)
        if resp is not None:
            sys.stdout.write(json.dumps(resp, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
