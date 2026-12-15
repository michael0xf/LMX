"""On every built stage that still has a Graph tool, run the given declaration controls and print the phase of each.

    python -I -B dev/pointer_forms/coder/p2911/bracket_controls.py NEW_OUTPUT_DIR --since "DD.MM HH:MM" PROGRAM [PROGRAM ...]

coder, 4 December 2026. A lead's reading tool for the takeover after Codex: it brackets a change of behaviour by the
builds that exist, without building anything. PROGRAM is a name under dev/pointer_forms/sonnet/controls/programs
(run FILE 1 Case\\run through the lmx-dev sandbox slot, as check_scope.observe does). Only the stages whose Graph tool
is not older than the --since time (the local time of the tool) are read. One row: label, local time of the tool,
then the phase of every program.
"""
import sys
import time
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
sys.path.insert(0, str(ROOT / "dev/pointer_forms/codex/p2911"))
from check_scope import observe

PROGRAMS = ROOT / "dev/pointer_forms/sonnet/controls/programs"


def main():
    out = Path(sys.argv[1])
    since = sys.argv[3] if len(sys.argv) > 3 and sys.argv[2] == "--since" else None
    names = sys.argv[4:] if since else sys.argv[2:]
    since_stamp = time.mktime(time.strptime("2026 " + since, "%Y %d.%m %H:%M")) if since else 0.0
    out.mkdir(parents=True, exist_ok=False)
    stages = []
    for stage in (ROOT / "build2/opus-lw").glob("stage-*"):
        label = stage.name[len("stage-"):]
        graph = stage / f"opus-{label}-graph02" / "graph_trans-prod.exe"
        if graph.is_file() and graph.stat().st_mtime >= since_stamp:
            stages.append((graph.stat().st_mtime, label, graph))
    stages.sort()
    print("label\ttool time\t" + "\t".join(names))
    for stamp, label, graph in stages:
        work = out / label
        work.mkdir()
        row = []
        for name in names:
            try:
                phase, _, _, _ = observe(graph, work, PROGRAMS / (name + ".lm3"), "Case\\run", "run")
            except Exception as error:  # the row names the failure; the lead reads the log
                phase = "ERROR " + str(error)[:70]
            row.append(phase)
        print(label + "\t" + time.strftime("%d.%m %H:%M", time.localtime(stamp)) + "\t" + "\t".join(row), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
