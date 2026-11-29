# The first differing lines of one generated L1 module of two stages, with the identity tags folded
# (L2S%08X%08X_ and l2_u%08X%08X_m%d). Working tool of coder (2026-11-28).
#   python -I lm1_tag_show.py STAGE_A STAGE_B NAME.lm1 [COUNT]
import difflib
import os
import re
import sys

TAG = re.compile(rb"(L2S[0-9A-F]{16}_|l2_u[0-9A-F]{16}_m\d+)")


def lines(stage, name):
    data = open(os.path.join(stage, "src", "l2src", name), "rb").read().replace(b"\r\n", b"\n")
    return [line.rstrip(b"\n") for line in TAG.sub(b"TAG", data).split(b"\n")]


def main():
    a, b, name = sys.argv[1:4]
    count = int(sys.argv[4]) if len(sys.argv) > 4 else 12
    la, lb = lines(a, name), lines(b, name)
    print("lines %d and %d" % (len(la), len(lb)))
    shown = 0
    for index, (x, y) in enumerate(zip(la, lb)):
        if x != y:
            print("%d\n  A: %s\n  B: %s" % (index + 1, x[:230].decode("utf-8", "replace"), y[:230].decode("utf-8", "replace")))
            shown += 1
            if shown >= count:
                break
    if len(la) != len(lb):
        extra = la[len(lb):] if len(la) > len(lb) else lb[len(la):]
        print("the longer file has %d more lines; first: %s" % (len(extra), extra[0][:200] if extra else ""))


if __name__ == "__main__":
    main()
