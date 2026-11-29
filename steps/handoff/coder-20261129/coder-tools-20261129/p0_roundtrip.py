# Round trip of the P0 print: source -> P0 -> print -> P0 (-> print), for a parser corpus.
# Working tool of coder (2026-11-27). Read-only for the corpus; writes only under OUT_DIR.
# usage: p0_roundtrip.py GRAPH_EXE CORPUS_DIR OUT_DIR
import hashlib
import os
import subprocess
import sys


def run(exe, *args):
    p = subprocess.run([exe, "0", "entry", "0", "--", "p0", *args], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    return p.returncode, p.stdout, p.stderr


def sha(b):
    return hashlib.sha256(b).hexdigest()[:12]


def main():
    exe, corpus, out = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(os.path.join(out, "print1"), exist_ok=True)
    rows = []
    names = sorted(n for n in os.listdir(corpus) if n.endswith(".lmx"))
    for n in names:
        src_path = os.path.join(corpus, n)
        with open(src_path, "rb") as f:
            src = f.read()
        rc1, out1, err1 = run(exe, src_path)
        row = {"case": n, "rc1": rc1}
        if rc1 != 0:
            row["class"] = "REFUSED"
            row["err1"] = err1.decode("utf-8", "replace").strip().splitlines()[-1] if err1.strip() else ""
            rows.append(row)
            continue
        p1 = os.path.join(out, "print1", n + ".txt")
        with open(p1, "wb") as f:
            f.write(out1)
        rc2, out2, err2 = run(exe, p1)
        row["rc2"] = rc2
        row["src_eq_print1"] = int(src == out1)
        row["print1_eq_print2"] = int(out1 == out2)
        rc3, nodes_src, _ = run(exe, src_path, "nodes")
        rc4, nodes_p1, _ = run(exe, p1, "nodes")
        row["nodes_eq"] = int(nodes_src == nodes_p1)
        row["rc_nodes"] = "%d/%d" % (rc3, rc4)
        row["sha"] = sha(out1)[:12]
        if rc2 != 0:
            row["class"] = "REPARSE_REFUSED"
            row["err2"] = err2.decode("utf-8", "replace").strip().splitlines()[-1] if err2.strip() else ""
        elif out1 != out2:
            row["class"] = "PRINT_DIFFERS"
        elif nodes_src != nodes_p1:
            row["class"] = "NODES_DIFFER"
        elif src != out1:
            row["class"] = "SRC_DIFFERS"
        else:
            row["class"] = "ROUNDTRIP_OK"
        rows.append(row)
    with open(os.path.join(out, "roundtrip.tsv"), "w", encoding="utf-8", newline="\n") as f:
        keys = ["case", "class", "rc1", "rc2", "src_eq_print1", "print1_eq_print2", "nodes_eq", "rc_nodes", "sha", "err1", "err2"]
        f.write("\t".join(keys) + "\n")
        for r in rows:
            f.write("\t".join(str(r.get(k, "")) for k in keys) + "\n")
    from collections import Counter
    c = Counter(r["class"] for r in rows)
    print("CASES", len(rows))
    for k in sorted(c):
        print(k, c[k])


if __name__ == "__main__":
    main()
