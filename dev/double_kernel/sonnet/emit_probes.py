"""The graph emitter (`emit FILE OUT native|forced`) over the same probes; nothing is compiled."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = Path(__file__).resolve().parent
WORK = ROOT / "build2/sonnet-double-20261129"
TOOL = ROOT / "build2/coder-grammar-20261127/stage-p0a2-fu-02/coder-p0a2f02-graph02/graph_trans-prod.exe"

results = {"tool": str(TOOL), "sha256": hashlib.sha256(TOOL.read_bytes()).hexdigest(), "cases": {}}
(WORK / "emit").mkdir(exist_ok=True)
for source, route in [(s, r) for s in sorted((HERE / sys.argv[1]).glob("*.lm3")) for r in ("native", "forced")]:
    try:
        run = subprocess.run([str(TOOL), "0", "entry", "0", "--", "emit", str(source), str(WORK / "emit" / (source.stem + "-" + route + ".lm1")), route], cwd=WORK, stdout=subprocess.PIPE,
                             stderr=subprocess.PIPE, timeout=60)
        record = {"exit": run.returncode, "stdout": run.stdout.decode("utf-8", "replace"),
                  "stderr": run.stderr.decode("utf-8", "replace")[-1500:]}
    except subprocess.TimeoutExpired:
        record = {"exit": "timeout"}
    results["cases"][source.stem + " " + route] = record
    print(source.stem, record["exit"])
(WORK / ("emit-results-" + sys.argv[1] + ".json")).write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
