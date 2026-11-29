"""Spot-check of the audit of the C99 bundle (helper's audit.tsv) by direct git commands: for a sample of rows of every
class compare the digest of the blob at HEAD and of the working tree's file with the author's line.

    python -I c99_spot.py AUDIT.tsv N

Reads only. Prints one line per sampled row and the counts that agree with the class.
"""
import hashlib
import io
import random
import subprocess
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
BUNDLE = REPO / "third_party/lmx_c99_bundle"


def git_blob(path):
    out = subprocess.run(["git", "-C", str(REPO), "cat-file", "blob", "HEAD:third_party/lmx_c99_bundle/" + path],
                         capture_output=True)
    return out.stdout if out.returncode == 0 else None


def main():
    audit, count = Path(sys.argv[1]), int(sys.argv[2])
    by_class = {}
    for line in io.open(audit, encoding="utf-8", newline="").read().split("\n")[1:]:
        if line:
            path, want, cls, got = line.split("\t")
            by_class.setdefault(cls, []).append((path, want))
    random.seed(20261125)
    agree = disagree = 0
    for cls, rows in sorted(by_class.items()):
        for path, want in sorted(random.sample(rows, min(count, len(rows)))):
            blob = git_blob(path)
            work = (BUNDLE / path).read_bytes() if (BUNDLE / path).is_file() else None
            blob_sha = hashlib.sha256(blob).hexdigest() if blob is not None else None
            work_sha = hashlib.sha256(work).hexdigest() if work is not None else None
            crlf_sha = hashlib.sha256(blob.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")).hexdigest() if blob is not None else None
            if cls == "exact":
                ok = blob_sha == want
            elif cls == "crlf_restore":
                ok = blob is not None and blob_sha != want and crlf_sha == want and work_sha == want
            elif cls == "missing":
                ok = blob is None and work is None
            else:
                ok = blob is not None and blob_sha != want and crlf_sha != want
            agree += ok
            disagree += not ok
            print("%-13s %-4s blob %s  work %s  crlf %s  %s" % (
                cls, "ok" if ok else "NO", (blob_sha or "-")[:12], (work_sha or "-")[:12], (crlf_sha or "-")[:12], path[-70:]))
    print("agree %d, disagree %d" % (agree, disagree))


if __name__ == "__main__":
    main()
