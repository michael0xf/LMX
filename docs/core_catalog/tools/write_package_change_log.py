#!/usr/bin/env python3
"""Rewrite .cursor/log — full snapshot of pending changes (± lines only, no truncation)."""
from __future__ import annotations

import argparse
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
LOG = ROOT / ".cursor/log"


def git(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


def list_paths(base: str) -> list[str]:
    out = git("diff", "--name-only", base).stdout.splitlines()
    return sorted({p for p in out if p and not p.startswith(".cursor/")})


def numstat(path: str, base: str) -> tuple[int, int]:
    rows = git("diff", "--numstat", base, "--", path).stdout.strip().splitlines()
    if not rows:
        return 0, 0
    parts = rows[0].split("\t")
    if len(parts) < 2 or parts[0] == "-":
        return 0, 0
    return int(parts[0]), int(parts[1])


def replacement_lines(path: str, base: str) -> str | None:
    body = git("diff", "-U0", "--no-color", base, "--", path).stdout
    if not body.strip():
        return None
    lines: list[str] = []
    for line in body.splitlines():
        if line.startswith(("--- ", "+++ ", "diff --git ", "index ", "@@")):
            continue
        if line.startswith("-") or line.startswith("+"):
            lines.append(line)
    if not lines:
        return "(binary or no line changes)\n"
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--base",
        default="origin/main",
        help="revision to diff against (default: origin/main)",
    )
    args = parser.parse_args()
    base: str = args.base
    rev = git("rev-parse", "--short", base).stdout.strip() or base
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    paths = list_paths(base)
    LOG.parent.mkdir(parents=True, exist_ok=True)

    total_add = total_del = 0
    written = 0
    with LOG.open("w", encoding="utf-8") as handle:
        handle.write("# Full change snapshot\n")
        handle.write(f"# generated: {now}\n")
        handle.write(f"# base: {base} ({rev})\n")
        handle.write("# format: path (+added/-deleted), blank line, '-' / '+' lines only\n")
        handle.write("#\n")
        for rel in paths:
            added, deleted = numstat(rel, base)
            block = replacement_lines(rel, base)
            if not block:
                continue
            total_add += added
            total_del += deleted
            handle.write(f"{rel} (+{added}/-{deleted})\n\n")
            handle.write(block)
            handle.write("\n")
            written += 1
        handle.write(f"# total: {written} files, +{total_add}/-{total_del} vs {base}\n")

    print(f"wrote {LOG.relative_to(ROOT)} ({written} files, +{total_add}/-{total_del} vs {base})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())