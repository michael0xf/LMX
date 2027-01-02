"""Compile WASI guest archives from the pinned C collection, independently of host feature detection."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
COLLECTION = HERE.parents[3] / "third_party/lmx_c99_compact"
VENDOR = COLLECTION / "vendor"
ZIG = os.environ.get("ZIG", "zig")


def generate(original, dest, changes):
    text = original.read_text()
    for find, replace, count in changes:
        if text.count(find) != count:
            raise ValueError(f"Check WASI port of {original}: {find}")
        text = text.replace(find, replace)
    dest.write_text(text)
    return dest


def compile_archive(work, archive, units, flags):
    out = work / archive
    build = work / archive.removesuffix(".a")
    build.mkdir(exist_ok=True)

    def compile_unit(src):
        obj = build / (src.name + ".o")
        subprocess.run([ZIG, "cc", "-target", "wasm32-wasi", "-Oz", "-fno-lto", "-std=gnu99",
                        f"-ffile-prefix-map={work}=generated", f"-ffile-prefix-map={HERE.parents[3]}=LMX",
                        "-D_WASI_EMULATED_SIGNAL", "-D_WASI_EMULATED_MMAN",
                        "-D_WASI_EMULATED_PROCESS_CLOCKS", *flags, "-c", src, "-o", obj], check=True)
        if obj.read_bytes()[:4] != b"\x00asm":
            raise ValueError(f"Expected wasm32 object: {src}")
        return obj

    if len({src.name for src in units}) != len(units):
        raise ValueError(f"Duplicate unit in {archive}")
    print("WASI", archive, len(units), flush=True)
    with ThreadPoolExecutor(max_workers=min(4, os.cpu_count() or 1)) as pool:
        objects = list(pool.map(compile_unit, units))
    subprocess.run([ZIG, "ar", "rcs", out, *objects], check=True)


def cephes(work):
    # Include the toolchain's math definitions before renaming Cephes symbols.
    # Otherwise INFINITY / NAN may expand to compiler builtins inside the port.
    source = VENDOR / "cephes"
    cmake = (COLLECTION / "cmake/ScientificCephesSources.cmake").read_text()
    sources, names = [re.search(r"set\(_lmx_cephes_" + key + r"\s+([^)]+)\)", cmake)[1].split()
                      for key in ("rel_sources", "symbols")]
    rename = work / "rename.h"
    rename.write_text("#include <math.h>\n" +
                      "".join(f"#undef {n}\n#define {n} lmx_cephes_{n}\n" for n in names))
    units = []
    for rel in sources:
        src = source / rel
        dst = work / src.name
        shutil.copyfile(src, dst)
        units.append(dst)
    shutil.copyfile(source / "cprob/mconf.h", work / "mconf.h")
    compile_archive(work, "liblmx_cephes.a", units, ["-include", rename, "-fno-strict-aliasing",
                    "-Wno-deprecated-non-prototype", "-Wno-macro-redefined"])


def qcbor(work):
    # WebAssembly has no floating-point exception flags. Check conversion
    # bounds before casting, including the first unrepresentable power of two.
    src = VENDOR / "qcbor"
    decode = (src / "src/qcbor_decode.c").read_text()
    for field in ["fnum", "dfnum"]:
        start = decode.index("feclearexcept(FE_INVALID")
        end = decode.index("         break;", start)
        decode = decode[:start] + f"""if (pItem->val.{field} < -0x1p63 || pItem->val.{field} >= 0x1p63)
            return QCBOR_ERR_FLOAT_EXCEPTION;
         *pnValue = llround(pItem->val.{field});
""" + decode[end:]
    # The unsigned branch already tests NaN, sign and range.
    start = decode.index("feclearexcept(FE_INVALID")
    end = decode.index("if(pItem->uDataType", start)
    decode = decode[:start] + decode[end:]
    start = decode.index("if(fetestexcept(")
    end = decode.index("         } else {", start)
    decode = decode[:start].rstrip() + "\n\n" + decode[end:]
    decode = decode.replace(" > (double)(UINT64_MAX- 0x7ff)", " >= 0x1p64")
    decode = decode.replace(" > (float)(UINT64_MAX- 0x7ff)", " >= 0x1p64f")
    (work / "qcbor_decode.c").write_text(decode)
    units = [src / "src" / name for name in ["qcbor_encode.c", "qcbor_err_to_str.c", "ieee754.c", "UsefulBuf.c"]]
    compile_archive(work, "liblmx_storage_qcbor.a", [*units, work / "qcbor_decode.c"],
                    ["-I", src / "inc", "-I", src / "src"])


def pdfio(work):
    # Use the WASI libc random provider, without the Unix fallback paths.
    src = VENDOR / "pdfio"
    units = [p for p in sorted(src.glob("pdfio-*.c")) if p.name != "pdfio-crypto.c"]
    text = (src / "pdfio-crypto.c").read_text()
    start = text.index("#ifdef __APPLE__", text.index("void\n_pdfioCryptoMakeRandom"))
    end = text.index("#endif // __APPLE__", start) + len("#endif // __APPLE__")
    crypto = work / "pdfio-crypto.c"
    crypto.write_text(text[:start] + "  arc4random_buf(buffer, bytes);" + text[end:])
    compile_archive(work, "liblmx_pdfio.a", [*units, src / "ttf.c", crypto, HERE / "pdf-memory.c"],
                    ["-D_GNU_SOURCE", "-DHAVE_TIMEGM=1", "-I", src, "-I", VENDOR / "zlib"])


def xml2(work):
    src = VENDOR / "libxml2"
    dotted = (src / "VERSION").read_text().strip()
    major, minor, patch = map(int, dotted.split("."))
    version = major * 10000 + minor * 100 + patch
    generated = work / "xml"
    (generated / "libxml").mkdir(parents=True, exist_ok=True)
    # WASI has getentropy, no shared modules or external network services.
    (generated / "config.h").write_text("""#define HAVE_STDINT_H 1
#define XML_SYSCONFDIR "/etc"
#define HAVE_DECL_GETENTROPY 1
#define HAVE_DECL_GLOB 0
#define HAVE_DECL_MMAP 0
""")
    text = (src / "include/libxml/xmlversion.h.in").read_text()
    text = text.replace("@VERSION@", dotted).replace("@LIBXML_VERSION_NUMBER@", str(version))
    text = text.replace("@LIBXML_VERSION_EXTRA@", "").replace("@MODULE_EXTENSION@", "")
    omit = {"THREADS", "THREAD_ALLOC", "MODULES", "HTTP", "ICU", "ICONV", "ZLIB"}
    text = re.sub(r"@WITH_([A-Z0-9_]+)@", lambda m: "0" if m[1] in omit else "1", text)
    (generated / "libxml/xmlversion.h").write_text(text)
    cmake = (src / "CMakeLists.txt").read_text()
    sources = re.search(r"set\(\s*LIBXML2_SRCS\s+([^)]+)\)", cmake)[1].split()
    for feature, files in re.findall(r"if\(LIBXML2_WITH_(\w+)\)\s+list\(APPEND LIBXML2_SRCS ([^)]+)\)", cmake):
        if feature not in omit:
            sources.extend(files.split())
    # WASI has no dup(). Borrow caller descriptors, transfer ownership
    # only when libxml2 itself opened the input, and never close stdout.
    xmlio = generate(src / "xmlIO.c", generated / "xmlIO.c", [
        ("    copy = dup(fd);", "    copy = fd;", 2),
        ("        close(copy);\n        return(XML_ERR_NO_MEMORY);",
         "        return(XML_ERR_NO_MEMORY);", 1),
        ("buf->readcallback = xmlFdRead;\n    buf->closecallback = xmlFdClose;",
         "buf->readcallback = xmlFdRead;\n    buf->closecallback = xmlFdFree;", 1),
        ("ret = xmlInputFromFd(buf, fd, flags);\n                close(fd);",
         "ret = xmlInputFromFd(buf, fd, flags);\n                if (ret == XML_ERR_OK) buf->closecallback = xmlFdClose; else close(fd);", 1),
        ("fd = dup(STDOUT_FILENO);", "fd = STDOUT_FILENO;", 1),
        ("        close(fd);\n        return(XML_ERR_NO_MEMORY);",
         '        if (strcmp(filename, "-")) close(fd);\n        return(XML_ERR_NO_MEMORY);', 1),
        ("buf->writecallback = xmlFdWrite;\n    buf->closecallback = xmlFdClose;",
         'buf->writecallback = xmlFdWrite;\n    buf->closecallback = strcmp(filename, "-") ? xmlFdClose : xmlFdFree;', 1),
    ])
    compile_archive(work, "libxml2.a", [xmlio if n == "xmlIO.c" else src / n for n in sources], ["-std=gnu11", "-D_GNU_SOURCE",
                        "-DLIBXML_STATIC", "-I", generated, "-I", src / "include", "-I", src])


def mbed(work):
    src = VENDOR / "mbedtls"
    library = src / "library"
    cmake = (library / "CMakeLists.txt").read_text()
    everest = src / "3rdparty/everest"
    p256 = src / "3rdparty/p256-m"
    flags = ['-DMBEDTLS_USER_CONFIG_FILE="mbed-wasi.h"', "-I", HERE, "-I", src / "include",
             "-I", library, "-I", everest / "include", "-I", everest / "include/everest",
             "-I", everest / "include/everest/kremlib", "-I", p256, "-I", p256 / "p256-m"]
    for target in ["crypto", "tls", "x509"]:
        names = re.search(r"set\(src_" + target + r"\s+([^)]+)\)", cmake)[1].split()
        units = [library / n for n in names]
        if target == "crypto":
            units.append(HERE / "mbed-wasi.c")
        compile_archive(work, f"libmbed{target}.a", units, flags)
    compile_archive(work, "libeverest.a", [everest / "library" / n for n in [
        "everest.c", "x25519.c", "Hacl_Curve25519_joined.c"]], flags)
    compile_archive(work, "libp256m.a", [p256 / "p256-m_driver_entrypoints.c",
                                         p256 / "p256-m/p256-m.c"], flags)


def callbacks(work, folder):
    # Append only the embedding adapters. The original WASI archives
    # keep every upstream translation unit and can still be linked alone.
    fat = work / "fatfs"
    fat.mkdir(exist_ok=True)
    for header in ["ff.h", "diskio.h"]:
        shutil.copyfile(VENDOR / "fatfs/source" / header, fat / header)
    shutil.copyfile(COLLECTION / "extensions/storage_extra/config/ffconf.h", fat / "ffconf.h")
    for name, src, headers in [("liblmx_storage_fatfs.a", "fatfs.c", fat),
                               ("liblmx_llhttp.a", "llhttp.c", VENDOR / "llhttp/include"),
                               ("libssh2.a", "ssh-io.c", VENDOR / "libssh2/include")]:
        shutil.copyfile(folder / name, work / name)
        compile_archive(work, name, [HERE / src], ["-I", headers])


def sodium(work):
    root = VENDOR / "libsodium"
    src = root / "src/libsodium"
    version = (root / "configure").read_text()
    values = {k: re.search("^" + k + "='?([0-9.]+)", version, re.MULTILINE)[1]
              for k in ["PACKAGE_VERSION", "SODIUM_LIBRARY_VERSION_MAJOR", "SODIUM_LIBRARY_VERSION_MINOR"]}
    headers = work / "sodium"
    headers.mkdir(exist_ok=True)
    generate(src / "include/sodium/version.h.in", headers / "version.h", [
        ("@VERSION@", values["PACKAGE_VERSION"], 1),
        ("@SODIUM_LIBRARY_MINIMAL_DEF@", "", 1),
        *[("@" + k + "@", values[k], 1) for k in values if k.startswith("SODIUM_")],
    ])
    # Select upstream portable C sources, no target assembly or CPU features.
    makefile = (src / "Makefile.in").read_text()
    files = []
    for label in ["libsodium_la_SOURCES", "@HAVE_AMD64_ASM_FALSE@am__append_4",
                  "@MINIMAL_FALSE@am__append_6", "@EMSCRIPTEN_FALSE@am__append_10"]:
        block = makefile.split("\n" + label + " = ", 1)[1].split("\n\n", 1)[0]
        files.extend(src / unit for unit in block.split() if unit.endswith(".c"))
    compile_archive(work, "libsodium.a", files, ["-D_GNU_SOURCE", "-DSODIUM_STATIC", "-DCONFIGURED=1",
                    "-DNATIVE_LITTLE_ENDIAN=1", "-I", work, "-I", headers,
                    "-I", src / "include", "-I", src / "include/sodium"])


def xlsx(work):
    # A writer normally feeds its ZIP thread through a pipe. On a single
    # thread, spool the XML in memory and synchronously zip it on close.
    src = VENDOR / "xlsxio"
    original = src / "lib/xlsxio_write.c"
    text = original.read_text()
    first = text.index("    //create pipe")
    last = text.index("    //write initial worksheet data", first)
    thread = text.index("  //wait for thread to finish")
    clean = text.index("  //clean up", thread)
    generated = generate(original, work / original.name, [
        ("  pthread_t thread;", "  char *xml;\n  size_t xml_size;\n  int io_error;", 1),
        ("DLL_EXPORT_XLSXIO xlsxiowriter xlsxiowrite_open (const char* filename, const char* sheetname)",
         '#include "xlsx-memory.h"\nstatic xlsxiowriter open_workbook(const char *filename, const char *sheetname, struct lmx_xlsx_output *result)', 1),
        ("    int pipefd[2];", "    handle->xml = NULL; handle->xml_size = 0; handle->io_error = 0;", 1),
        ("    unlink(filename);", "    if (!result) unlink(filename);", 1),
        ("zipOpen(handle->filename, 0)", "open_zip(handle->filename, result)", 1),
        ('      free(handle->filename);\n      free(handle);', '      free(handle->filename);\n      free(handle->sheetname);\n      free(handle);', 1),
        (text[first:last], """    handle->pipe_read = NULL;
    handle->pipe_write = open_memstream(&handle->xml, &handle->xml_size);
    if (!handle->pipe_write) {
      zipClose(handle->zip, NULL);
      free(handle->filename);
      free(handle->sheetname);
      free(handle);
      return NULL;
    }
""", 1),
        ("    fclose(handle->pipe_write);", """    if (ferror(handle->pipe_write)) handle->io_error = -1;
    if (fclose(handle->pipe_write)) handle->io_error = -1;""", 1),
        (text[thread:clean], """  handle->pipe_read = fmemopen(handle->xml, handle->xml_size, "rb");
  if (handle->pipe_read) thread_proc(handle);
  else handle->io_error = -1;
""", 1),
        ("  free(handle);\n  return 0;", """  int status = handle->io_error;
  free(handle->xml);
  free(handle);
  return status;""", 1),
        ('    fprintf(stderr, "Error adding file");', '    handle->io_error = -1;', 2),
        ('      fprintf(stderr, "Memory allocation error");/////', '      handle->io_error = -1;', 1),
        ('          fprintf(stderr, "Error writing file inside archive");/////', '          handle->io_error = -1;', 1),
        ("    fclose(handle->pipe_read);\n    zipCloseFileInZip(handle->zip);\n    zipClose(handle->zip, NULL);\n  }",
         """    if (zipCloseFileInZip(handle->zip) != ZIP_OK) handle->io_error = -1;
  }
  if (ferror(handle->pipe_read)) handle->io_error = -1;
  fclose(handle->pipe_read);
  if (zipClose(handle->zip, NULL) != ZIP_OK) handle->io_error = -1;""", 1),
    ])
    compile_archive(work, "liblmx_xlsxio_write.a", [generated], ["-I", HERE, "-I", src / "lib",
                    "-I", src / "include", "-I", VENDOR / "zlib", "-I", VENDOR / "zlib/contrib",
                    "-DBUILD_XLSXIO_STATIC", "-DBUILD_XLSXIO", "-DUSE_MINIZIP", "-D_GNU_SOURCE"])


def whereami(work):
    src = VENDOR / "whereami/src"
    source = generate(src / "whereami.c", work / "whereami.c", [
        ("#else\n\n#error unsupported platform",
         '#elif defined(__wasi__)\n#include "whereami-wasi.h"\n#else\n#error unsupported platform', 1),
    ])
    compile_archive(work, "liblmx_extras_whereami.a", [source], ["-I", src, "-I", HERE])


def miniaudio(work):
    compile_archive(work, "liblmx_media_miniaudio.a", [COLLECTION / "extensions/media/adapters/miniaudio.c"],
                    ["-DMA_NO_DEVICE_IO", "-DMA_NO_THREADING", "-DMA_NO_RUNTIME_LINKING",
                     "-I", VENDOR / "miniaudio"])


def bson_headers(work):
    root = VENDOR / "mongo_c_driver"
    common = root / "src/common/src"
    src = root / "src/libbson/src"
    headers = work / "bson"
    headers.mkdir(exist_ok=True)
    version = (root / "VERSION_CURRENT").read_text().strip()
    generate(common / "common-config.h.in", work / "common-config.h",
             [("@MONGOC_ENABLE_DEBUG_ASSERTIONS@", "0", 1)])
    generate(src / "bson/version.h.in", headers / "version.h",
             [("@libbson_VERSION_FULL@", version, 2), ("@libbson_VERSION_PRERELEASE@", "0", 1),
              *[("@libbson_VERSION_" + key + "@", n, 1) for key, n in
                zip(["MAJOR", "MINOR", "PATCH"], version.split("."))]])
    config = (src / "bson/config.h.in").read_text()
    config = config.replace("@BSON_BYTE_ORDER@", "1234").replace("@BSON_OS@", "1")
    (headers / "config.h").write_text(re.sub(r"@BSON_HAVE_[A-Z_0-9]+@", "1", config))
    (work / "mlib").mkdir(exist_ok=True)
    generate(common / "mlib/test.h", work / "mlib/test.h",
             [("#ifndef _WIN32\n#include <sys/wait.h>", "#if !defined(_WIN32) && !defined(__wasi__)\n#include <sys/wait.h>", 1)])
    generate(common / "mlib/time_point.h", work / "mlib/time_point.h",
             [("static inline int\nmlib_now_clockid", "static inline clockid_t\nmlib_now_clockid", 1),
              ("#if (defined(_POSIX_C_SOURCE)", "#if defined(__wasi__) || (defined(_POSIX_C_SOURCE)", 1)])
    return common, src


def bson(work):
    common, src = bson_headers(work)
    # Object IDs need unique per-process data. WASI has no fork or host
    # name, so use a stable random instance ID and independent WASI entropy.
    original = src / "bson/bson-context.c"
    text = original.read_text()
    hostname = text[text.index("   if (gethostname("):text.index("   out[HOST_NAME_MAX - 1]")]
    context = generate(original, work / original.name, [
        ("   pid = (uint64_t)getpid();", """   static uint64_t instance;
   while (!instance) arc4random_buf(&instance, sizeof instance);
   pid = instance;""", 1),
        (hostname, "   arc4random_buf(out, HOST_NAME_MAX);\n", 1),
    ])
    files = [context if p == original else p for p in sorted(src.rglob("*.c"))]
    files.extend(p for p in sorted(common.glob("*.c")) if p.name != "common-thread.c")
    compile_archive(work, "libbson2.a", files, ["-std=gnu11", "-D_GNU_SOURCE", "-D_XOPEN_SOURCE=700", "-DBSON_STATIC",
                    "-DBSON_COMPILATION", "-DJSONSL_PARSE_NAN", "-DMCOMMON_NAME_PREFIX=_bson_mcommon",
                    "-I", work, "-I", common, "-I", src, "-I", src / "bson"])


def build(folder):
    manifest = json.loads((folder / "contents.json").read_text())
    if manifest["target"] != "wasm-wasi-node":
        raise ValueError("Expected WASI library folder")
    with tempfile.TemporaryDirectory(prefix="lmx-ports-") as directory:
        work = Path(directory)
        for recipe in [cephes, qcbor, pdfio, xml2, mbed, sodium, xlsx, whereami, miniaudio, bson]:
            recipe(work)
        callbacks(work, folder)
        names = sorted(p.name for p in work.glob("*.a"))
        for name in names:
            shutil.copyfile(work / name, folder / name)
    manifest["present"] = sorted(set(manifest["present"]) | set(names))
    manifest["missing"] = sorted(set(manifest["missing"]) - set(names))
    manifest["files"] = sorted(p.name for p in folder.iterdir() if p.is_file() and p.name != "contents.json")
    (folder / "contents.json").write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    build(parser.parse_args().folder.resolve())
