#!/usr/bin/env python3
"""Compare both Compact kits against the corresponding Full ZIPs after packaging."""
import hashlib
from io import BytesIO
from pathlib import Path
import re
import sys
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from distribution import HERE, source_files


def check(ok, name):
    if not ok:
        raise ValueError(name)


def members(path, dos):
    with ZipFile(path) as z:
        files = {}
        names = set()
        for item in z.infolist():
            name = item.filename
            parts = name.split("/")
            check(parts[0] == "LMX" and not set(parts) & {"", ".", ".."}
                  and "\\" not in name and ":" not in name, name)
            check(name.casefold() not in names, name)
            names.add(name.casefold())
            if dos:
                check(all(re.fullmatch(r"[\w-]{1,8}(?:\.[\w-]{1,3})?", p, re.ASCII)
                          for p in parts), name)
            files[name[4:]] = z.read(item)
    return files


def verify(folder, dos):
    platform = "freedos" if dos else "windows-nt4"
    paths = sorted(folder.glob(f"LMX-*-{platform}-x86.zip"))
    check(len(paths) == 4, paths)
    reference = None
    exe = "LMX.EXE" if dos else "lmx.exe"
    for compact in [p for p in paths if p.name.startswith("LMX-Compact-")]:
        full = compact.with_name(compact.name.replace("LMX-Compact-", "LMX-", 1))
        kit, app = members(compact, dos), members(full, dos)
        check(not {"lmx.lmx", "lmx.sqlite", "lmx.db"} & {p.lower() for p in kit}, compact)
        check({"TOOL/LMX.EXE", "TOOL/LMX.LMX", "TOOL/lmx.c", "MODULES/FILES.TSV",
               "SOURCE.ZIP", exe} <= set(app), full)
        required = ({"ABI/LIBLMX.A", "ABI/CHECK.C", "ABI/CHECK.CPP", "ABI/MPY/LMXMP.C"}
                    if dos else {"lmx.dll", "check.exe", "python24/lmx24.c", "lmx/_api.py",
                                 "bindings/files.txt", "fortran/lmx.f90", "pascal/lmx.pas"})
        check(required <= set(kit), compact)
        rebuild = "REBUILD.BAT" if dos else "REBUILD.CMD"
        for command in ("GET", "PYTEST", "GCCENV"):
            script = command + (".BAT" if dos else ".CMD")
            check(app[script] == kit[script], script)
        check(rebuild in app and b"TOOL\\LMX SRC\\recipe.lm2" in app[rebuild], rebuild)
        check("TOOL/toolio.h" in app if dos else "TOOL/adapt.c" in app, full)
        for filename in app:
            binary = filename.split("/")[-1].lower()
            check(not re.fullmatch(r"(?:cc1|gcc|tcc|clang|python[0-9.]*|lmxmp|micropython)\.(?:dll|exe)", binary), filename)
        for name, content in kit.items():
            shared = name.startswith("SRC/") or (dos and name.startswith("ABI/"))
            prefix = "" if shared else ("COMPACT/" if dos else "abi/")
            check(app.get(prefix + name) == content, f"{full}: {name}")
        for index in ("SRC/FILES.TSV", "MODULES/FILES.TSV"):
            rows = app[index].decode().splitlines()[1:]
            check(rows, index)
            for row in rows:
                digest, shipped, original = row.split("\t")
                check(hashlib.sha256(app[shipped]).hexdigest() == digest and
                      app[shipped] == (HERE.parents[3]/original).read_bytes(), shipped)
        source_names = {row.split("\t")[2] for row in app["SRC/FILES.TSV"].decode().splitlines()[1:]}
        for base in ("src/kernel", "src/tool", "lmx-dev/kernel-3/kernel"):
            original = HERE.parents[3]
            for path in (original / base).rglob("*"):
                if path.suffix in {".lm2", ".lm3", ".lmx"}:
                    check(path.relative_to(original).as_posix() in source_names, path)
        for name, content in source_files(full=False, dos=dos,
                                          recipe=kit["SRC/recipe.lm2"]).items():
            check(kit.get(name) == content, name)
        with ZipFile(BytesIO(app["SOURCE.ZIP"])) as source:
            check(not source.testzip(), full)
            for name in ("src/kernel/tool/tool.lm2", "seed/linux/lmx.c", "seed/linux/lmx.lmx",
                         "tools/build_from_seed.sh", "lmx-dev/kernel-3/kernel/tool.lm2", "lmx-dev/libraries/install/install.lm2",
                         "tools/platforms/lmx_sources.py", "dev/k3-work/astra-web/x86/guest-tool.sh"):
                check(name in source.namelist(), name)
        code = {k: v for k, v in kit.items() if k not in (exe, "PACKAGE.LMX", "README.TXT")}
        if reference is None and not dos and len(sys.argv) == 4:
            # Compile and test the in-guest adapter against the Python cross build.
            peer = Path(sys.argv[3]) / full.name.replace("windows-nt4", "freedos")
            check(peer.is_file(), peer)
            with TemporaryDirectory() as tmp, ZipFile(peer) as other:
                work = Path(tmp)
                (work / "adapt.c").write_bytes(app["TOOL/adapt.c"])
                (work / "lmx.c").write_bytes(other.read("LMX/TOOL/lmx.c"))
                subprocess.run(["cc", "-O2", "-o", "adapt", "adapt.c"], cwd=work, check=True)
                subprocess.run(["./adapt"], cwd=work, check=True)
                check((work / "nt.c").read_bytes() == app["TOOL/lmx.c"], "Native NT adaptation")
        check(reference is None or code == reference, "Different platform libraries or adapters")
        reference = code
        print(f"{full.name}: {len(app)} files, {len(kit)} matching Compact files")
    check(reference and len([p for p in paths if p.name.startswith("LMX-Compact-")]) == 2,
          "Expected two Compact ZIPs")


if __name__ == "__main__":
    verify(Path(sys.argv[1]), {"dos": True, "nt": False}[sys.argv[2]])
