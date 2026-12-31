"""Package the NT4 display adapters without mixing their graphs or launchers."""
import argparse
import hashlib
from pathlib import Path
import re
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

root = Path(__file__).resolve().parents[5]
parser = argparse.ArgumentParser()
parser.add_argument("version")
for arg in ("full", "compact", "output"):
    parser.add_argument(arg, type=Path)
parser.add_argument("--tool", type=Path, help="native Tool build from guest-tool.sh")
args = parser.parse_args()
sys.path.insert(0, str(root/"dev/k3-work/astra-web/x86"))
from distribution import guide, include_kit, payloads
shared, extras = payloads(args.tool or args.full/"tool", dos=False)
clients = {}
if not re.fullmatch(r"[0-9]+-r[0-9]+", args.version):
    parser.error("Expected a release version such as 233-r18")
args.output.mkdir(parents=True, exist_ok=True)
catalogue = (root/"lmx-dev/libraries/install/modules.v2.lmx").read_bytes()
sdk = root/"lmx-dev/libraries/install/compact"
api = root/"lmx-dev/libraries/api"
bindings = api/"bindings"
dll = (args.compact/"lmx.dll").read_bytes()
if not catalogue or catalogue not in dll or b"windows-i686" not in dll:
    raise SystemExit("Wrong embedded catalogue or platform")
if len((args.compact/"exports.txt").read_text().splitlines()) != 34:
    raise SystemExit("Incomplete ABI 1 library")


def compact_files():
    # Only ship bindings with a matching Windows i686 host.
    names = ("lmx.dll", "lmx.def", "liblmx.dll.a", "lmx.h", "lmx_module.h",
             "lmx_loader.h", "check.exe", "check.c", "exports.txt")
    files = {name: (args.compact/name).read_bytes() for name in names}
    files["SDK.md"] = (sdk/"SDK.md").read_bytes()
    port = Path(__file__).resolve().parent
    files["python24/pyabi.h"] = (port.parent/"pyabi.h").read_bytes()
    for name in ("build.sh", "lmx24.c", "check.py", "README.TXT"):
        files["python24/" + name] = (port/"python24"/name).read_bytes()
    for name in ("actors.c", "message.c", "example.c", "example.py"):
        files[name] = (root/"html/c-api"/name).read_bytes()
    files["table.c"] = (api/"tests/table.c").read_bytes()
    for path in sorted((api/"python/lmx").glob("*.py")):
        files["lmx/"+path.name] = path.read_bytes()
    for folder, sources in {
        "pascal": ("lmx.pas", "checkpas.pas", "nt4rtl.py", "README.md"),
        "fortran": ("lmx.f90", "example.f90", "generate.py", "README.md"),
    }.items():
        for source in sources:
            files[folder+"/"+source] = (api/folder/source).read_bytes()
    manifest = [name for name in (bindings/"files.txt").read_text().splitlines()
                if not name.startswith(("swift/", "dart/"))]
    files["bindings/files.txt"] = ("\n".join(manifest)+"\n").encode()
    for name in manifest:
        if not name or "\\" in name or ".." in Path(name).parts or Path(name).is_absolute():
            raise SystemExit("Invalid binding manifest entry")
        files["bindings/"+name] = (bindings/name).read_bytes()
    index = files["bindings/README.md"].decode().splitlines()
    index = [line for line in index if not line.startswith(("- **Swift**", "- **Dart "))]
    pos = index.index("## One request from any host")
    index[pos:pos] = ["- **Free Pascal** · [Unit and example](../pascal/README.md)",
                      "- **Fortran** · [ISO_C_BINDING](../fortran/README.md)", ""]
    files["bindings/README.md"] = ("\n".join(index)+"\n").encode()
    return files


def compact_notices(data):
    # Keep the runtime, API catalogue and transport dependencies, without
    # attributing Commander viewers, graphics or audio libraries to the DLL.
    names = {"LMX.txt", "LMX-C99.txt", "NOTICES.txt", "CC0-1.0.txt", "curl.txt",
             "libsodium.txt", "mbedtls.txt", "zlib.txt", "miniz.txt", "cjson.txt",
             "sqlite3.txt", "MINGW_W64_COPYRIGHT.txt", "GCC_RUNTIME_AND_EXCEPTION.txt",
             "GPL-3.txt", "CA.txt", "ca-roots.txt"}
    rows = re.split(br"(?m)^===== ([^=\r\n]+) =====\r\n", data)
    parts = dict(zip(rows[1::2], rows[2::2]))
    return b"".join(b"===== "+name.encode()+b" =====\r\n"+parts[name.encode()]
                    for name in sorted(names))


for compact, build in ((True, args.compact), (False, args.full)):
    title = "Compact" if compact else "Commander Full"
    kind = "compact" if compact else "lmx"
    for mode, display in (("gdi", "GDI"), ("console", "Win32 Console")):
        name = kind + ("-terminal" if mode == "console" else "")
        stem = "LMX" + ("-Compact" if compact else "") + ("-Terminal" if mode == "console" else "")
        outfile = args.output/f"{stem}-{args.version}-windows-nt4-x86.zip"
        exe = (build/mode/"lmx.exe").read_bytes()
        image = dll if compact else exe
        if not exe.startswith(b"MZ") or b"-----BEGIN CERTIFICATE-----" not in image:
            raise SystemExit(f"Missing PE or CA bundle in {mode} {title}")
        if compact and ((build/mode/"lmx.dll").read_bytes() != dll or
                        b"lmx.dll" not in exe.lower() or catalogue in exe):
            raise SystemExit("Expected a client of the common lmx.dll")
        readme = f"""LMX {title} {args.version} for Windows NT x86 / {display}

Single nt32 target, PE minimum NT 4.0. No separate XP or Windows 7
package or manual compatibility switch. Consult the test results for
verified systems.

Use an i686 (Pentium Pro or newer), a writable directory and a separate
folder for each edition. For a VM allow 256 MiB RAM. Run LMX\\lmx.exe.
"""
        if compact:
            readme += """
Embed lmx.dll in a 32-bit process. Both clients use the same ABI 1 DLL.
See lmx.h, lmx_loader.h, SDK.md, example.c, example.py and bindings/.
For Free Pascal use pascal/lmx.pas. For Fortran use fortran/lmx.f90.
See python24/README.TXT for CPython 2.4 on NT 4.0.
On NT 4.0 see pascal/README.md for the compatible Win32 RTL.
For C++ use a static MinGW runtime, an 8 MiB stack and liblmx.dll.a.
For 32-bit Node.js use TypeScript 5.9.3 for the TypeScript example.
Modern language runtimes may require newer Windows than the DLL.
Run check.exe to read a document through the C API and verify the signed
module list. Compile check.c with a 32-bit MinGW compiler and liblmx.dll.a.
Use a compatible language runtime. The adapter sources do not bundle
runtimes or imply they run on NT 4.0.
"""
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
        notices = (args.full/mode/"NOTICES.TXT").read_bytes().split(b"\n", 1)[1]
        files = {"lmx.exe": exe, "PACKAGE.LMX": descriptor.encode("ascii"),
                 "LICENSE.TXT": (root/"LICENSE").read_bytes(),
                 "README.TXT": readme.replace("\n", "\r\n").encode("ascii"),
                 "NOTICES.TXT": b"LMX NT 4.0 build components\r\n" + notices}
        if compact:
            files["NOTICES.TXT"] = b"LMX Compact ABI 1 for NT x86\r\n"+compact_notices(notices)
            files.update(compact_files())
        else:
            for leaf in ("lmx.lmx", "lmx.sqlite"):
                files[leaf] = (build/mode/leaf).read_bytes()
        files["README.TXT"] += guide(not compact, dos=False)
        if compact:
            files.update(shared)
            clients[mode] = files
        else:
            files.update(extras)
            include_kit(files, clients[mode])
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
