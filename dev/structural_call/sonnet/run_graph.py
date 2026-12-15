"""Run the graph probes on the accepted graph tool: `run FILE 1 Main` (interpreter route)."""
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = Path(__file__).resolve().parent
OUT = Path("C:/Nyasha_Planet/LMX/build2/sonnet-callable-20261129")
WORK = OUT
(OUT / "graph").mkdir(parents=True, exist_ok=True)
TOOL = ROOT / "build2/coder-grammar-20261127/stage-p0a2-fu-02/coder-p0a2f02-graph02/graph_trans-prod.exe"
results = {"tool": str(TOOL), "sha256": hashlib.sha256(TOOL.read_bytes()).hexdigest(), "cases": {}}
for source in sorted((HERE / "graph").glob("*.lm3")):
    argv = [str(TOOL), "0", "entry", "0", "--", "run", str(source), "1", "Main"]
    try:
        run = subprocess.run(argv, cwd=WORK, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=60)
        out = run.stdout.decode("utf-8", "replace")
        (WORK / "graph" / (source.stem + ".log")).write_text(out, encoding="utf-8")
        answered = [line for line in out.splitlines() if "answered" in line or "refused" in line]
        after = out.split("AFTER", 1)[1] if "AFTER" in out else ""
        seen = [line.strip() for line in after.splitlines() if line.strip().startswith(("int: seen", "int: steps"))]
        record = {"exit": run.returncode, "answered": answered, "after": seen}
    except subprocess.TimeoutExpired:
        record = {"exit": "timeout"}
    results["cases"][source.stem] = record
    print(source.stem, json.dumps(record, ensure_ascii=False))
(WORK / "results-graph.json").write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
