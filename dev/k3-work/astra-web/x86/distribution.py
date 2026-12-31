"""Join a native Tool, LMX sources and the matching Compact client to Full."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / "tools/platforms"))
from lmx_sources import source_files


def batch(lines):
    return ("\r\n".join(lines) + "\r\n").encode("ascii")


def installers(dos):
    """Use the same signed module loader in Full and Compact."""
    import hashlib
    import json

    platform = "freedos-i386" if dos else "windows-i686"
    catalog = HERE.parents[3] / "tools/platforms/catalog.json"
    rows = {row["name"]: row for row in json.loads(catalog.read_text())["x86_tools"]
            if row["platform"] == platform}

    def folder(name):
        tag = name + "@" + rows[name]["version"]
        if dos:
            # Same unambiguous long-tag spelling as dos/compact/tags.h.
            digest = hashlib.sha256(tag.encode()).hexdigest().upper()
            tag = "M" + digest[:7] + "." + digest[7:10]
        return ("%LMMODS%\\" if dos else "DATA\\MODULES\\") + tag

    suffix = ".BAT" if dos else ".CMD"
    base = (["@echo off", "set LFN=n", "set LMBASE=%_CWD%",
             r"if exist COMPACT\LMX.EXE set LMBASE=%_CWD%\COMPACT",
             r"set LMMODS=DATA\M",
             r"if exist %LMBASE%\DATA\MODULES\NUL set LMMODS=DATA\MODULES"] if dos else
            ["@echo off", "setlocal", "set LMX_APP_DIR=",
             """for /f "delims=" %%d in ('cd') do set LMBASE=%%d""",
             r"if exist abi\lmx.dll set LMBASE=%LMBASE%\abi"])
    gcc = r"%LMBASE%" + "\\" + folder("gcc")
    py = r"%LMBASE%" + "\\" + folder("python")
    loader = r"%LMBASE%\LMX.EXE" if dos else r'"%LMBASE%\LMX.EXE"'
    get = base + ['if "%1"=="GCC" goto gcc', 'if "%1"=="gcc" goto gcc',
                  'if "%1"=="PYTHON" goto py', 'if "%1"=="python" goto py',
                  "echo Use GET GCC or GET PYTHON. Append a mirror folder for offline use.",
                  "goto fail", ":gcc", "set LMARG=gcc "+rows["gcc"]["version"],
                  "goto get", ":py", "set LMARG=python "+rows["python"]["version"],
                  ":get", 'if "%2"=="" goto web', 'if "%2"=="ONLINE" goto web',
                  loader+" install add %LMARG% --from %2 --yes",
                  "if errorlevel 1 goto fail", "goto end", ":web",
                  loader+" install add %LMARG% --online --yes",
                  "if errorlevel 1 goto fail", "goto end", ":fail",
                  "echo Installation failed. See loader output."] + (
                      [] if dos else ["exit /b 1"]) + [":end", "set LMARG=", "set LMBASE="]
    if dos:
        env = base + [r"if not exist "+gcc+r"\BIN\GCC.EXE goto end",
                      "set DJGPP="+gcc+r"\DJGPP.ENV", "set PATH="+gcc+r"\BIN;%PATH%",
                      "set TEMP=%_CWD%", "set TMP=%TEMP%", "set TMPDIR=%TEMP%",
                      gcc+r"\BIN\CWSDPMI -p -s-", ":end", "set LMBASE="]
        test = base + [py+r"\PYTHON.EXE ABI\MPY\CHECK.PY", "set LMBASE="]
    else:
        # GCCENV changes the calling shell's PATH. Other commands use setlocal.
        env = [s for s in base if s not in ("setlocal", "set LMX_APP_DIR=")]
        env += ['if exist "'+gcc+r'\bin\gcc.exe" set PATH='+gcc+r"\bin;%PATH%", "set LMBASE="]
        test = base + ["set PYTHONHOME="+py, "set PYTHONPATH=%PYTHONHOME%",
                       "set PATH=%LMBASE%;%PYTHONHOME%;%PATH%",
                       r'"%PYTHONHOME%\python.exe" -S "%LMBASE%\python24\check.py"',
                       "if errorlevel 1 exit /b 1", r'pushd "%PYTHONHOME%"',
                       "if errorlevel 1 exit /b 1", "embed.exe",
                       "if errorlevel 1 goto error", "popd", "goto end",
                       ":error", "popd", "exit /b 1", ":end"]
    return {name + suffix: batch(lines) for name, lines in
            (("GET", get), ("GCCENV", env), ("PYTEST", test))}



def rebuild(dos):
    # Run in the extracted LMX directory. Never compile the canned C unit or
    # overwrite an earlier product if translation failed.
    common = ["@echo off", "if exist OUT\\NUL goto busy", "md OUT",
              "if errorlevel 1 goto fail",
              r"TOOL\LMX SRC\recipe.lm2 SRC SRC\tool.lm2 OUT",
              "if errorlevel 1 goto fail", r"if not exist OUT\lmx.c goto fail",
              r"if not exist OUT\lmx.lmx goto fail"]
    if dos:
        return batch(["@echo off", "call GCCENV.BAT", "set LFN=n", "if exist OUT\\T.O goto link",
                      "if exist OUT\\READY goto threads"] + common[1:] + [
            r"echo translated >OUT\READY", "goto reboot", ":threads",
            r"gcc -march=i386 -O0 -Itool -c tool\threads.c -o OUT\T.TMP",
            "if errorlevel 1 goto fail", r"ren OUT\T.TMP T.O", "if errorlevel 1 goto fail",
            "goto reboot", ":link", r"if exist OUT\LMX.EXE goto busy",
            "cd OUT", r"gcc -I..\TOOL -march=i386 -O0 -std=gnu99 -fsanitize-coverage=trace-pc -include platform.h lmx.c t.o -s -o lmx.exe -lemu",
            "if errorlevel 1 goto linkfail", "cd ..",
            r"echo Reboot and run OUT\LMX with CWSDPMI.", "goto end",
            ":linkfail", "cd ..", "goto fail", ":reboot",
            "echo Reboot and run REBUILD again in this folder.", "goto end",
            ":busy", "echo Use a fresh OUT folder.", "goto end",
            ":fail", "echo Rebuild failed", ":end"])
    return batch(["@echo off", "setlocal", "call GCCENV.CMD"] + common[1:] + [
        "cd OUT", r"gcc -O2 -static-libgcc -o adapt.exe ..\TOOL\adapt.c",
        "if errorlevel 1 goto localfail", "adapt.exe", "if errorlevel 1 goto localfail",
        r"gcc -std=gnu99 -march=i686 -O0 -static-libgcc -include abi.h -include files.h "
        r"-D_WIN32_WINNT=0x0400 -DWINVER=0x0400 -I..\TOOL -Wl,--major-os-version,4,"
        "--minor-os-version,0,--major-subsystem-version,4,--minor-subsystem-version,0 "
        "-Wl,--stack,8388608 -s -o lmx.exe nt.c -mconsole",
        "if errorlevel 1 goto localfail", "cd ..", r"echo Built OUT\LMX.EXE", "goto end",
        ":localfail", "cd ..", "goto fail", ":busy", "echo Use a fresh OUT folder.",
        ":fail", "echo Rebuild failed", "exit /b 1", ":end"])


def native_files(folder, dos):
    product = folder / "product"
    build = folder / ("dos/tool" if dos else "nt")
    graph = (product / "lmx.lmx").read_bytes()
    if graph != (build / "lmx.lmx").read_bytes():
        raise ValueError("Tool and kernel graph differ")
    files = {"TOOL/LMX.LMX": graph, "TOOL/LMX.EXE": (build / "lmx.exe").read_bytes(),
             "TOOL/abi.h": (HERE / "abi.h").read_bytes()}
    if dos:
        files["REBUILD.BAT"] = rebuild(True)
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
        files["TOOL/platform.h"] += b'\n#include "toolio.h"\n'
        files["TOOL/toolio.h"] = (src / "toolio.h").read_bytes()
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
        files["REBUILD.CMD"] = rebuild(False)
        files["TOOL/adapt.c"] = (HERE / "nt/adapt.c").read_bytes()
        from nt.adapt import adapt
        files["TOOL/lmx.c"] = adapt((product / "lmx.c").read_text()).encode()
        files["TOOL/files.h"] = (HERE / "nt/files.h").read_bytes()
        files["TOOL/BUILD.CMD"] = batch([
            "@echo off",
            "gcc -std=gnu99 -march=i686 -O0 -static-libgcc -include abi.h -include files.h "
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
    compact.update(installers(dos))
    full.update(installers(dos))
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
             "SRC/verified holds the verified src/kernel and src/tool tree.",
             "SRC/native.lm2 is the original development recipe for reference.",
             "SRC/FILES.TSV maps the shipped names to the original source files.",
             "No C compiler or Python runtime is bundled. From this directory run",
             "GET GCC or GET PYTHON for on-demand installation using the signed list.",
             r"For an offline mirror, use GET GCC C:\MIRROR or GET PYTHON C:\MIRROR.",
             "The mirror holds modules.lmx and the corresponding ZIPs under TOOLS.",
             "Use PYTEST to check the LMX adapter and GCCENV for a compiler shell.",
             "Use trusted local scripts with these legacy runtimes."]
    if full:
        lines += ["", "TOOL/LMX.EXE is the native LMX translator. Keep its own LMX.LMX",
                  "beside it. Run GET GCC once, then run REBUILD from this",
                  "directory. This translates SRC and compiles OUT/lmx.c with",
                  "the platform adapter to produce OUT/LMX.EXE and OUT/LMX.LMX.",
                  "Use a fresh directory. To translate only, create directory OUT",
                  "under LMX and run this command from the LMX directory.",
                  "", r"  TOOL\LMX SRC\recipe.lm2 SRC SRC\tool.lm2 OUT", "",
                  "To compile the supplied C translation separately, put GCC on PATH,",
                  "change to TOOL and run BUILD. The output is LOCAL.EXE and LOCAL.LMX.",
                  "MODULES contains LMX library sources. SOURCE.ZIP preserves original",
                  "paths, project sources and host build scripts for extraction on the",
                  "development computer. In a fresh WSL directory, extract SOURCE.ZIP,",
                  "run ulimit -s 65536 and CC=gcc sh tools/build_from_seed.sh.",
                  "External build dependencies are separate."]
        if dos:
            lines += ["Use COMPACT/LMX.EXE for the loader and ABI/ for its SDK.",
                      "Use DJGPP 9.3, DJGPP and PATH set, a writable TEMP and CWSDPMI.",
                      "The native Tool writes LMX.BLD instead of LMX.BUILD on FAT.",
                      "REBUILD needs three passes. Reboot when prompted and restore",
                      "the same working folder. REBUILD sets DJGPP and PATH itself."]
        else:
            lines += ["Use abi/lmx.exe for the loader and abi/lmx.dll for embedding.",
                      "See abi/README.TXT. BUILD was prepared for MinGW GCC 4.7.2."]
    return batch(lines)
