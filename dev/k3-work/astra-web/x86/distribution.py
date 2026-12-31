"""Join a native Tool, LMX sources and the matching Compact client to Full."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / "tools/platforms"))
from lmx_sources import source_files


def batch(lines):
    return ("\r\n".join(lines) + "\r\n").encode("ascii")


def native_files(folder, dos):
    product = folder / "product"
    build = folder / ("dos/tool" if dos else "nt")
    graph = (product / "lmx.lmx").read_bytes()
    if graph != (build / "lmx.lmx").read_bytes():
        raise ValueError("Tool and kernel graph differ")
    files = {"TOOL/LMX.LMX": graph, "TOOL/LMX.EXE": (build / "lmx.exe").read_bytes(),
             "TOOL/abi.h": (HERE / "abi.h").read_bytes()}
    if dos:
        from dos.full.standalone import distribution, standalone
        stub, _ = distribution(folder)
        with TemporaryDirectory() as temp:
            path = Path(temp) / "LMX.EXE"
            path.write_bytes(files["TOOL/LMX.EXE"])
            standalone(path, stub)
            files["TOOL/LMX.EXE"] = path.read_bytes()
        src = HERE / "dos"
        files["TOOL/lmx.c"] = (product / "lmx.c").read_bytes()
        files["TOOL/platform.h"] = (src / "platform.h").read_bytes().replace(
            b'#include "../abi.h"', b'#include "abi.h"')
        for name in ["threads.c", "sched.h", "pthread.h"]:
            files["TOOL/"+name] = (src / "threads" / name).read_bytes()
        files["TOOL/sys/mman.h"] = (src / "sys/mman.h").read_bytes()
        files["TOOL/BUILD.BAT"] = batch([
            "@echo off", "set LFN=n", "if exist threads.o goto kernel",
            "gcc -march=i386 -O0 -I. -c threads.c -o threads.o",
            "if errorlevel 1 goto fail",
            "echo Reboot FreeDOS, return to this folder and run BUILD again.",
            "goto end", ":kernel",
            "gcc -I. -march=i386 -O0 -std=gnu99 -fsanitize-coverage=trace-pc -include platform.h lmx.c threads.o -s -o local.exe -lemu",
            "if errorlevel 1 goto fail", "copy lmx.lmx local.lmx",
            "echo Reboot before starting LOCAL with a DPMI provider.",
            "goto end", ":fail", "echo Compilation failed", ":end"])
    else:
        from nt.adapt import adapt
        files["TOOL/lmx.c"] = adapt((product / "lmx.c").read_text()).encode()
        files["TOOL/files.h"] = (HERE / "nt/files.h").read_bytes()
        files["TOOL/BUILD.CMD"] = batch([
            "@echo off",
            "gcc -std=c99 -march=i686 -O0 -static-libgcc -include abi.h -include files.h "
            "-D_WIN32_WINNT=0x0400 -DWINVER=0x0400 -I. -Wl,--major-os-version,4,"
            "--minor-os-version,0,--major-subsystem-version,4,--minor-subsystem-version,0 "
            "-Wl,--stack,8388608 -s -o local.exe lmx.c -mconsole",
            "if errorlevel 1 goto fail", "copy lmx.lmx local.lmx", "goto end",
            ":fail", "echo Compilation failed", ":end"])
    return files


def payloads(tool_dir, *, dos=False):
    recipe = (tool_dir / "recipe.lm2").read_bytes()
    full = source_files(full=True, dos=dos, recipe=recipe)
    compact = {name: data for name, data in full.items() if name.startswith("SRC/")}
    full.update(native_files(tool_dir, dos))
    return compact, full


def include_kit(files, compact, *, dos=False):
    # Preserve all Compact files. Shared source and DJGPP library trees occur
    # only once on disk. Keep each launcher's own name and relative DLL path.
    for leaf, data in compact.items():
        if leaf.startswith("SRC/") or (dos and leaf.startswith("ABI/")):
            if files[leaf] != data:
                raise ValueError("Shared payload mismatch: "+leaf)
            continue
        name = ("COMPACT/" if dos else "abi/") + leaf
        if name in files:
            raise ValueError("Duplicate Full path: "+name)
        files[name] = data


def guide(full, dos):
    lines = ["", "SRC contains the LMX kernel sources, recipe and Tool program.",
             "SRC/FILES.TSV maps the shipped names to the original source files.",
             "Install a C compiler and a Python runtime separately when needed."]
    if full:
        lines += ["", "TOOL/LMX.EXE is the native LMX translator. Keep its own LMX.LMX",
                  "beside it. To translate the kernel, create a new directory OUT",
                  "under LMX and run this command from the LMX directory.",
                  "", r"  TOOL\LMX SRC\recipe.lm2 SRC SRC\tool.lm2 OUT", "",
                  "To compile the supplied C translation separately, put GCC on PATH,",
                  "change to TOOL and run BUILD. The output is LOCAL.EXE and LOCAL.LMX.",
                  "MODULES contains LMX library sources. SOURCE.ZIP preserves original",
                  "paths, project sources and host build scripts for extraction on the",
                  "development computer. External build dependencies are separate."]
        if dos:
            lines += ["Use COMPACT/LMX.EXE for the loader and ABI/ for its SDK.",
                      "Use DJGPP 9.3 for BUILD and provide CWSDPMI for LOCAL.EXE."]
        else:
            lines += ["Use abi/lmx.exe for the loader and abi/lmx.dll for embedding.",
                      "See abi/README.TXT. BUILD was prepared for MinGW GCC 4.7.2."]
    return batch(lines)
