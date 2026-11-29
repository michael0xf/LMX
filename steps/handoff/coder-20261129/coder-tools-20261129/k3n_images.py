"""The images (native/p.lm1 and forced/p.lm1) of the old rows of the regression: baseline against candidate, with the
paths of the run directory masked. Compares only the rows that are not of the slice.

    python k3n_images.py OUT_ROOT
"""
import hashlib
import io
import os
import sys


def text(path):
    if not os.path.isfile(path):
        return None
    with io.open(path, encoding="utf-8", errors="replace") as handle:
        return handle.read()


def masked(value, which, root):
    return value.replace("%s/%s/" % (root.replace("\\", "/"), which), "<OUT>/") if value is not None else None


def main():
    root = sys.argv[1].replace("\\", "/")
    names = sorted(name[:-8] for name in os.listdir(root + "/candidate") if name.endswith(".verdict"))
    equal = differ = missing = 0
    for name in names:
        if name.startswith("sc_nested_"):
            continue
        same = True
        seen = False
        for mode in ("native", "forced"):
            a = masked(text("%s/baseline/%s/%s/p.lm1" % (root, name, mode)), "baseline", root)
            b = masked(text("%s/candidate/%s/%s/p.lm1" % (root, name, mode)), "candidate", root)
            if a is None or b is None:
                continue
            seen = True
            if hashlib.sha256(a.encode("utf-8")).hexdigest() != hashlib.sha256(b.encode("utf-8")).hexdigest():
                same = False
        if not seen:
            missing += 1
        elif same:
            equal += 1
        else:
            differ += 1
            print("DIFFER %s" % name)
    print("old rows with an image: %d equal, %d differ; without an image: %d" % (equal, differ, missing))


if __name__ == "__main__":
    main()
