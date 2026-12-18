#!/usr/bin/env python3
"""Validate all n8n Lite workflow JSON templates and MCP config files."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORKFLOW_DIR = ROOT / "workflows"
SECRET_PATTERNS = [
    re.compile(r"sk_(live|test)_[0-9A-Za-z]{16,}"),
    re.compile(r"apify_api_[0-9A-Za-z]{20,}"),
    re.compile(r"gh[pousr]_[0-9A-Za-z]{20,}"),
    re.compile(r"xox[baprs]-[0-9A-Za-z-]{16,}"),
]


def check_no_secrets(path: Path, text: str) -> list[str]:
    errs = []
    for pat in SECRET_PATTERNS:
        if pat.search(text):
            errs.append(f"{path.name}: potential hardcoded secret matched {pat.pattern}")
    return errs


def validate_workflow(path: Path) -> list[str]:
    errs: list[str] = []
    raw = path.read_text(encoding="utf-8")
    errs.extend(check_no_secrets(path, raw))
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        return [f"{path.name}: invalid JSON ({exc})"]

    for key in ("name", "nodes", "connections", "active"):
        if key not in data:
            errs.append(f"{path.name}: missing required top-level key '{key}'")

    if data.get("active") is not False:
        errs.append(f"{path.name}: 'active' must be false so imported templates stay safe")

    nodes = data.get("nodes", [])
    if not isinstance(nodes, list) or len(nodes) < 4:
        errs.append(f"{path.name}: expected at least 4 nodes")
        return errs

    names = set()
    ids = set()
    for node in nodes:
        n_name = node.get("name")
        n_id = node.get("id")
        if not n_name or not n_id or not node.get("type"):
            errs.append(f"{path.name}: node missing name/id/type: {node}")
            continue
        if n_name in names:
            errs.append(f"{path.name}: duplicate node name '{n_name}'")
        if n_id in ids:
            errs.append(f"{path.name}: duplicate node id '{n_id}'")
        names.add(n_name)
        ids.add(n_id)

    connections = data.get("connections", {})
    for src, targets in connections.items():
        if src not in names:
            errs.append(f"{path.name}: connection source '{src}' not found in nodes")
        for branch_list in targets.get("main", []):
            for edge in branch_list:
                dst = edge.get("node")
                if dst not in names:
                    errs.append(f"{path.name}: connection target '{dst}' not found in nodes")

    return errs


def main() -> int:
    files = sorted(WORKFLOW_DIR.glob("*.json"))
    if not files:
        print("FAIL: no workflow JSON files found under workflows/", file=sys.stderr)
        return 1

    all_errors: list[str] = []
    for wf in files:
        errs = validate_workflow(wf)
        if errs:
            all_errors.extend(errs)
        else:
            data = json.loads(wf.read_text(encoding="utf-8"))
            print(f"PASS: {wf.name} ({len(data['nodes'])} nodes)")

    mcp_file = ROOT / "examples" / "claude-cursor-mcp.json"
    if mcp_file.exists():
        raw = mcp_file.read_text(encoding="utf-8")
        all_errors.extend(check_no_secrets(mcp_file, raw))
        json.loads(raw)
        print(f"PASS: {mcp_file.name}")

    if all_errors:
        for err in all_errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1

    print(f"ALL CHECKS PASSED ({len(files)} workflows validated)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
