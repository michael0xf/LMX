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
from zipfile import ZipFile

ROOTS = (
    "LICENSE", "third_party", "lmx-dev/libraries", "lmx-dev/kernel-3", "src",
    "seed", "tools", "include_languages", "docs/core_catalog", "docs/com.mtk.map",
    "docs/runtime_server", "html/c-api", "dev/k3-work/astra-web/x86",
    "dev/k3-work/astra-web/wasm", "dev/k3-work/astra-web/port-checks", ".github/workflows",
)
TAG = "lmx-downloads"
PIN = Path(".github/library-payload.json")


def digest(path):
    with path.open("rb") as stream:
        h = hashlib.sha256()
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
        return h.hexdigest()


def run(*args):
    subprocess.run(args, check=True)


def native_examples(folder, target, artifact, run_id):
    """Reuse the adapter tests for the exact same native image."""
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp)
        run("gh", "run", "download", str(run_id), "-n", artifact, "-D", source)
        if artifact.startswith("Full-test-"):
            kit, = source.glob("*.zip")
            with ZipFile(kit) as archive:
                for entry in archive.infolist():
                    if entry.filename.startswith(("abi/full/", "LMX/abi/full/")):
                        archive.extract(entry, source)
            if (source/"LMX").is_dir():
                source = source/"LMX"
            source = source/"abi/full"
        image = "liblmx_full." + ("dylib" if target.startswith("macos-") else "so")
        if not (folder/image).is_file() or digest(source/image) != digest(folder/image):
            print(target, "test kit used another image, retaining its separate diagnostics")
            return
        shutil.copytree(source, folder, dirs_exist_ok=True)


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
        listing = json.loads(subprocess.check_output([
            "gh", "api", f"repos/{repo}/actions/runs/{run_id}/artifacts?per_page=100"]))
        artifacts = {a["name"] for a in listing["artifacts"] if not a["expired"]}
        for target in item["targets"]:
            if not re.fullmatch("[a-z0-9_-]+", target):
                raise ValueError(target)
            folder = dest / target
            folder.mkdir()
            run("gh", "run", "download", str(run_id), "-n", "code-" + target, "-D", folder)
            manifest = json.loads((folder/"contents.json").read_text())
            if manifest["target"] != target or set(manifest["files"]) != {p.name for p in folder.iterdir()} - {"contents.json"}:
                raise ValueError(f"Inconsistent archive transfer for {target}")
            # Older Win64 producers shipped the MinGW runtimes only with
            # the tested L2 client. Match its DLL before reusing them.
            if (target == "windows-x64" and (folder/"lmx_full.dll").is_file()
                    and "diagnostic-win-client" in artifacts):
                with tempfile.TemporaryDirectory() as tmp:
                    tested = Path(tmp)
                    run("gh", "run", "download", str(run_id), "-n", "diagnostic-win-client", "-D", tested)
                    if digest(tested/"lmx_full.dll") != digest(folder/"lmx_full.dll"):
                        raise ValueError("Windows client used a different Full DLL")
                    for runtime in tested.glob("*.dll"):
                        destination = folder / runtime.name
                        if destination.exists():
                            if digest(runtime) != digest(destination):
                                raise ValueError(f"Conflicting Win64 runtime {runtime.name}")
                        else:
                            shutil.copy2(runtime, destination)
            for prefix in ("Full-test-196-", "libraries-"):
                if prefix + target in artifacts:
                    native_examples(folder, target, prefix + target, run_id)
                    break
            manifest["files"] = sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*")
                                       if p.is_file() and p != folder/"contents.json")
            (folder/"contents.json").write_text(json.dumps(manifest, indent=2) + "\n")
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
        tar.add("tools/full/CONTENTS.md", arcname="LMX/CONTENTS.md", filter=stable)
    with source.open("rb") as raw, dest.open("xb") as dst:
        with gzip.GzipFile(filename="", mode="wb", fileobj=dst, mtime=0, compresslevel=5) as stream:
            shutil.copyfileobj(raw, stream, 1024*1024)
    source.unlink()
    tracked = subprocess.check_output(["git", "ls-files", "-z", "--", *ROOTS])
    expect = {"LMX/"+p for p in tracked.decode().split("\0") if p}
    expect.add("LMX/CONTENTS.md")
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
                if Path(leaf).is_absolute() or ".." in Path(leaf).parts or "\\" in leaf:
                    raise ValueError(leaf)
                # Make this ABI directly accessible as well as retaining the
                # complete all-platform set for recompilation and cross builds.
                (out/leaf).parent.mkdir(parents=True, exist_ok=True)
                with src.extractfile(item) as rd, (out / leaf).open("wb") as wr:
                    shutil.copyfileobj(rd, wr)
                if leaf.endswith(".sh"):
                    (out / leaf).chmod(0o755)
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
            (binaries/"source-commit.txt").write_bytes(subprocess.check_output(["git", "rev-parse", "HEAD"]))
            assemble(Path(request["name"]), binaries)
    elif sys.argv[1] == "deliver":
        deliver(Path(sys.argv[2]), *sys.argv[3:])
    else:
        raise SystemExit("Use assemble or deliver")
