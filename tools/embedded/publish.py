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


def unpack(port, name, raw, dest):
    # Preserve the WASI artifact itself. RV64 already has an inner distribution ZIP.
    with zipfile.ZipFile(BytesIO(raw)) as z:
        check(z.testzip() is None, name)
        if port.startswith("mir-"):
            mode = port.rsplit("-", 1)[1]
            mir_zip(z.read(f"LMX-MIR-{mode}.tar.gz"), dest)
            prefix = "LMX-MIR/" + ("window/" if mode == "graphics" else "terminal/")
            executables = [prefix + "c2m", prefix + "lmx_commander", prefix + "ld-musl-x86_64.so.1"]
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
            required = ["lmx.lmx", "lmx.wasm", "wasi.mjs", "commander.mjs", "device.mjs",
                        "x11.mjs", "screen.mjs", "host/x11/lib/xcore.js", "host/x11/LICENSE",
                        "host/x11/node_modules/os-homedir/index.js", "licenses/DejaVu.txt"]
        else:
            dest.write_bytes(z.read(name + ".zip"))
            executables = ["LMX/lmx", "LMX/lmx-gui", "LMX/ld-musl-riscv64.so.1"]
            required = ["LMX/" + item for item in ("lmx.lmx", "lmx.sqlite", "libSDL3.so.0",
                        "libnc_image.so", "libncfont.so", "licenses/linux-runtime.txt",
                        "licenses/DB-NOTICES.txt", "libasound.so.2", "alsa/alsa.conf")]
    with zipfile.ZipFile(dest) as z:
        check(z.testzip() is None and len(z.namelist()) == len(set(z.namelist())), dest)
        for part in required + executables:
            check(z.getinfo(part).file_size, part)
        for part in executables:
            check((z.getinfo(part).external_attr >> 16) & 0o111, part)
    return digest(dest.read_bytes())


def prepare(version, port, pin, dest):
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
    check(unpack(port, name, raw, dest) == pin["sha256"], dest)
    print(pin["sha256"], dest.name, flush=True)


def verify_public(name, expected):
    url = f"https://github.com/{REPO}/releases/download/{TAG}/{name}"
    for delay in (0, 3, 8, 15):
        time.sleep(delay)
        result = subprocess.run(["curl", "-fsSL", "--max-time", "75", "--proto", "=https", url],
                                stdout=subprocess.PIPE)
        if not result.returncode and digest(result.stdout) == expected:
            print("Verified", url, flush=True)
            return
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


def publish(directory):
    request = json.loads(Path(".github/commander-publication.json").read_text())
    version = request["version"]
    check(re.fullmatch(r"[0-9]+-r[0-9]+", version), version)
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


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        publish(Path(tmp))
