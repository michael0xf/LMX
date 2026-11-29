"""Calibration of the speed measure: one run of each program with N iterations on each Graph, the time of the run and
the exit. Unbuffered output.

    python -u k3n_bench_probe.py N [program ...]
"""
import io
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import k3n_bench  # noqa: E402

OUT = k3n_bench.OUT


def main():
    count = int(sys.argv[1])
    names = sys.argv[2:] or list(k3n_bench.PROGRAMS)
    os.makedirs(OUT, exist_ok=True)
    for name in names:
        path = "%s/%s.lm3" % (OUT, name)
        with io.open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(k3n_bench.source(name, count))
        for label, graph in k3n_bench.SETS.items():
            if name == "block" and label == "baseline":
                continue
            spent, code = k3n_bench.run(graph, path)
            print("%-10s %-10s N %d: %.3f s, %.1f us per iteration, exit %d" % (
                name, label, count, spent, spent * 1e6 / count, code), flush=True)


if __name__ == "__main__":
    main()
