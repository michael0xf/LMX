"""Package Commander and the loader with a shared, independent DJGPP SDK."""
from pathlib import Path
import argparse
import hashlib
import re
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

here = Path(__file__).resolve().parent
root = here.parents[5]
parser = argparse.ArgumentParser()
parser.add_argument("version")
for arg in ("full", "compact", "output"):
    parser.add_argument(arg, type=Path)
parser.add_argument("--tool", type=Path, help="native Tool build from guest-tool.sh")
args = parser.parse_args()
sys.path.insert(0, str(root/"dev/k3-work/astra-web/x86"))
from distribution import guide, include_kit, payloads
shared, extras = payloads(args.tool or args.full/"tool", dos=True)
clients = {}
version = args.version
if not re.fullmatch(r"[0-9]+-r[0-9]+", version):
    parser.error("Expected a release version such as 233-r15")
args.output.mkdir(parents=True, exist_ok=True)

for f in ("LMX.DB", "LMX.LMX"):
    if (args.full/"terminal"/f).read_bytes() != (args.full/"graphics"/f).read_bytes():
        raise SystemExit("Full editions disagree on "+f)

# FreeDOS clients link a static COFF archive. Keep the complete tree 8.3
# and ship the C and C++ sources cross-compiled against this exact archive.
sdk = {"ABI/" + name: (args.compact/"djgpp"/name).read_bytes()
       for name in ("LIBLMX.A", "LMX.H", "LOADER.H", "CHECK.C",
                    "LMX.HPP", "CHECK.CPP", "EXPORTS.TXT")}
sdk["ABI/MPY/PYABI.H"] = (here.parents[1]/"pyabi.h").read_bytes()
for name in ("LMXMP.C", "HOST.C", "BUILD.SH", "ALLOCA.H", "CHECK.PY", "README.TXT"):
    sdk["ABI/MPY/" + name] = (here.parent/"mpy"/name).read_bytes()
if not sdk["ABI/LIBLMX.A"].startswith(b"!<arch>\n") or not all(sdk.values()):
    raise SystemExit("Incomplete DJGPP SDK")
sdk["ABI/README.TXT"] = f"""LMX {version} for DJGPP, i386, ABI 1

LIBLMX.A is the static compact library. It includes document operations,
in-memory tables and the signed module loader. It does not include
Commander, MCP or SQLite. lmx_message reports LMX_UNAVAILABLE.
Use a single caller at a time. Link the math library and 387 emulator.

Run these commands in ABI with DJGPP GCC 12.2 or its Linux cross tools
(prefix gcc and g++ with i586-pc-msdosdjgpp- when cross-compiling).

gcc -march=i386 -Os -s -x c CHECK.C -x none LIBLMX.A -lm -lemu -o CHECK.EXE
g++ -march=i386 -std=gnu++11 -Os -s -x c++ CHECK.CPP -x none LIBLMX.A -lm -lemu -o CHECKCPP.EXE

On FreeDOS provide DPMI, e.g. CWSDPMI.EXE on PATH. Run CHECK to test
the C API and verify the embedded catalogue offline. Run CHECKCPP to
test the C++ wrapper. LMX.H and LOADER.H declare the C interface.
LMX.HPP includes both. EXPORTS.TXT lists the public ABI functions.
See MPY/README.TXT to embed MicroPython and access LMX documents.
See ../LICENSE.TXT and ../NOTICES.TXT for licenses.
""".replace("\n", "\r\n").encode("ascii")

for compact, build in ((True, args.compact), (False, args.full)):
    kind = "loader" if compact else "lmx"
    title = "LMX Compact" if compact else "LMX Commander"
    notices = (args.full/"NOTICES.TXT").read_bytes()
    if compact:
        notices = notices.replace(b"LMX Commander for FreeDOS", b"LMX Compact for FreeDOS", 1)
        # Only the static dependencies used by the loader, including miniz.
        allowed = ("LMX.txt", "ca-roots.txt", "CWSDPMI.txt", "LMX-C99.txt", "NOTICES.txt", "DJGPP-", "GCC-", "GPL-",
                   "curl.txt", "mbedtls.txt", "libsodium.txt", "Watt-32.txt",
                   "miniz.txt", "Info-Zip.txt", "zlib.txt", "cjson.txt")
        sections = re.split(rb"(?m)(?=^===== [^\n]+ =====$)", notices)
        notices = sections[0] + b"".join(s for s in sections[1:]
                  if s[6:].startswith(tuple(x.encode() for x in allowed)))
    for terminal, mode in ((True, "terminal"), (False, "graphics")):
        stem = "LMX" + ("-Compact" if compact else "") + ("-Terminal" if terminal else "")
        name = kind + ("-terminal" if terminal else "")
        outfile = args.output / f"{stem}-{version}-freedos-x86.zip"
        display = "80x25 text" if terminal else "VGA 640x480 or VESA 800x600"
        readme = f"""{title} {version} for FreeDOS x86, {display}

Use a writable FAT directory per edition. CWSDPMI is built into LMX.EXE.
Use 8.3 names. For a virtual machine, start with 256 MiB of RAM.
Enter the LMX directory and run LMX. Initial startup can take several
minutes in an emulator. Files in DATA stay next to the application.

"""
        if compact:
            readme += """Use the arrows or Tab, Enter to select, F2 to change module and
version, PgUp/PgDn to read the output and Esc to exit. Confirm with Y
only after reviewing the plan. Direct DOS commands are also supported.

LMX check
LMX install list
LMX install --help

The signed catalogue controls which modules can be installed.
For Commander, use the separate full archive. HTTPS requires a packet
driver, Watt-32 configuration, a correct clock and the RANDOM$ driver.
"""
        else:
            readme += """Keep LMX.EXE, LMX.LMX and LMX.DB together. Tab switches panels,
Ctrl+Tab moves between controls. Enter opens an application. Use F3
to view a file, F4 to edit, F5 to copy and F10 to exit.
For mouse input load a driver supporting INT 33h. Graphical canvases
require the VGA/VESA edition. See the port notes for device support.
"""
        port = "compact" if compact else "full"
        readme += "\nABI contains LIBLMX.A and C, C++ and MicroPython adapters. See ABI/README.TXT.\n"
        readme += "\nhttps://github.com/michael0xf/LMX/tree/main/dev/k3-work/astra-web/x86/dos/" + port + "\n"
        description = f'''package:
    name: "{name}"
    version: "{version}"
    platform: "freedos-i386"
    entry: "LMX/LMX.EXE"
'''
        files = {"LMX.EXE": (build/mode/"LMX.EXE").read_bytes(),
                 "PACKAGE.LMX": description.encode("ascii"),
                 "README.TXT": readme.replace("\n", "\r\n").encode("ascii"),
                 "LICENSE.TXT": (root/"LICENSE").read_bytes(), "NOTICES.TXT": notices}
        files.update(sdk)
        if not compact:
            for f in ("LMX.LMX", "LMX.DB"):
                files[f] = (build/mode/f).read_bytes()
            files["FONT.TXT"] = (here.parent/"full/screen/FONT.TXT").read_bytes()
        files["README.TXT"] += guide(not compact, dos=True)
        if compact:
            files.update(shared)
            clients[mode] = files
        else:
            files.update(extras)
            include_kit(files, clients[mode], dos=True)
        exe = files["LMX.EXE"]
        if (not exe.startswith(b"MZ") or b"-----BEGIN CERTIFICATE-----" not in exe
                or b"freedos-i386" not in exe or not all(files.values())):
            raise SystemExit("Incomplete release: " + str(outfile))
        if compact and (root/"lmx-dev/libraries/install/modules.v2.lmx").read_bytes() not in exe:
            raise SystemExit("Embedded list differs from the publisher's copy")
        with ZipFile(outfile, "x") as archive:
            for leaf, content in files.items():
                # Store as regular DOS files. No symlinks or external paths.
                member = ZipInfo("LMX/"+leaf)
                member.create_system = 0
                member.external_attr = 32
                archive.writestr(member, content, compress_type=ZIP_DEFLATED, compresslevel=9)
        with ZipFile(outfile) as archive:
            if archive.testzip():
                raise SystemExit("Corrupt archive: " + str(outfile))
        print(hashlib.sha256(outfile.read_bytes()).hexdigest(), " "+outfile.name)
