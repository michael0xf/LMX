import subprocess, sys
from pathlib import Path
here = Path(__file__).resolve().parent
out = Path("C:/Nyasha_Planet/LMX/build2/sonnet-callable-20261129/forms/repr")
out.mkdir(parents=True, exist_ok=True)
tool = "C:/Nyasha_Planet/LMX/build2/coder-grammar-20261127/stage-p0a2-fu-02/coder-p0a2f02-graph02/graph_trans-prod.exe"
done = subprocess.run([tool, "0", "entry", "0", "--", "p0", str(here / "forms.lm2"), "flags"], cwd=out, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=60)
(out / "forms.p0.txt").write_bytes(done.stdout)
print(done.returncode)
sys.stdout.write(done.stdout.decode("utf-8", "replace"))
