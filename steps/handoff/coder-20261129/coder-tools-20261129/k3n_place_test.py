"""Place the K3n kernel self-test and its suite row: repository -> stage -> package; the small list of the kernel
self-tests of the graph for the stage. Writes only what is listed; every step is checked before it is written.

    python k3n_place_test.py
"""
import hashlib
import io
import os
import shutil

REPO = "C:/Nyasha_Planet/LMX"
STAGE = REPO + "/build2/codex_fix250generationchain01/coder-k3n-build-01"
PKG = REPO + "/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/w21-7-k3-structure-coder"
TEST = "tests/dyn/graph_structure_result.lm2"
OLD = b"machine\tdyn/graph_context_ownership.lm2\t7\tnf\twc_graph_context_check\n"
NEW = OLD + b"machine\tdyn/graph_structure_result.lm2\t7\tnf\tgsr_check\n"


def main():
    data = open(REPO + "/selfbuild/" + TEST, "rb").read()
    assert b"\r" not in data and data.endswith(b"\n") and not data.startswith(b"\xef\xbb\xbf")
    for target in (STAGE + "/" + TEST, PKG + "/out/selfbuild/" + TEST):
        os.makedirs(os.path.dirname(target), exist_ok=True)
        shutil.copyfile(REPO + "/selfbuild/" + TEST, target)
    print("%s  %s" % (hashlib.sha256(data).hexdigest()[:16], TEST))
    for path in (REPO + "/selfbuild/tests/full-suite.tsv", STAGE + "/tests/full-suite.tsv"):
        raw = open(path, "rb").read()
        if NEW in raw:
            print("already there: " + path)
            continue
        assert raw.count(OLD) == 1 and b"graph_structure_result" not in raw and b"\r" not in raw, path
        with open(path, "wb") as handle:
            handle.write(raw.replace(OLD, NEW))
        print("%s  %s" % (hashlib.sha256(raw.replace(OLD, NEW)).hexdigest()[:16], path))
    with io.open(STAGE + "/tests/full-suite.tsv", encoding="utf-8", newline="") as handle:
        lines = handle.read().split("\n")
    rows = [line for line in lines if "\tdyn/graph_" in line]
    with io.open(STAGE + "/tests/k3n-graph.tsv", "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(rows) + "\n")
    print("%d rows of the kernel self-tests:" % len(rows))
    for row in rows:
        print("   " + row)


if __name__ == "__main__":
    main()
