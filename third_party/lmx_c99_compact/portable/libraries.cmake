# Upstream's fast paths assume the MS compiler when only its target
# architecture macro is present. TinyCC for Windows also sets _M_X64.
function(portable_scalar path)
    file(READ "${path}" c)
    string(REPLACE "#elif (defined(_M_X64) || defined(_M_IA64)) && !defined(_M_ARM64EC)"
                   "#elif !defined(__TINYC__) && (defined(_M_X64) || defined(_M_IA64)) && !defined(_M_ARM64EC)" out "${c}")
    if(out STREQUAL c)
        message(FATAL_ERROR "Review portable xxHash product in ${path}")
    endif()
    set(flags "#ifdef __TINYC__\n#define XXH_VECTOR 0\n#endif\n")
    if(name STREQUAL "zstd")
        string(REPLACE "#ifndef __EMSCRIPTEN__\n#define ZSTD_MULTITHREAD"
            "#if !defined(__EMSCRIPTEN__) && !defined(__TINYC__)\n#define ZSTD_MULTITHREAD" out "${out}")
        string(APPEND flags "#ifdef __TINYC__\n#define ZSTD_NO_INTRINSICS 1\n#endif\n")
    endif()
    file(WRITE "${path}" "${flags}${out}")
endfunction()

macro(prepare_xxhash)
    portable_scalar("${dir}/xxhash.h")
endmacro()

macro(prepare_whereami)
    file(READ "${dir}/src/whereami.c" c)
    string(REPLACE "#ifndef WAI_NOINLINE" "#if defined(__TINYC__) && !defined(WAI_NOINLINE)\n#define WAI_NOINLINE\n#endif\n#ifndef WAI_NOINLINE" c "${c}")
    string(REPLACE "#define WAI_RETURN_ADDRESS() _ReturnAddress()"
        "#define WAI_RETURN_ADDRESS() _ReturnAddress()\n#elif defined(__TINYC__)\n#define WAI_RETURN_ADDRESS() __builtin_return_address(0)" c "${c}")
    string(REPLACE "#include <intrin.h>" "#ifndef __TINYC__\n#include <intrin.h>\n#endif" c "${c}")
    file(WRITE "${dir}/src/whereami.c" "${c}")
endmacro()

# Keep the C files included as data in HEADERS. They must not be linked twice.
package(zlib base:zlib Zlib
    SOURCES adler32.c compress.c crc32.c deflate.c gzclose.c gzlib.c gzread.c gzwrite.c
        infback.c inffast.c inflate.c inftrees.c trees.c uncompr.c zutil.c
    HEADERS crc32.h deflate.h gzguts.h inffast.h inffixed.h inflate.h inftrees.h trees.h zconf.h zlib.h zutil.h
    SAMPLE [=[#include "zlib.h"
int main(void) { return crc32(0, (const Bytef *)"123456789", 9) != 0xcbf43926UL; }]=])
package(miniz systems:miniz MIT
    SOURCES miniz.c miniz_tdef.c miniz_tinfl.c miniz_zip.c
    HEADERS miniz.h miniz_export.h miniz_common.h miniz_tdef.h miniz_tinfl.h miniz_zip.h
    DEFINES MINIZ_NO_ZLIB_COMPATIBLE_NAMES=1
    SAMPLE [=[#include "miniz.h"
int main(void) { return mz_crc32(0, (const unsigned char *)"123456789", 9) != 0xcbf43926UL; }]=])
package(zstd archives:zstd BSD-3-Clause
    HEADERS lib/zstd.h lib/zstd_errors.h INCLUDES lib THREADS
    NOTICE "LMX amalgamation. TinyCC uses scalar xxHash and single-thread Zstandard."
    SAMPLE [=[#include "zstd.h"
int main(void) {
    char buf[100], result[3];
    size_t n = ZSTD_compress(buf, sizeof buf, "abc", 3, 1);
    return ZSTD_isError(n) || ZSTD_decompress(result, 3, buf, n) != 3 || result[2] != 'c';
}]=])
package(lz4 systems:lz4 BSD-2-Clause SOURCES lib/lz4.c lib/lz4hc.c lib/lz4frame.c lib/lz4file.c lib/xxhash.c
    HEADERS lib/lz4.h lib/lz4hc.h lib/lz4frame.h lib/lz4file.h lib/lz4frame_static.h lib/xxhash.h INCLUDES lib
    SAMPLE [=[#include "lz4.h"
int main(void) { char buf[30]; return LZ4_compress_default("abc", buf, 3, sizeof buf) <= 0; }]=])
package(microtar systems:microtar MIT SOURCES src/microtar.c HEADERS src/microtar.h INCLUDES src
    SAMPLE [=[#include "microtar.h"
int main(void) { return !mtar_strerror(MTAR_ESUCCESS); }]=])
package(sqlite3 base:sqlite3 Public-Domain SOURCES lmx_sqlite3.c HEADERS sqlite3.h sqlite3.c MATH THREADS
    NOTICE "LMX wrapper, thread mode 2, no extension loader."
    SAMPLE [=[#include "sqlite3.h"
int main(void) {
    sqlite3 *db = 0;
    int status = sqlite3_open(":memory:", &db);
    if (!status) status = sqlite3_exec(db, "create table t(id integer)", 0, 0, 0);
    return sqlite3_close(db) || status;
}]=])
package(decquad base:decnumber ICU SOURCES lmx_decquad.c
    HEADERS decContext.c decQuad.c decContext.h decQuad.h decNumberLocal.h decDPD.h decCommon.c decBasic.c
    NOTICE "LMX single translation unit for decQuad and decContext."
    SAMPLE [=[#include "decQuad.h"
int main(void) { decQuad q; return !decQuadIsZero(decQuadZero(&q)); }]=])
package(cjson systems:cjson MIT SOURCES cJSON.c cJSON_Utils.c HEADERS cJSON.h cJSON_Utils.h MATH
    SAMPLE [=[#include <stdlib.h>
#include "cJSON.h"
int main(void) {
    cJSON *a = cJSON_Parse("[1,2]");
    int n = cJSON_GetArraySize(a);
    cJSON_Delete(a);
    return n != 2;
}]=])
package(llhttp http_parser:llhttp MIT SOURCES src/api.c src/http.c src/llhttp.c HEADERS include/llhttp.h INCLUDES include
    NOTICE "LMX typed C99 callbacks."
    SAMPLE [=[#include "llhttp.h"
int main(void) {
    llhttp_t p;
    llhttp_settings_t s;
    const char req[] = "GET / HTTP/1.0\r\n\r\n";
    llhttp_settings_init(&s);
    llhttp_init(&p, HTTP_REQUEST, &s);
    return llhttp_execute(&p, req, sizeof(req)-1) != HPE_OK || p.method != HTTP_GET;
}]=])
package(dyad systems:dyad MIT SOURCES src/dyad.c HEADERS src/dyad.h INCLUDES src
    NOTICE "LMX select_add bound and private Winsock address formatter."
    SAMPLE [=[#ifdef _WIN32
#include <winsock2.h>
#endif
#include "dyad.h"
int main(void) { dyad_init(); dyad_shutdown(); return 0; }]=])
package(libvterm systems:libvterm MIT+Kuhn SOURCES src/encoding.c src/keyboard.c src/mouse.c src/parser.c
        src/pen.c src/screen.c src/state.c src/unicode.c src/vterm.c
    HEADERS include/vterm.h include/vterm_keycodes.h src/rect.h src/utf8.h src/vterm_internal.h
        src/fullwidth.inc src/encoding/DECdrawing.inc src/encoding/uk.inc INCLUDES include src
    SAMPLE [=[#include "vterm.h"
int main(void) {
    VTerm *vt = vterm_new(24,80);
    if (!vt) return 1;
    vterm_free(vt);
    return 0;
}]=])
package(utf8proc text_paths:utf8proc MIT+Unicode SOURCES utf8proc.c HEADERS utf8proc.h utf8proc_data.c
    DEFINES UTF8PROC_STATIC
    SAMPLE [=[#include "utf8proc.h"
int main(void) { return utf8proc_toupper(0x436) != 0x416 || utf8proc_charwidth(0x301) != 0; }]=])
package(uthash text_hash_extra:uthash BSD-1-Clause KIT HEADERS uthash.h utlist.h ENTRY uthash.h)
package(cwalk text_paths:cwalk MIT SOURCES src/cwalk.c HEADERS include/cwalk.h INCLUDES include
    SAMPLE [=[#include "cwalk.h"
int main(void) { char p[10]; cwk_path_set_style(CWK_STYLE_UNIX); return cwk_path_normalize("/a/..",p,10) != 1; }]=])
package(utf8 text_paths:utf8 Unlicense KIT HEADERS utf8.h ENTRY utf8.h)
package(tinycthread systems:tinycthread Zlib SOURCES source/tinycthread.c HEADERS source/tinycthread.h INCLUDES source THREADS
    SAMPLE [=[#include "tinycthread.h"
int main(void) { mtx_t lock; if (mtx_init(&lock, mtx_plain) != thrd_success) return 1; mtx_destroy(&lock); return 0; }]=])
package(tinydir systems:tinydir BSD-2-Clause KIT HEADERS tinydir.h ENTRY tinydir.h)
package(whereami extras:whereami MIT NOTICE "TinyCC uses __builtin_return_address(0)." SOURCES src/whereami.c HEADERS src/whereami.h INCLUDES src
    SAMPLE [=[#include "whereami.h"
int main(void) { return wai_getExecutablePath(0, 0, 0) <= 0; }]=])
package(monocypher systems:monocypher BSD-2-Clause SOURCES src/monocypher.c src/optional/monocypher-ed25519.c
    HEADERS src/monocypher.h src/optional/monocypher-ed25519.h INCLUDES src src/optional
    SAMPLE [=[#include "monocypher.h"
int main(void) { unsigned char a[16] = {0}; return crypto_verify16(a,a); }]=])
package(jsmn systems:jsmn MIT KIT HEADERS jsmn.h ENTRY jsmn.h)
package(inih text_hash_extra:inih BSD-3-Clause SOURCES ini.c HEADERS ini.h
    SAMPLE [=[#include "ini.h"
static int value(void *p, const char *section, const char *key, const char *v) {
    *(int*)p = *v == '7';
    return 1;
}
int main(void) { int ok = 0; return ini_parse_string("x=7",value,&ok) || !ok; }]=])
package(tiny-regex extras:tiny_regex_c Unlicense SOURCES re.c HEADERS re.h
    SAMPLE [=[#include "re.h"
int main(void) { int n = 0; return re_match("a+", "baa", &n) != 1 || n != 2; }]=])
package(qrcodegen extras:qrcodegen MIT SOURCES c/qrcodegen.c HEADERS c/qrcodegen.h INCLUDES c
    SAMPLE [=[#include "qrcodegen.h"
int main(void) {
    unsigned char temp[qrcodegen_BUFFER_LEN_MAX], data[qrcodegen_BUFFER_LEN_MAX];
    return !qrcodegen_encodeText("ok",temp,data,qrcodegen_Ecc_LOW,1,5,qrcodegen_Mask_AUTO,1);
}]=])
package(quirc extras:quirc ISC SOURCES lib/decode.c lib/identify.c lib/quirc.c lib/version_db.c
    HEADERS lib/quirc.h lib/quirc_internal.h INCLUDES lib MATH
    SAMPLE [=[#include "quirc.h"
int main(void) { struct quirc *q = quirc_new(); if (!q) return 1; quirc_destroy(q); return 0; }]=])
package(xxhash text_hash_extra:xxhash_modern BSD-2-Clause NOTICE "TinyCC uses scalar operations." SOURCES xxhash.c HEADERS xxhash.h
    SAMPLE [=[#include "xxhash.h"
int main(void) { return XXH32("",0,0) != 0x02cc5d05U; }]=])
package(heatshrink storage_extra:heatshrink ISC SOURCES heatshrink_encoder.c heatshrink_decoder.c
    HEADERS heatshrink_encoder.h heatshrink_decoder.h heatshrink_config.h heatshrink_common.h
    SAMPLE [=[#include "heatshrink_decoder.h"
int main(void) { heatshrink_decoder *d=heatshrink_decoder_alloc(16,8,4); if (!d) return 1; heatshrink_decoder_free(d); return 0; }]=])

package(stb-truetype base:stb MIT HEADERS stb_truetype.h MATH
    IMPLEMENTATION [=[#define STB_TRUETYPE_IMPLEMENTATION
#include "stb_truetype.h"]=]
    SAMPLE [=[#include <stddef.h>
#include "stb_truetype.h"
int main(void) { unsigned char tag[16]={0}; return stbtt_GetFontOffsetForIndex(tag,0) != -1; }]=])
package(stb-image base:stb MIT HEADERS stb_image.h MATH
    IMPLEMENTATION [=[#define STBI_NO_SIMD
#define STB_IMAGE_IMPLEMENTATION
#include "stb_image.h"]=]
    SAMPLE [=[#include "stb_image.h"
int main(void) {
    static const unsigned char p[] = "P6\n1 1\n255\nabc";
    int w, h, c;
    unsigned char *a = stbi_load_from_memory(p,sizeof p-1,&w,&h,&c,3);
    int ok = a && w==1 && h==1 && a[0]=='a';
    stbi_image_free(a);
    return !ok;
}]=])
package(stb-write base:stb MIT HEADERS stb_image_write.h MATH
    IMPLEMENTATION [=[#define STB_IMAGE_WRITE_IMPLEMENTATION
#include "stb_image_write.h"]=]
    SAMPLE [=[#include "stb_image_write.h"
static void count(void *n,void *p,int len) { if (p) *(int *)n += len; }
int main(void) { int n=0; return !stbi_write_png_to_func(count,&n,1,1,3,"rgb",3) || n<8; }]=])
package(qoi graphics:qoi MIT HEADERS qoi.h
    IMPLEMENTATION [=[#define QOI_IMPLEMENTATION
#include "qoi.h"]=]
    SAMPLE [=[#include <stdlib.h>
#include "qoi.h"
int main(void) {
    int n=0;
    qoi_desc d={1,1,3,QOI_SRGB};
    void *p=qoi_encode("rgb",&d,&n);
    free(p);
    return n<14;
}]=])
foreach(format mp3 wav flac)
    string(TOUPPER "${format}" macro)
    package(dr-${format} media:dr_${format} MIT-0 HEADERS dr_${format}.h MATH
        IMPLEMENTATION "#define DR_${macro}_NO_SIMD\n#define DR_${macro}_IMPLEMENTATION\n#include \"dr_${format}.h\""
        SAMPLE "#include \"dr_${format}.h\"\nint main(void) { return !dr${format}_version_string(); }")
endforeach()
package(miniaudio media:miniaudio MIT-0 KIT ENTRY miniaudio.h HEADERS miniaudio.h
    NOTICE "Define MINIAUDIO_IMPLEMENTATION once. Device backends depend on the OS.")
package(libunibreak text_hash_extra:libunibreak Zlib+Unicode-3.0 INCLUDES src
    SOURCES src/unibreakbase.c src/unibreakdef.c src/linebreak.c src/linebreakdata.c src/linebreakdef.c
        src/eastasianwidthdef.c src/emojidef.c src/graphemebreak.c src/wordbreak.c
    HEADERS src/eastasianwidthdata.c src/eastasianwidthdef.h src/emojidata.c src/emojidef.h
        src/graphemebreak.h src/graphemebreakdata.c src/graphemebreakdef.h src/indicconjunctbreakdata.c
        src/indicconjunctbreakdef.h src/linebreak.h src/linebreakauxdata.c src/linebreakdef.h
        src/unibreakbase.h src/unibreakdef.h src/wordbreak.h src/wordbreakdata.c src/wordbreakdef.h
    SAMPLE [=[#include "graphemebreak.h"
int main(void) {
    const utf8_t text[] = {97, 204, 129};
    char marks[3];
    set_graphemebreaks_utf8(text,3,0,marks);
    return marks[0] != GRAPHEMEBREAK_NOBREAK;
}]=])

# c-ares compiles its OS branches under preprocessor guards. The Apple port
# embeds an APSL header. On Apple the kit uses the system resolver instead.
macro(prepare_cares)
    file(READ "${dir}/src/lib/Makefile.inc" inc)
    string(REGEX REPLACE "  ares_sysconfig_mac[.]c[^\n]*\n" "" inc "${inc}")
    string(REGEX REPLACE "(util/ares_uri[.]h)[^\n]*\n  thirdparty/apple/dnsinfo.h" "\\1" inc "${inc}")
    file(WRITE "${dir}/src/lib/Makefile.inc" "${inc}")
    file(READ "${dir}/CMakeLists.txt" upstream)
    string(REPLACE "SET (CARES_VERSION " [=[
# Static library only. The APSL header and the port that imports it are omitted.
if(APPLE)
    message(FATAL_ERROR "Use the native resolver on Apple platforms")
endif()
set(CARES_STATIC ON CACHE BOOL "" FORCE)
foreach(flag SHARED INSTALL BUILD_TOOLS BUILD_TESTS BUILD_CONTAINER_TESTS)
    set(CARES_${flag} OFF CACHE BOOL "" FORCE)
endforeach()
SET (CARES_VERSION ]=] upstream "${upstream}")
    file(WRITE "${dir}/CMakeLists.txt" "${upstream}\nset_target_properties(c-ares PROPERTIES C_STANDARD 99 C_STANDARD_REQUIRED ON C_EXTENSIONS OFF)\n")
endmacro()

set(dns "${collection}/vendor/cares")
file(GLOB_RECURSE dns_files RELATIVE "${dns}" CONFIGURE_DEPENDS "${dns}/src/lib/*.c" "${dns}/src/lib/*.h")
list(REMOVE_ITEM dns_files src/lib/thirdparty/apple/dnsinfo.h src/lib/ares_sysconfig_mac.c)
package(cares network_extra:cares MIT+ISC+BSD-3-Clause KIT ENTRY CMakeLists.txt
    SOURCES ${dns_files}
    HEADERS CMakeLists.txt cmake/EnableWarnings.cmake docs/CMakeLists.txt include/CMakeLists.txt
        include/ares.h include/ares_dns.h include/ares_dns_record.h include/ares_nameser.h include/ares_version.h
        include/ares_build.h.cmake src/CMakeLists.txt src/tools/CMakeLists.txt src/lib/CMakeLists.txt
        src/lib/Makefile.inc src/lib/ares_config.h.cmake
    NOTICE "LMX static C99 profile without the Apple port. Use the system resolver on macOS.")
# Use the same translation units as the standalone CMake build. The five
# additional .c files below are included by other sources.
set(tls "${collection}/vendor/openssl")
include("${tls}/sources.cmake")
file(GLOB_RECURSE ossl_headers RELATIVE "${tls}" CONFIGURE_DEPENDS
    "${tls}/config/*.h" "${tls}/include/*.h" "${tls}/crypto/*.h" "${tls}/ssl/*.h"
    "${tls}/providers/*.h" "${tls}/providers/*.inc")
package(openssl base:openssl Apache-2.0 KIT ENTRY CMakeLists.txt
    SOURCES ${ossl_crypto} ${ossl_ssl} ${ossl_win}
    HEADERS CMakeLists.txt sources.cmake buildinf.h.in include/crypto/riscv_arch.def ${ossl_headers}
        crypto/LPdir_unix.c crypto/LPdir_win.c crypto/LPdir_win32.c crypto/des/ncbc_enc.c
        providers/implementations/macs/blake2_mac_impl.c
    EXTRAS README.md example.c
    NOTICE "Static C99 kit. Prepared headers and provider tables. See README.md for the supported targets.")
package(trilogy mysql:trilogy MIT KIT ENTRY inc/trilogy.h EXTRAS UPSTREAM.md NEEDS "openssl@3.5.10"
    SOURCES src/blocking.c src/buffer.c src/builder.c src/client.c src/error.c
        src/packet_parser.c src/protocol.c src/reader.c src/socket.c src/charset.c
    HEADERS inc/trilogy.h inc/trilogy/allocator.h inc/trilogy/blocking.h inc/trilogy/buffer.h
        inc/trilogy/builder.h inc/trilogy/charset.h inc/trilogy/client.h inc/trilogy/error.h
        inc/trilogy/packet_parser.h inc/trilogy/protocol.h inc/trilogy/reader.h inc/trilogy/socket.h
    NOTICE "POSIX only. Uses the bundled OpenSSL 3. See UPSTREAM.md for the LMX changes.")

# Commander takes decNumber with 34 digits. The separate decQuad profile
# above is the smaller selection for the number module.
package(decnumber base:decnumber ICU SOURCES decContext.c decNumber.c
    HEADERS decNumber.h decContext.h decNumberLocal.h DEFINES DECNUMDIGITS=34
    NOTICE "Commander decimal profile, DECNUMDIGITS=34."
    SAMPLE [=[#include "decNumber.h"
int main(void) { decNumber n; return !decNumberIsZero(decNumberZero(&n)); }]=])

macro(prepare_libbf)
    file(READ "${dir}/libbf.h" header)
    string(REPLACE "#if defined(__SIZEOF_INT128__) && (INTPTR_MAX >= INT64_MAX)"
                   "#if 0 /* LMX scalar profile uses 32-bit limbs */" header "${header}")
    file(WRITE "${dir}/libbf.h" "${header}")
    file(READ "${dir}/libbf.c" c)
    string(REPLACE "#ifdef __AVX2__" "#if 0" c "${c}")
    string(REPLACE "defined(__AVX2__)" "0" c "${c}")
    # Same checked allocation as extensions/numeric_extra/prepare_libbf.py.
    string(REPLACE "    cur_limb = 0;\n    bf_resize(a, 1);\n    pos = 0;"
        "    cur_limb = 0;\n    if (bf_resize(a, 1))\n        goto mem_error;\n    pos = 0;" fixed "${c}")
    if(fixed STREQUAL c OR NOT header MATCHES "LMX scalar profile")
        message(FATAL_ERROR "Review LibBF scalar profile")
    endif()
    file(WRITE "${dir}/libbf.c" "${fixed}")
endmacro()
package(libbf numeric_extra:libbf MIT SOURCES lmx_libbf.c
    HEADERS libbf.h libbf.c cutils.h cutils.c lmx_bigint.c lmx_real.c MATH
    NOTICE "LMX 32-bit limbs, no AVX2. Initial parse allocation checked. Wrappers include the implementation."
    SAMPLE [=[#include <stdlib.h>
#include "libbf.h"
static void *mem(void *ctx, void *p, size_t n) {
    if (!n) { free(p); return NULL; }
    return realloc(p, n);
}
int main(void) {
    bf_context_t ctx;
    bf_t value;
    int rc;
    bf_context_init(&ctx, mem, NULL);
    bf_init(&ctx, &value);
    rc = bf_set_ui(&value, 17);
    bf_delete(&value);
    bf_context_end(&ctx);
    return rc || LIMB_BITS != 32;
}]=])

# Backend files are included by sljitLir.c for different CPU/OS combinations.
set(jit "${collection}/vendor/sljit")
file(GLOB backends RELATIVE "${jit}" CONFIGURE_DEPENDS
    "${jit}/sljit_src/sljitNative*.c" "${jit}/sljit_src/allocator_src/*.c")
package(sljit base:sljit BSD-2-Clause SOURCES sljit_src/sljitLir.c
    HEADERS sljit_src/sljitConfig.h sljit_src/sljitConfigCPU.h sljit_src/sljitConfigInternal.h
        sljit_src/sljitLir.h sljit_src/sljitSerialize.c sljit_src/sljitUtils.c ${backends}
    INCLUDES sljit_src DEFINES SLJIT_CONFIG_AUTO=1 SLJIT_SINGLE_THREADED=1
    NOTICE "Catalogue copy, single-threaded allocator. Keep separate from the kernel snapshot."
    SAMPLE [=[#include "sljitLir.h"
int main(void) {
    struct sljit_compiler *compiler = sljit_create_compiler(NULL);
    if (!compiler) return 1;
    sljit_free_compiler(compiler);
    return 0;
}]=])
