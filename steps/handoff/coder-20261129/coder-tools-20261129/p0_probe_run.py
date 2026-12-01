# Run `p0 FILE flags` of a Graph producer over every probe of a directory; write one log per probe.
# Working tool of coder (2026-11-27). usage: p0_probe_run.py GRAPH_EXE PROBE_DIR OUT_DIR
import os
import subprocess
import sys


def main():
    exe, probes, out = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(out, exist_ok=True)
    for n in sorted(os.listdir(probes)):
        if not n.endswith(".lmx"):
            continue
        p = subprocess.run([exe, "0", "entry", "0", "--", "p0", os.path.join(probes, n), "flags"],
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        text = p.stdout.decode("utf-8", "replace").replace("\r\n", "\n")
        err = p.stderr.decode("utf-8", "replace").replace("\r\n", "\n")
        # the driver's own self-check line is not part of the tree
        lines = [l for l in text.split("\n") if not l.startswith("l2_eternal_driver:")]
        err = "\n".join(l for l in err.split("\n") if not l.startswith("l2_eternal_driver:"))
        with open(os.path.join(out, n + ".log"), "w", encoding="utf-8", newline="\n") as f:
            f.write("exit %d\n" % p.returncode)
            f.write("\n".join(lines).rstrip("\n") + "\n")
            if err.strip():
                f.write("stderr: " + err.strip() + "\n")
        print(n, "exit", p.returncode)


if __name__ == "__main__":
    main()
