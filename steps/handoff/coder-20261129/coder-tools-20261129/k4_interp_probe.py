"""Run probe programs in interpreter mode on the accepted Graph and print exit, tail and the AFTER int places.

    python k4_interp_probe.py NAME [NAME ...]

Reads probes/src/NAME.lm3 of the K4 package, writes probes/baseline-interp/NAME.log, and (with --take) writes the
AFTER block as the stage's tests/graph/NAME.expected.
"""
import io
import os
import subprocess
import sys

CF = "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01"
T = CF + "/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121"
PKG = T + "/w21-7-k4-graph-caller-coder"
STAGE = CF + "/coder-k4-build-01"
GRAPH = CF + "/sol-typed297-stable01/typed297-g2-graph/graph_trans-prod.exe"


def main():
    take = "--take" in sys.argv
    for name in [word for word in sys.argv[1:] if not word.startswith("--")]:
        source = "%s/probes/src/%s.lm3" % (PKG, name)
        log = "%s/probes/baseline-interp/%s.log" % (PKG, name)
        done = subprocess.run([GRAPH, "0", "entry", "0", "--", "run", source, "1", "Main"], capture_output=True)
        text = done.stdout.decode("utf-8", "replace").replace("\r\n", "\n")
        with io.open(log, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
            handle.write(done.stderr.decode("utf-8", "replace").replace("\r\n", "\n"))
        after = text.split("GRAPH-AFTER-BEGIN\n", 1)[1].split("\nGRAPH-AFTER-END", 1)[0] if "GRAPH-AFTER-BEGIN\n" in text else ""
        print("%-32s exit %d | %s | %s" % (name, done.returncode, " ".join(line for line in after.splitlines() if line.startswith(("int: ", "size_t: "))),
                                            text.strip().splitlines()[-1][:80]))
        if take and done.returncode == 0:
            with io.open("%s/tests/graph/%s.expected" % (STAGE, name), "w", encoding="utf-8", newline="\n") as handle:
                handle.write(after + "\n")
            with io.open("%s/tests/graph/%s.lm3" % (STAGE, name), "wb") as handle:
                handle.write(open(source, "rb").read())
            print("   taken into the stage")


if __name__ == "__main__":
    main()
