"""Build the portable Full kit. No native input or MPI installation required."""
import hashlib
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
                 "ports/README.md", "README.md", "extra/check.mjs", "check-node.mjs", "network.mjs",
                 "scientific.mjs", "host/db-check.mjs", "host/portable.mjs"):
        dest = "host/index.mjs" if name == "host/portable.mjs" else name
        (abi/dest).parent.mkdir(exist_ok=True)
        shutil.copyfile(HERE/name, abi/dest)
    catalog = (HERE.parents[1]/"full/archives.txt").read_text().splitlines()
    reactor = data("reactor.json")
    wasm = set()
    modules = {}

    def record(name, archives, expected=None):
        digest = hashlib.sha256((abi/name).read_bytes()).hexdigest()
        if (expected and expected != digest) or wasm.intersection(archives):
            raise ValueError("Changed module or duplicate provider: " + name)
        modules[name] = dict(archives=sorted(archives), sha256=digest)
        wasm.update(archives)

    # These names identify entries in the project catalogue. Only the static
    # archives listed in contents.json are shipped as standalone .a files.
    # klib exports ksplit_core and has a dedicated test. Its transport is
    # partial. KANN uses the separate parallel kernel below.
    main = set(reactor["linked"]) - set(reactor["partial"])
    if "liblmx_klib.a" in reactor["linked"]:
        main.add("liblmx_klib.a")
    record("libraries.wasm", main, reactor["sha256"])
    for key in ("science", "db", "event"):
        info = data(f"{key}/{key}.json")
        record(f"{key}/{key}.wasm", info["archives"], info["sha256"])
    record("mpi/pnetcdf.wasm", ["libpnetcdf.a"], (abi/"mpi/pnetcdf.sha256").read_text().strip())
    record("threads/pool.wasm", ["liblmx_kann.a", "liblmx_sys_tinycthread.a",
                                 "liblmx_klib_threads.a", "liblmx_cute_sync.a"])
    record("system/text.wasm", ["libapr-1.a", "libaprutil-1.a", "liblmx_extras_tinyfiledialogs.a",
                                "liblmx_klib_posix.a"])
    record("system/media.wasm", ["libSDL3.a", "liblmx_cute_sound.a"])
    record("system/jit.wasm", ["liblmx_sljit.a"])
    node = {"libcrypto.a": "node:crypto", "libssl.a": "node:tls"}
    inventory = data("contents.json")
    if (len(set(catalog)) != 198 or wasm | set(node) != set(catalog) or wasm.intersection(node)
            or set(inventory["present"]) != set(reactor["linked"]) | set(reactor["unlinked"])
            or set(inventory["missing"]) != set(catalog) - set(inventory["present"])):
        raise ValueError(f"Invalid coverage: missing {set(catalog) - wasm - set(node)}, extra {wasm-set(catalog)}")
    providers = dict(archives=sorted(catalog), wasm=sorted(wasm), node=sorted(node),
                     modules=modules, builtins=node)
    (abi/"providers.json").write_text(json.dumps(providers, indent=2) + "\n")
    inventory["files"] = sorted(p.relative_to(abi).as_posix() for p in abi.rglob("*")
                                if p.is_file() and p != abi/"contents.json")
    if any(Path(name).suffix.lower() in {".so",".dll",".exe",".node",".dylib"} for name in inventory["files"]):
        raise ValueError("Native dependency in portable kit")
    (abi/"contents.json").write_text(json.dumps(inventory, indent=2) + "\n")
    print(f"Distinct library coverage: {len(wasm)} WASM + {len(node)} Node = {len(catalog)}")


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
    abi, source = (Path(p).resolve() for p in sys.argv[1:])
    for step in ("ports/", "extra/", "", "workers/", "threads/", "system/", "science/", "mpi/",
                 "db/", "event/", "clients/", "sftp/"):
        subprocess.run([sys.executable, "-B", HERE/(step+"build.py"), abi], check=True)
    index(abi)
    demo(abi.parents[1], source)
