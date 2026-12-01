"""Add new files of the K3n part 2 candidate to the input listing (package out/, repository, stage) and compute the
input manifest of the three again from the listing. The new names go to the end of the listing, as the eleven fixtures
of the slice did.

    python k3n2_add_inputs.py STAGE_DIR NAME...

NAME is relative to selfbuild/ (for example tests/graph/sc_tail_later_wrong.lm3).
"""
import hashlib
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
PKG = (REPO / "build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/"
       "w21-7-k3-structure-coder-2/out/selfbuild")
STAGE = Path(sys.argv[1])
NAMES = sys.argv[2:]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    listing = (REPO / "selfbuild/inputs.list").read_bytes().decode("utf-8")
    names = listing.split("\n")[:-1]
    assert listing.endswith("\n")
    for name in NAMES:
        assert name not in names, name
        assert (REPO / "selfbuild" / name).is_file(), name
        names.append(name)
    new_listing = listing + "".join(name + "\n" for name in NAMES)
    for root in (PKG, REPO / "selfbuild", STAGE):
        for name in NAMES:
            if root != REPO / "selfbuild":
                (root / name).write_bytes((REPO / "selfbuild" / name).read_bytes())
        (root / "inputs.list").write_bytes(new_listing.encode("utf-8"))
        manifest = "\n".join("%s  %s" % (sha((REPO / "selfbuild" / name).read_bytes()), name) for name in names) + "\n"
        (root / "inputs.sha256").write_bytes(manifest.encode("utf-8"))
        print("%-20s inputs %d entries, manifest %s..." % (root.name if root != REPO / "selfbuild" else "repository", len(names), sha(manifest.encode("utf-8"))[:16]))


if __name__ == "__main__":
    main()
