"""Build offline PostgreSQL and MongoDB functions from the pinned C sources."""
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
ROOT = HERE.parents[3]
VENDOR = ROOT / "third_party/lmx_c99_compact/vendor"
ZIG = os.environ.get("ZIG", "zig")


def section(src, start, end):
    if src.count(start) != 1:
        raise ValueError(f"Review pinned source: {start}")
    i = src.index(start)
    return src[i:src.index(end, i) + len(end)] + "\n"


def through(src, start, function):
    """Take a group of contiguous definitions through the closing brace of function."""
    if src.count(start) != 1:
        raise ValueError(f"Review pinned source: {start}")
    i = src.index(start)
    return src[i:src.index("\n}", src.index("\n" + function + "(", i)) + 2] + "\n"


def postgres(work):
    # PQconninfoParse never requests environment, service-file or server defaults.
    # The option table's private PGconn offsets are unused in the standalone parser.
    pg = VENDOR / "postgresql/src"
    pq = pg / "interfaces/libpq"
    conn = (pq / "fe-connect.c").read_text()
    codec = (pq / "fe-exec.c").read_text()
    table = section(conn, "#define DefaultHost", "\n};")
    table = re.sub(r"offsetof\(struct pg_conn, \w+\)", "-1", table)
    defs = section(conn, "static const char uri_designator[]", '"postgres://";')
    functions = (through(conn, "PQconninfoOption *\nPQconninfoParse(", "conninfo_parse")
                 + through(conn, "static PQconninfoOption *\nconninfo_uri_parse(", "conninfo_find")
                 + section(conn, "void\nPQconninfoFree(", "\n}"))
    functions, n = re.subn(r"\tif \(use_defaults\)\n\t\{.*?\n\t\}", "\tAssert(!use_defaults);", functions,
                           flags=re.S)
    if n != 2:
        raise ValueError("Check libpq default handlers")
    decls = section(conn, "static PQconninfoOption *conninfo_init(", "const char *keyword);\n")
    decls += section(conn, "static PQconninfoOption *conninfo_storeval(", "const char *keyword);\n")
    # PQescapeBytea always passes NULL for the connection. The connection-specific
    # variant and its private error path are outside this offline build.
    bytea = through(codec, "static const char hextbl[]", "PQescapeByteaInternal")
    bytea, n = re.subn(r"if \(conn\)\s*libpq_append_conn_error\(conn,[^;]+;", "Assert(!conn);", bytea)
    if n != 2:
        raise ValueError("Check libpq error handlers")
    src = work / "libpq.c"
    src.write_text('#include "postgres_fe.h"\n' + table + defs + decls
                   + section((pq / "fe-misc.c").read_text(), "void\nlibpq_append_error(", "\n}")
                   + functions
                   + section(codec, "void\nPQfreemem(", "\n}")
                   + section(codec, "static bool static_std_strings", ";")
                   + bytea + through(codec, "unsigned char *\nPQescapeBytea(", "PQunescapeBytea"))
    return [src, pq / "pqexpbuffer.c"], ["-I", HERE, "-I", pq, "-I", pg / "include"]


def mongo(work, ports):
    common, bson = ports["bson_headers"](work)
    src = VENDOR / "mongo_c_driver/src/libmongoc/src"
    uri = (src / "mongoc/mongoc-uri.c").read_text()
    (work / "mongoc-uri.inc").write_text(
        section(uri, "static const mstr_view AT =", "format, __VA_ARGS__)")
        + section(uri, "static char *\n_strdup_pct_decode(", "\n}")
        + section(uri, "static bool\n_parse_path(", "\n}")
        + through(uri, "typedef struct {\n   /// The scheme of the URI", "_decompose_uri_string")
        + section(uri, "char *\nmongoc_uri_unescape(", "\n}"))
    files = [HERE / "uri.c"]
    for name in ["mongoc-read-concern.c", "mongoc-write-concern.c"]:
        # Pull in only public error definitions. These two modules use neither
        # server descriptions, thread-local logging, nor the driver's socket layer.
        changes = [
            ("#include <mongoc/mongoc-error-private.h>",
             "#include <mongoc/mongoc-error.h>\n#define _mongoc_set_error bson_set_error", 1),
            ("#include <mongoc/mongoc-log.h>",
             '#include <stdio.h>\n#define MONGOC_ERROR(...) fprintf(stderr, __VA_ARGS__)', 1),
        ]
        if name == "mongoc-write-concern.c":
            changes.append(("#include <mongoc/mongoc-util-private.h>", "", 1))
        files.append(ports["generate"](src / "mongoc" / name, work / name, changes))
    return files, ["-D_GNU_SOURCE", "-DMONGOC_STATIC", "-DMONGOC_COMPILATION", "-DBSON_STATIC",
                   "-DMCOMMON_NAME_PREFIX=_bson_mcommon", "-I", work, "-I", common,
                   "-I", bson, "-I", bson / "bson", "-I", src]


def build(abi, work):
    bson = abi / "libbson2.a"
    if not bson.is_file():
        raise ValueError("Missing WASI libbson2.a in staged ABI")
    out = abi / "db"
    out.mkdir(exist_ok=True)
    ports = runpy.run_path(str(HERE.parent / "ports/build.py"))
    symbols = runpy.run_path(str(HERE.parent / "build.py"))["symbols"]
    archives = {}
    exports = {"malloc", "free", "bson_new", "bson_free", "bson_destroy", "bson_get_data",
               "bson_as_relaxed_extended_json", "bson_new_from_json", "lmx_find", "lmx_insert", "lmx_mongo_database"}
    flags = ["-std=gnu11", "-DNDEBUG"]
    mongo_units, mongo_flags = mongo(work, ports)
    inputs = {"liblmx_pq.a": postgres(work), "libmongoc2.a": (mongo_units, mongo_flags)}
    for name, (units, opts) in inputs.items():
        ports["compile_archive"](work, name, units, [*flags, *opts])
        shutil.copyfile(work / name, abi / name)
        funcs = symbols(work / name)
        if not funcs:
            raise ValueError(f"No public exports found in {name}")
        archives[name] = len(funcs)
        exports.update(funcs)
    wasm = out / "db.wasm"
    subprocess.run([ZIG, "cc", "-target", "wasm32-wasi", "-Oz", "-fno-lto", "-s",
                    f"-ffile-prefix-map={work}=generated", f"-ffile-prefix-map={ROOT}=LMX",
                    "-mexec-model=reactor", "-Wl,--stack,2097152", *flags, *mongo_flags,
                    *(f"-Wl,--export={f}" for f in sorted(exports)),
                    HERE / "command.c", *(work / name for name in archives), bson, "-lm", "-lc",
                    "-lwasi-emulated-signal", "-lwasi-emulated-mman", "-lwasi-emulated-process-clocks",
                    "-o", wasm], check=True)
    info = {"archives": archives, "sha256": hashlib.sha256(wasm.read_bytes()).hexdigest()}
    (out / "db.json").write_text(json.dumps(info, indent=2) + "\n")
    for name in ["README.md", "index.mjs", "check.mjs"]:
        shutil.copyfile(HERE / name, out / name)
    for name in ["postgresql/COPYRIGHT", "mongo_c_driver/COPYING", "mongo_c_driver/THIRD_PARTY_NOTICES"]:
        shutil.copyfile(VENDOR / name, out / (name.replace("/", "-") + ".txt"))


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(prefix="lmx-db-") as tmp:
        build(Path(sys.argv[1]).resolve(), Path(tmp))
