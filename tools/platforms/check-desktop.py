#!/usr/bin/env python3
"""Audit the final desktop ZIPs, including shared libraries inside the kits.

Read imports without executing any payload. Device plugins and runtime dlopen
calls still need feature tests. Use readelf and objdump on Linux build hosts.
"""
import os
from pathlib import Path, PurePosixPath
import re
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

WINDOWS = set("""advapi32 bcrypt crypt32 dnsapi dwrite gdi32 imm32 iphlpapi
    kernel32 msvcrt ole32 oleaut32 comdlg32 rpcrt4 secur32 setupapi shell32 user32 version winmm ws2_32""".split())
GLIBC = {"libm.so.6", "libc.so.6", "ld-linux-x86-64.so.2"}
MUSL = {"libc.so", "libc.musl-x86_64.so.1"}


def mach(data):
    """Parse LC_LOAD_DYLIB, weak, re-export and upward loads, including fat files."""
    if data[:4] == b"\xca\xfe\xba\xbe":
        for i in range(struct.unpack_from(">I", data, 4)[0]):
            off, size = struct.unpack_from(">II", data, 16 + 20*i)
            if off < 8 or off + size > len(data) or data[off:off+4] != b"\xcf\xfa\xed\xfe":
                raise ValueError("Expected 64-bit Mach-O slice")
            yield from mach(data[off:off+size])
        return
    at = 32
    for _ in range(struct.unpack_from("<I", data, 16)[0]):
        command, size = struct.unpack_from("<II", data, at)
        if size < 8 or at + size > len(data):
            raise ValueError("Invalid Mach-O load command")
        if command & 0x7fffffff in (12, 24, 31, 35):
            start = struct.unpack_from("<I", data, at+8)[0]
            if not 24 <= start < size:
                raise ValueError("Invalid Mach-O install name")
            yield data[at+start:at+size].split(b"\0", 1)[0].decode()
        at += size


def imports(file, pe):
    cmd = ["objdump", "-p"] if pe else ["readelf", "-d"]
    output = subprocess.check_output([*cmd, file], text=True, errors="replace",
                                     env=dict(os.environ, LC_ALL="C"))
    return re.findall(r"DLL Name:\s+(\S+)" if pe else r"\(NEEDED\).*\[([^\]]+)\]", output)


def check_kit(path, archive, *, nt_full=False):
    """Require a working host interface, even when the loader runs by itself."""
    nt32 = path.name.endswith("-windows-nt4-x86.zip")
    win = "-windows-" in path.name
    root = "LMX/" if nt32 or "LMX/lmx-cli" in archive.namelist() or "LMX/lmx-cli.exe" in archive.namelist() else "LMX-Embedded/"
    if nt_full:
        root = "LMX/abi/"
    dll = "lmx.dll" if win else "liblmx.dylib" if "-macos-" in path.name else "liblmx.so"
    exe = ".exe" if win else ""
    launcher = ("lmx" if nt32 else "compact/lmx") + exe
    required = {dll, "check" + exe, "check.c", "example.c", "example.py",
                "lmx.h", "lmx_loader.h", "lmx_module.h", "exports.txt",
                "lmx/__init__.py", "lmx/_api.py", "lmx/_abi.py", "bindings/files.txt"}
    if not nt32 and root + "lmx-cli" + exe in archive.namelist():
        required.add("lmx-cli" + exe)
        if not path.name.startswith("LMX-Compact-Terminal-"):
            required.add("lmx-gui" + exe)
    else:
        required.add(launcher)
    if win:
        required.update(("liblmx.dll.a", "lmx.def"))
    names = {i.filename[len(root):] for i in archive.infolist()
             if i.filename.startswith(root) and i.file_size}
    if not required <= names:
        sys.exit(f"{path.name}: incomplete Compact kit, missing {sorted(required - names)}")
    if any(PurePosixPath(i).name.lower() in ("lmx.lmx", "lmx.sqlite", "lmx_commander.exe",
                                             "lmx_commander") for i in archive.namelist() if i.startswith(root)):
        sys.exit(f"{path.name}: Commander payload in Compact kit")
    files = archive.read(root + "bindings/files.txt").decode().splitlines()
    reference = Path(__file__).resolve().parents[2] / "lmx-dev/libraries/api/bindings/files.txt"
    expected = reference.read_text().splitlines()
    if nt32:
        required_hosts = {"pascal/lmx.pas", "pascal/checkpas.pas", "pascal/nt4rtl.py",
                          "fortran/lmx.f90", "fortran/example.f90"}
        if not required_hosts <= names:
            sys.exit(f"{path.name}: missing {sorted(required_hosts - names)}")
    if files != expected:
        sys.exit(f"{path.name}: unexpected binding manifest")
    for file in files:
        if "bindings/" + file not in names:
            sys.exit(f"{path.name}: missing adapter file {file}")
    return root + dll, {root + "check" + exe, root + launcher} if nt32 else set()


def check(path):
    count = 0
    missing = []
    with ZipFile(path) as archive, TemporaryDirectory() as work:
        members = set(archive.namelist())
        kit = path.name.startswith(("LMX-Embedded-", "LMX-Compact-"))
        nt_full = not kit and path.name.endswith("-windows-nt4-x86.zip")
        if nt_full and not {"LMX/SRC/FILES.TSV", "LMX/TOOL/LMX.EXE", "LMX/MODULES/FILES.TSV"} <= members:
            sys.exit(f"{path.name}: missing kernel, Tool or modules")
        library, clients = check_kit(path, archive, nt_full=nt_full) if kit or nt_full else (None, set())
        nt_dual = path.name.endswith("-windows-nt4-x86-full198.zip")
        if nt_dual:
            from verify_full import verify
            verify(path)
            library = "LMX/abi/lmx.dll"
            clients = {"LMX/abi/lmx.exe","LMX/abi/check.exe"}
        binaries = set()
        for item in archive.infolist():
            with archive.open(item) as source:
                magic = source.read(4)
            pe = magic.startswith(b"MZ")
            elf = magic == b"\x7fELF"
            parent = PurePosixPath(item.filename).parent
            if pe or elf:
                file = Path(work, "program")
                file.write_bytes(archive.read(item))
                needs = imports(file, pe)
            elif magic in (b"\xcf\xfa\xed\xfe", b"\xca\xfe\xba\xbe"):
                needs = mach(archive.read(item))
            else:
                continue
            count += 1
            binaries.add(item.filename)
            if item.filename in clients and "lmx.dll" not in {name.lower() for name in needs}:
                missing.append(f"{item.filename} must load lmx.dll")
            if item.filename == library and pe:
                public = archive.read(str(parent/"exports.txt")).decode().splitlines()
                output = subprocess.check_output(["objdump", "-p", file], text=True, errors="replace")
                # Binutils 2.44 also prints the base ordinal and a hexadecimal hint.
                row = r"^\s*\[\s*\d+\]\s+(?:\+base\[\s*\d+\]\s+[0-9a-fA-F]+\s+)?(lmx_\w+)\s*$"
                exports = set(re.findall(row, output, re.M))
                old = {"lmx_loader_check", "lmx_loader_apply"}
                current = old | {"lmx_loader_list", "lmx_loader_install"}
                header = str(parent/"lmx_loader.h")
                if header in members:
                    loader = set(re.findall(r"^LI_API int (lmx_loader_\w+)\(",
                                            archive.read(header).decode(), re.M))
                else:
                    # The NT Full 198 r34 archive shipped no ABI headers.
                    loader = old if nt_dual and "-r34-" in path.name and len(public) == 34 else current
                if (loader not in (old, current) or len(exports) != 32 + len(loader)
                        or sorted(exports) != public or not loader <= exports):
                    missing.append(f"{library} does not export the ABI 1 interface")
            for name in needs:
                local = (parent / name.removeprefix("@loader_path/")).as_posix()
                if pe:
                    lib = name.lower()
                    # These probes run with abi/full explicitly on PATH.
                    if (nt_dual and lib == "lmx_full.dll" and "LMX/abi/full/lmx_full.dll" in members
                            and item.filename in {"LMX/abi/full/check/"+probe+".exe"
                               for probe in ("nt-dynamic","nt-pair-dll","l2/nt-l2")}):
                        continue
                    if (lib.removesuffix(".dll") in WINDOWS or lib.startswith("api-ms-win-crt-")
                            or any(f.lower() == local.lower() for f in members)):
                        continue
                elif elf:
                    if local in members or (name in MUSL and str(parent/"ld-musl-x86_64.so.1") in members):
                        continue
                    if (kit or parent.name == "abi") and name in GLIBC:
                        continue
                elif (name.startswith(("/usr/lib/", "/System/Library/"))
                      or (name.startswith("@loader_path/") and local in members)):
                    continue
                missing.append(f"{item.filename} requires {name}")
        if (kit or nt_full or nt_dual) and not ({library} | clients) <= binaries:
            missing.append("invalid Compact library or client image")
    if missing or not count:
        raise SystemExit(f"{path.name}: " + ("\n".join(missing) or "no desktop binaries"))
    print(f"{path.name}: checked {count} executable images and their declared imports")


if __name__ == "__main__":
    if not sys.argv[1:]:
        sys.exit("usage: check-desktop.py ZIP ...")
    for filename in sys.argv[1:]:
        check(Path(filename))
