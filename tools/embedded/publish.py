"""Promote verified main artifacts to the permanent Commander download URLs."""
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import tarfile
import tempfile
import time
import zipfile

REPO = "michael0xf/LMX"
TAG = "lmx-downloads"
PORTS = {
    "linux-riscv64-musl-graphics": ("rv64-graphics", "LMX-Graphics-{version}-linux-riscv64-musl"),
    "mir-linux-x86_64-terminal": ("commander-mir", "LMX-MIR-terminal-{sha}"),
    "mir-linux-x86_64-graphics": ("commander-mir", "LMX-MIR-graphics-{sha}"),
    "wasm-wasi-node": ("commander-wasi", "LMX-Commander-WASI-Node"),
}


def check(condition, label):
    if not condition:
        raise ValueError(label)


def api(path, *args):
    return subprocess.check_output(["gh", "api", f"repos/{REPO}/{path}", *args])


def metadata(path):
    return json.loads(api(path))


def digest(data):
    return sha256(data).hexdigest()


def mir_zip(data, dest):
    # Preserve the tested directory layout and executable bits. Never run payloads.
    with tarfile.open(fileobj=BytesIO(data), mode='r:gz') as src, zipfile.ZipFile(dest, 'w') as out:
        for item in src:
            path = PurePosixPath(item.name)
            check(path.parts[0] == 'LMX-MIR' and '..' not in path.parts, path)
            if item.isdir():
                continue
            z = zipfile.ZipInfo(str(path), time.gmtime(max(315532800, item.mtime))[:6])
            z.create_system = 3
            if item.issym():
                check(PurePosixPath(item.linkname).name == item.linkname and item.linkname not in ('', '.', '..'), path)
                z.external_attr = (stat.S_IFLNK | 0o777) << 16
                body = item.linkname.encode()
            else:
                check(item.isfile(), path)
                z.external_attr = (stat.S_IFREG | (item.mode & 0o777)) << 16
                body = src.extractfile(item).read()
            out.writestr(z, body, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)


def check_wasi_zip(z, require_abi):
    # Promotion runs from a sparse checkout. Validate the artifact without
    # executing its JS or WebAssembly. The build checks exact WASM imports.
    files = set(z.namelist())
    check(len(files) == len(z.infolist()), "Duplicate WASI ZIP members")
    shared = ["wasi.mjs", "commander.mjs", "host/x11/lib/xcore.js", "host/x11/LICENSE",
              "host/x11/node_modules/os-homedir/index.js", "licenses/DejaVu.txt"]
    tool = ["LMX-Tool/lmx.mjs", "LMX-Tool/lmx.lmx", "LMX-Tool/compile.mjs",
            "LMX-Tool/rebuild.mjs", "LMX-Tool/lmx.wasm"]
    panels = ["lmx.lmx", "lmx.wasm", "device.mjs", "x11.mjs", "screen.mjs"]
    extra = ["files.mjs", "window.py", "programs/panels/recipe.lm2", "programs/panels/program.lm2"]
    commander = any(p.startswith(("commander/", "programs/commander/", "terminal/", "window/"))
                    for p in files)
    if commander:
        check(not (set(panels + extra) & files) and not any(p.startswith("programs/panels/") for p in files),
              "Legacy panels mixed with Commander")
        required = shared + tool + """
            commander/launch.mjs commander/tty/tty.mjs
            commander/gui/index.mjs commander/gui/display.mjs commander/gui/x11.mjs commander/gui/audio.mjs
            commander/gui/tk.mjs commander/gui/window.py commander/network/network.mjs
            commander/network/tcp.mjs commander/db/index.mjs commander/db/worker.mjs
            commander/posix/index.mjs commander/posix/focus.mjs commander/posix/portable.mjs commander/posix/portable-worker.mjs
        """.split()
        for view in ("terminal", "window"):
            root = "programs/commander/" + view + "/"
            required += [view + "/lmx.wasm", view + "/lmx.lmx", view + "/lmx.sqlite", root + "recipe.lm2",
                         root + "program.lm2", root + "modules/db_command.lm2"]
            with z.open(view + "/lmx.sqlite") as database:
                check(database.read(16) == b"SQLite format 3\0", f"Wrong {view} database")
            entry = rb"NcDbCommand.app\run()"
            check(z.read(root + "program.lm2").strip() == entry, f"Wrong {view} entry")
            check(z.read(view + "/lmx.lmx").rstrip().rsplit(b"\n", 1)[-1] == entry, f"Wrong {view} graph")
        if require_abi:
            required += ["core/FILES.TSV", "core/src/tool/tool-program.lm2", "core/lmx-dev/libraries/api/table.lm2",
                         "abi/full/contents.json", "abi/full/full.mjs",
                         "abi/full/link.json", "abi/full/providers.json"]
            catalog = json.loads(z.read("abi/full/contents.json"))
            present = set(catalog["present"])
            archives = {p.removeprefix("abi/full/") for p in files
                        if p.startswith("abi/full/") and p.endswith(".a")}
            check(catalog["target"] == "wasm-wasi-node" and not catalog["missing"] and
                  len(present) == 198 and present == archives, "Check WASI Full archives")
    else:
        required = shared + panels + (extra + tool if require_abi else [])
    for part in required:
        info = z.getinfo(part)
        check(info.file_size and not stat.S_ISLNK(info.external_attr >> 16), part)
        if part.endswith(".wasm") and (commander or require_abi):
            with z.open(info) as stream:
                check(stream.read(8) == b"\0asm\x01\0\0\0", part)
            if commander:
                # Compile without instantiating the program or running its start function.
                script = """const m = new WebAssembly.Module(require('node:fs').readFileSync(0));
                    const exp = Object.fromEntries(WebAssembly.Module.exports(m).map(e => [e.name, e.kind]));
                    if (exp.memory !== 'memory' || exp._start !== 'function') process.exit(1);"""
                subprocess.run(["node", "-e", script], input=z.read(info), check=True)
    if commander or require_abi:
        for info in z.infolist():
            if info.is_dir():
                continue
            path = info.filename.lower().replace("\\", "/")
            check(not re.search(r"\.(?:so(?:\.[^/]*)?|exe|dll|dylib|node)$", path)
                  and not re.search(r"(?:^|/)(?:koffi|mpirun|libmpi)(?:[./_-]|$)", path), info.filename)
            with z.open(info) as stream:
                check(stream.read(4) != b"\x7fELF", info.filename)


def check_abi(z, port):
    if port == "wasm-wasi-node":
        return check_wasi_zip(z, require_abi=True)
    rv = port == "linux-riscv64-musl-graphics"
    base = "LMX/" if rv else ("LMX-MIR/" if port.startswith("mir-") else "")
    root = base + "abi/"
    required = ["liblmx.so", "lmx.h", "lmx_module.h", "lmx_loader.h", "check.c",
                "example.c", "example.py", "lmx/_abi.py", "lmx/_api.py", "lmx/__init__.py",
                "fortran/lmx.f90", "fortran/example.f90", "fortran/README.md", "ABI.md"]
    files = z.read(root + "bindings/files.txt").decode().splitlines()
    check(files == sorted(set(files)), f"Bad binding manifest in {port}")
    expected = {"cpp/lmx.hpp", "go/lmx.go", "rust/src/lib.rs", "jvm/src/lmx/Lmx.java",
                "node/index.js", "node/index.d.ts", "dart/lib/lmx.dart", "ruby/lmx.rb",
                "swift/LMX.swift", "php/Lmx.php", "zig/lmx.zig", "check_abi.py"}
    if not rv:
        expected.update(("dotnet/Lmx/Native.cs", "dotnet/Example.ps1", "luajit/lmx.lua", "julia/LMX.jl"))
    check(expected <= set(files), f"Missing adapters in {port}: {expected - set(files)}")
    for name in files:
        path = PurePosixPath(name)
        check(not path.is_absolute() and ".." not in path.parts, name)
        required.append("bindings/" + name)
    for name in required:
        info = z.getinfo(root + name)
        check(info.file_size and not stat.S_ISLNK(info.external_attr >> 16), info.filename)

    # Validate the shipped ELF without executing code from a CI archive.
    image = z.read(root + "liblmx.so")
    check(image[:6] == bytes.fromhex("7f454c460201") and image[16:18] == b"\x03\x00"
          and int.from_bytes(image[18:20], "little") == (243 if rv else 62), port)
    exports = z.read(root + "exports.txt").decode().splitlines()
    old = {"lmx_loader_check", "lmx_loader_apply"}
    current = old | {"lmx_loader_list", "lmx_loader_install"}
    header = z.read(root + "lmx_loader.h").decode()
    loader = set(re.findall(r"^LI_API int (lmx_loader_\w+)\(", header, re.M))
    check(loader in (old, current) and len(exports) == 32 + len(loader)
          and exports == sorted(set(exports)) and ({"lmx_abi", "lmx_open"} | loader) <= set(exports), port)
    with tempfile.NamedTemporaryFile() as f:
        f.write(image)
        f.flush()
        rows = subprocess.check_output(["readelf", "--wide", "--dyn-syms", f.name],
                                       env={**os.environ, "LC_ALL": "C"}, text=True)
    names = [row[7] for row in map(str.split, rows.splitlines())
             if len(row) >= 8 and row[4] == "GLOBAL" and row[6] != "UND"]
    check(sorted(names) == exports, f"Wrong ABI 1 exports in {port}")


def unpack(port, name, raw, dest, *, require_abi=False):
    # Preserve the WASI artifact itself. RV64 already has an inner distribution ZIP.
    with zipfile.ZipFile(BytesIO(raw)) as z:
        check(z.testzip() is None, name)
        if port.startswith("mir-"):
            mode = port.rsplit("-", 1)[1]
            mir_zip(z.read(f"LMX-MIR-{mode}.tar.gz"), dest)
            prefix = "LMX-MIR/" + ("window/" if mode == "graphics" else "terminal/")
            executables = [prefix + "mir-run", prefix + "lmx_commander", prefix + "ld-musl-x86_64.so.1"]
            required = [prefix + item for item in ("liblmxlibraries.so", "commander.bmir",
                                                     "lmx_commander.lmx", "lmx.sqlite", "libxcb.so.1")]
            required.append("LMX-MIR/licenses/DB-NOTICES.txt")
            if mode == "graphics":
                required.extend(prefix + item for item in ("sdl.bmir", "libSDL3.so.0", "libncfont.so",
                                                            "libnc_image.so", "libX11.so.6",
                                                            "libasound.so.2", "alsa/alsa.conf"))
        elif port == "wasm-wasi-node":
            dest.write_bytes(raw)
            executables = []
            required = []
        else:
            dest.write_bytes(z.read(name + ".zip"))
            executables = ["LMX/lmx", "LMX/lmx-gui", "LMX/ld-musl-riscv64.so.1"]
            required = ["LMX/" + item for item in ("lmx.lmx", "lmx.sqlite", "libSDL3.so.0",
                        "libnc_image.so", "libncfont.so", "licenses/linux-runtime.txt",
                        "licenses/DB-NOTICES.txt", "libasound.so.2", "alsa/alsa.conf")]
    with zipfile.ZipFile(dest) as z:
        check(z.testzip() is None and len(z.namelist()) == len(set(z.namelist())), dest)
        if port == "wasm-wasi-node":
            check_wasi_zip(z, require_abi)
        elif require_abi:
            check_abi(z, port)
        for part in required + executables:
            check(z.getinfo(part).file_size, part)
        for part in executables:
            check((z.getinfo(part).external_attr >> 16) & 0o111, part)
    return digest(dest.read_bytes())


def prepare(version, port, pin, dest, *, require_abi=False):
    workflow, template = PORTS[port]
    run = metadata(f"actions/runs/{pin['run']}")
    check(run["head_branch"] == "main" and run["conclusion"] == "success"
          and run["event"] == "push" and run["head_sha"] == pin["commit"]
          and run["head_repository"]["full_name"] == REPO
          and run["path"] == f".github/workflows/{workflow}.yml", port)
    name = template.format(version=version, sha=pin["commit"])
    path = f"actions/artifacts/{pin['artifact']}"
    info = metadata(path)
    check(info["name"] == name and not info["expired"] and info["workflow_run"]["id"] == run["id"]
          and info["digest"] == "sha256:" + pin["input"], name)
    raw = api(path + "/zip")
    check(digest(raw) == pin["input"], name)
    result = unpack(port, name, raw, dest, require_abi=require_abi)
    if not require_abi or "sha256" in pin:
        check(result == pin["sha256"], f"Output SHA-256 mismatch for {dest.name}")
    return result


def checked_kit(version, port, pin, dest):
    # Verify both the original native build and the final source-inclusive kit.
    name = f"LMX-Preview-{version}-{port}"
    check(dest.name == name + ".zip", name)
    original = dest.with_suffix(".source")
    prepare(pin["sourceVersion"], port, pin["source"], original, require_abi=True)
    subprocess.run(["python3", "-B", "tools/verify_platform_run.py", str(pin["run"]), dest.name], check=True)
    run = metadata(f"actions/runs/{pin['run']}")
    check(run["head_sha"] == pin["commit"] and run["path"] == ".github/workflows/release-kits.yml", name)
    path = f"actions/artifacts/{pin['artifact']}"
    info = metadata(path)
    check(info["name"] == name and not info["expired"] and info["workflow_run"]["id"] == run["id"]
          and info["digest"] == "sha256:" + pin["input"], name)
    raw = api(path + "/zip")
    check(digest(raw) == pin["input"], name)
    with zipfile.ZipFile(BytesIO(raw)) as artifact:
        data = artifact.read(dest.name)
        result = digest(data)
        check(result == pin["sha256"] and artifact.read("SHA256SUMS") ==
              f"{result}  {dest.name}\n".encode("ascii"), name)
    with zipfile.ZipFile(original) as before, zipfile.ZipFile(BytesIO(data)) as after:
        check(after.testzip() is None and len(after.namelist()) == len(set(after.namelist())), name)
        check_abi(after, port)
        for item in before.infolist():
            file = item.filename
            expected = before.read(item)
            if file == "LMX/PACKAGE.LMX":
                expected = expected.replace(pin["sourceVersion"].encode(), version.encode())
            check(after.read(file) == expected and after.getinfo(file).external_attr == item.external_attr, file)
        prefix = "LMX/" if port.startswith("linux-") else "LMX-MIR/" if port.startswith("mir-") else ""
        rows = after.read(prefix + "core/FILES.TSV").decode().splitlines()
        check(len(rows) > 200 and rows[0] == "SHA256\tfile", name)
        for row in rows[1:]:
            expected, file = row.split("\t")
            check(digest(after.read(prefix + "core/" + file)) == expected, file)
        required = (("LMX-Tool/lmx.wasm", "core/src/tool/tool-program.lm2") if port == "wasm-wasi-node"
                    else ("LMX-Tool/lmx", "core/tools/build_from_seed.sh"))
        for item in (*required, "core/lmx-dev/libraries/api/table.lm2"):
            check(after.getinfo(prefix + item).file_size > 0, item)
    dest.write_bytes(data)
    return result


def verify_public(name, expected):
    url = f"https://github.com/{REPO}/releases/download/{TAG}/{name}"
    for delay in (0, 3, 8, 15):
        time.sleep(delay)
        result = subprocess.run(["curl", "-fsSL", "--max-time", "75", "--proto", "=https", url],
                                stdout=subprocess.PIPE)
        if not result.returncode and digest(result.stdout) == expected:
            print("Verified", url, flush=True)
            return result.stdout
    raise ValueError(url)


def assets():
    release = metadata(f"releases/tags/{TAG}")
    check(not release["draft"] and release["tag_name"] == TAG, TAG)
    return {item["name"]: item for item in release["assets"]}


def rename(item, name):
    path = f"releases/assets/{item['id']}"
    current = metadata(path)
    check(current["name"] == item["name"] and current["digest"] == item["digest"], path)
    result = json.loads(api(path, "--method", "PATCH", "-f", "name=" + name))
    check(result["name"] == name and result["digest"] == item["digest"], path)
    item["name"] = name


def replace(file, old, expected):
    name = file.name
    pending = "pending-" + os.environ["GITHUB_RUN_ID"] + "-" + name
    retired = "retired-" + os.environ["GITHUB_RUN_ID"] + "-" + name
    file = file.rename(file.with_name(pending))
    subprocess.run(["gh", "release", "upload", TAG, "--repo", REPO, file], check=True)
    new = assets()[pending]
    try:
        check(new["digest"] == "sha256:" + expected and new["state"] == "uploaded", name)
        rename(old, retired)
        rename(new, name)
        verify_public(name, expected)
    except Exception:
        if new["name"] == name:
            rename(new, pending)
        if old["name"] == retired:
            rename(old, name)
        api(f"releases/assets/{new['id']}", "--method", "DELETE")
        raise
    api(f"releases/assets/{old['id']}", "--method", "DELETE")


def replace_legacy(directory, request):
    # Only the legacy reissue of r17 used the existing website sums as pins.
    version = request["version"]
    sums = Path(f"html/downloads/{version}/SHA256SUMS").read_text()
    prior = {name: value for value, name in (line.split() for line in sums.splitlines() if line)}
    current = assets()
    jobs = []
    for port, pin in request["ports"].items():
        check(port in PORTS, port)
        name = f"LMX-Preview-{version}-{port}.zip"
        old = current[name]
        if old["digest"] == "sha256:" + pin["sha256"]:
            verify_public(name, pin["sha256"])
            continue
        check(old["digest"] == "sha256:" + prior[name], f"Unexpected release digest for {name}")
        prepare(version, port, pin, directory / name)
        jobs.append((directory / name, old, pin["sha256"]))
    for job in jobs:
        replace(*job)


def report(name, result):
    line = f"{result}  {name}"
    print(line, flush=True)
    if os.environ.get("GITHUB_ACTIONS") == "true":
        print(f"::notice title=Preview SHA-256::{line}", flush=True)
    if summary := os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(summary, "a", encoding="utf8") as stream:
            stream.write(f"    {line}\n")


def publish(directory):
    request = json.loads(Path(".github/commander-publication.json").read_text())
    version = request["version"]
    check(re.fullmatch(r"[0-9]+-r[0-9]+", version), version)
    if version == "233-r17" and "mode" not in request:
        return replace_legacy(directory, request)
    # New filenames may be staged before any website changes. The artifact
    # digest always pins the input. An optional output pin also checks the
    # MIR tar-to-ZIP conversion. "inspect" computes all sums without uploads.
    mode = request.get("mode", "stage")
    check(mode in ("inspect", "stage") and request["ports"], "Expected inspect or stage with ports")
    current = assets() if mode == "stage" else {}
    jobs = []
    for port, pin in request["ports"].items():
        check(port in PORTS and re.fullmatch("[0-9a-f]{64}", pin["input"]), port)
        name = f"LMX-Preview-{version}-{port}.zip"
        file = directory / name
        old = current.get(name)
        if old and "sha256" in pin:
            # A retry also works after the original Actions artifact expires.
            result = pin["sha256"]
            check(old["digest"] == "sha256:" + result, f"Use a new version for changed bytes: {name}")
            with zipfile.ZipFile(BytesIO(verify_public(name, result))) as z:
                check(z.testzip() is None, name)
                check_abi(z, port)
        else:
            result = (checked_kit(version, port, pin, file) if "source" in pin
                      else prepare(version, port, pin, file, require_abi=True))
            if old:
                check(old["digest"] == "sha256:" + result, f"Use a new version for changed bytes: {name}")
                verify_public(name, result)
            elif mode == "stage":
                jobs.append((file, result))
        report(name, result)

    # All requested archives passed inspection. Never rename or remove an
    # existing asset here. The site's normal retirement step runs after Pages.
    for file, result in jobs:
        subprocess.run(["gh", "release", "upload", TAG, "--repo", REPO, file], check=True)
        item = assets()[file.name]
        check(item["state"] == "uploaded" and item["digest"] == "sha256:" + result, file.name)
        verify_public(file.name, result)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        publish(Path(tmp))
