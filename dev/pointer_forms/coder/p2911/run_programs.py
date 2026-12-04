"""Run given programs on one Graph tool in the lmx-dev sandbox slot and print what each printed.

    python -I -B dev/pointer_forms/coder/p2911/run_programs.py GRAPH NEW_OUTPUT_DIR [--op run|native|forced|check] FILE [FILE ...]

coder, 4 December 2026. A lead's reading tool. The default operation is `run FILE 1 Case\\run` (the form of the
declaration controls); `--op native` and `--op forced` emit L1 for the entry `Case\\run`; `--op check` is the system
check of the file. Everything goes through check_scope.observe. One line per file: the name, the phase (`ok`, `run-N`,
`build-N`, `emit-N`, `exit-N`), whether an L1 file was written, and the lines of the graph printed after the run that
hold a `seen` field. The logs stay in the output directory.
"""
import sys
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
sys.path.insert(0, str(ROOT / "dev/pointer_forms/codex/p2911"))
from check_scope import observe


def main():
    graph = Path(sys.argv[1]).resolve(strict=True)
    out = Path(sys.argv[2])
    rest = sys.argv[3:]
    operation = "run"
    if rest and rest[0] == "--op":
        operation = rest[1]
        rest = rest[2:]
    if operation not in ("run", "native", "forced", "check"):
        raise SystemExit("unknown operation " + operation)
    out.mkdir(parents=True, exist_ok=False)
    for name in rest:
        source = Path(name).resolve(strict=True)
        try:
            phase, names, lines, has_l1 = observe(graph, out, source, "Case\\run", operation)
        except Exception as error:
            phase, names, lines, has_l1 = "ERROR " + str(error)[:80], [], [], False
        seen = [line for line in lines if "seen" in line]
        print("%-44s %-8s %-9s L1=%d %s" % (source.name, operation, phase, int(has_l1), " | ".join(seen)), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
