# Working tool of coder: a scan for the look of keys and passwords in the files that are about to be committed (a file
# with a hit is read by hand before anything is staged). Read-only. Takes files and directories; a companion of the
# older `secret_scan.py` of 24 Nov (which takes one folder and knows more patterns).
#   python -I handoff_secret_scan.py PATH [PATH ...]
import io
import os
import re
import sys

PATTERNS = [
    ("openai-like key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}")),
    ("github token", re.compile(r"\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}|\bgithub_pat_[A-Za-z0-9_]{30,}")),
    ("aws key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("google key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}")),
    ("private key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{10,}")),
    ("assigned secret", re.compile(r"(?i)(api[_-]?key|apikey|secret|password|passwd|auth[_-]?token|access[_-]?token)\s*[:=]\s*[\"'][^\"'\s]{8,}[\"']")),
]
files = []
for path in sys.argv[1:]:
    if os.path.isdir(path):
        for folder, _, names in os.walk(path):
            for name in names:
                files.append(os.path.join(folder, name))
    else:
        files.append(path)
hits = 0
for path in sorted(files):
    with io.open(path, "rb") as handle:
        data = handle.read()
    text = data.decode("utf-8", "replace")
    for number, line in enumerate(text.split("\n"), 1):
        for label, pattern in PATTERNS:
            found = pattern.search(line)
            if found:
                hits += 1
                print("%s | %s:%d | %s" % (label, path.replace(os.sep, "/")[-70:], number, line.strip()[:110]))
print("SECRET-SCAN: files %d | hits %d" % (len(files), hits))
sys.exit(1 if hits else 0)
