"""Distribute all library sources and all available target code together."""
import gzip
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile

ROOTS = (
    "LICENSE", "third_party", "lmx-dev/libraries", "lmx-dev/kernel-3", "src",
    "seed", "tools", "docs/core_catalog/bindings", "docs/com.mtk.map",
    "docs/runtime_server", "html/c-api", "dev/k3-work/astra-web/x86",
    "dev/k3-work/astra-web/wasm", "dev/k3-work/astra-web/port-checks", ".github/workflows",
)
TAG = "lmx-downloads"
PIN = Path(".github/library-payload.json")


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def run(*args):
    subprocess.run(args, check=True)


def fetch_code(sources, dest):
    repo = os.environ["GITHUB_REPOSITORY"]
    for item in sources:
        run_id = int(item["run"])
        meta = json.loads(subprocess.check_output(["gh", "api", f"repos/{repo}/actions/runs/{run_id}"]))
        if (meta["head_repository"]["id"] != meta["repository"]["id"] or
                meta["repository"]["full_name"] != repo or meta["head_branch"] != "main" or
                meta["event"] not in ("push", "workflow_dispatch") or
                meta["path"] != ".github/workflows/full-inventory.yml" or meta["head_sha"] != item["commit"]):
            raise ValueError("Unexpected library producer")
        for target in item["targets"]:
            if not re.fullmatch("[a-z0-9_-]+", target):
                raise ValueError(target)
            folder = dest / target
            folder.mkdir()
            run("gh", "run", "download", str(run_id), "-n", "code-" + target, "-D", folder)
            manifest = json.loads((folder/"contents.json").read_text())
            if manifest["target"] != target or set(manifest["files"]) != {p.name for p in folder.iterdir()} - {"contents.json"}:
                raise ValueError(f"Inconsistent archive transfer for {target}")
            print(target, len(manifest["present"]), "built", manifest["missing"], flush=True)


def assemble(dest, binaries):
    # No extension list, target filter, include scanner or live build directory.
    # git archive preserves licence files, executable bits and generated headers.
    dest = dest.resolve()
    source = dest.with_suffix(".tar")
    run("git", "archive", "--format=tar", "--prefix=LMX/", "-o", source, "HEAD", "--", *ROOTS)
    def stable(info):
        if not (info.isfile() or info.isdir()):
            raise ValueError(info.name)
        info.uid = info.gid = info.mtime = 0
        info.uname = info.gname = ""
        return info
    with tarfile.open(source, "a") as tar:
        tar.add(binaries, arcname="LMX/prebuilt", filter=stable)
    with source.open("rb") as raw, dest.open("xb") as dst:
        with gzip.GzipFile(filename="", mode="wb", fileobj=dst, mtime=0, compresslevel=5) as stream:
            shutil.copyfileobj(raw, stream, 1024*1024)
    source.unlink()
    tracked = subprocess.check_output(["git", "ls-files", "-z", "--", *ROOTS])
    expect = {"LMX/"+p for p in tracked.decode().split("\0") if p}
    expect.update("LMX/prebuilt/"+p.relative_to(binaries).as_posix() for p in binaries.rglob("*") if p.is_file())
    with tarfile.open(dest, "r|gz") as tar:
        for info in tar:
            if not info.isdir():
                expect.remove(info.name)
    if expect:
        raise ValueError(f"Files missing in {dest}: {sorted(expect)[:10]}")
    print(digest(dest), dest.name, sep="  ", flush=True)


def deliver(folder, target=None):
    pin = json.loads(PIN.read_text())
    name = pin["name"]
    if not re.fullmatch(r"LMX-Libraries-[0-9]+-r[0-9]+\.tar\.gz", name):
        raise ValueError(name)
    folder.mkdir(parents=True, exist_ok=True)
    archive = folder / name
    if not archive.exists():
        run("gh", "release", "download", TAG, "-p", name, "-D", folder)
    if digest(archive) != pin["sha256"]:
        raise ValueError(f"Changed libraries in {archive}")
    if target:
        prefix = f"LMX/prebuilt/{target}/"
        out = folder / "abi/full"
        out.mkdir(parents=True, exist_ok=True)
        with tarfile.open(archive, "r|gz") as src:
            for item in src:
                if not item.isfile() or not item.name.startswith(prefix):
                    continue
                leaf = item.name[len(prefix):]
                if Path(leaf).name != leaf:
                    raise ValueError(leaf)
                # Make this ABI directly accessible as well as retaining the
                # complete all-platform set for recompilation and cross builds.
                if leaf.endswith((".dll", ".so", ".dylib", ".json", ".dll.a")):
                    with src.extractfile(item) as rd, (out / leaf).open("wb") as wr:
                        shutil.copyfileobj(rd, wr)
        bindings = out/"bindings"
        bindings.mkdir(exist_ok=True)
        for p in Path("docs/core_catalog/bindings").glob("*.lm2"):
            shutil.copy2(p, bindings/p.name)
    return archive


if __name__ == "__main__":
    if sys.argv[1] == "assemble":
        request = json.loads(Path(".github/library-inputs.json").read_text())
        with tempfile.TemporaryDirectory() as tmp:
            binaries = Path(tmp)
            fetch_code(request["sources"], binaries)
            shutil.copyfile(".github/library-inputs.json", binaries/"inputs.json")
            assemble(Path(request["name"]), binaries)
    elif sys.argv[1] == "deliver":
        deliver(Path(sys.argv[2]), *sys.argv[3:])
    else:
        raise SystemExit("Use assemble or deliver")
