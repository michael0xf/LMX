"""Assemble the WASI-only and optional Linux x64 providers in one Full kit."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent


def index(abi):
    def data(name):
        return json.loads((abi/name).read_text())

    for name in ("coverage.mjs", "check-all.mjs", "guest.mjs", "run.mjs", "ports/check.mjs",
                 "ports/README.md", "README.md"):
        (abi/name).parent.mkdir(exist_ok=True)
        shutil.copyfile(HERE/name, abi/name)
    catalog = (HERE.parents[1]/"full/archives.txt").read_text().splitlines()
    reactor = data("reactor.json")
    wasm = set(reactor["linked"]) - set(reactor["partial"])
    host = set(data("host/host.json")["archives"])
    inventory = data("contents.json")
    if (len(set(catalog)) != 198 or wasm | host != set(catalog)
            or set(inventory["present"]) != set(reactor["linked"]) | set(reactor["unlinked"])
            or set(inventory["missing"]) != set(catalog) - set(inventory["present"])):
        raise ValueError(f"Wrong provider coverage: missing {set(catalog) - wasm - host}, extra {(wasm|host)-set(catalog)}")
    providers = dict(archives=sorted(catalog), wasm=sorted(wasm), host=sorted(host), hostOnly=sorted(host - wasm))
    (abi/"providers.json").write_text(json.dumps(providers, indent=2) + "\n")
    inventory["files"] = sorted(p.relative_to(abi).as_posix() for p in abi.rglob("*")
                                if p.is_file() and p != abi/"contents.json")
    (abi/"contents.json").write_text(json.dumps(inventory, indent=2) + "\n")
    print(f"Distinct library coverage: {len(wasm)} WASM + {len(host - wasm)} Linux = {len(wasm | host)}")


def demo(root, source):
    target = root/"programs/services"
    shutil.copytree(HERE/"demo", target)
    (root/"LMX-Tool").mkdir(exist_ok=True)
    header = HERE/"lmx_services.h"
    shutil.copyfile(header, root/"LMX-Tool"/header.name)
    with tempfile.TemporaryDirectory() as tmp, ZipFile(source) as archive:
        work = Path(tmp)
        for path in archive.namelist():
            if path.startswith("LMX-Tool/") or path == "wasi.mjs":
                archive.extract(path, work)
        shutil.copyfile(header, work/"LMX-Tool"/header.name)
        subprocess.run(["node", "LMX-Tool/lmx.mjs", target/"recipe.lm2", target,
                        target/"program.lm2", "product"], cwd=work, check=True)
        subprocess.run(["node", "LMX-Tool/compile.mjs", "product"], cwd=work, check=True)
        for name in ("lmx.wasm", "lmx.lmx"):
            shutil.copyfile(work/"product"/name, target/name)


if __name__ == "__main__":
    abi, linux, source = (Path(p).resolve() for p in sys.argv[1:])
    for step in ("ports/build.py", "build.py", "workers/build.py", "host/build.py"):
        extra = [linux] if step == "host/build.py" else []
        subprocess.run([sys.executable, "-B", HERE/step, abi, *extra], check=True)
    index(abi)
    demo(abi.parents[1], source)
