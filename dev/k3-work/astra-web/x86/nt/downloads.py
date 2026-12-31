"""Package the NT4 display adapters without mixing their graphs or launchers."""
import argparse
import hashlib
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

root = Path(__file__).resolve().parents[5]
parser = argparse.ArgumentParser()
parser.add_argument("version")
for arg in ("full", "compact", "output"):
    parser.add_argument(arg, type=Path)
args = parser.parse_args()
if not re.fullmatch(r"[0-9]+-r[0-9]+", args.version):
    parser.error("Expected a release version such as 233-r18")
args.output.mkdir(parents=True, exist_ok=True)
catalogue = (root/"lmx-dev/libraries/install/modules.v2.lmx").read_bytes()
for compact, build in ((False, args.full), (True, args.compact)):
    title = "Compact" if compact else "Commander Full"
    kind = "loader" if compact else "lmx"
    for mode, display in (("gdi", "GDI"), ("console", "Win32 Console")):
        name = kind + ("-terminal" if mode == "console" else "")
        stem = "LMX" + ("-Compact" if compact else "") + ("-Terminal" if mode == "console" else "")
        outfile = args.output/f"{stem}-{args.version}-windows-nt4-x86.zip"
        exe = (build/mode/"lmx.exe").read_bytes()
        if not exe.startswith(b"MZ") or b"-----BEGIN CERTIFICATE-----" not in exe:
            raise SystemExit(f"Missing PE or CA bundle in {mode} {title}")
        if compact and (not catalogue or catalogue not in exe or b"windows-i686" not in exe):
            raise SystemExit("Wrong embedded catalogue or platform")
        readme = f"""LMX {title} {args.version} for Windows NT x86 / {display}

Single nt32 target, PE minimum NT 4.0. No separate XP or Windows 7
package or manual compatibility switch. Consult the test results for
verified systems.

Use an i686 (Pentium Pro or newer), a writable directory and a separate
folder for each edition. For a VM allow 256 MiB RAM. Run LMX\\lmx.exe.
"""
        if compact:
            if mode == "gdi":
                readme += """
Choose Check for an offline self-test. Use Update list online to refresh
the signed list. Select lmx or lmx-terminal, enter its version from the
list and review Preview before Install. Close after the command finishes.
"""
            else:
                readme += """
lmx check
lmx install list
lmx install list --online --yes
lmx install --help

Use install add NAME VERSION --online to see the plan. Append --yes only
to confirm. Use --from DIR for offline installation from a local mirror.
"""
            readme += """
Newer releases require an updated signed list. Online operations need
network access and a correct system clock. For Commander without a
download use the corresponding Full ZIP.
"""
        else:
            readme += """
Keep lmx.exe, lmx.lmx and lmx.sqlite together. Tab switches panels.
Enter opens an application, F3 views a file, F4 edits, F5 copies,
F6 moves and F10 exits. Graphical canvases require the GDI edition.
"""
        readme += "\nhttps://github.com/michael0xf/LMX/tree/main/dev/k3-work/astra-web/x86/nt\n"
        descriptor = f'''package:
    name: "{name}"
    version: "{args.version}"
    platform: "windows-i686"
    entry: "LMX/lmx.exe"
'''
        # Compact uses a subset of the same objects. Keep all attribution.
        notices = (args.full/mode/"NOTICES.TXT").read_bytes().split(b"\n", 1)[1]
        files = {"lmx.exe": exe, "PACKAGE.LMX": descriptor.encode("ascii"),
                 "LICENSE.TXT": (root/"LICENSE").read_bytes(),
                 "README.TXT": readme.replace("\n", "\r\n").encode("ascii"),
                 "NOTICES.TXT": b"LMX NT 4.0 build components\r\n" + notices}
        if not compact:
            for leaf in ("lmx.lmx", "lmx.sqlite"):
                files[leaf] = (build/mode/leaf).read_bytes()
        if not all(files.values()) or not notices:
            raise SystemExit(f"Empty release component in {outfile}")
        with ZipFile(outfile, "x") as archive:
            for leaf, content in files.items():
                member = ZipInfo("LMX/" + leaf)
                member.create_system = 0
                member.external_attr = 32
                archive.writestr(member, content, compress_type=ZIP_DEFLATED, compresslevel=9)
        with ZipFile(outfile) as archive:
            if archive.testzip():
                raise SystemExit(f"Corrupt archive {outfile}")
        print(hashlib.sha256(outfile.read_bytes()).hexdigest(), " " + outfile.name)
