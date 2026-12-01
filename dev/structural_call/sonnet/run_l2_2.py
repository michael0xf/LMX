import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path("C:/Nyasha_Planet/LMX")
HERE = Path(__file__).resolve().parent
OUT = Path("C:/Nyasha_Planet/LMX/build2/sonnet-callable-20261129")
WORK = OUT / "l2-2"
WORK.mkdir(parents=True, exist_ok=True)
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

observations = {}
for f in sorted((HERE / "l2-2").glob("*.lm2")):
    label = f.stem
    case = WORK / label
    case.mkdir(exist_ok=True)
    h = case / (label + ".h.lm1")
    lm1 = case / (label + ".lm1")
    c = case / (label + ".c")
    exe = case / (label + ".exe")
    steps = [
        ("L2", src, [FRONT, "0", "entry", "0", "--", "--library", "--machine", "main", "--header", h, f, "l2src/convert.lm2", "l2src/primitive.lm2", lm1]),
        ("Header", case, [BACK, "--unit-root", case, h.name, label + ".lm1.h"]),
        ("C", case, [BACK, "--unit-root", case, lm1.name, c.name]),
        ("Link", case, [GCC, "-std=gnu11", "-O0", "-Werror=implicit-function-declaration", "-Werror=incompatible-pointer-types", c.name, "-o", exe.name]),
        ("Run", case, [exe]),
    ]
    records = {}
    for phase, cwd, argv in steps:
        log = case / (phase + ".log")
        status = invoke(cwd, argv, log)
        records[phase] = status
        if status != 0:
            records["diagnostic"] = log.read_text(encoding="utf-8",errors="replace").strip().splitlines()[-12:]
            break
    observations[label] = records
    print(label, json.dumps(records), flush=True)
(WORK.parent / "results-l2-2.json").write_text(json.dumps(observations, indent=2) + "\n", encoding="utf-8")
