"""Add the readable kernel to each distribution, plus a native Tool and modules to Full."""
from copy import copy
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile, ZipInfo
import universal

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools/embedded"))
import publish as previews


def require(ok, label):
    if not ok:
        raise ValueError(label)


def select(name):
    for platform in ("windows-nt4-x86", "freedos-x86"):
        if name.endswith("-" + platform + ".zip"):
            return platform
    if name.startswith("LMX-Preview-"):
        return "linux-riscv64-musl" if name.endswith("-musl-graphics.zip") else "linux-x86_64"
    match = re.fullmatch(r'LMX-(?:(?:Compact-)?Terminal-|Compact-|Embedded-)?\d+-(?:abi1-)?r\d+-(linux-x86_64|linux-riscv64-musl|windows-x64|macos-arm64|macos-x86_64|android(?:-arm64|-x86_64)?)\.zip', name)
    require(match, name)
    return "android-arm64" if match[1] == "android" else match[1]


def acquire(target, request, work):
    inputs = []
    for name, pin in request["packages"].items():
        if select(name) != target:
            continue
        path = work / name
        run = str(pin["run"])
        require(run.isdecimal(), run)
        subprocess.run([sys.executable, "-B", "tools/verify_platform_run.py", run, name], check=True)
        subprocess.run(["gh", "run", "download", run, "-n", path.stem, "-D", work / path.stem], check=True)
        original = work / path.stem / name
        require(not original.is_symlink() and sha256(original.read_bytes()).hexdigest() == pin["sha256"], name)
        original.rename(path)
        inputs.append(path)
    for port, pin in request.get("ports", {}).items():
        require(port in previews.PORTS, port)
        name = "LMX-Preview-" + request["previewVersion"] + "-" + port + ".zip"
        if select(name) != target:
            continue
        path = work / name
        previews.prepare(request["previewInput"], port, pin, path, require_abi=True)
        inputs.append(path)
    require(inputs, target)
    return inputs


def write_file(archive, name, data, executable=False):
    info = ZipInfo(name, (2000, 1, 1, 0, 0, 0))
    info.create_system = 3
    info.external_attr = (0o100755 if executable else 0o100644) << 16
    if name.endswith((".tar.gz", "LIBS.TGZ")):
        archive.writestr(info, data, ZIP_STORED)
    else:
        archive.writestr(info, data, ZIP_DEFLATED, compresslevel=7)


def package(target, src, compact, work, out):
    full = not src.name.startswith(("LMX-Compact-", "LMX-Embedded-"))
    folder = out / src.stem
    folder.mkdir(parents=True, exist_ok=False)
    dest = folder / src.name
    tree = work / ("full" if full else "compact")
    if src.name.endswith("-wasm-wasi-node.zip"):
        tree = work / "wasm"
        if not tree.exists():
            tree.mkdir()
            for path in (work / "full").iterdir():
                if path.name != "abi":
                    (shutil.copytree if path.is_dir() else shutil.copy2)(path, tree/path.name)
            universal.deliver(tree, "wasm-wasi-node")
    expected = {}
    with ZipFile(src) as old, ZipFile(dest, "x") as new:
        names = old.namelist()
        root = next((p for p in ("LMX/", "LMX-Embedded/", "LMX-MIR/") if all(n.startswith(p) for n in names)), "")
        abi = root + ("abi/" if full else "")
        require(abi + "bindings/files.txt" in names, src.name)
        for item in old.infolist():
            name = item.filename
            require(name not in expected and not name.startswith("/") and ".." not in name.split("/"), name)
            require(name.rsplit("/", 1)[-1].lower() not in ("c2m", "python", "python.exe", "gcc", "gcc.exe", "clang", "clang.exe", "tcc", "tcc.exe"), name)
            data = old.read(item)
            if name == "LMX/PACKAGE.LMX" and src.name.startswith("LMX-Preview-"):
                data = data.replace(b'233-r18', b'233-r19')
            expected[name] = (sha256(data).digest(), item.external_attr)
            new.writestr(copy(item), data, compresslevel=7)
        for file in sorted(tree.rglob("*")):
            if file.is_dir():
                continue
            require(file.is_file() and not file.is_symlink(), file)
            name = root + file.relative_to(tree).as_posix()
            if name in expected and name.startswith(abi + "full/"):
                # Android terminal carries the exact client image it linked.
                continue
            require(name not in expected, name)
            data = file.read_bytes()
            executable = bool(file.stat().st_mode & 0o111)
            write_file(new, name, data, executable)
            expected[name] = (sha256(data).digest(), new.getinfo(name).external_attr)
        if full:
            suffix = ".exe" if target == "windows-x64" else ""
            require(root + "LMX-Tool/lmx" + suffix in expected, dest.name)
            require(root + "core/lmx-dev/libraries/api/table.lm2" in expected, dest.name)
            if not target.startswith("android") and target != "linux-riscv64-musl":
                cli = "lmx-cli" + suffix
                lib = "lmx.dll" if suffix else "liblmx.dylib" if target.startswith("macos") else "liblmx.so"
                with ZipFile(compact) as client:
                    if not src.name.startswith("LMX-Preview-"):
                        require(client.read("LMX/" + lib) == old.read(abi + lib), lib)
                    data = client.read("LMX/" + cli)
                require(abi + cli not in expected, cli)
                write_file(new, abi + cli, data, True)
                expected[abi + cli] = (sha256(data).digest(), new.getinfo(abi + cli).external_attr)
        else:
            require(not any(n.startswith((root + "LMX-Tool/", root + "core/lmx-dev/libraries/")) for n in expected), src.name)
    with ZipFile(dest) as archive:
        for item in archive.infolist():
            require((sha256(archive.read(item)).digest(), item.external_attr) == expected.pop(item.filename), item.filename)
        require(not expected, expected.keys())
        paths = ("src/kernel", "src/tool", "lmx-dev/kernel-3/kernel", "lmx-dev/kernel-3/recipe.lm2", "lmx-dev/kernel-3/tool-program.lm2")
        tracked = subprocess.check_output(["git", "ls-files", "-z", "--", *paths]).decode().split("\0")
        for file in filter(None, tracked):
            require(archive.read(root + "core/" + file) == Path(file).read_bytes(), file)
        print(dest.name, len(tracked)-1, "kernel and recipe files checked")
    digest = sha256(dest.read_bytes()).hexdigest()
    line = f"{digest}  {dest.name}\n"
    (folder / "SHA256SUMS").write_text(line, encoding="ascii")
    print(line, end="", flush=True)


def legacy(inputs, work):
    payload = universal.deliver(work / "libs")
    for src in inputs:
        folder = Path("dist") / src.stem
        folder.mkdir(parents=True)
        dest = folder / src.name
        shutil.copyfile(src, dest)
        if not src.name.startswith("LMX-Compact-"):
            with ZipFile(dest, "a") as archive:
                write_file(archive, "LMX/LIBS.TGZ", payload.read_bytes())
            with ZipFile(dest) as archive:
                require(archive.testzip() is None, dest.name)
                require(sha256(archive.read("LMX/LIBS.TGZ")).hexdigest() == universal.digest(payload), dest.name)
        line = f"{universal.digest(dest)}  {dest.name}\n"
        (folder / "SHA256SUMS").write_text(line, encoding="ascii")
        print(line, end="", flush=True)


def outputs(inputs):
    with open(os.environ["GITHUB_OUTPUT"], "a") as out:
        require(len(inputs) <= 8, "Too many release artifacts in one job")
        for i, path in enumerate(inputs):
            print(f"file{i}={path.stem}", file=out)


def main():
    target = sys.argv[1]
    request = json.loads(Path(".github/kit-inputs.json").read_text())
    work = Path(os.environ["RUNNER_TEMP"]) / "kits"
    work.mkdir()
    inputs = acquire(target, request, work)
    if target in ("freedos-x86", "windows-nt4-x86"):
        legacy(inputs, work)
        return outputs(inputs)
    compact, = [p for p in inputs if p.name.startswith("LMX-Compact-Terminal-")]
    for flavor in ("compact", "full"):
        args = ["--mac"] if target.startswith("macos-") else []
        if flavor == "full":
            args.append("--full")
        subprocess.run([sys.executable, "-B", "tools/platforms/source-kit.py", work / flavor / "core", *args], check=True)
    tool = "linux-riscv64" if target == "linux-riscv64-musl" else target
    subprocess.run(["bash", "tools/platforms/kit-tool.sh", tool, work / "full/LMX-Tool"], check=True)
    if target in ("linux-x86_64", "windows-x64", "macos-arm64", "macos-x86_64"):
        shutil.copyfile("tools/platforms/rebuild-kit.py", work / "full/rebuild-kit.py")
    universal.deliver(work / "full", target)
    for src in inputs:
        package(target, src, compact, work, Path("dist"))
    outputs(inputs)


if __name__ == "__main__":
    main()
