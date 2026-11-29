# Compare two frontends on tiny L2 probes: the first diagnostic line of each. Working tool of coder (2026-11-27).
#   python -I fe_compare.py FRONTEND_A FRONTEND_B STAGE_SRC PROBE_DIR OUT_DIR NAME...
import io
import os
import subprocess
import sys


def run(frontend, stage_src, probe, out, tag):
    header = "l2src/z_probe_%s_%s.h.lm1" % (tag, os.path.basename(probe))
    target = os.path.join(out, os.path.basename(probe) + "." + tag + ".lm1")
    args = [frontend, "0", "entry", "0", "--", "--library", "--machine", "z_probe", "--header", header, probe,
            "l2src/convert.lm2", "l2src/primitive.lm2", target]
    p = subprocess.run(args, cwd=stage_src, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=300)
    text = (p.stdout + p.stderr).decode("utf-8", "replace").replace("\r\n", "\n")
    lines = [l for l in text.split("\n") if l.startswith("l2trans") and "l2_eternal_driver" not in l]
    return p.returncode, (lines[0] if lines else "(no diagnostic line)")


def main():
    fa, fb, stage_src, probe_dir, out = sys.argv[1:6]
    os.makedirs(out, exist_ok=True)
    for name in sys.argv[6:]:
        probe = os.path.join(probe_dir, name + ".lm2")
        ra = run(fa, stage_src, probe, out, "a")
        rb = run(fb, stage_src, probe, out, "b")
        print("%-14s A: %s | B: %s %s" % (name, ra[1][:150], rb[1][:150], "" if ra[1] == rb[1] else "  <<< DIFFERENT"))
        print("               src: %s" % io.open(probe, encoding="utf-8").read().replace("\n", "~"))


if __name__ == "__main__":
    main()
