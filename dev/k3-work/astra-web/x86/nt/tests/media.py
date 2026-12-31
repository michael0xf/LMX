"""Check the four distribution ZIPs, prepare offline guest files and UI fixtures."""
import argparse
import hashlib
import re
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

nt = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("sums", type=Path, help="SHA256SUMS next to the four nt32 ZIPs")
parser.add_argument("probe", type=Path)
parser.add_argument("mirror", type=Path, help="signed modules.lmx and matching apps/ ZIPs")
parser.add_argument("output", type=Path, help="new staging folder, mount as drive E:")
parser.add_argument("--dlls", type=Path, action="append", default=[])
args = parser.parse_args()
out = args.output
out.mkdir(parents=True)
variants = {"g": "", "t": "-Terminal", "w": "-Compact", "c": "-Compact-Terminal"}
sums = {}
for row in args.sums.read_text().splitlines():
    digest, filename = row.split()
    if filename in sums or not re.fullmatch(r"[0-9a-f]{64}", digest):
        sys.exit("Invalid digest list")
    sums[filename] = digest
if len(sums) != 4:
    sys.exit("Expected four nt32 ZIPs")
versions = set()
full_kits = {}
for key, suffix in variants.items():
    pattern = rf"LMX{suffix}-([0-9]+-r[0-9]+)-windows-nt4-x86.zip"
    [filename] = [s for s in sums if re.fullmatch(pattern, s)]
    versions.add(re.fullmatch(pattern, filename)[1])
    package = args.sums.parent / filename
    if hashlib.sha256(package.read_bytes()).hexdigest() != sums[filename]:
        sys.exit("Wrong SHA-256: " + filename)
    print("OK", sums[filename], filename)
    folder = out / key
    folder.mkdir()
    with ZipFile(package) as archive:
        names = ["lmx.exe", "PACKAGE.LMX", "LICENSE.TXT", "NOTICES.TXT", "README.TXT"]
        if key in "gt":
            names.extend(["lmx.lmx", "lmx.sqlite"])
        else:
            names.extend(["lmx.dll", "check.exe"])
            if not {"LMX/lmx.h", "LMX/lmx_loader.h", "LMX/bindings/files.txt",
                    "LMX/lmx/__init__.py"}.issubset(archive.namelist()):
                sys.exit("Missing Compact API or bindings")
            if archive.testzip():
                sys.exit("Damaged SDK payload")
        members = set(archive.namelist())
        if not {"LMX/SRC/recipe.lm2", "LMX/SRC/FILES.TSV"} <= members:
            sys.exit("Missing kernel sources: " + filename)
        if key in "gt":
            if not {"LMX/TOOL/LMX.EXE", "LMX/TOOL/LMX.LMX", "LMX/abi/lmx.dll",
                    "LMX/MODULES/FILES.TSV", "LMX/SOURCE.ZIP"} <= members:
                sys.exit("Incomplete Full layout: " + filename)
            full_kits[key] = {n[8:]: hashlib.sha256(archive.read(n)).digest()
                              for n in members if n.startswith("LMX/abi/")}
        else:
            included = full_kits["g" if key == "w" else "t"]
            expected = {n[4:]: hashlib.sha256(archive.read(n)).digest()
                        for n in members if not n.startswith("LMX/SRC/")}
            if included != expected:
                sys.exit("Different ABI kits: " + filename)
        if not {"LMX/" + name for name in names} <= members:
            sys.exit("Missing files: " + filename)
        for name in members:
            if (not name.startswith("LMX/") or "\\" in name or ":" in name or
                    set(name.split("/")) & {"", ".", ".."}):
                sys.exit("Invalid member " + name)
            target = folder / name[4:]
            target.parent.mkdir(exist_ok=True, parents=True)
            target.write_bytes(archive.read(name))
if len(versions) != 1:
    sys.exit("Mixed versions")
for name in ["lmx.lmx", "lmx.sqlite"]:
    if (out/"g"/name).read_bytes() != (out/"t"/name).read_bytes():
        sys.exit("Mismatched Full data: " + name)
(out/"probe.exe").write_bytes(args.probe.read_bytes())
if (out/"w/lmx.dll").read_bytes() != (out/"c/lmx.dll").read_bytes():
    sys.exit("Different client DLLs")
for directory in args.dlls:
    subprocess.run([sys.executable, nt/"check-exports.py", directory,
                    out/"c/lmx.dll", out/"c/check.exe",
                    *(out/key/"lmx.exe" for key in variants), out/"probe.exe"], check=True)

# Use the published version in the signed mirror, even for candidate ZIPs.
catalogue = (args.mirror/"modules.lmx").read_bytes()
(out/"modules.lmx").write_bytes(catalogue)
(out/"apps").mkdir()
[reference] = re.findall(rb'path: "apps/LMX-(\d+-r\d+)-windows-nt4-x86\.zip"', catalogue)
version = reference.decode("ascii")
for suffix in ["", "-Terminal"]:
    name = f"LMX{suffix}-{version}-windows-nt4-x86.zip"
    data = (args.mirror/"apps"/name).read_bytes()
    if name.encode() not in catalogue or hashlib.sha256(data).hexdigest().encode() not in catalogue:
        sys.exit("Unexpected offline reference " + name)
    (out/"apps"/name).write_bytes(data)

def batch(name, lines):
    (out/name).write_bytes(("\r\n".join(["@echo off", *lines]) + "\r\n").encode("ascii"))

(out/"files").mkdir()
(out/"files"/"a.txt").write_bytes(b"alpha\r\n")
(out/"files"/"b.txt").write_bytes(b"beta\r\n")
(out/"files"/"c.txt").write_bytes("Привет, мир!\r\n".encode())
(out/"tree").mkdir()
(out/"tree"/"Данные 1.txt").write_bytes("Кириллица\r\n".encode())
prep = ["d:", "cd \\", "if exist nt32\\probe.exe goto busy", "md nt32", "cd nt32",
        "copy e:\\probe.exe .", "ver > system.txt"]
for key in variants:
    prep += [f"md {key}", f"copy e:\\{key}\\*.* {key}"]
    for directory in sorted(p for p in (out/key).rglob("*") if p.is_dir()):
        rel = str(directory.relative_to(out)).replace("/", "\\")
        prep.append(f'md "{rel}"')
        if any(p.is_file() for p in directory.iterdir()):
            prep.append(f'copy "e:\\{rel}\\*.*" "{rel}" >nul')
    if key in "gt":
        prep += [f"md {key}\\left", f"md {key}\\right", f"md {key}\\left\\tree",
                 f"md {key}\\left\\tree\\empty", f'md "{key}\\left\\tree\\sub dir"',
                 f"copy e:\\files\\*.* {key}\\left", f'copy e:\\tree\\*.* "{key}\\left\\tree\\sub dir"']
        batch(key+".cmd", ["d:", f"cd \\nt32\\{key}", f"set LMX_LEFT=/D:/nt32/{key}/left",
                           f"set LMX_RIGHT=/D:/nt32/{key}/right", "lmx.exe"])
batch("lock.cmd", ["d:", "cd \\nt32\\%1\\left", "if not exist note.txt copy a.txt note.txt",
                   "e:\\probe.exe --window"])
batch("start.cmd", prep + ["probe.exe >probe.txt", "type probe.txt", "goto done",
                           ":busy", "echo Use a new scratch disk", ":done"])
compact = ["d:"]
for key, name in (("c", "lmx-terminal"), ("w", "lmx")):
    compact += [f"cd \\nt32\\{key}", "check.exe", "if errorlevel 1 goto fail"]
    for log, command in (("check", "check"), ("list", "install list --from E:\\ --yes"),
                         ("add", f"install add {name} {version} --from E:\\ --yes")):
        launch = "start /wait " if key=="w" else ""
        compact += [f"{launch}lmx.exe {command} >{log}.txt 2>&1", "if errorlevel 1 goto fail",
                    f"type {log}.txt"]
batch("compact.cmd", compact + ["echo Compact checks complete", "goto done",
                                ":fail", "echo Compact failure", ":done"])
