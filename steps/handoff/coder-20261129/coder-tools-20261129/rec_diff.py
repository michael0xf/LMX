"""Compare the outputs of two build records (a step's record.txt): for every output named in both, say whether the
files are equal as bytes, equal after CRLF -> LF, and equal after the stage folder name is normalized.

    python rec_diff.py RECORD_A RECORD_B [NAME_A NAME_B]
"""
import re
import sys
from pathlib import Path


def outs(record):
    rows = {}
    for line in Path(record).read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"\s+out\s+([0-9a-f]{64})\s+(\S+)", line)
        if m:
            rows[m.group(2).replace("\\", "/")] = m.group(1)
    return rows


def read(path):
    p = Path(path)
    return p.read_bytes() if p.exists() else None


def main():
    a, b = outs(sys.argv[1]), outs(sys.argv[2])
    na = sys.argv[3] if len(sys.argv) > 3 else "coder-gate-build-01"
    nb = sys.argv[4] if len(sys.argv) > 4 else "coder-d7-build-02"
    # key: the path with the stage folder replaced by STAGE; value: (hash, real path)
    a = {p.replace(na, "STAGE"): (h, p) for p, h in a.items()}
    b = {p.replace(nb, "STAGE"): (h, p) for p, h in b.items()}
    same_bytes = same_lf = same_name = only_stage = crlf_a = crlf_b = 0
    rest = []
    for path in sorted(set(a) & set(b)):
        if path not in b:
            continue
        ha, pa = a[path]
        hb, pb = b[path]
        if ha == hb:
            same_bytes += 1
            continue
        other = pb
        da, db = read(pa), read(other)
        if da is None or db is None:
            rest.append(("MISSING", path))
            continue
        if b"\r\n" in da:
            crlf_a += 1
        if b"\r\n" in db:
            crlf_b += 1
        la, lb = da.replace(b"\r\n", b"\n"), db.replace(b"\r\n", b"\n")
        if la == lb:
            same_lf += 1
            continue
        if la.replace(na.encode(), b"STAGE") == lb.replace(nb.encode(), b"STAGE"):
            same_name += 1
            continue
        rest.append(("DIFF", path.split("/")[-1]))
    print("outputs in both: %d; equal bytes: %d; equal after CRLF->LF: %d; equal after the stage name is normalized: %d; other: %d"
          % (len(set(a) & set(b)), same_bytes, same_lf, same_name, len(rest)))
    print("files with CRLF among the differing: A %d, B %d" % (crlf_a, crlf_b))
    for kind, name in rest[:60]:
        print("  %s %s" % (kind, name))


if __name__ == "__main__":
    main()
