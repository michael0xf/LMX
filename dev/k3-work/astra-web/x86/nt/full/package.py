"""Bundle the two NT Full hosts with their graph, database and notices."""
from hashlib import sha256
from pathlib import Path
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

root = Path(__file__).resolve().parents[6]
bundle = root / "third_party/lmx_c99_compact"
vendor = bundle / "vendor"
toolchain = bundle / "prebuilt/windows-x86_64/licenses"
out = Path(sys.argv[1]).resolve()
work = out / "work"


def read(path):
    data = path.read_bytes()
    if not data.strip():
        raise SystemExit(f"Empty package input: {path}")
    return data


def notices():
    shared = work / "libs/licenses"
    files = {p.name: read(p) for p in shared.iterdir()}
    files["GPL-3.txt"] = read(toolchain / "GPL-3.txt")
    # Prefer the actual cross-toolchain notices on the WSL build host.
    for name, package in (("MINGW_W64_COPYRIGHT.txt", "mingw-w64-i686-dev"),
                          ("GCC_RUNTIME_AND_EXCEPTION.txt", "gcc-mingw-w64-i686-win32-runtime")):
        local = Path("/usr/share/doc") / package / "copyright"
        files[name] = read(local if local.is_file() else toolchain / name)
    if b"GCC RUNTIME LIBRARY EXCEPTION" not in files["GCC_RUNTIME_AND_EXCEPTION.txt"]:
        raise SystemExit("Missing GCC runtime exception")
    if b"#define LI_EMBED_CERTS 1" in read(work / "https/install_ca.h"):
        files["CA.txt"] = (b"Mozilla CA Certificate Program\n"
                           b"https://www.mozilla.org/en-US/about/governance/policies/security-group/certs/")
    return files


def write_notices(folder, files):
    files = files.copy()
    if folder.name == "gdi":
        copyrights = set()
        for name in ("include/svgtiny.h", "src/svgtiny_path.c", "src/svgtiny_parse.h"):
            header = read(vendor / "libsvgtiny" / name).split(b"*/", 1)[0]
            if b"Copyright" not in header or b"MIT License" not in header:
                raise SystemExit(f"Review libsvgtiny notice in {name}")
            copyrights.update(line.strip(b" *") for line in header.splitlines() if b"Copyright" in line)
        files["libsvgtiny.txt"] = b"\n".join(sorted(copyrights)) + b"\n" + read(work / "libsvgtiny-COPYING.txt")
    chunks = [b"LMX Commander Full for NT 4.0 - " + folder.name.encode("ascii")]
    for name in ["LMX.txt"] + sorted(files.keys() - {"LMX.txt"}):
        chunks.extend([b"===== " + name.encode("ascii") + b" =====", files[name]])
    data = b"\n\n".join(chunks) + b"\n"
    (folder / "NOTICES.TXT").write_bytes(data.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"))


def package(folder):
    target = out / f"lmx-commander-full-nt4-x86-{folder.name}.zip"
    names = ("lmx.exe", "lmx.lmx", "lmx.sqlite", "NOTICES.TXT")
    with ZipFile(target, "w", allowZip64=False) as z:
        for name in names:
            entry = ZipInfo(name, (1980, 1, 1, 0, 0, 0))
            entry.create_system = 0
            entry.external_attr = 0x20
            z.writestr(entry, read(folder / name), compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(target) as z:
        if z.namelist() != list(names) or any(z.read(n) != read(folder / n) for n in names):
            raise SystemExit(f"ZIP verification failed: {target}")
    return sha256(target.read_bytes()).hexdigest() + "  " + target.name + "\n"


common = notices()
checks = []
for variant in ("console", "gdi"):
    write_notices(out / variant, common)
    checks.append(package(out / variant))
(out / "SHA256SUMS").write_text("".join(checks), encoding="ascii")
