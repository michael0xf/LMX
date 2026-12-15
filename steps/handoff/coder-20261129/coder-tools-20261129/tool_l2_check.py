# By-hand L2 translation of the tool program (the unit lmxtool_methods with its parts), as build-self starts it:
# the first command line of the record of a previous attempt is taken, its header and output paths are redirected
# into CHECK_DIR, and the frontend is run with cwd = STAGE/src. Working tool of coder (2026-11-27).
#   python -I tool_l2_check.py RECORD_TXT CHECK_DIR
import io
import os
import subprocess
import sys


def main():
    record, check = sys.argv[1], sys.argv[2]
    first = io.open(record, encoding="utf-8", errors="replace").read().splitlines()[0]
    assert first.startswith("$ "), first[:80]
    args = first[2:].split(" ")
    os.makedirs(check, exist_ok=True)
    out_index = args.index("--header") + 1
    header = os.path.join(check, "lmxtool_methods.h.lm1")
    args[out_index] = header
    out = os.path.join(check, "lmxtool_methods.lm1")
    args[-1] = out
    cwd = os.path.join(os.path.dirname(os.path.dirname(record)), "src")
    log = io.open(out + ".log", "w", encoding="utf-8", newline="\n")
    done = subprocess.run(args, cwd=cwd, stdout=log, stderr=subprocess.STDOUT)
    log.close()
    print("tool unit: frontend exit %d | parts %d | cwd %s" % (done.returncode, args.count(".lm2") - 0, cwd))
    for line in io.open(out + ".log", encoding="utf-8", errors="replace").read().splitlines():
        if "l2trans" in line:
            print("  " + line[:400])


if __name__ == "__main__":
    main()
