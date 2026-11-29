"""Second placement of the K3n part 2 candidate after a change of the kernel text alone (a comment): the package's
kernel goes to the repository working tree and to the stage (the stage may hold the previous candidate), and the
input manifest of the package, of the repository and of the stage is computed again from the listing.

    python k3n2_restage.py STAGE_DIR PREVIOUS_KERNEL_SHA16

The other files (the kernel self-test, the eleven fixtures) are not touched: they are where prepare_k3n2_pkg.py
put them.
"""
import hashlib
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
PKG = (REPO / "build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/"
       "w21-7-k3-structure-coder-2")
RUN = "src/l2src/lmx_graph_run.lm2"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    stage = Path(sys.argv[1])
    previous = sys.argv[2]
    data = (PKG / "out/selfbuild" / RUN).read_bytes()
    for path in (REPO / "selfbuild" / RUN, stage / RUN):
        have = sha(path.read_bytes())[:16]
        if have not in (previous, sha(data)[:16]):
            raise SystemExit("neither the previous nor the new candidate in %s: %s" % (path, have))
        path.write_bytes(data)
    print("kernel %s… placed (%s -> %s)" % (sha(data)[:16], previous, sha(data)[:16]))
    for root in (PKG / "out/selfbuild", REPO / "selfbuild", stage):
        listing = (root / "inputs.list").read_bytes().decode("utf-8")
        names = listing.split("\n")[:-1]
        assert listing.endswith("\n")
        lines = ["%s  %s" % (sha((REPO / "selfbuild" / name).read_bytes()), name) for name in names]
        manifest = "\n".join(lines) + "\n"
        (root / "inputs.list").write_bytes(listing.encode("utf-8"))
        (root / "inputs.sha256").write_bytes(manifest.encode("utf-8"))
        print("%-36s inputs %d entries, manifest %s…" % (root.name if root != REPO / "selfbuild" else "repository", len(names), sha(manifest.encode("utf-8"))[:16]))


if __name__ == "__main__":
    main()
