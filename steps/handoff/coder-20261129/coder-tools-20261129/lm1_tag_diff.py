# The generated L1 of every module of two stages, compared with the identity tags folded away (the tags
# `L2S%08X%08X_` and `l2_u%08X%08X_m%d` are a hash of the path of the module's source, so two stages in different
# folders never spell them alike). The receipt that two producers read the same sources into the same trees.
#   python -I lm1_tag_diff.py STAGE_A STAGE_B
import hashlib
import os
import re
import sys

TAG = re.compile(rb"(L2S[0-9A-F]{16}_|l2_u[0-9A-F]{16}_m\d+)")


def folded(path):
    return hashlib.sha256(TAG.sub(b"TAG", open(path, "rb").read()).replace(b"\r\n", b"\n")).hexdigest()


def main():
    a, b = sys.argv[1:3]
    fa = os.path.join(a, "src", "l2src")
    fb = os.path.join(b, "src", "l2src")
    names = sorted(n for n in os.listdir(fa) if n.endswith(".lm1") and os.path.exists(os.path.join(fb, n)))
    equal = 0
    for name in names:
        da, db = folded(os.path.join(fa, name)), folded(os.path.join(fb, name))
        if da == db:
            equal += 1
        else:
            print("DIFFERS", name, da[:12], db[:12])
    only_a = sorted(n for n in os.listdir(fa) if n.endswith(".lm1") and not os.path.exists(os.path.join(fb, n)))
    only_b = sorted(n for n in os.listdir(fb) if n.endswith(".lm1") and not os.path.exists(os.path.join(fa, n)))
    print("LM1 modules in both %d | equal with the tags folded %d | differ %d | only in %s: %s | only in %s: %s"
          % (len(names), equal, len(names) - equal, os.path.basename(a), " ".join(only_a) or "none", os.path.basename(b), " ".join(only_b) or "none"))


if __name__ == "__main__":
    main()
