#!/usr/bin/env python3
"""Create a Terminal ZIP from a verified Windows or macOS Commander ZIP.

Run on Linux with Python 3.11+, sh, sha256sum and Zig 0.15.2 on PATH.
Place the trusted SHA256SUMS beside the input archive. Use a separate
output directory for each parallel job. Native smoke tests on the target
are still required before publishing.
"""
import argparse
import hashlib
from pathlib import Path
import re
import struct
import subprocess
import tempfile
import zipfile


ROOT = Path(__file__).resolve().parents[2]
PROGRAMS = ("check/lmx", "client/lmx", "pair/lmx-pair", "terminal/lmx", "tree/lmx")
GRAPHICS = (b"sdl3.dll", b"libsdl3.", b"ncfont.dll", b"libncfont.", b"nc_image.dll", b"libnc_image.")
SYSTEMS = {"windows-x64": "Windows x64", "macos-arm64": "macOS arm64", "macos-x86_64": "macOS Intel"}


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def digest(file):
    with file.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def check_executable(data, system, name):
    if system == "windows-x64":
        header = struct.unpack_from("<I", data, 60)[0]
        ok = (data.startswith(b"MZ") and data[header:header+6] == b"PE\0\0\x64\x86"
              and data[header+24:header+26] == b"\x0b\x02"
              and data[header+92:header+94] == b"\x03\0")  # PE32+ console
    else:
        cpu = 0x0100000C if system == "macos-arm64" else 0x01000007
        ok = (struct.unpack_from("<II", data) == (0xFEEDFACF, cpu)
              and struct.unpack_from("<I", data, 12)[0] == 2)  # MH_EXECUTE
    require(ok, f"Wrong executable type for {system}: {name}")
    lower = data.lower()
    require(not any(dep in lower for dep in GRAPHICS), f"Graphics dependency in {name}")


def extract(source, kit, system, suffix):
    prefix = "LMX/" if suffix else "LMX Commander.app/Contents/Resources/"
    apps = {p + suffix for p in PROGRAMS}
    required = apps | {p + ".lmx" for p in PROGRAMS} | {"terminal/lmx.sqlite"}
    with zipfile.ZipFile(source) as archive:
        names = archive.namelist()
        require(len(names) == len(set(names)), "Duplicate input ZIP entries")
        require(prefix + "window/lmx" + suffix in names, "Expected graphical Commander")
        # A fixed allowlist excludes the window, old launcher, personal data,
        # profiles, any installed modules and the enclosing macOS app bundle.
        for name in sorted(required):
            item = archive.getinfo(prefix + name)
            require(0 < item.file_size <= 128 * 1024**2, f"Invalid component size: {name}")
            data = archive.read(item)
            if name in apps:
                check_executable(data, system, name)
            if name.endswith(".sqlite"):
                require(data.startswith(b"SQLite format 3\0") and data[68:72] == b"LMXD",
                        "Expected the LMX SQLite catalogue")
            dest = kit / name
            dest.parent.mkdir(exist_ok=True, parents=True)
            dest.write_bytes(data)
        # Keep the exact ABI library and source adapters checked in the Full build.
        prefix = "LMX/abi/" if suffix else "abi/"
        for entry in archive.infolist():
            if not entry.filename.startswith(prefix):
                continue
            leaf = entry.filename[len(prefix):]
            require(re.fullmatch(r"[a-zA-Z0-9_./-]+", leaf) and ".." not in leaf
                    and not leaf.startswith("/") and 0 < entry.file_size < 128 * 1024**2, leaf)
            dest = kit / "abi" / leaf
            dest.parent.mkdir(exist_ok=True, parents=True)
            dest.write_bytes(archive.read(entry))
            required.add("abi/" + leaf)
        for leaf in ("lmx.dll" if suffix else "liblmx.dylib", "lmx.h", "bindings/files.txt",
                     "lmx/_api.py", "fortran/lmx.f90", "example.py"):
            require("abi/" + leaf in required, "Missing " + leaf)
        subprocess.run(["python3", "-B", kit / "abi/bindings/check_abi.py"], check=True)
    return required


def guides(kit, version, system, suffix):
    cmd = r".\lmx.exe" if suffix else "./lmx"
    usage = f"```\n{cmd} check\n{cmd} install list\n{cmd}\n```"
    title = f"# LMX Commander Terminal {version} · {SYSTEMS[system]}\n\n"
    ru = f"""Распакуйте ZIP в отдельную папку с правом записи. Откройте терминал в папке `LMX`.
Проверьте комплект, выведите список модулей и запустите Commander.

{usage}

Без параметров Commander открывает панели в текущем терминале. Нажмите Tab для смены панели и F10 для выхода.
Команда `{cmd} help` показывает другие команды. Для `check` нужен доступ к локальной петле сети.
Распаковывайте новую версию отдельно. Сохраняйте рабочие графы `.lmx`, изменённые модули, каталог `data` и отдельный профиль, если задан `LMX_KIT_HOME`.

[Лицензия LMX](licenses/LMX.txt) · [Лицензии зависимостей](licenses/)
"""
    en = f"""Extract the ZIP to a separate writable directory. Open a terminal in the `LMX` folder.
Check the kit, list available modules and start Commander.

{usage}

Without arguments Commander opens its panels in the current terminal. Press Tab to switch panels and F10 to quit.
Use `{cmd} help` to see all commands. The `check` command requires local loopback access.
Extract updates separately. Keep your working `.lmx` graphs, modified modules, `data` and any separate profile specified by `LMX_KIT_HOME`.

[LMX license](licenses/LMX.txt) · [Third-party notices](licenses/)
"""
    for lang, body in (("en", en), ("ru", ru)):
        (kit / f"README.{lang}.md").write_text(title + body, encoding="utf-8")


def pack(kit, archive, required, suffix):
    programs = {p + suffix for p in (*PROGRAMS, "lmx")}
    notices = {"licenses/" + p.name for p in (kit / "licenses").iterdir()}
    for name in ("LMX.txt", "libsodium.txt", "DB-NOTICES.txt", "miniaudio.txt", "sqlite3.txt"):
        require("licenses/" + name in notices, f"Missing license: {name}")
    require(not notices.intersection({"licenses/SDL3.txt", "licenses/GLYPHS-LICENSE.txt"}),
            "Unexpected window notices")
    files = required | notices | {"lmx" + suffix, "README.ru.md", "README.en.md"}
    with zipfile.ZipFile(archive, "x") as out:
        for name in sorted(files):
            path = kit / name
            require(re.fullmatch(r"[a-zA-Z0-9_./-]+", name) and path.is_file()
                    and not path.is_symlink() and path.stat().st_size, f"Invalid kit file: {name}")
            info = zipfile.ZipInfo("LMX/" + name, (2000, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = (0o100755 if name in programs else 0o100644) << 16
            out.writestr(info, path.read_bytes(), zipfile.ZIP_DEFLATED, compresslevel=9)
    with zipfile.ZipFile(archive) as result:
        require(result.testzip() is None, "Damaged output ZIP")


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("input_zip", type=Path)
    args.add_argument("output_directory", type=Path)
    opts = args.parse_args()
    source = opts.input_zip.resolve()
    match = re.fullmatch(r"LMX-([0-9]+-r[0-9]+)-(windows-x64|macos-arm64|macos-x86_64)\.zip", source.name)
    require(match, "Expected LMX-VERSION-{windows-x64,macos-arm64,macos-x86_64}.zip")
    version, system = match.groups()
    suffix = ".exe" if system == "windows-x64" else ""
    sums = source.with_name("SHA256SUMS").read_text(encoding="utf-8").splitlines()
    expected = [line.split()[0] for line in sums if line.split()[1:] == [source.name]]
    require(expected == [digest(source)], "Missing, ambiguous or incorrect input SHA256SUMS entry")
    out = opts.output_directory.resolve()
    out.mkdir(parents=True, exist_ok=True)
    name = f"LMX-Terminal-{version}-{system}.zip"
    manifest = out / "SHA256SUMS"
    lines = manifest.read_text(encoding="utf-8").splitlines() if manifest.exists() else []
    require(not (out / name).exists() and not any(line.split()[1:] == [name] for line in lines),
            f"Existing output: {name}")
    with tempfile.TemporaryDirectory(dir=out) as temp:
        stage = Path(temp)
        kit = stage / "LMX"
        required = extract(source, kit, system, suffix)
        subprocess.run(["sh", "tools/platforms/terminal-desktop.sh", stage, system, version],
                       cwd=ROOT, check=True)
        # The executable is copied intact. Preserve the exact public CA
        # notice from its original release, including when repacking offline.
        prefix = "LMX/" if suffix else "LMX Commander.app/Contents/Resources/"
        with zipfile.ZipFile(source) as archive:
            notice = prefix + "licenses/ca-roots.txt"
            if notice in archive.namelist():
                require(0 < archive.getinfo(notice).file_size <= 65536, "Invalid CA notice")
                (kit / "licenses/ca-roots.txt").write_bytes(archive.read(notice))
        launcher = (kit / ("lmx" + suffix)).read_bytes()
        check_executable(launcher, system, "lmx" + suffix)
        require(b"Terminal edition." in launcher and f"LMX {version}".encode() in launcher,
                "Missing terminal-only launcher or incorrect version")
        for component in required:
            if component.startswith("abi/"):
                continue
            require(digest(kit / component).encode() in launcher, f"Missing launcher digest: {component}")
        guides(kit, version, system, suffix)
        pack(kit, stage / name, required, suffix)
        lines.append(f"{digest(stage / name)}  {name}")
        (stage / "SHA256SUMS").write_text("\n".join(lines) + "\n", encoding="utf-8")
        (stage / name).rename(out / name)
        (stage / "SHA256SUMS").replace(manifest)
        print(lines[-1])


if __name__ == "__main__":
    main()
