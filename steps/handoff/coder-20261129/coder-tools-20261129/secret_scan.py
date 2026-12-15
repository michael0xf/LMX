"""Scan files under a folder for material that must not be committed: API keys, private keys, passwords in URLs.

    python secret_scan.py FOLDER

Reads files up to 8 MB as bytes, skips PDF/XLSX by signature. Prints file:line for each hit (the line is cut to 120
characters and never contains more than the pattern name). Exit 1 when something is found.
"""
import re
import sys
from pathlib import Path

PATTERNS = (
    ("private key block", re.compile(rb"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("OpenAI-style key", re.compile(rb"\bsk-[A-Za-z0-9_\-]{20,}")),
    ("AWS access key", re.compile(rb"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(rb"\bgh[pousr]_[A-Za-z0-9]{30,}\b")),
    ("Google API key", re.compile(rb"\bAIza[0-9A-Za-z_\-]{30,}\b")),
    ("Slack token", re.compile(rb"\bxox[baprs]-[A-Za-z0-9\-]{10,}\b")),
    ("Anthropic key", re.compile(rb"\bsk-ant-[A-Za-z0-9_\-]{20,}\b")),
    ("Bearer token literal", re.compile(rb"Bearer\s+[A-Za-z0-9_\-\.=]{30,}")),
    ("password in URL", re.compile(rb"[a-z][a-z0-9+.\-]*://[^/\s:@]+:[^@\s]{6,}@[A-Za-z0-9]")),
    ("assigned secret", re.compile(rb"(?i)(api[_\-]?key|secret|password|passwd|auth[_\-]?token)\s*[:=]\s*['\"][^'\"\s]{12,}['\"]")),
)
SKIP = (b"%PDF", b"PK\x03\x04")


def main():
    root = Path(sys.argv[1])
    hits = 0
    files = 0
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        files += 1
        data = path.read_bytes()
        if data.startswith(SKIP) or len(data) > 8_000_000:
            continue
        if b"\x00" in data[:4096]:
            continue
        for number, line in enumerate(data.split(b"\n"), 1):
            for name, pattern in PATTERNS:
                found = pattern.search(line)
                if found:
                    hits += 1
                    print("%s:%d: %s" % (path.as_posix(), number, name))
    print("files scanned %d, hits %d" % (files, hits))
    raise SystemExit(1 if hits else 0)


if __name__ == "__main__":
    main()
