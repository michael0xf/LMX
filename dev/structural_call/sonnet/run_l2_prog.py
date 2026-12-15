import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = Path(__file__).resolve().parent
OUT = Path("C:/Nyasha_Planet/LMX/build2/sonnet-callable-20261129")
WORK = OUT / "prog"
BASE = OUT
PIN = json.loads((ROOT / "dev/application_sandboxes/check_coverage/toolchain.json").read_text(encoding="utf-8"))
STAGE = ROOT / PIN["stage"]
FRONT = STAGE / PIN["frontend"]
BACK = STAGE / PIN["backend"]
GCC = Path("C:/Qt/Tools/mingw1310_64/bin/gcc.exe")

def sha(path):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()

for name in ("inputs.sha256", PIN["frontend"], PIN["backend"]):
    if sha(STAGE / name) != PIN["sha256"][name]:
        raise SystemExit(f"Pin differs: {name}")
manifest = ROOT / PIN["stageManifest"]
if sha(manifest) != PIN["stageManifestSha256"]:
    raise SystemExit("Stage manifest differs")
for line in manifest.read_text(encoding="ascii").splitlines():
    digest, name = line.split("  ", 1)
    if sha(STAGE / name) != digest:
        raise SystemExit(f"Stage file differs: {name}")

src = WORK / "src"
if not src.exists():
    shutil.copytree(STAGE / "src", src)

def invoke(cwd, argv, log):
    result = subprocess.run([str(arg) for arg in argv], cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=25)
    log.write_bytes(result.stdout)
    return result.returncode

WORK.mkdir(parents=True, exist_ok=True)
observations = {}
files = sorted((HERE / "l2").glob("*.lm2")) + sorted((HERE / "l2-2").glob("*.lm2"))
for f in files:
    case = WORK / f.stem
    case.mkdir(exist_ok=True)
    lm1 = case / (f.stem + ".lm1")
    log = case / "L2.log"
    status = invoke(src, [FRONT, "0", "entry", "0", "--", f, "l2src/convert.lm2", "l2src/primitive.lm2", lm1], log)
    lines = [l for l in log.read_text(encoding="utf-8", errors="replace").splitlines() if l.startswith("l2trans")]
    observations[f.stem] = {"L2": status, "diagnostic": [l.split(f.name + ":")[-1] for l in lines]}
    print(f.stem, json.dumps(observations[f.stem], ensure_ascii=False), flush=True)
(BASE / "results-l2-prog.json").write_text(json.dumps(observations, indent=2) + chr(10), encoding="utf-8")
