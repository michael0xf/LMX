"""Package the same loader, kernel and Tool in Compact and Full. Full adds all modules."""
from copy import copy
from hashlib import sha256
from io import BytesIO
import argparse
import json
import os
from pathlib import Path
import re
import runpy
import shlex
import stat
import shutil
import subprocess
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo
import full_libraries
from kit_launcher import launcher

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools/embedded"))
import publish as previews
from check_runtime import check_portable_file, check_wasi


def require(ok, label):
    if not ok:
        raise ValueError(label)


def select(name):
    if name.endswith(("-wasm-wasi-node-full.zip", "-wasm-wasi-node-host-full.zip",
                      "-wasm-wasi-node-portable-full.zip", "-wasm-wasi-node-full198.zip")):
        return "wasm-wasi-node"
    for platform in ("windows-nt4-x86", "freedos-x86"):
        if name.endswith(("-" + platform + ".zip", "-" + platform + "-full198.zip")):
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
        if target == "windows-nt4-x86" and request.get("ntFullOnly") and name.startswith("LMX-Compact-"):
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
        suffix = "-full198" if port == "wasm-wasi-node" else ""
        name = "LMX-Preview-" + request["previewVersion"] + "-" + port + suffix + ".zip"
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
    archive.writestr(info, data, ZIP_DEFLATED, compresslevel=6)


def sdk_source(name):
    """SDK examples and foreign-language bindings belong in Embedded."""
    rel = name.lower()
    if rel.endswith((".lm1", ".lm2", ".lm3", ".lmx")):
        return False
    return (rel.startswith(("bindings/", "lmx/", "fortran/", "pascal/", "python24/", "mpy/"))
            and not rel.endswith((".a", ".exe", ".o", ".so", ".dll", ".dylib", ".pyd", ".lib"))
            or rel.endswith((".c", ".cpp", ".h", ".hpp", ".py", ".pas", ".f90")))


def loader_graph(image):
    """Read the contiguous graph embedded by install/compact/graph.sh."""
    marker = b'include: "<stdlib.h>"\ninclude: "<stdint.h>"\ninclude: "<string.h>"\n'
    start = image.find(marker)
    if start < 0:
        return None
    stop = image.find(b"\0", start)
    graph = image[start:stop if stop >= 0 else len(image)]
    graph.decode("utf-8")
    return graph


def runtime_file(rel):
    # A CLI may be an executable with no filename extension.
    return (not sdk_source(rel) and rel.lower() not in {"abi.md", "readme.md", "package.lmx"}
            and not rel.startswith("licenses/"))


def package(target, src, compact, work, out):
    sdk = src.name.startswith("LMX-Embedded-")
    full = not sdk and not src.name.startswith("LMX-Compact-")
    folder = out / src.stem
    folder.mkdir(parents=True, exist_ok=False)
    dest = folder / src.name
    tree = work / ("full" if full else "compact")
    wasi = target == "wasm-wasi-node"
    if wasi:
        objects = full_libraries.deliver(tree, target)
        subprocess.run([sys.executable, "-B", "tools/full/dual.py", target, objects, "--source", src], check=True)
    replacements = launcher(src)
    # Android terminal must retain the image that its Commander was linked
    # against. Include the C++ runtime in the final physical manifest.
    if full and target.startswith("android-"):
        folder_full = tree / "abi/full"
        with ZipFile(src) as android:
            for leaf in ("liblmx_full.so", "inventory.json", "libc++_shared.so"):
                (folder_full / leaf).write_bytes(android.read("LMX/abi/full/" + leaf))
        path = folder_full / "contents.json"
        manifest = json.loads(path.read_text())
        manifest["files"] = sorted(set(manifest["files"]) | {"libc++_shared.so"})
        full_libraries.validate_files(folder_full, target, manifest)
        path.write_text(json.dumps(manifest, indent=2) + "\n")
    expected = {}
    with ZipFile(src) as old, ZipFile(dest, "x") as new:
        names = old.namelist()
        root = next((p for p in ("LMX/", "LMX-Embedded/", "LMX-MIR/") if all(n.startswith(p) for n in names)), "")
        abi = root + ("abi/" if full else "")
        if sdk:
            require(abi + "bindings/files.txt" in names, src.name)
        for item in old.infolist():
            name = item.filename
            require(name not in expected and not name.startswith("/") and ".." not in name.split("/"), name)
            if not sdk and name.startswith(abi):
                # Foreign-language SDK examples are published in Embedded.
                # Replace the complete WASI payload, including any old native providers.
                rel = name[len(abi):]
                if wasi or sdk_source(rel) or rel == "ABI.md":
                    continue
            data = replacements[name] if name in replacements else old.read(item)
            if not full and not sdk and name == root + "README.md":
                cli = ("lmx" if target.startswith("android-") else "compact/lmx"
                       if target == "linux-riscv64-musl" else "lmx-cli.exe"
                       if target == "windows-x64" else "lmx-cli")
                command = (".\\" if target == "windows-x64" else "./") + cli
                data = (data.split(b"\n")[0] + ("\n\n"
                        f"Обновите список модулей командой `{command} install list --online --yes`.\n"
                        "Сохраняйте графы LMX вместе с программами. См. core/README.md и LMX-Tool/README.md.\n"
                        "Адаптеры других языков и примеры доступны в отдельном SDK.\n\n"
                        f"Run `{command} install list --online --yes` to refresh the module list.\n"
                        "Keep the LMX graphs with their programs. See core/README.md and LMX-Tool/README.md.\n"
                        "Language bindings and host examples are in the separate Embedded SDK.\n").encode())
            if name == "LMX/PACKAGE.LMX" and src.name.startswith("LMX-Preview-"):
                version = re.search(r"-(\d+-r\d+)-", src.name)[1].encode()
                data = re.sub(rb'(version: ")[0-9]+-r[0-9]+(")', lambda m: m[1]+version+m[2], data)
            expected[name] = (sha256(data).digest(), item.external_attr)
            new.writestr(copy(item), data, compresslevel=7)
        for file in sorted(tree.rglob("*")):
            if file.is_dir() or (sdk and "LMX-Tool" in file.relative_to(tree).parts):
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
        if wasi:
            for leaf in ("lmx.wasm", "lmx.mjs", "lmx.lmx", "lmx.build", "lmx.header", "rebuild.mjs",
                         "compile.mjs", "system.c", "tag.s", "sys/wait.h", "lmx_services.h"):
                require(new.getinfo("LMX-Tool/" + leaf).file_size > 0, leaf)
            for leaf in ("libraries.wasm", "libraries.mjs", "contents.json", "reactor.json",
                         "providers.json", "full.mjs", "link.json", "openssl/openssl.wasm",
                         "transfer/transfer.wasm", "check/l2/static.wasm", "check/l2/dynamic.wasm", "guest.mjs", "run.mjs", "check-all.mjs", "workers/batch.wasm",
                         "event/event.wasm", "threads/pool.wasm", "mpi/pnetcdf.wasm",
                         "system/text.wasm", "system/media.wasm", "system/jit.wasm",
                         "science/science.wasm", "db/db.wasm", "clients/index.mjs",
                         "sftp/index.mjs", "host/db-check.mjs"):
                require(new.getinfo("abi/full/" + leaf).file_size > 0, leaf)
        elif not sdk:
            suffix = ".exe" if target == "windows-x64" else ""
            require(root + "LMX-Tool/lmx" + suffix in expected, dest.name)
            require(root + "LMX-Tool/lmx.lmx" in expected, dest.name)
        if not wasi:
            # Both editions use the same Compact image. Retain all the
            # launchers, including the Android CLI and RISC-V client.
            if full:
                with ZipFile(compact) as client:
                    for item in client.infolist():
                        rel = item.filename.removeprefix("LMX/")
                        if not runtime_file(rel) or abi + rel in expected:
                            continue
                        name = abi + rel
                        data = client.read(item)
                        write_file(new, name, data, bool((item.external_attr >> 16) & 0o111))
                        expected[name] = (sha256(data).digest(), new.getinfo(name).external_attr)
            for entry in names:
                if entry.startswith(abi) and entry.endswith(("/lmx.dll", "/liblmx.so", "/liblmx.dylib")):
                    graph = loader_graph(old.read(entry))
                    if graph is not None:
                        name = entry.rsplit("/", 1)[0] + "/loader.lmx"
                        write_file(new, name, graph)
                        expected[name] = (sha256(graph).digest(), new.getinfo(name).external_attr)
                        print(dest.name, name, len(graph), "bytes from", entry)
    with ZipFile(dest) as archive:
        for item in archive.infolist():
            data = archive.read(item)
            if wasi:
                check_portable_file(item.filename, data[:4])
            require((sha256(data).digest(), item.external_attr) == expected.pop(item.filename), item.filename)
        require(not expected, expected.keys())
        export = runpy.run_path(str(ROOT / "tools/platforms/lmx-sources.py"))
        export["verify_src"](archive, root + "core/")
        if full:
            staged = archive.read(root + "core/FILES.TSV").decode().splitlines()[1:]
            names = {row.split("\t")[1] for row in staged}
            require(root+"abi/full/contents.json" in archive.namelist(), dest.name)
            print(dest.name, len(names)-1, "LMX sources", tree.name)
    if full:
        sys.path.insert(0, str(ROOT / "tools/full/coverage"))
        from inventory import inspect
        print(dest.name, "checked", len(inspect(dest, target)["archives"]), "libraries")
    digest = sha256(dest.read_bytes()).hexdigest()
    line = f"{digest}  {dest.name}\n"
    (folder / "SHA256SUMS").write_text(line, encoding="ascii")
    print(line, end="", flush=True)

    return dest


def commander_host(work):
    """Use a supplied native Tool, or build the same Linux seed as the WASI job."""
    if os.environ.get("HOST_TOOL"):
        tool = Path(os.environ["HOST_TOOL"]).resolve(strict=True)
        require(tool.is_file() and os.access(tool, os.X_OK), tool)
        return tool
    host = work / "host-tool"
    host.mkdir()
    for leaf in ("lmx.c", "lmx.build", "lmx.lmx"):
        shutil.copyfile(ROOT / "seed/linux" / leaf, host / leaf)
    rows = dict(line.split("=", 1) for line in (host / "lmx.build").read_text().splitlines() if "=" in line)
    switches = shlex.split(rows["default.switches"])
    libraries = ["-l" + lib for lib in rows["default.libraries"].split()]
    subprocess.run(["gcc", "-O0", "-w", *switches, "lmx.c", *libraries, "-o", "lmx"], cwd=host, check=True)
    return host / "lmx"


def write_commander_kit(root, original, dest):
    """Check the actual two programs and preserve the validated sources and ABI."""
    from verify_full import verify

    check_wasi(root.resolve())
    require((root / "terminal/lmx.wasm").is_file() and (root / "window/lmx.wasm").is_file(),
            "Expected both Full Commander programs")
    expected = {}
    with ZipFile(original) as base, ZipFile(dest, "x") as archive:
        retained = {name for name in base.namelist()
                    if name.startswith(("core/", "abi/full/")) and not name.endswith("/")}
        for path in sorted(root.rglob("*")):
            require(not path.is_symlink(), path)
            if path.is_dir():
                continue
            require(path.is_file(), path)
            name = path.relative_to(root).as_posix()
            data = path.read_bytes()
            if name.startswith(("core/", "abi/full/")):
                require(name in retained and data == base.read(name), f"Changed Full file: {name}")
                retained.remove(name)
            write_file(archive, name, data, bool(path.stat().st_mode & 0o111))
            expected[name] = sha256(data).digest()
        require(not retained, f"Missing Full files: {sorted(retained)}")
    with ZipFile(dest) as archive:
        previews.check_abi(archive, "wasm-wasi-node")
        for item in archive.infolist():
            require(sha256(archive.read(item)).digest() == expected.pop(item.filename), item.filename)
        require(not expected, expected.keys())
    print(dest.name, verify(dest))
    line = f"{sha256(dest.read_bytes()).hexdigest()}  {dest.name}\n"
    (dest.parent / "SHA256SUMS").write_text(line, encoding="ascii")
    print(line, end="", flush=True)


def full_commander(base_zip, work, out):
    # The old panels are an intermediate build input only. Stage the new ZIP
    # outside dist until its imports, payload and library inventory all pass.
    base = work / "commander-base"
    base.mkdir()
    with ZipFile(base_zip) as archive:
        for item in archive.infolist():
            name = item.filename
            require(not name.startswith("/") and "\\" not in name and ".." not in name.split("/")
                    and not stat.S_ISLNK(item.external_attr >> 16), name)
            path = Path(archive.extract(item, base))
            if not item.is_dir() and (item.external_attr >> 16) & 0o111:
                path.chmod(0o755)
    root = work / "commander-output"
    script = ROOT / "dev/k3-work/astra-web/wasm/build.sh"
    subprocess.run(["sh", script, "--full", commander_host(work), base, root], check=True)
    stage = work / "commander-zip"
    stage.mkdir()
    write_commander_kit(root, base_zip, stage / base_zip.name)
    out.mkdir(parents=True, exist_ok=True)
    destination = out / base_zip.stem
    require(not destination.exists(), destination)
    shutil.move(stage, destination)


def legacy(inputs, work, target):
    from lmx_sources import developer_sources
    dos = target == "freedos-x86"
    code = full_libraries.deliver(work / "native", target)
    if not dos:
        subprocess.run([sys.executable, "-B", "tools/full/dual.py", target, code], check=True)
    sources = developer_sources()
    # DOS can access these files without long-name support. Keep the
    # original linker names in a plain-text map beside the objects.
    extra, mapping, aliases = {}, [], {}
    prefix = "LMX/ABI/FULL/" if dos else "LMX/abi/full/"
    for i, path in enumerate(sorted(p for p in code.rglob("*") if p.is_file()), 1):
        leaf = path.relative_to(code).as_posix()
        if dos:
            suffix = ".JSN" if path.suffix == ".json" else path.suffix.upper()
            leaf = f"L{i:07d}" + suffix
            aliases[path.name] = leaf
            mapping.append(f"{leaf}  {path.name}\r\n")
        extra[prefix + leaf] = path.read_bytes()
    if mapping:
        extra["LMX/ABI/FULL/FILES.TXT"] = "".join(mapping).encode("ascii")
        sys.path.insert(0, str(ROOT / 'tools/full'))
        from dos.kit import extras
        from verify_freedos import verify_compact
        extra.update(extras(aliases, work))
    # Preserve the same executable/graph pairs in both starting sets.
    export = runpy.run_path(str(ROOT / "tools/platforms/lmx-sources.py"))
    compact_sources = BytesIO()
    with ZipFile(BytesIO(sources)) as original, ZipFile(compact_sources, "w") as reduced:
        for item in original.infolist():
            if item.filename.startswith("src/"):
                reduced.writestr(copy(item), original.read(item))
    initial = set(export["starter"]())
    if not dos:
        for group in ("api", "door", "db", "mcp", "door/json", "mcp/actions", "mcp/agent"):
            initial.update(path.relative_to(ROOT).as_posix()
                           for path in (ROOT / "lmx-dev/libraries" / group).glob("*.lm2"))
        initial.add("docs/com.mtk.map/http/app/http.lm2")
    for idx, src in enumerate(inputs):
        compact = src.name.startswith("LMX-Compact-")
        stem = src.stem if dos or compact else src.stem + "-full198"
        folder = Path("dist") / stem
        folder.mkdir(parents=True)
        dest = folder / (stem + ".zip")
        inputs[idx] = dest
        paired = src.with_name(src.name.replace("LMX-Compact-", "LMX-", 1))
        additions = {}
        with ZipFile(paired) as pair:
            if compact:
                additions["LMX/SOURCE.ZIP"] = compact_sources.getvalue()
                for name in pair.namelist():
                    if name.startswith(("LMX/TOOL/", "LMX/REBUILD.")):
                        additions[name] = pair.read(name)
            else:
                additions.update(extra)
                additions["LMX/SOURCE.ZIP"] = sources
        rows = ["SHA256\tfile\tsource"]
        with ZipFile(BytesIO(sources)) as originals:
            for index, path in enumerate(sorted(originals.namelist())):
                if path not in initial and (compact or not path.startswith("lmx-dev/libraries/")):
                    continue
                leaf = path.removeprefix("lmx-dev/libraries/")
                if dos:
                    leaf = f"m{index:07d}" + Path(path).suffix
                rel = "MODULES/" + leaf
                data = additions["LMX/" + rel] = originals.read(path)
                rows.append(f"{sha256(data).hexdigest()}\t{rel}\t{path}")
        additions["LMX/MODULES/FILES.TSV"] = ("\r\n".join(rows) + "\r\n").encode("ascii")
        with ZipFile(src) as old, ZipFile(dest, "x") as archive:
            for item in old.infolist():
                name = item.filename
                if name in additions or name.startswith("LMX/MODULES/"):
                    continue
                rel = re.sub("^(?:abi|compact)/", "", name[4:], flags=re.I)
                # The legacy Python runtime uses these modules after GET PYTHON.
                if not name.startswith(("LMX/TOOL/", "LMX/SRC/")) and sdk_source(rel):
                    if not (rel.lower().endswith(".py") and
                            rel.lower().startswith(("mpy/", "python24/", "lmx/"))):
                        continue
                data = old.read(item)
                if name.lower().endswith(("/lmx.dll", "/liblmx.a")):
                    graph = loader_graph(data)
                    if graph:
                        additions["LMX/LOADER.LMX"] = graph
                if not compact and not dos and name == "LMX/README.TXT":
                    data += b"\r\nFull C libraries: see abi/full/README.md for 198 static archives, lmx_full.dll and examples.\r\n"
                if compact and name == "LMX/README.TXT":
                    data += b"\r\nSOURCE.ZIP holds the complete src tree.\r\nTOOL/LMX.EXE and TOOL/LMX.LMX translate the kernel. Run GET GCC, then REBUILD.\r\n"
                archive.writestr(copy(item), data, compresslevel=6)
            for name, data in additions.items():
                write_file(archive, name, data)
        with ZipFile(dest) as archive:
            require(archive.testzip() is None, dest.name)
            with ZipFile(BytesIO(archive.read("LMX/SOURCE.ZIP"))) as source:
                export["verify_src"](source)
            for name, data in additions.items():
                require(archive.read(name) == data, name)
        if dos and compact:
            info = verify_compact(dest)
            require(info['version'] in dest.name, dest.name)
        if not dos and not compact:
            from verify_full import verify
            print(dest.name, verify(dest))
        line = f"{full_libraries.digest(dest)}  {dest.name}\n"
        (folder / "SHA256SUMS").write_text(line, encoding="ascii")
        print(line, end="", flush=True)


def outputs(inputs):
    with open(os.environ["GITHUB_OUTPUT"], "a") as out:
        require(len(inputs) <= 8, "Too many release artifacts in one job")
        for i, path in enumerate(inputs):
            print(f"file{i}={path.stem}", file=out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target")
    parser.add_argument("--full-commander", action="store_true",
                        help="Compatibility flag. WASI always builds both Commander programs. "
                             "Set HOST_TOOL to reuse a Linux Tool, or build it from seed/linux.")
    args = parser.parse_args()
    target = args.target
    if args.full_commander and target != "wasm-wasi-node":
        parser.error("--full-commander requires wasm-wasi-node")
    request = json.loads(Path(".github/kit-inputs.json").read_text())
    work = Path(os.environ["RUNNER_TEMP"]) / "kits"
    work.mkdir()
    inputs = acquire(target, request, work)
    if target in ("freedos-x86", "windows-nt4-x86"):
        legacy(inputs, work, target)
        return outputs(inputs)
    if target == "wasm-wasi-node":
        require(request["wasmProfile"] == "node-full" and request["wasmRevision"] >= 5,
                "Expected portable WASI Full profile")
        src, = inputs
        subprocess.run([sys.executable, "-B", "tools/platforms/source-kit.py",
                        work / "full/core", "--full"], check=True)
        # A base kit contains the bootstrap panels. It must never be an
        # installable output, including when invoked without CI flags.
        base = package(target, src, None, work, work / "base-kit")
        full_commander(base, work, Path("dist"))
        return outputs(inputs)
    compact, = [p for p in inputs if p.name.startswith("LMX-Compact-Terminal-")]
    for flavor in ("compact", "full"):
        args = []
        if flavor == "full":
            args.append("--full")
        subprocess.run([sys.executable, "-B", "tools/platforms/source-kit.py", work / flavor / "core", *args], check=True)
    tool = "linux-riscv64" if target == "linux-riscv64-musl" else target
    subprocess.run(["bash", "tools/platforms/kit-tool.sh", tool, work / "full/LMX-Tool"], check=True)
    shutil.copytree(work / "full/LMX-Tool", work / "compact/LMX-Tool")
    full_libraries.deliver(work / "full", target)
    for src in inputs:
        match = src.name.replace("LMX-", "LMX-Compact-", 1)
        client = next((item for item in inputs if item.name == match), compact)
        package(target, src, client, work, Path("dist"))
    outputs(inputs)


if __name__ == "__main__":
    main()
