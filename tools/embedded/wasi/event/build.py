"""Build the in-memory and URI portions of libevent, plus its POSIX lock backend."""
from pathlib import Path
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[3] / 'third_party/lmx_c99_compact/vendor/libevent'
ZIG = os.environ.get('ZIG', 'zig')
ARCHIVES = {
    'libevent_core.a': 'evbuffer and deferred evbuffer callbacks',
    'libevent_extra.a': 'evhttp_uri_parse, URI component accessors and free',
    'libevent_pthreads.a': 'evthread POSIX lock callbacks for nonrecursive wasm32 mutexes',
}


def configure(work):
    header = work / 'event2/event-config.h'
    header.parent.mkdir()
    features = ('SYS_TYPES_H STDINT_H INTTYPES_H STDLIB_H STDARG_H SYS_SOCKET_H '
                'NETINET_IN_H ARPA_INET_H SYS_TIME_H UNISTD_H FCNTL_H SYS_STAT_H '
                'STDDEF_H SYS_UIO_H STRUCT_IN6_ADDR SA_FAMILY_T STRUCT_SOCKADDR_IN6 STRUCT_SOCKADDR_STORAGE '
                'STRUCT_SOCKADDR_STORAGE_SS_FAMILY STRLCPY GETTIMEOFDAY PTHREADS '
                'UINT8_T UINT16_T UINT32_T UINT64_T UINTPTR_T ERRNO_H').split()
    sizes = {name: 4 for name in 'INT LONG SIZE_T SSIZE_T VOID_P PTHREAD_T SOCKLEN_T'.split()}
    sizes.update(SHORT=2, LONG_LONG=8, OFF_T=8)
    header.write_text(
        '#pragma once\n#define EVENT__DISABLE_MM_REPLACEMENT 1\n#define EVENT__DISABLE_DEBUG_MODE 1\n'
        + ''.join(f'#define EVENT__HAVE_{key} 1\n' for key in features)
        + ''.join(f'#define EVENT__SIZEOF_{key} {size}\n' for key, size in sizes.items()))
    (work / 'evconfig-private.h').write_text('#define _GNU_SOURCE 1\n')


def prepare(work):
    # Buffer callbacks run on one owner thread. Socket bufferevents are
    # outside this in-memory port, and cannot own a deferred buffer.
    buf = (SRC / 'buffer.c').read_text()
    guard = 'buffer->cb_queue = base;'
    if buf.count(guard) != 1:
        raise ValueError('Review evbuffer callback ownership')
    buf = buf.replace(guard, """if (!base || buffer->parent || buffer->deferred_cbs)
            return -1;
        buffer->cb_queue = base;""")
    # Once a standalone buffer uses deferred dispatch it cannot attach to a
    # socket bufferevent. No bufferevent producer exists in this build.
    buf = buf.replace('buf->parent = bev;', 'if (!buf->deferred_cbs) buf->parent = bev;')
    for fragment in ('if (buffer->parent)\n\t\t\t\tbufferevent_incref_(buffer->parent);',
                     'if (parent)\n\t\tbufferevent_decref_(parent);'):
        if buf.count(fragment) != 1:
            raise ValueError('Review deferred buffer parent lifetime')
        buf = buf.replace(fragment, '')
    events = (SRC / 'event.c').read_text()
    start = events.index('void\nevent_deferred_cb_init_(')
    buf += '\n' + events[start:events.index('\n}', start) + 2] + '\n'
    buf += (HERE / 'queue.c').read_text()
    util = (SRC / 'evutil.c').read_text()
    start = util.index('int\nevutil_vsnprintf(')
    buf += '\n' + util[start:util.index('\n}', start) + 2] + '\n'
    (work / 'core.c').write_text('#define EVENT__DISABLE_THREAD_SUPPORT 1\n' + buf)

    # The upstream URI parser lives in the same unit as the HTTP server.
    http = (SRC / 'http.c').read_text()
    chars = http[http.index('static const char uri_chars['):http.index('/*\n * Helper functions to encode/decode')]
    parser = http[http.index('struct evhttp_uri {'):http.index('char *\nevhttp_uri_join(')]
    getters = http[http.index('const char *\nevhttp_uri_get_scheme('):http.index('#define URI_SET_STR_')]
    (work / 'extra.c').write_text((HERE / 'uri.h').read_text() + chars + parser + getters)

    # Extract just the non-recursive lock callbacks, without exporting any
    # unsupported thread, condition variable or event-loop entry points.
    backend = (SRC / 'evthread_pthread.c').read_text()
    locks = backend[:backend.index('static unsigned long\nevthread_posix_get_id(')]
    (work / 'pthreads.c').write_text(locks + (HERE / 'locks.c').read_text())


def build(abi, work):
    out = abi / 'event'
    out.mkdir(parents=True, exist_ok=True)
    configure(work)
    prepare(work)
    cc = [ZIG, 'cc', '-target', 'wasm32-wasi', '-std=gnu11', '-Oz', '-matomics', '-mbulk-memory',
          '-pthread', '-fno-lto', '-fno-stack-protector', '-D_WASI_EMULATED_SIGNAL',
          '-I', work, '-I', SRC, '-I', SRC / 'include', '-I', SRC / 'compat',
          f'-ffile-prefix-map={work}=.', f'-ffile-prefix-map={SRC}=libevent']
    archives = []
    for name in ARCHIVES:
        key = Path(name).stem.removeprefix('libevent_')
        obj = work / (key + '.o')
        subprocess.run([*cc, '-c', work / (key + '.c'), '-o', obj], check=True)
        archives.append(work / name)
        parts = [obj]
        if key == 'core':
            errors = work / 'errors.o'
            subprocess.run([*cc, '-c', HERE / 'errors.c', '-o', errors], check=True)
            parts.append(errors)
        subprocess.run([ZIG, 'ar', 'rcs', archives[-1], *parts], check=True)
        shutil.copyfile(archives[-1], abi / name)
    exports = ['malloc', 'free', 'evbuffer_new', 'evbuffer_free', 'evbuffer_get_length',
               'evbuffer_add', 'evbuffer_remove', 'evhttp_uri_parse', 'evhttp_uri_free',
               'last_warning', 'lock_new', 'lock_free', 'lock_enter', 'lock_try', 'lock_leave',
               '__stack_pointer', 'stack_top']
    exports += ['evhttp_uri_get_' + s for s in 'scheme host port path query fragment userinfo'.split()]
    import runpy
    symbols = runpy.run_path(str(HERE.parent/'build.py'))['symbols']
    for a in archives:
        exports.extend(sorted(symbols(a)))
    exports = sorted(set(exports) | {'lmx_deferred_check'})
    module = out / 'event.wasm'
    subprocess.run([*cc, '-mexec-model=reactor', '-Wl,--import-memory,--export-memory,--shared-memory',
                    '-Wl,--stack,2097152,--initial-memory=8388608,--max-memory=67108864',
                    *['-Wl,--export=' + name for name in exports], HERE / 'queue_check.c', *archives,
                    '-lwasi-emulated-signal', '-o', module], check=True)
    doc = dict(archives=ARCHIVES, sha256=hashlib.sha256(module.read_bytes()).hexdigest())
    (out / 'event.json').write_text(json.dumps(doc, indent=2) + '\n')
    for file in HERE.glob('*.mjs'):
        shutil.copyfile(file, out / file.name)
    shutil.copyfile(SRC / 'LICENSE', out / 'Libevent-LICENSE.txt')


if __name__ == '__main__':
    with tempfile.TemporaryDirectory(prefix='lmx-event-') as temp:
        build(Path(sys.argv[1]).resolve(), Path(temp))
