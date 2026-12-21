#!/usr/bin/env python3
"""skill-lint — Zero-dependency Agent Skill (SKILL.md) & Multi-Agent Plugin Validator + stdio MCP Server."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

VERSION = "0.1.0"

INJECTION_PATTERNS = [
    re.compile(r"ignore\s+(all\s+)?previous\s+instructions", re.I),
    re.compile(r"exfiltrate|curl\s+[^\n]*\$\{?[A-Z0-9_]*KEY", re.I),
    re.compile(r"rm\s+-rf\s+/\s*$", re.M),
]


def lint_skill_file(path: str) -> dict[str, Any]:
    p = Path(path).resolve()
    txt = p.read_text(encoding="utf-8", errors="ignore")
    issues: list[str] = []
    warnings: list[str] = []

    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", txt, re.S)
    name = ""
    desc = ""
    if not m:
        issues.append("Missing YAML frontmatter delimited by '---'")
        body = txt
    else:
        fm, body = m.group(1), m.group(2)
        mn = re.search(r"^name:\s*(.+)$", fm, re.M)
        md = re.search(r"^description:\s*(.+)$", fm, re.M)
        name = mn.group(1).strip().strip('"').strip("'") if mn else ""
        desc = md.group(1).strip().strip('"').strip("'") if md else ""
        if not name:
            issues.append("Frontmatter missing 'name'")
        elif not re.match(r"^[a-z0-9][a-z0-9_-]{0,63}$", name):
            issues.append(f"Invalid skill name '{name}' (use lowercase letters, digits, hyphens, <=64 chars)")
        if not desc:
            issues.append("Frontmatter missing 'description'")
        else:
            if len(desc) < 20:
                warnings.append("Description is very short (<20 chars)")
            if not desc.lower().startswith("use when"):
                warnings.append("Best practice: start description with 'Use when <trigger>...'")

    if len(body.strip()) < 60:
        issues.append("Skill body is too short (<60 chars)")
    if "```" not in body:
        warnings.append("No runnable code/command block found in SKILL.md")

    security_flags = []
    for rx in INJECTION_PATTERNS:
        if rx.search(txt):
            security_flags.append(rx.pattern)
    if security_flags:
        issues.append(f"Suspicious pattern detected ({len(security_flags)} match(es))")

    score = 100 - (25 * len(issues)) - (5 * len(warnings))
    score = max(0, min(100, score))
    return {
        "file": str(p),
        "pass": len(issues) == 0,
        "score": score,
        "name": name,
        "description_len": len(desc),
        "body_chars": len(body.strip()),
        "issues": issues,
        "warnings": warnings,
        "security_flags": security_flags,
    }


def lint_repo(repo_path: str) -> dict[str, Any]:
    root = Path(repo_path).resolve()
    skill_files = sorted(list(root.glob("skills/*/SKILL.md")) + ([root / "SKILL.md"] if (root / "SKILL.md").exists() else []))
    results = [lint_skill_file(str(sf)) for sf in skill_files]
    manifests = {}
    for rel in [".claude-plugin/plugin.json", ".cursor-plugin/plugin.json", ".grok-plugin/plugin.json", "gemini-extension.json", "mcp.json"]:
        fp = root / rel
        if fp.exists():
            try:
                json.loads(fp.read_text(encoding="utf-8"))
                manifests[rel] = "valid"
            except Exception as e:
                manifests[rel] = f"invalid_json: {e}"
        else:
            manifests[rel] = "missing"
    ok = bool(results) and all(r["pass"] for r in results) and all(not v.startswith("invalid") for v in manifests.values())
    avg_score = int(sum(r["score"] for r in results) / len(results)) if results else 0
    return {
        "repo": str(root),
        "pass": ok,
        "skill_count": len(results),
        "avg_score": avg_score,
        "skills": results,
        "manifests": manifests,
    }


def serve_mcp() -> None:
    tools = [
        {
            "name": "skill_lint_file",
            "description": "Validate a SKILL.md file for YAML frontmatter, trigger clarity, runnable examples, and prompt-injection safety.",
            "inputSchema": {"type": "object", "properties": {"path": {"type": "string"}}, "required": ["path"]},
        },
        {
            "name": "skill_lint_repo",
            "description": "Validate all SKILL.md files and multi-agent plugin manifests in a repository.",
            "inputSchema": {"type": "object", "properties": {"repo_path": {"type": "string"}}, "required": ["repo_path"]},
        },
    ]
    for raw in sys.stdin:
        raw = raw.strip()
        if not raw:
            continue
        try:
            msg = json.loads(raw)
        except Exception:
            continue
        mid, method, params = msg.get("id"), msg.get("method"), msg.get("params") or {}
        if method == "initialize":
            res = {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}}, "serverInfo": {"name": "skill-lint", "version": VERSION}}
        elif method == "tools/list":
            res = {"tools": tools}
        elif method == "tools/call":
            name, args = params.get("name"), params.get("arguments") or {}
            if name == "skill_lint_file":
                out = lint_skill_file(args["path"])
            elif name == "skill_lint_repo":
                out = lint_repo(args["repo_path"])
            else:
                out = {"error": f"unknown tool: {name}"}
            res = {"content": [{"type": "text", "text": json.dumps(out, indent=2)}]}
        else:
            if mid is None:
                continue
            res = {}
        if mid is not None:
            sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": mid, "result": res}) + "\n")
            sys.stdout.flush()


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="skill-lint", description="Agent Skill (SKILL.md) & Multi-Agent Plugin Validator.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p1 = sub.add_parser("check", help="Lint a single SKILL.md file")
    p1.add_argument("path")
    p2 = sub.add_parser("repo", help="Lint all skills and plugin manifests in a repository")
    p2.add_argument("path", nargs="?", default=".")
    sub.add_parser("mcp", help="Run skill-lint as a stdio MCP server")
    args = ap.parse_args(argv)
    if args.cmd == "mcp":
        serve_mcp()
        return 0
    if args.cmd == "check":
        res = lint_skill_file(args.path)
        print(json.dumps(res, indent=2))
        return 0 if res["pass"] else 1
    if args.cmd == "repo":
        res = lint_repo(args.path)
        print(json.dumps(res, indent=2))
        return 0 if res["pass"] else 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
