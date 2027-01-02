"""Build the pinned OpenSSL sources for wasm32-wasi with memory BIO transport."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[3] / "third_party/lmx_c99_compact/vendor/openssl"
ZIG = os.environ.get("ZIG", "zig")
CC = [ZIG, "cc", "-target", "wasm32-wasi", "-Oz", "-fno-lto", "-std=gnu11"]
SUPPORT = ["-lwasi-emulated-signal", "-lwasi-emulated-getpid"]
SEED = "providers/implementations/rands/seeding/rand_unix.c"


def wasm32(s):
    if "define SIXTY_FOUR_BIT_LONG" not in s or "undef THIRTY_TWO_BIT" not in s:
        raise ValueError("Review OpenSSL bignum profile")
    return (s.replace("define SIXTY_FOUR_BIT_LONG", "undef SIXTY_FOUR_BIT_LONG")
             .replace("undef THIRTY_TWO_BIT", "define THIRTY_TWO_BIT")
             .replace("undef BN_LLONG", "define BN_LLONG"))


def prepare(work, output):
    headers = output / "include"
    shutil.copytree(SRC / "include/openssl", headers / "openssl", dirs_exist_ok=True)
    # Keep the pinned feature set except the data model and OS interfaces.
    config = wasm32((SRC / "config/linux-lp64/configuration.h").read_text())
    config = (config.replace("OPENSSL_THREADS", "OPENSSL_NO_THREADS")
                    .replace("OPENSSL_RAND_SEED_OS", "OPENSSL_RAND_SEED_GETRANDOM"))
    disabled = ("SOCK", "DGRAM", "ASYNC", "UI_CONSOLE", "SECURE_MEMORY", "POSIX_IO",
                "THREAD_POOL", "DEFAULT_THREAD_POOL")
    config = config.replace("#pragma once", "#pragma once\n" + "".join(
        f"#define OPENSSL_NO_{name}\n" for name in disabled), 1)
    (headers / "openssl/configuration.h").write_text(config)
    (work / "crypto").mkdir()
    (work / "crypto/bn_conf.h").write_text(wasm32((SRC / "config/lp64/bn_conf.h").read_text()))
    shutil.copyfile(SRC / "config/linux/dso_conf.h", work / "crypto/dso_conf.h")
    (work / "buildinf.h").write_text((SRC / "buildinf.h.in").read_text()
        .replace("@profile@", "wasm32-wasi").replace("@CMAKE_C_COMPILER_ID@", "Zig")
        .replace("@CMAKE_C_COMPILER_VERSION@", "0.17.1"))

    # wasi-libc getentropy uses random_get. Preserve OpenSSL's pool and retry
    # logic and propagate any failure without a fallback PRNG.
    seed = (SRC / SEED).read_text()
    start = seed.index("static ssize_t syscall_random(void *buf, size_t buflen)\n{")
    end = seed.index("\n}", start)
    (work / "rand_unix.c").write_text(seed[:start] + """static ssize_t syscall_random(void *buf, size_t buflen)
{
    size_t n = buflen < 256 ? buflen : 256;
    return getentropy(buf, n) == 0 ? (ssize_t)n : -1;""" + seed[end:])
    return headers


def build(abi, work):
    out = abi / "openssl"
    out.mkdir(exist_ok=True)
    headers = prepare(work, out)
    flags = [*CC, "-D_WASI_EMULATED_SIGNAL", "-D_WASI_EMULATED_GETPID", "-DL_ENDIAN",
             "-DOPENSSL_BUILDING_OPENSSL", "-DNDEBUG", '-DOPENSSLDIR="/etc/ssl"',
             '-DENGINESDIR=""', '-DMODULESDIR=""', "-I", work, "-I", headers,
             f"-ffile-prefix-map={work}=generated", f"-ffile-prefix-map={headers}=include"]
    flags += ["-I" + d for d in ("include", ".", "crypto", "crypto/modes", "providers/common/include",
              "providers/common/include/prov", "providers/implementations/include", "providers/fips/include")]
    sources = (SRC / "sources.cmake").read_text()
    groups = {name: re.search(r"set\(ossl_" + name + r"\s+([^)]*)\)", sources)[1].split()
              for name in ("ssl", "crypto")}
    groups["crypto"].remove("crypto/thread/internal.c")  # no-threads profile

    def compile_one(unit):
        obj = work / (unit.replace("/", "_") + ".o")
        # wasi-libc provides POSIX strerror_r even with GNU extensions.
        feature = "-D_POSIX_C_SOURCE=200809L" if unit == "crypto/o_str.c" else "-D_GNU_SOURCE"
        subprocess.run([*flags, feature, "-c", work / "rand_unix.c" if unit == SEED else unit,
                        "-o", obj], cwd=SRC, check=True)
        return obj

    symbols = runpy.run_path(str(HERE.parent / "build.py"))["symbols"]
    libs, counts = [], {}
    exports = {"malloc", "free"}
    with ThreadPoolExecutor(max_workers=min(os.cpu_count() or 1, 6)) as pool:
        for name, units in groups.items():
            objects = list(pool.map(compile_one, units))
            target = work / ("lib" + name + ".a")
            subprocess.run([ZIG, "ar", "rcs", target, *objects], check=True)
            names = symbols(target)
            counts[target.name] = len(names)
            exports.update(names)
            libs.append(target)
            print("WASI", target.name, len(names), "symbols", flush=True)

    # The upstream test generates an ephemeral certificate and checks matching
    # and mismatching peer names in an offline handshake over a pair of BIOs.
    example = out / "example.c"
    shutil.copyfile(SRC / "example.c", example)
    static = work / "client.wasm"
    subprocess.run([*CC, "-I", headers, example, *libs, *SUPPORT, "-o", static], check=True)
    subprocess.run(["node", HERE / "static.mjs", static], check=True)

    reactor = out / "openssl.wasm"
    exports.add("lmx_openssl_handshake_test")
    response = work / "exports.rsp"
    response.write_text("".join(f"-Wl,--export={name}\n" for name in sorted(exports)))
    subprocess.run([*CC, "-mexec-model=reactor", "-Wl,--export-table", "@" + str(response),
                    "-Dmain=lmx_openssl_handshake_test", "-I", headers, example, *libs,
                    *SUPPORT, "-o", reactor], check=True)
    info = dict(archives=counts, sha256=hashlib.sha256(reactor.read_bytes()).hexdigest())
    (out / "openssl.json").write_text(json.dumps(info, indent=2) + "\n")
    for lib in libs:
        shutil.copyfile(lib, abi / lib.name)
    for name in ("check.mjs", "index.mjs", "README.md", "static.mjs"):
        shutil.copyfile(HERE / name, out / name)
    shutil.copyfile(SRC / "LICENSE.txt", out / "OpenSSL-LICENSE.txt")
    subprocess.run(["node", out / "check.mjs"], check=True)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="lmx-openssl-") as tmp:
        build(Path(sys.argv[1]).resolve(), Path(tmp))
