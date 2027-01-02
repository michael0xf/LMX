"""Build the additional NT x86 static libraries from the vendored sources."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse
import json
import os
import re
import runpy
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
V = ROOT / 'third_party/lmx_c99_compact/vendor'
CLIENTS = ROOT / 'lmx-dev/libraries/db/clients/win'
TARGET = 'i686-w64-mingw32-'
CC = TARGET + 'gcc-posix'
AR = TARGET + 'ar'
JOBS = min(8, int(os.getenv('JOBS', '4')))
CFLAGS = ['-std=gnu11', '-Os', '-march=i686', '-D_WIN32_WINNT=0x0400', '-DWINVER=0x0400']


def run(*args, **kwargs):
    subprocess.run(args, check=True, **kwargs)


def stage_ssl(work):
    # OpenSSL's MinGW configuration is LLP64. Generate an ILP32 target view
    # with 32-bit BN limbs, preserving the library's no-asm build profile.
    src = work/'openssl'
    shutil.copytree(V/'openssl', src, dirs_exist_ok=True)
    # This target has Win32 mutexes and events but no Vista SRW API.
    # The upstream version gate otherwise selects empty locks for its
    # provider name map even though the build enables threading.
    arch = src/'include/internal/thread_arch.h'
    gate = '#elif _WIN32_WINNT >= 0x0501'
    text = arch.read_text()
    if text.count(gate) != 1 or 'OPENSSL_THREADS_WINNT_LEGACY' not in text:
        raise ValueError('Review the Win32 OpenSSL threading backend')
    arch.write_text(text.replace(gate, '#elif _WIN32_WINNT >= 0x0400'))
    # NT 4.0's default CSP rejects CRYPT_SILENT. Retry only that error,
    # keeping the system provider and a verification-only, unnamed context.
    rng = src/'providers/implementations/rands/seeding/rand_win.c'
    text = rng.read_text()
    acquire = """if (CryptAcquireContextW(&hProvider, NULL, NULL, PROV_RSA_FULL,
                CRYPT_VERIFYCONTEXT | CRYPT_SILENT)
            != 0) {"""
    retry = """if (CryptAcquireContextW(&hProvider, NULL, NULL, PROV_RSA_FULL,
                CRYPT_VERIFYCONTEXT | CRYPT_SILENT)
            != 0 || (nt4 && GetLastError() == (DWORD)NTE_BAD_FLAGS
                && CryptAcquireContextW(&hProvider, NULL, NULL, PROV_RSA_FULL,
                    CRYPT_VERIFYCONTEXT) != 0)) {"""
    decl = 'HCRYPTPROV hProvider;'
    done = 'if (entropy_available > 0)'
    before, _, after = text.partition(acquire)
    if text.count(acquire) != 1 or before.count(decl) != 1 or after.count(done) != 2:
        raise ValueError('Review the Win32 OpenSSL entropy providers')
    # NT platform bit clear, major 4 and minor 0. Fail closed on this OS
    # instead of continuing to the optional Intel hardware provider.
    before = before.replace(decl, decl + '\n    const int nt4 = (GetVersion() & 0x8000ffffUL) == 4;')
    after = after.replace(done, 'if (nt4 || entropy_available > 0)', 1)
    rng.write_text(before + retry + after)
    for rel in ('bn_conf.h','configuration.h'):
        file = src/'config/mingw64'/rel
        text = file.read_text()
        text = re.sub(r'define SIXTY_FOUR_BIT$', 'undef SIXTY_FOUR_BIT', text, flags=re.M)
        text = text.replace('undef THIRTY_TWO_BIT', 'define THIRTY_TWO_BIT')
        text = text.replace('undef BN_LLONG','define BN_LLONG').replace('OPENSSL_SYS_MINGW64','OPENSSL_SYS_MINGW')
        if 'define THIRTY_TWO_BIT' not in text or 'define SIXTY_FOUR_BIT' in text:
            raise ValueError(f'Check target word size in {rel}')
        if rel == 'configuration.h':
            # NT4 lacks the Windows certificate store and XP fiber cleanup.
            # Select OpenSSL's synchronous implementation and explicit CA files.
            text = '#define OPENSSL_NO_ASYNC 1\n#define OPENSSL_NO_WINSTORE 1\n'+text
        file.write_text(text)
    source_list = src/'sources.cmake'
    source_list.write_text(source_list.read_text().replace(
        '    providers/implementations/storemgmt/winstore_store.c',''))
    cmake = src/'CMakeLists.txt'
    text = cmake.read_text().replace('NOT CMAKE_SIZEOF_VOID_P EQUAL 8', 'NOT CMAKE_SIZEOF_VOID_P EQUAL 4')
    text = text.replace('a 64-bit little-endian target', 'a 32-bit little-endian target')
    text = text.replace('elseif(MINGW AND cpu MATCHES "^(x86_64|amd64)$")','elseif(MINGW AND cpu STREQUAL "i686")')
    cmake.write_text(text)
    tls = work/'tls'
    shutil.copytree(src/'include/openssl',tls/'include/openssl',dirs_exist_ok=True)
    shutil.copyfile(src/'config/mingw64/configuration.h', tls/'include/openssl/configuration.h')
    (tls/'lib').mkdir(exist_ok=True)
    (src/'buildinf.h.in').write_text((src/'buildinf.h.in').read_text().replace('@profile@','mingw-i686'))


def openssl(work):
    stage_ssl(work)
    build = work/'ssl-build'
    run('cmake','-G','Ninja','-S',work/'openssl','-B',build,'-DCMAKE_SYSTEM_NAME=Windows',
        '-DCMAKE_SYSTEM_PROCESSOR=i686',f'-DCMAKE_C_COMPILER={CC}','-DBUILD_TESTING=OFF',
        '-DCMAKE_BUILD_TYPE=MinSizeRel','-DCMAKE_C_FLAGS='+' '.join(CFLAGS[2:]))
    run('cmake','--build',build,'-j',str(JOBS),'--target','lmx_crypto','lmx_ssl')
    for name in ('libcrypto.a','libssl.a'):
        shutil.copyfile(build/name,work/'tls/lib'/name)


def archive(work,name,sources,flags=()):
    work.mkdir(exist_ok=True)
    paths = [work/f'{i:03}-{s.stem}.o' for i,s in enumerate(sources)]
    def compile_one(pair):
        src, obj = pair
        run(CC,*CFLAGS,*flags,'-c',src,'-o',obj)
    with ThreadPoolExecutor(max_workers=JOBS) as pool:
        list(pool.map(compile_one,zip(sources,paths)))
    out = work/name
    out.unlink(missing_ok=True)
    run(AR,'rcs',out,*paths)
    return out


def curl(work):
    out = work/'curl'
    out.mkdir(exist_ok=True)
    # Build all transfer units, using the same Mbed TLS and compression
    # archives already in the NT kit. NT shims supply the modern API subset.
    template = ROOT/'lmx-dev/libraries/install/https/win/curl_config.h'
    config = template.read_text().replace('x86_64-pc-win32','i686-pc-win32')
    config = config.replace('SIZEOF_SIZE_T 8','SIZEOF_SIZE_T 4').replace('SIZEOF_TIME_T 8','SIZEOF_TIME_T 4')
    config = re.sub(r'^#define CURL_DISABLE_(?!LDAPS? )\w+ 1\n','',config,flags=re.M)
    (out/'curl_config.h').write_text(config + '\n#define USE_LIBSSH2 1\n')
    lib = V/'curl/lib'
    sources = [lib/path for path in re.findall(r'^\s*([\w./-]+\.c)\s*(?:\\|$)',(lib/'Makefile.inc').read_text(),re.M)]
    if len(sources) < 160 or len(set(sources)) != len(sources):
        raise ValueError('Check libcurl unit selection')
    return archive(out,'libcurl.a',sources,
        ['-U_WIN32_WINNT','-D_WIN32_WINNT=0x0601','-UWINVER','-DWINVER=0x0601',
         '-DNDEBUG','-DCURL_STATICLIB','-DBUILDING_LIBCURL','-DHAVE_CONFIG_H','-DLIBSSH2_STATIC',
         '-DWIN32_LEAN_AND_MEAN','-DNOGDI','-I',out,'-I',lib,'-I',V/'curl/include','-I',V/'zlib',
         '-I',V/'libssh2/include','-I',V/'mbedtls/include','-I',V.parent/'include',
         '-DMBEDTLS_USER_CONFIG_FILE="lmx_mbedtls_user_config.h"'])


def postgresql(work):
    out = work/'pg'
    # Use the same upstream frontend selection as Win64. The i686 ABI
    # decorates C symbols with a leading underscore.
    script = (CLIENTS/'postgresql.sh').read_text()
    script = script.replace('here=$(cd "$(dirname "$0")" && pwd)','here="$LMX_CLIENTS"')
    script = script.replace("-f lmx-static.mk lmx-static", "-f lmx-static.mk WIN32RES= lmx-static")
    script = script.replace('$3 ~ /^pthread_/ {print $3, "lmx_pq_" $3}',
                            '$3 ~ /^_pthread_/ {print $3, "_lmx_pq" $3}')
    run('sh','-c',script,'postgresql.sh',out,work/'tls',
        env={**os.environ,'LMX_CLIENTS':str(CLIENTS),'CC':CC,'LMX_DB_JOBS':str(JOBS)})
    run(TARGET+'ld','-r','-o',out/'client.o','--whole-archive',out/'libpq-static.a',
        '--no-whole-archive','--start-group',out/'src/common/libpgcommon_shlib.a',
        out/'src/port/libpgport_shlib.a',out/'src/common/libpgcommon.a',
        out/'src/port/libpgport.a','--end-group')
    run(AR,'rcs',out/'liblmx_pq.a',out/'client.o')
    return out/'liblmx_pq.a'


def klib(work):
    lib = V/'klib'
    return archive(work/'klib','liblmx_klib_posix.a',
                   [lib/'khmm.c',lib/'knetfile.c',HERE/'kopen.c'],['-I',lib,'-include',HERE/'klib.h','-fno-strict-aliasing'])


def pnetcdf(work):
    common = HERE.parent/'pnetcdf'
    recipe = runpy.run_path(str(common/'prepare.py'))
    src = recipe['SRC']
    out = work/'mpi'
    out.mkdir(exist_ok=True)
    files = [common/'runtime.c', HERE/'resize.c', *recipe['sources'](out, 'i686-w64-mingw32')]
    (out/'sys').mkdir(exist_ok=True)
    (out/'sys/errno.h').write_text('#include <errno.h>\n')
    shutil.copyfile(common/'mpi.h', out/'mpi.h')
    posix = src/'drivers/common/error_posix2nc.c'
    body = posix.read_text().replace('case EDQUOT:', '#ifdef EDQUOT\n        case EDQUOT:').replace(
            'return NC_EQUOTA;', 'return NC_EQUOTA;\n        #endif')
    files[files.index(posix)] = out/posix.name
    (out/posix.name).write_text(body)
    # NT paths use drive letters, not MPI's fs-prefix scheme. Use the
    # ordinary filesystem driver used for non-Lustre filesystems.
    fs = src/'drivers/ncmpio/ncmpio_fstype.c'
    files[files.index(fs)] = out/fs.name
    (out/fs.name).write_text(fs.read_text().split('#if !defined(S_ISLNK)')[0] +
        '\nint ncmpio_FileSysType(const char *name) { return PNC_FS_UFS; }\n')
    return archive(out,'libpnetcdf.a',files,
         ['-I',out,'-I',HERE,'-I',src/'include','-I',src/'drivers/include',
          '-I',src/'drivers/ncmpio','-I',src/'drivers/common',
          '-DHAVE_CONFIG_H','-D_FILE_OFFSET_BITS=64','-include',HERE/'positional.h'])


def trilogy(work):
    out = work/'mysql'
    run('sh', CLIENTS/'trilogy.sh', out, work/'tls',
        env={**os.environ, 'CC': CC, 'AR': AR})
    return out/'libtrilogy.a'


# Keep archive names and public ABI probes aligned with the Full manifest.
EXTRA = {
    'libcrypto.a': ('tls/lib/libcrypto.a', 'OpenSSL_version'),
    'libssl.a': ('tls/lib/libssl.a', 'SSL_new'),
    'libcurl.a': ('curl/libcurl.a', 'curl_easy_init'),
    'liblmx_db_trilogy.a': ('mysql/libtrilogy.a', 'trilogy_init'),
    'liblmx_pq.a': ('pg/liblmx_pq.a', 'PQconnectdb'),
    'liblmx_klib_posix.a': ('klib/liblmx_klib_posix.a', 'kopen'),
    'libpnetcdf.a': ('mpi/libpnetcdf.a', 'ncmpi_inq_libvers'),
}


def manifest(abi):
    expected = set((HERE.parent/'archives.txt').read_text().split())
    present = {archive.name for archive in abi.glob('*.a')}
    if len(expected) != 198 or expected - present - EXTRA.keys() or present - expected:
        raise ValueError(f'Unexpected NT ABI input: missing {expected-present}, extra {present-expected}')
    inventory = json.loads((abi/'inventory.json').read_text())
    if inventory['target'] != 'windows-nt4-x86' or {r['library'] for r in inventory['libraries']} != expected:
        raise ValueError('Check NT ABI inventory')
    return inventory


def install(abi, work):
    inventory = manifest(abi)
    content = json.loads((abi/'contents.json').read_text())
    rows = {row['library']: row for row in inventory['libraries']}
    for name, (source, probe) in EXTRA.items():
        path = work/source
        members = subprocess.check_output([AR, 't', path], text=True).splitlines()
        formats = subprocess.check_output([TARGET+'objdump','-f',path], text=True)
        if not members or formats.count('file format pe-i386') != len(members):
            raise ValueError(f'Not an i386 archive: {name}')
        symbols = subprocess.check_output([TARGET+'nm','-g','--defined-only',path], text=True)
        strong = set(re.findall(r'^[0-9a-f]+ [ABCDGIRST] (\S+)', symbols, flags=re.M))
        if '_'+probe not in strong:
            raise ValueError(f'{name} lacks {probe}')
        rows[name].clear()
        rows[name].update(library=name, members=len(members), strong=len(strong), path=name, missing=[])
    for name, (source, _) in EXTRA.items():
        shutil.copyfile(work/source, abi/name)
    checks = abi/'check'
    checks.mkdir(exist_ok=True)
    # This standalone client links PnetCDF before Full's support objects exist.
    # Use only the NT4 CRT conversions, without bringing in socket or UI code.
    crt = ROOT/'dev/k3-work/astra-web/x86/nt/full/compat.c'
    run(CC,*CFLAGS,'-static','-s','-I',work/'mpi',HERE/'test-pair.c',HERE/'tick.c',
        '-DLMX_NT4_NUMBERS_ONLY',crt,abi/'libpnetcdf.a',
        '-Wl,--major-os-version,4,--minor-os-version,0,--major-subsystem-version,4,'
        '--minor-subsystem-version,0,--no-insert-timestamp,--stack,67108864',
        '-o',checks/'test-pair.exe')
    inventory.update(built=len(rows), expected=len(rows))
    content.update(present=sorted(rows), missing=[], files=sorted(set(content['files'])|set(rows)|{'check/test-pair.exe'}))
    for name, record in [('inventory',inventory), ('contents', content)]:
        (abi/(name+'.json')).write_text(json.dumps(record, indent=2)+'\n')
    print(f"NT i386 static libraries: {len(rows)}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('abi', type=Path, help='directory containing the staged NT static archives')
    parser.add_argument('--work', type=Path, required=True, help='build directory outside the ABI tree')
    args = parser.parse_args()
    abi, work = args.abi.resolve(), args.work.resolve()
    manifest(abi)
    work.mkdir(parents=True, exist_ok=True)
    # PostgreSQL and Trilogy both compile against the staged 32-bit TLS headers.
    openssl(work)
    trilogy(work)
    postgresql(work)
    curl(work)
    klib(work)
    pnetcdf(work)
    install(abi, work)


if __name__ == '__main__':
    main()
