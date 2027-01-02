"""Build nine FreeDOS Full network archives. Supply a pinned local tarball with --openssl for offline builds."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
KIT = ROOT / 'third_party/lmx_c99_compact'
V = KIT / 'vendor'
DOS = ROOT / 'dev/k3-work/astra-web/x86/dos'
PREFIX = 'i586-pc-msdosdjgpp-'
CFLAGS = ['-std=gnu99', '-march=i386', '-Os']
MBED = ['-DMBEDTLS_USER_CONFIG_FILE="tls.h"', '-I', DOS / 'full/net', '-I', DOS / 'threads',
        '-I', V / 'mbedtls/include', '-I', V / 'mbedtls/library']
ARCHIVES = ('libcrypto.a', 'libssl.a', 'libssh2.a', 'libcurl.a', 'libmbedcrypto.a',
            'libmbedx509.a', 'libmbedtls.a', 'libcares.a', 'liblmx_db_hiredis.a')
JOBS = max(1, min(8, int(os.getenv('JOBS', '4'))))


def run(*args, **kwargs):
    subprocess.run(args, check=True, **kwargs)


def openssl(work, watt, tarball):
    # Use upstream's DJGPP platform and header generator, never the desktop
    # kit's LP64 headers. Like the Android port, pin to the registry.
    pin, = (p for p in json.loads((KIT / 'SOURCES.json').read_text())['components']
            if p['id'] == 'base:openssl')
    if pin['version'] != '3.5.10':
        raise ValueError('Review the DJGPP OpenSSL profile after updating the registry')
    dist = 'openssl-' + pin['version']
    if not tarball:
        tarball = work / (dist + '.tar.gz')
        run('curl', '-fsSL', '--retry', '2', '--max-time', '180', '--proto', '=https',
            '-o', tarball, pin['urls'][1])
    if sha256(tarball.read_bytes()).hexdigest() != pin['source_archives'][0]['sha256']:
        raise ValueError('OpenSSL source SHA256 mismatch')
    run('tar', '-xzf', tarball.resolve(), cwd=work)
    # The compiler flags become part of OpenSSL_version(). Keep host paths out.
    (work / 'watt').symlink_to(watt, target_is_directory=True)
    build = work / 'ssl-build'
    build.mkdir()
    env = dict(os.environ, SOURCE_DATE_EPOCH='1767225600')
    for key in ('CC', 'CXX', 'AR', 'RANLIB', 'CFLAGS', 'CXXFLAGS', 'CPPFLAGS', 'LDFLAGS', 'CROSS_COMPILE'):
        env.pop(key, None)
    run('perl', f'../{dist}/Configure', 'DJGPP', '--cross-compile-prefix=' + PREFIX,
        '--prefix=/dev/env/DJDIR', '--openssldir=/dev/env/DJDIR/etc/ssl', '-I../watt/inc',
        '-D_STRUCT_TIMESPEC', *CFLAGS, 'no-shared', 'no-threads', 'no-asm', 'no-apps', 'no-tests',
        'no-docs', 'no-module', 'no-engine', 'no-legacy', 'no-zlib', 'no-zstd', 'no-brotli',
        'no-dso', 'no-autoload-config', 'no-quic', 'no-async', cwd=build, env=env)
    for targets in (['build_generated'], ['libcrypto.a', 'libssl.a']):
        run('make', '-s', f'-j{JOBS}', 'ARFLAGS=qcD', 'RANLIB=' + PREFIX + 'ranlib -D',
            *targets, cwd=build, env=env)
    for name in ('libcrypto.a', 'libssl.a'):
        (build / name).rename(work / name)
    # Both upstream and generated public headers are needed by clients.
    for tree in (work / dist, build):
        shutil.copytree(tree / 'include/openssl', work / 'include/openssl',
                        ignore=shutil.ignore_patterns('*.in'), dirs_exist_ok=True)


def archive(work, watt, name, sources, *extra):
    objdir = work / (name + '-objects')
    objdir.mkdir()
    flags = [*CFLAGS, '-DNDEBUG', '-D_STRUCT_TIMESPEC', '-DLMX_DOS_FULL_THREADS=1',
             f'-ffile-prefix-map={ROOT}=.', f'-ffile-prefix-map={work}=.', '-I', watt / 'inc', *extra]

    def compile_one(pair):
        i, source = pair
        obj = objdir / f'{i:03}-{source.stem}.o'
        run(PREFIX + 'gcc', *flags, '-c', source, '-o', obj)
        return obj

    with ThreadPoolExecutor(max_workers=JOBS) as pool:
        objects = list(pool.map(compile_one, enumerate(sources)))
    run(PREFIX + 'ar', 'rcsD', work / name, *objects)


def mbedtls(work, watt):
    # Use exactly the same target configuration in all three libraries and
    # their consumers. NOISE.SYS is accessed through libsodium's DOS adapter.
    lib = V / 'mbedtls/library'
    listing = (lib / 'CMakeLists.txt').read_text()
    for part in ('crypto', 'x509', 'tls'):
        group = listing.split('set(src_' + part, 1)[1].split(')', 1)[0]
        sources = [lib / name for name in group.split()]
        if part == 'crypto':
            sources.append(DOS / 'full/net/random.c')
        archive(work, watt, f'libmbed{part}.a', sources, *MBED)


def cares(work, watt):
    # The supplied DOS profile expects getservbyport_r, absent on this
    # Watt-32 release. Use getservbyport in the single-threaded resolver.
    lib = V / 'cares/src/lib'
    inc = (lib / 'Makefile.inc').read_text().split('CSOURCES =', 1)[1].split('HHEADERS =', 1)[0]
    sources = [lib / p for p in re.findall(r'[\w./-]+\.c\b', inc)]
    if len(sources) != 91 or len(set(sources)) != len(sources):
        raise ValueError('Review c-ares source list')
    archive(work, watt, 'libcares.a', sources, '-DCARES_BUILDING_LIBRARY', '-DHAVE_CONFIG_H',
            '-DWATT32', '-I', lib, '-I', lib / 'include', '-I', V / 'cares/include', '-I', HERE,
            '-Werror=implicit-function-declaration')


def hiredis(work, watt):
    lib = V / 'hiredis'
    sources = [lib / p for p in 'alloc.c async.c hiredis.c net.c read.c sds.c sockcompat.c'.split()]
    # DJGPP descriptors and Watt-32 sockets have distinct close and
    # non-blocking APIs. hiredis uses these calls only for sockets.
    archive(work, watt, 'liblmx_db_hiredis.a', sources, '-D_DEFAULT_SOURCE=1',
            '-Dfcntl=fcntlsocket', '-Dclose=closesocket', '-DENOTSUP=EOPNOTSUPP',
            '-include', DOS / 'threads/pthread.h', '-I', DOS / 'threads', '-I', lib)


def transport(work, watt):
    # Use the collection's checked libssh2 view. Watt-32 has poll() and
    # fcntlsocket(), but no Unix-domain socket backend for ssh-agent.
    flags = [*MBED, '-DLIBSSH2_STATIC', '-DHAVE_CONFIG_H', '-I', V / 'zlib', '-I', V / 'libssh2/include']
    ssh = work / 'ssh'
    shutil.copytree(V / 'libssh2/src', ssh / 'src')
    run('cmake', f'-DKIT={KIT}', f'-DVIEW={ssh}', '-P', HERE / 'ssh.cmake')
    src = ssh / 'src'
    features = ('UNISTD_H NETINET_IN_H SYS_SELECT_H STRTOLL SNPRINTF GETTIMEOFDAY ARPA_INET_H '
                'SYS_SOCKET_H SYS_TIME_H SYS_UIO_H POLL POLL_H O_NONBLOCK INTTYPES_H '
                'SYS_IOCTL_H SELECT STDLIB_H')
    (src / 'libssh2_config.h').write_text(''.join(f'#define HAVE_{x} 1\n' for x in features.split()))
    inc = (src / 'Makefile.inc').read_text().split('CSOURCES =', 1)[1].split('\n\n', 1)[0]
    sources = [src / path for path in re.findall(r'[\w.-]+\.c\b', inc)]
    if len(sources) != 26 or len(set(sources)) != len(sources):
        raise ValueError('Review libssh2 source list')
    archive(work, watt, 'libssh2.a', sources, *flags, '-DLIBSSH2_MBEDTLS', '-DLIBSSH2_HAVE_ZLIB',
            '-Dfcntl=fcntlsocket', '-I', src)

    # Same DJGPP + Watt-32 socket profile as Commander. Enable the Full
    # protocols, including libssh2, and keep LDAP disabled as on desktop.
    config = (ROOT / 'lmx-dev/libraries/install/https/curl_config.h').read_text()
    config = config.replace('"POSIX"', '"FreeDOS"')
    config = re.sub(r'(SIZEOF_(?:LONG|OFF_T|TIME_T|SIZE_T)) 8', r'\1 4', config)
    config = re.sub(r'^#define HAVE_(?:FSEEKO|GMTIME_R|LOCALTIME_R|CLOCK_GETTIME_MONOTONIC|'
                    r'SIGACTION|SUSECONDS_T|GETADDRINFO_THREADSAFE|FCNTL) 1\n', '', config, flags=re.M)
    config = config.replace('HAVE_FCNTL_O_NONBLOCK', 'HAVE_IOCTLSOCKET_FIONBIO')
    config = re.sub(r'^#define CURL_DISABLE_(?!LDAPS? )\w+ 1\n', '', config, flags=re.M)
    config += '\n#define USE_WATT32 1\n#define CURL_DISABLE_SOCKETPAIR 1\n#define USE_LIBSSH2 1\n'
    (work / 'curl_config.h').write_text(config)
    lib = V / 'curl/lib'
    sources = [lib / p for p in re.findall(r'^\s*([\w./-]+\.c)\s*(?:\\|$)',
                                           (lib / 'Makefile.inc').read_text(), re.M)]
    if len(sources) < 160 or len(set(sources)) != len(sources):
        raise ValueError('Review libcurl source list')
    archive(work, watt, 'libcurl.a', sources, *flags, '-DCURL_STATICLIB', '-DBUILDING_LIBCURL',
            '-I', work, '-I', lib, '-I', V / 'curl/include')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    parser.add_argument('watt', type=Path)
    parser.add_argument('--openssl', type=Path)
    args = parser.parse_args()
    out, watt = args.out.resolve(), args.watt.resolve()
    if not (watt / 'lib/libwatt.a').is_file() or not (watt / 'inc/sys/djgpp.err').is_file():
        parser.error('Prepare Watt-32 with dos/full/watt.sh first')
    out.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=out) as temp:
        work = Path(temp)
        hiredis(work, watt)
        cares(work, watt)
        mbedtls(work, watt)
        transport(work, watt)
        openssl(work, watt, args.openssl)
        shutil.copytree(work / 'include', out / 'include', dirs_exist_ok=True)
        for name in ARCHIVES:
            (work / name).replace(out / name)


if __name__ == '__main__':
    main()
