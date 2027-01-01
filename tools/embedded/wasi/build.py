"""Link the shipped WASI archives into an independently loadable Node reactor."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
EXPAT = HERE.parents[2] / "third_party/lmx_c99_compact/vendor/expat"
# Keep these archives for applications providing their own host bindings.
# Exclude them from the reactor rather than importing fake host functions.
UNLINKED = {
    "libevent_pthreads.a": "Needs libevent_core and pthread support",
    "libeverest.a": "Needs Mbed TLS crypto",
    "liblmx_cute_sound.a": "Needs an SDL3 audio backend",
    "liblmx_klib_threads.a": "Needs pthread workers",
    "libmbedx509.a": "Needs Mbed TLS crypto",
    "libp256m.a": "Needs the PSA driver and Mbed TLS crypto",
    "libssh2.a": "Needs Mbed TLS and socket services",
}
# Identify a translation unit by one of its public definitions. Member
# numbers can change when the producer adds or reorders source files.
PARTIAL = {
    "liblmx_kann.a": ("kann_mt", "pthread trainer"),
    "liblmx_klib.a": ("kurl_init", "curl transport"),
    "liblmx_llhttp.a": ("llhttp_alloc", "application-specific parser callbacks"),
    "liblmx_storage_fatfs.a": ("f_mount", "physical disk operations"),
}


def symbols(path):
    """Read the GNU archive index written by llvm-ar for wasm32 objects."""
    with path.open("rb") as f:
        header = f.read(68)
        if not header.startswith(b"!<arch>\n/ ") or header[-2:] != b"`\n":
            raise ValueError(f"{path}: expected an indexed GNU archive")
        data = f.read(int(header[56:66]))
    count, = struct.unpack_from(">I", data)
    positions = struct.unpack_from(f">{count}I", data, 4)
    names = data[4 + 4 * count:].rstrip(b"\0").decode("ascii").split("\0")
    if len(names) != count or any(not re.fullmatch(r"[A-Za-z_][A-Za-z_0-9]*", s) for s in names):
        raise ValueError(f"{path}: invalid symbol index")
    return dict(zip(names, positions))


def compile_expat(cc, src, work):
    # The inventory used a host-only random provider. Compile the native
    # WASI arc4random_buf implementation together with Expat's XML parser.
    objects = []
    for unit in ("xmlparse", "xmlrole", "xmltok", "xcs", "random_arc4random_buf"):
        obj = work / (unit + ".o")
        subprocess.run([*cc, "-I", src, "-I", src/"lib", "-c", src/"lib"/(unit + ".c"), "-o", obj], check=True)
        objects.append(obj)
    archive = work / "libexpat.a"
    subprocess.run([cc[0], "ar", "rcs", archive, *objects], check=True)
    return archive


def build(folder, expat, work):
    manifest = json.loads((folder / "contents.json").read_text())
    archives = {p.name: p for p in folder.glob("*.a")}
    if manifest["target"] != "wasm-wasi-node" or set(manifest["present"]) != archives.keys():
        raise ValueError("WASI source inventory changed")
    cc = [os.environ.get("ZIG", "zig"), "cc", "-target", "wasm32-wasi", "-Oz", "-std=gnu99", "-fno-lto"]
    if "libexpat.a" in manifest["missing"] or (folder / "reactor.json").exists():
        archives["libexpat.a"] = compile_expat(cc, expat, work)
    exports = {"malloc", "free", "lmx_query_limits"}
    linked, partial, excluded = {}, {}, {}
    for name, path in sorted(archives.items()):
        if name in UNLINKED:
            excluded[name] = UNLINKED[name]
            continue
        table = symbols(path)
        if name in PARTIAL:
            marker, reason = PARTIAL[name]
            omit = table[marker]
            table = {s: v for s, v in table.items() if v != omit}
            partial[name] = reason
        if not table:
            raise ValueError(f"No exports for {name}")
        linked[name] = len(table)
        exports.update(table)
    # Keep the native ABI entry points even if no other library calls them.
    # WASI libc supplies real setjmp/longjmp, clock and signal support.
    flags = work / "exports.rsp"
    flags.write_text("".join(f"-Wl,--export={s}\n" for s in sorted(exports)))
    wasm = work / "libraries.wasm"
    subprocess.run([*cc, "-mexec-model=reactor", "-mexception-handling", "-mllvm", "-wasm-enable-sjlj",
                    HERE / "system.c", "@" + str(flags), *(archives[n] for n in linked),
                    "-lm", "-lc", "-lsetjmp", "-lwasi-emulated-mman", "-lwasi-emulated-signal",
                    "-lwasi-emulated-process-clocks", "-o", wasm], check=True)
    info = dict(sha256=hashlib.sha256(wasm.read_bytes()).hexdigest(), linked=linked, partial=partial,
                unlinked=excluded, exports=len(exports))
    (work / "reactor.json").write_text(json.dumps(info, indent=2) + "\n")
    for f in (wasm, work / "reactor.json", HERE / "libraries.mjs", HERE / "README.md"):
        shutil.copyfile(f, folder / f.name)
    if (work / "libexpat.a").exists():
        shutil.copyfile(work / "libexpat.a", folder / "libexpat.a")
        shutil.copyfile(expat / "COPYING", folder / "Expat-LICENSE.txt")
    manifest["present"] = sorted(archives)
    manifest["missing"] = sorted(set(manifest["missing"]) - archives.keys())
    manifest["files"] = sorted(p.name for p in folder.iterdir() if p.is_file() and p.name != "contents.json")
    (folder / "contents.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"WASI: {len(linked)}/{len(archives)} archives linked, {len(partial)} partial, {len(exports)} symbols")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="staged abi/full directory")
    parser.add_argument("--expat", type=Path, default=EXPAT)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="lmx-wasi-") as tmp:
        build(args.folder.resolve(), args.expat.resolve(), Path(tmp))
