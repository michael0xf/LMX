"""Portable protocol, parsing and in-memory transport libraries for WASI."""
import argparse
import json
from pathlib import Path
import runpy
import shutil
import tempfile

HERE = Path(__file__).resolve().parent
ports = runpy.run_path(str(HERE.parent / "ports/build.py"))
VENDOR = ports["VENDOR"]
compile_archive = ports["compile_archive"]
generate = ports["generate"]


def between(text, first, last):
    """Take a pinned upstream section, failing on a moved boundary."""
    start = text.index(first)
    return text[start:text.index(last, start)]


def hiredis(work):
    src = VENDOR / "hiredis"
    # Redis RESP2/3 reply parsing and binary-safe request formatting. The
    # embedding program provides the stream and sends the resulting bytes.
    original = (src / "hiredis.c").read_text()
    codec = work / "hiredis.c"
    codec.write_text(original[:original.index("static redisContextFuncs")] +
                     between(original, "static redisReply *createReplyObject", "void __redisSetError") +
                     between(original, "redisReader *redisReaderCreate(void)", "static void redisPushAutoFree"))
    compile_archive(work, "liblmx_db_hiredis.a", [codec, src / "sds.c", src / "alloc.c", src / "read.c"],
                    ["-I", src])


def trilogy(work):
    root = VENDOR / "trilogy"
    src = root / "src"
    # Leave login and TLS to the caller. Build the actual request builders,
    # result set parser and prepared statement protocol without libcrypto.
    file = src / "protocol.c"
    auth = between(file.read_text(), "static void trilogy_pack_scramble_native_hash", "int trilogy_build_ping_packet")
    protocol = generate(file, work / file.name, [("#include <openssl/evp.h>", "", 1), (auth, "", 1)])
    units = ["buffer", "builder", "charset", "error", "packet_parser", "reader"]
    compile_archive(work, "liblmx_db_trilogy.a", [protocol, *[src/(n + ".c") for n in units]],
                    ["-I", root / "inc"])


def sokol(work):
    root = VENDOR / "sokol"
    compile_archive(work, "liblmx_graphics_sokol.a", [HERE / "sokol.c"],
                    ["-I", root, "-I", root/"util"])


def gb(work):
    # File configuration parser and path operations without OS threading,
    # architecture-specific atomics, VM management and affinity controls.
    root = VENDOR / "gb"
    text = (root / "gb.h").read_text()
    path = work / "gb.c"
    path.write_text("""#include <assert.h>
#include <stdbool.h>
#include <string.h>
#define GB_INI_IMPLEMENTATION
#include "gb_ini.h"
#define gb_inline
#define GB_PATH_SEPARATOR '/'
#define GB_ASSERT_NOT_NULL(p) assert(p)
#define gb_strlen strlen
typedef int b32;
""" + between(text, "gb_inline char const *gb_char_first_occurence", "gb_inline char const *gb_char_last_occurence") +
        between(text, "gb_inline char const *gb_char_last_occurence", "\n}\n") + "\n}\n" +
        between(text, "gb_inline b32 gb_path_is_absolute", "#if !defined(_WINDOWS_)"))
    compile_archive(work, "liblmx_bundle_gb.a", [path], ["-I", root])


def isocline(work):
    root = VENDOR / "isocline"
    src = root / "src"
    # There is no TIOCGWINSZ in WASI Preview 1. Let the embedder supply
    # dimensions via COLUMNS/LINES, falling back to the existing defaults.
    copied = work / "isocline"
    shutil.copytree(root, copied)
    term = src / "term.c"
    dim = between(term.read_text(), "  struct winsize ws;", "  // update width and return")
    generate(term, copied / "src/term.c", [(dim, """  const char *width = getenv("COLUMNS");
  const char *height = getenv("LINES");
  if (width && height) { cols = atoi(width); rows = atoi(height); }
""", 1)])
    # WASI streams have no termios raw mode. Use upstream's non-TTY path.
    tty = src / "tty.c"
    unavail = between(tty.read_text(), "// We install various signal handlers", "static void tty_done_raw(tty_t* tty) {")
    generate(tty, copied / "src/tty.c", [(unavail, """ic_private bool tty_start_raw(tty_t* tty) {
  return false;
}
ic_private void tty_end_raw(tty_t* tty) {
  ic_unused(tty);
}
static bool tty_init_raw(tty_t* tty) {
  return false;
}
""", 1), ("  signals_restore();", "", 1)])
    compile_archive(work, "liblmx_isocline.a", [copied / "src/isocline.c"], ["-D_GNU_SOURCE"])


def cares(work):
    root = VENDOR / "cares"
    src = root / "src/lib"
    headers = work / "cares"
    headers.mkdir(exist_ok=True)
    for name in ["ares.h", "ares_dns.h", "ares_version.h", "ares_nameser.h", "ares_dns_record.h"]:
        shutil.copyfile(root / "include" / name, headers / name)
    (headers / "ares_build.h").write_text("""#pragma once
#define CARES_TYPEOF_ARES_SOCKLEN_T socklen_t
#define CARES_TYPEOF_ARES_SSIZE_T ssize_t
#define CARES_HAVE_SYS_TYPES_H 1
#define CARES_HAVE_SYS_SOCKET_H 1
#define CARES_HAVE_SYS_SELECT_H 1
#include <sys/types.h>
#include <sys/socket.h>
#include <sys/select.h>
""")
    features = """AF_INET6 ARPA_INET_H ASSERT_H CLOCK_GETTIME_MONOTONIC ERRNO_H FCNTL_H
        GETENV GETTIMEOFDAY INET_NTOP INET_PTON INTTYPES_H LIMITS_H LONGLONG MEMORY_H
        NETDB_H NETINET_IN_H PF_INET6 STRNLEN STRUCT_SOCKADDR_IN6_SIN6_SCOPE_ID
        STDBOOL_H STDINT_H STDLIB_H STRCASECMP STRDUP STRINGS_H STRING_H STRNCASECMP
        STRUCT_ADDRINFO STRUCT_IN6_ADDR STRUCT_SOCKADDR_IN6 STRUCT_SOCKADDR_STORAGE STRUCT_TIMEVAL
        SYS_SELECT_H SYS_SOCKET_H SYS_STAT_H SYS_TIME_H SYS_TYPES_H SYS_UIO_H TIME_H
        UNISTD_H ARC4RANDOM_BUF STAT WRITEV""".split()
    (headers / "ares_config.h").write_text("".join(f"#define HAVE_{n} 1\n" for n in features))
    mk = (src / "Makefile.inc").read_text().split("CSOURCES =")[1].split("HHEADERS =")[0]
    units = [src / n for n in mk.split() if n.endswith(".c")]
    native = src / "ares_set_socket_functions.c"
    text = native.read_text()
    body = text[text.index("static int setsocknonblock"):text.index("static const struct ares_socket_functions_ex default_socket_functions")]
    sockets = generate(native, work / native.name, [
        (body, '#include "cares-io.h"\n', 1),
        ("default_agetsockname,\n  default_abind,\n  default_aif_nametoindex,\n  default_aif_indextoname", "NULL, NULL, NULL, NULL", 1),
    ])
    errors = generate(src / "ares_socket.c", work / "ares_socket.c", [
        ("    case EHOSTDOWN:\n      return ARES_CONN_ERR_HOSTDOWN;\n", "", 1)])
    replacements = {p.name: p for p in [sockets, errors]}
    for name in ["ares_getnameinfo.c", "ares_getaddrinfo.c"]:
        replacements[name] = generate(src / name, work / name,
            [('#include "ares_private.h"', '#include "ares_private.h"\n#include "cares-services.h"', 1)])
    units = [replacements.get(p.name, p) for p in units]
    compile_archive(work, "libcares.a", units, ["-I", HERE, "-D_GNU_SOURCE", "-DHAVE_CONFIG_H",
                    "-DCARES_STATICLIB", "-DCARES_BUILDING_LIBRARY", "-I", headers, "-I", src, "-I", src / "include"])


def networking(work):
    # ENet provides the common raw lwIP transport used by all three
    # libraries. Guest loopback uses neither a socket import nor a host file.
    root = VENDOR / "enet"
    unix = generate(root / "unix.c", work / "unix.c", [
        ("#include <sys/types.h>", '#include "loop.h"\n#include <stdlib.h>', 1)])
    units = [u for u in sorted(root.glob("*.c")) if u.name not in ("unix.c", "win32.c")]
    flags = ["-DHAS_" + opt for opt in "GETNAMEINFO GETADDRINFO SOCKLEN_T MSGHDR_FLAGS FCNTL INET_NTOP INET_PTON".split()]
    compile_archive(work, "liblmx_sys_enet.a", [HERE/"loop.c", unix, *units], [
        "-I", HERE, "-I", root/"include", "-I", VENDOR/"lwip/src/include",
        "-I", VENDOR.parent/"extensions/control_extra/port/lwip", "-DLWIP_DONT_PROVIDE_BYTEORDER_FUNCTIONS=1",
        "-D_GNU_SOURCE", *flags])
    network = ["-include", HERE/"loop.h", "-D_GNU_SOURCE"]
    compile_archive(work, "liblmx_cute_net.a", [VENDOR.parent/"extensions/bundles_extra/src/cute_net.c"],
                    [*network, "-I", VENDOR/"cute_headers"])
    src = VENDOR/"dyad/src"
    text = (src / "dyad.c").read_text()
    add = between(text, "  unsigned *p;\n  while (s->capacity * FD_SETSIZE", "  if (fd > s->maxfd)")
    has = between(text, "  unsigned *p;\n  if (s->maxfd", "#endif")
    dyad = generate(src / "dyad.c", work / "dyad.c", [
        (add, "  if (!s->capacity) select_grow(s);\n  FD_SET(fd, s->fds[set]);\n", 1),
        (has, "  return s->capacity && FD_ISSET(fd, s->fds[set]);\n", 1)])
    compile_archive(work, "liblmx_sys_dyad.a", [dyad], [*network, "-I", src])


def curl(work):
    src = VENDOR / "curl/lib"
    # Keep the upstream URL API, URI scheme table and percent codec. Compile
    # without transfer handlers. Callers send requests via their own transport.
    helpers = work / "curl-helpers.c"
    helpers.write_text("""#include "curl_setup.h"
#include "urldata.h"
#include "url.h"
#include "curlx/strdup.h"
""" + between((src/"easy.c").read_text(), "curl_malloc_callback Curl_cmalloc", "\n#if defined(_MSC_VER)") +
        between((src/"url.c").read_text(), "CURLcode Curl_parse_login_details(", "\n}\n") + "\n}\n")
    units = """escape urlapi protocol mprintf strequal strcase curl_memrchr idn curlx/dynbuf curlx/inet_ntop
             curlx/inet_pton curlx/strdup curlx/strparse curlx/snprintf curlx/warnless curlx/strcopy""".split()
    features = """ARPA_INET_H FCNTL_H INET_NTOP INET_PTON INTTYPES_H NETDB_H NETINET_IN_H
        SIGNAL_H STDBOOL_H STDINT_H STRDUP STRINGS_H STRING_H STRSTR SYS_SELECT_H SYS_SOCKET_H
        SYS_STAT_H SYS_TIME_H SYS_TYPES_H TIME_H UNISTD_H STRUCT_TIMEVAL SOCKLEN_T""".split()
    disable = "DICT FILE FTP GOPHER HTTP IMAP LDAP MQTT POP3 RTSP SMTP TELNET TFTP WEBSOCKETS".split()
    compile_archive(work, "libcurl.a", [helpers, *[src/(name + ".c") for name in units]], [
        "-I", src, "-I", src.parent/"include", "-D_GNU_SOURCE", "-DBUILDING_LIBCURL",
        "-Dsread=read", "-Dswrite=write", "-DCURL_STATICLIB", "-DUSE_IPV6", "-DSIZEOF_CURL_OFF_T=8", "-DSIZEOF_OFF_T=8",
        "-DSIZEOF_TIME_T=8", "-DSIZEOF_SIZE_T=4", "-DSIZEOF_LONG=4", "-DSIZEOF_INT=4",
        *["-DHAVE_" + name for name in features], *["-DCURL_DISABLE_" + name for name in disable]])


def build(folder):
    inventory = folder / "contents.json"
    manifest = json.loads(inventory.read_text())
    if manifest["target"] != "wasm-wasi-node":
        raise ValueError("Expected wasm-wasi-node input")
    with tempfile.TemporaryDirectory(prefix="lmx-extra-") as tmp:
        work = Path(tmp)
        for recipe in (curl, networking, hiredis, trilogy, sokol, gb, isocline, cares):
            recipe(work)
        additions = sorted(p.name for p in work.glob("*.a"))
        for name in additions:
            shutil.copyfile(work / name, folder / name)
    manifest["present"] = sorted(set(manifest["present"]) | set(additions))
    manifest["missing"] = sorted(set(manifest["missing"]) - set(additions))
    manifest["files"] = sorted(p.name for p in folder.iterdir() if p.is_file() and p != inventory)
    inventory.write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    build(parser.parse_args().folder.resolve())
