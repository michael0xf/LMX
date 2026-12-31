"""Make two standalone Commander archives and two standalone loader archives."""
from pathlib import Path
import argparse
import hashlib
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

here = Path(__file__).resolve().parent
root = here.parents[5]
parser = argparse.ArgumentParser()
parser.add_argument("version")
for arg in ("full", "compact", "output"):
    parser.add_argument(arg, type=Path)
args = parser.parse_args()
version = args.version
if not re.fullmatch(r"[0-9]+-r[0-9]+", version):
    parser.error("Expected a release version such as 233-r15")
args.output.mkdir(parents=True, exist_ok=True)

for f in ("LMX.DB", "LMX.LMX"):
    if (args.full/"terminal"/f).read_bytes() != (args.full/"graphics"/f).read_bytes():
        raise SystemExit("Full editions disagree on "+f)

for compact, build in ((False, args.full), (True, args.compact)):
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
        if not compact:
            for f in ("LMX.LMX", "LMX.DB"):
                files[f] = (build/mode/f).read_bytes()
            files["FONT.TXT"] = (here.parent/"full/screen/FONT.TXT").read_bytes()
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
