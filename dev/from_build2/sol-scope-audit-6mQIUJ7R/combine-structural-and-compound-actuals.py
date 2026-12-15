from pathlib import Path
import subprocess


job = Path(__file__).resolve().parent
module = Path("src/l2src/lmx_graph_run.lm2")
result = subprocess.run(
    ["git", "merge-file", "-p", job / "overlay-actual-compound-updates" / module,
     job / "tree-required-actual-writes" / module, job / "overlay-structural-written-actuals" / module],
    capture_output=True,
    check=True,
)
target = job / "overlay-joined-actual-writes" / module
target.parent.mkdir(parents=True, exist_ok=True)
target.write_bytes(result.stdout.replace(b"\r\n", b"\n"))
