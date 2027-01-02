"""HTTP and HTTPS in C. The caller provides one TCP stream per WASM instance."""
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
VENDOR = HERE.parents[3] / "third_party/lmx_c99_compact/vendor"
CURL = VENDOR / "curl"
KLIB = VENDOR / "klib"
ZIG = os.environ.get("ZIG", "zig")
CC = [ZIG, "cc", "-target", "wasm32-wasi", "-Oz", "-fno-lto", "-std=gnu11", "-mexception-handling"]
SYMBOLS = runpy.run_path(str(HERE.parent / "build.py"))["symbols"]
FLAGS = ["-I", CURL / "include", "-I", KLIB, "-D_GNU_SOURCE", "-D_WASI_EMULATED_SIGNAL", "-DCURL_STATICLIB"]


def compile_curl(abi, work):
    src = CURL / "lib"
    features = """ARPA_INET_H FCNTL_H INET_NTOP INET_PTON INTTYPES_H NETDB_H NETINET_IN_H NETINET_TCP_H
        SIGNAL_H STDBOOL_H STDINT_H STRDUP STRINGS_H STRING_H STRSTR SYS_SELECT_H SYS_SOCKET_H
        SYS_STAT_H SYS_TIME_H SYS_TYPES_H TIME_H UNISTD_H STRUCT_TIMEVAL SOCKLEN_T
        GETADDRINFO FREEADDRINFO GETTIMEOFDAY SELECT CLOSESOCKET GETPEERNAME GETSOCKNAME
        STRCASECMP STRNCASECMP GMTIME_R STDIO_H STRTOULL STRTOLL MSG_NOSIGNAL
        GETADDRINFO_THREADSAFE C99_VARIADIC_MACROS USECONDS_T STDATOMIC_H
        GETRANDOM RECV SEND CLOCK_GETTIME_MONOTONIC""".split()
    disable = """DICT FILE FTP GOPHER IMAP LDAP LDAPS MQTT POP3 RTSP SMTP TELNET TFTP WEBSOCKETS
                 PROXY NETRC HSTS ALTSVC SOCKETPAIR""".split()
    flags = [*FLAGS, "-I", src, "-I", abi / "openssl/include", "-DBUILDING_LIBCURL", "-DUSE_IPV6",
             "-DUSE_OPENSSL", "-DSIZEOF_CURL_OFF_T=8", "-DSIZEOF_OFF_T=8", "-DSIZEOF_TIME_T=8",
             "-DSIZEOF_SIZE_T=4", "-DSIZEOF_LONG=4", "-DSIZEOF_INT=4", "-DNDEBUG",
             "-include", HERE / "network.h", *["-DHAVE_" + name for name in features],
             *["-DCURL_DISABLE_" + name for name in disable]]
    units = re.findall(r"^ +([\w./-]+\.c)\s", (src / "Makefile.inc").read_text(), re.M)

    def compile_one(unit):
        obj = work / (unit.replace("/", "_") + ".o")
        subprocess.run([*CC, *flags, "-c", unit, "-o", obj], cwd=src, check=True)
        return obj

    with ThreadPoolExecutor(max_workers=min(6, os.cpu_count() or 1)) as pool:
        objects = list(pool.map(compile_one, units))
    subprocess.run([*CC, *FLAGS, "-c", HERE / "network.c", "-o", work / "network.o"], check=True)
    subprocess.run([ZIG, "ar", "rcs", work / "libcurl.a", *objects, work / "network.o"], check=True)


def compile_klib(abi, work):
    archive = work / "liblmx_klib.a"
    shutil.copyfile(abi / archive.name, archive)
    # The member number depends on the producer's source ordering.
    offset = SYMBOLS(archive)["kurl_init"]
    with archive.open("rb") as stream:
        stream.seek(offset)
        name = stream.read(16).decode("ascii").strip().rstrip("/")
    if not re.fullmatch(r"[a-zA-Z0-9_.-]+\.o", name):
        raise ValueError("Unexpected kurl archive member " + name)

    # Keep libcurl's default peer and hostname verification. Supply the CA
    # bundle, avoid redirects, and use the same stream as the easy API.
    code = (KLIB / "kurl.c").read_text()
    start = code.index("curl_easy_setopt(ku->curl, CURLOPT_SSL_VERIFYPEER")
    end = code.index("\n\t}", start)
    code = code[:start] + """extern CURLcode wt_configure(CURL*);
        if (wt_configure(ku->curl)!=CURLE_OK) { kurl_close(ku); return NULL; }""" + code[end:]
    code = code.replace("select(maxfd", "wt_select(maxfd").replace('#include "kurl.h"', '''#include "kurl.h"
#include <sys/select.h>
extern int wt_select(int,fd_set*,fd_set*,fd_set*,struct timeval*);''')
    code = code.replace("CURLOPT_RESUME_FROM,", "CURLOPT_RESUME_FROM_LARGE,")
    # The original kurl treats CURLMSG_DONE errors as EOF. A shortened
    # Content-Length response must not be accepted as a complete file.
    done = "if (ku->l_buf < ku->m_buf - CURL_MAX_WRITE_SIZE) ku->done_reading = 1;"
    if code.count(done) != 1:
        raise ValueError("Review pinned kurl completion handler")
    code = code.replace(done, """if (rc != CURLM_OK || !n_running) {
            int pending;
            CURLMsg *msg = curl_multi_info_read(ku->multi, &pending);
            ku->done_reading = 1;
            if (rc != CURLM_OK || !msg || msg->msg != CURLMSG_DONE ||
                msg->data.result != CURLE_OK) {
                ku->err = -(int)CURLE_RECV_ERROR;
                ku->l_buf = 0;
                return -1;
            }
        }""")
    (work / "kurl.c").write_text(code)
    member = work / name
    subprocess.run([*CC, *FLAGS, "-c", work / "kurl.c", "-o", member], check=True)
    subprocess.run([ZIG, "ar", "rcs", archive, member], check=True)


def build(abi, work):
    out = abi / "transfer"
    out.mkdir(exist_ok=True)
    compile_curl(abi, work)
    compile_klib(abi, work)
    archives = [work / "liblmx_klib.a", work / "libcurl.a"]
    exports, counts = {"malloc", "free", "wt_read"}, {}
    for lib in archives:
        names = SYMBOLS(lib)
        missing = SYMBOLS(abi / lib.name).keys() - names.keys()
        if missing:
            raise ValueError(f"Lost exports in {lib.name}: {sorted(missing)}")
        counts[lib.name] = len(names)
        exports.update(names)
        print("WASI", lib.name, len(names), "symbols", flush=True)
    target = out / "transfer.wasm"
    response = work / "exports.rsp"
    response.write_text("".join(f"-Wl,--export={name}\n" for name in sorted(exports)))
    args = [*CC, *FLAGS, HERE / "client.c", "-mexec-model=reactor"]
    libs = [*archives, abi / "libz.a", abi / "libssl.a", abi / "libcrypto.a",
            "-lwasi-emulated-getpid", "-lwasi-emulated-signal"]
    subprocess.run([*args, "-Wl,--export-table", "@" + str(response), *libs, "-o", target], check=True)
    static = work / "client.wasm"
    subprocess.run([*args, "-Wl,--export=wt_read,--export=malloc", *libs, "-o", static], check=True)
    info = dict(archives=counts, sha256=hashlib.sha256(target.read_bytes()).hexdigest())
    (out / "transfer.json").write_text(json.dumps(info, indent=2) + "\n")
    for name in ("index.mjs", "check.mjs", "worker.mjs", "README.md", "client.c"):
        shutil.copyfile(HERE / name, out / name)
    shutil.copytree(CURL / "include/curl", out / "include/curl", dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("Makefile*", "CMakeLists.txt"))
    shutil.copyfile(KLIB / "kurl.h", out / "include/kurl.h")
    shutil.copyfile(CURL / "COPYING", out / "curl-COPYING.txt")
    shutil.copyfile(KLIB / "LICENSE.txt", out / "klib-LICENSE.txt")
    subprocess.run(["node", out / "check.mjs", static], check=True)
    for lib in archives:
        shutil.copyfile(lib, abi / lib.name)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="lmx-curl-") as tmp:
        build(Path(sys.argv[1]).resolve(), Path(tmp))
