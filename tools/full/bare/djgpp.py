"""Target-specific translation options for the DJGPP 2.05 C library."""
from pathlib import Path
import os
import re
import shutil

ROOT = Path(__file__).resolve().parents[3]
DOS = ROOT / 'dev/k3-work/astra-web/x86/dos'
VENDOR = ROOT / 'third_party/lmx_c99_compact/vendor'
PORT = ROOT / 'tools/full/dos'
WEBP = {'libwebp.a', 'libwebpmux.a', 'libsharpyuv.a'}
NETWORK = {'libcares.a', 'libevent_core.a', 'libevent_extra.a', 'libevent_pthreads.a', 'liblmx_isocline.a', 'liblmx_cute_net.a',
           'liblmx_db_hiredis.a', 'liblmx_db_trilogy.a', 'liblmx_sys_dyad.a',
           'liblmx_sys_enet.a', 'liblmx_klib_posix.a', 'liblmx_klib.a', 'libmongoc2.a'}


def rewrite(source, target, pattern, replacement):
    text, count = re.subn(pattern, replacement, source.read_text(), flags=re.M)
    if not count:
        raise ValueError(f'{source}: unexpected vendor source for DJGPP adaptation')
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text)


def configure(name, work, build):
    """Create private configuration headers. Do not modify upstream or native inputs."""
    inc = work / 'include'
    ext = build / 'collection/extensions'
    flags = ['-include', str(PORT/'support/math_dos.h')]
    if name in NETWORK or name in {
            'liblmx_xlsxio_write.a', 'liblmx_xlsxio_read.a', 'liblmx_quiet.a', 'libbson2.a',
            'liblmx_liquid_dsp.a', 'liblmx_minmea.a', 'liblmx_sobol.a', 'liblmx_kann.a',
            'liblmx_media_miniaudio.a', 'liblmx_arc_zstd.a', 'libtiff.a'}:
        flags.extend(['-DLMX_DOS_FULL_THREADS=1', '-I'+str(DOS/'threads')])
    if name in NETWORK and os.getenv('LMX_DOS_WATT'):
        flags.extend(['-DWATT32_NO_OLDIES', '-D_STRUCT_TIMESPEC', '-I' + str(Path(os.environ['LMX_DOS_WATT']).resolve()/'inc')])
    if name in ('liblmx_minizip.a','liblmx_xlsxio_write.a','liblmx_xlsxio_read.a'):
        flags.append('-DUSE_FILE32API')
    if name in ('liblmx_db_trilogy.a', 'libmongoc2.a') and os.getenv('LMX_DOS_OPENSSL'):
        flags.append('-I'+str(Path(os.environ['LMX_DOS_OPENSSL']).resolve()/'include'))
    if name == 'liblmx_xls.a':
        shutil.copytree(VENDOR/'libxls/include/libxls',inc/'libxls',dirs_exist_ok=True)
        header = inc/'libxls/locale.h'
        rewrite(header,header,r'typedef locale_t xls_locale_t;', 'typedef struct xls_dos_locale *xls_locale_t;')
    if name in ('liblmx_quiet.a', 'liblmx_klib.a'):
        flags.extend(['-include',str(DOS/'threads/pthread.h')])
    if name == 'liblmx_liquid_dsp.a':
        flags.extend(['-include',str(DOS/'threads/cute.h')])
    if name == 'liblmx_cute_net.a':
        flags.append('-DCUTE_NET_NO_IPV6')
    if name.startswith('libevent_'):
        src = ext/'network_extra/event/include/event2/event-config.h'
        (inc/'sys').mkdir(parents=True,exist_ok=True)
        shutil.copyfile(ext/'network_extra/generated/libevent/compat/sys/queue.h',inc/'sys/queue.h')
        text = src.read_text()
        skip = ('ACCEPT4 ARC4RANDOM ARC4RANDOM_BUF GETRANDOM EPOLL EPOLL_CREATE1 EPOLL_CTL '
                'EVENTFD GETIFADDRS GETHOSTBYNAME_R GETHOSTBYNAME_R_6_ARG IFADDRS_H '
                'DLFCN_H SETRLIMIT SENDFILE SPLICE TIMERFD_CREATE SYS_EPOLL_H SYS_EVENTFD_H '
                'SYS_MMAN_H SYS_RANDOM_H SYS_SENDFILE_H SYS_TIMERFD_H MMAP PIPE2 '
                'SYS_RESOURCE_H SYS_QUEUE_H STRUCT_SOCKADDR_UN TAILQFOREACH FD_MASK '
                'STRUCT_IN6_ADDR_S6_ADDR16 STRUCT_IN6_ADDR_S6_ADDR32 '
                'SYS_UN_H SETFD VASPRINTF SIGACTION TIMERADD TIMERCLEAR TIMERCMP TIMERISSET').split()
        text = re.sub(r'^#define EVENT__HAVE_(?:' + '|'.join(skip) + r')\b.*$', '', text, flags=re.M)
        text = re.sub(r'^(#define EVENT__SIZEOF_(?:LONG|OFF_T|SSIZE_T|PTHREAD_T|SIZE_T|VOID_P) )8$', r'\g<1>4', text, flags=re.M)
        dst = inc/'event2/event-config.h'
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(text)
        flags.extend(['-include',str(DOS/'threads/pthread.h')])
    if name == 'libtiff.a':
        tif = ext/'knowledge_extra/tiff/libtiff'
        rewrite(tif/'tif_config.h', inc/'tif_config.h', r'^#define HAVE_MMAP 1$', '')
        rewrite(inc/'tif_config.h', inc/'tif_config.h', r'^#define SIZEOF_SIZE_T 8$', '#define SIZEOF_SIZE_T 4')
        rewrite(tif/'tiffconf.h', inc/'tiffconf.h', r'^#define TIFF_SSIZE_T int64_t$', '#define TIFF_SSIZE_T int32_t')
    if name in WEBP:
        rewrite(ext/'media/webp/src/webp/config.h', inc/'src/webp/config.h',
                r'^#define WEBP_(USE_THREAD|HAVE_GL) .*$', '')
    elif name == 'libexpat.a':
        rewrite(ext/'xlsxio/expat/expat_config.h', inc/'expat_config.h',
                r'^#define HAVE_(?:ARC4RANDOM(?:_BUF)?|DLFCN_H|GETRANDOM|SYSCALL_GETRANDOM|MMAP)\b.*$', '')
        flags.extend(['-include',str(DOS/'full/libs/entropy.h')])
    elif name == 'libjansson.a':
        rewrite(ext/'acoustic/jansson/private_include/jansson_private_config.h',
                inc/'jansson_private_config.h',
                r'^#define HAVE_(?:ENDIAN_H|SCHED_H|SCHED_YIELD|SYNC_BUILTINS|ATOMIC_BUILTINS)\b.*$', '')
    elif name == 'liblmx_stc.a':
        flags.append('-Dsuseconds_t=long')
        # _Token is int32_t, which is long (not int) on DJGPP.
        tree = inc/'stc'
        shutil.copytree(VENDOR/'stc/include/stc',tree,dirs_exist_ok=True)
        header = tree/'priv/cregex_prv.c'
        rewrite(header, header, r'^static int  _bldcclass\(', 'static _Token _bldcclass(')
    elif name == 'liblmx_klib.a':
        rewrite(VENDOR/'klib/kbarena.h',inc/'kbarena.h',
                r'\bunsigned (?=blen|len|aln)', 'unsigned long ')
    elif name == 'liblmx_arc_zstd.a':
        flags.append('-UZSTD_MULTITHREAD')
    elif name == 'liblmx_kann.a':
        flags.append('-UHAVE_PTHREAD')
    elif name == 'liblmx_documents_ezxml.a':
        flags.append('-DEZXML_NOMMAP')
    elif name == 'liblmx_media_miniaudio.a':
        flags.extend(['-DMA_NO_DEVICE_IO', '-DMA_NO_RUNTIME_LINKING'])
    elif name == 'libh3.a':
        flags.extend(['-DH3_SKIP_FLT_EVAL_METHOD_CHECK', '-ffloat-store'])
    elif name in ('liblmx_minmea.a','liblmx_liquid_dsp.a'):
        flags.extend(['-include',str(DOS/'threads/pthread.h')])
    elif name == 'liblmx_isocline.a':
        flags.extend(['-DS_IFSOCK=0xc000','-DS_ISVTX=0'])
    elif name in ('libbson2.a','libmongoc2.a'):
        if name == 'libmongoc2.a':
            config = ext/'databases/mongo-c-driver-build/src/libmongoc/src/mongoc/mongoc-config.h'
            rewrite(config,inc/'mongoc/mongoc-config.h',r'^(#define MONGOC_(?:HAVE_RES_[A-Z]+|ENABLE_SRV)) 1$',r'\1 0')
        flags.extend(['-Dsuseconds_t=long', '-include',str(DOS/'threads/pthread.h')])
    elif name == 'liblmx_sljit.a':
        # The DJGPP DPMI process has a flat address space.
        flags.extend(['-DSLJIT_EXECUTABLE_ALLOCATOR=0', '-DSLJIT_UTIL_SIMPLE_STACK_ALLOCATION=1',
                      '-DSLJIT_MALLOC_EXEC(size,data)=malloc(size)',
                      '-DSLJIT_FREE_EXEC(ptr,data)=free(ptr)'])
    if name in ('liblmx_liquid_dsp.a','liblmx_quiet.a','liblmx_storage_qcbor.a'):
        flags.append('-I'+str(PORT/'include'))
    return ['-I'+str(inc), *flags]


def adapt(source, work):
    name = work.name
    target = work/'sources'/source.name
    if name == 'liblmx_liquid_dsp.a' and source == VENDOR/'liquid_dsp/src/utility/src/memory.c':
        rewrite(source, target, r'posix_memalign\(&ptr, _alignment, _size\);',
                'ptr = lmx_dos_aligned_alloc(_alignment, _size);')
        rewrite(target, target, r'^    free\(_p\);', '    lmx_dos_aligned_free(_p);')
        return target
    if name == 'liblmx_xlsxio_write.a' and source.name == 'write.c':
        if '#include "xlsxio_write.c"' not in source.read_text():
            raise ValueError('Review the XLSXIO adapter')
        source = VENDOR/'xlsxio/lib/xlsxio_write.c'
        # A DJGPP pipe is a temporary file. Its reader sees EOF until the
        # writer has finished. Use one seekable stream and feed the existing
        # miniZip producer synchronously after flushing the last row.
        rewrite(source, target, r'    //create pipe[\s\S]*?    //write initial worksheet data',
                """    handle->pipe_read = handle->pipe_write = tmpfile();
    if (!handle->pipe_write) {
      zipClose(handle->zip, NULL);
      unlink(handle->filename);
      free(handle->filename);
      free(handle->sheetname);
      free(handle);
      return NULL;
    }
    //write initial worksheet data""")
        rewrite(target, target, r'    //close pipe[\s\S]*?  //clean up',
                """  }
  int failed = ferror(handle->pipe_write) || fflush(handle->pipe_write)
      || fseek(handle->pipe_write, 0, SEEK_SET);
  if (!failed) thread_proc(handle);
  //clean up""")
        rewrite(target, target, r'  free\(handle\);\n  return 0;','  free(handle);\n  return failed ? -1 : 0;')
        return target
    if name == 'libmongoc2.a' and source.name == 'mongoc-counters.c':
        rewrite(source,target,r'^#include <sys/shm.h>$','')
        return target
    if name == 'liblmx_db_trilogy.a' and source.name == 'protocol.c':
        rewrite(source,target,r'^static size_t min\(', '#undef min\nstatic size_t min(')
        return target
    if name == 'libbson2.a' and source.name == 'error.c':
        rewrite(source,target, r'^#elif defined\(_AIX\)$',
                '#elif defined(__DJGPP__)\n   if (!strerror_r(err_code, buf, buflen)) ret = buf;\n#elif defined(_AIX)')
        return target
    if name == 'liblmx_xls.a':
        if source.name == 'locale.c':
            return PORT/'xls_locale.c'
        target.parent.mkdir(exist_ok=True)
        shutil.copyfile(source,target)
        return target
    if name == 'libevent_core.a' and source.name == 'evutil.c':
        rewrite(source, target, 'return socketpair\\(family, type, protocol, fd\\);',
                'return evutil_ersatz_socketpair_(family, type, protocol, fd);')
        return target
    if name == 'liblmx_extras_whereami.a':
        return PORT/'whereami.c'
    if name == 'liblmx_arc_lzma_sdk.a' and source.name == '7zCrc.c':
        rewrite(source, target, r'MY_ALIGN\(64\)', 'MY_ALIGN(16)')
    elif name == 'liblmx_xxhash_modern.a' and source.name == 'xxhash.c':
        rewrite(source.with_suffix('.h'),target.with_suffix('.h'),r'XXH_ALIGN\(64\)', 'XXH_ALIGN(16)')
        shutil.copyfile(source,target)
    elif name == 'liblmx_klib.a' and source.name == 'kbarena.c':
        target.parent.mkdir(exist_ok=True)
        shutil.copyfile(source,target)
    elif name == 'liblmx_stc.a' and source.name == 'cregex.c':
        rewrite(source,target,r'\.\./include/stc/', 'stc/')
    else:
        return source
    return target


def external(work):
    """Only these target recipes can supply objects outside the CMake graph."""
    groups = {
        'apr': 'libxml2 libapr-1 libaprutil-1',
        'data': 'liblmx_sqlite3 libsodium',
        'mpi': 'libpnetcdf',
        'netlib': ('libcrypto libssl libcurl libssh2 libmbedcrypto libmbedtls '
                   'libmbedx509 libcares liblmx_db_hiredis'),
        'pg': 'liblmx_pq',
        'science': 'libhdf5 libhdf5_hl liblmx_matio libnetcdf',
        'thrlib': ('liblmx_sys_tinycthread liblmx_klib_threads liblmx_cute_sync '
                   'liblmx_bundle_gb libSDL3 liblmx_graphics_sokol'),
    }
    return {stem+'.a': work/group/(stem+'.a') for group, stems in groups.items()
            for stem in stems.split()}


def install(out, names, compiled, symbols):
    import subprocess
    import sys
    sys.path.insert(0, str(PORT.parent))
    from verify_freedos import object_count, SERVICES
    work = out.parent
    if {r['archive'] for r in compiled if r['status'] == 'archive_verified'} != {'libz.a','libexpat.a'}:
        raise ValueError(f'Cannot build APR without Expat and zlib: {compiled}')
    objects = out/'objects'
    subprocess.run(['sh', PORT/'apr/build.sh', work/'apr', work/'watt',
                    objects/'libz.a/libz.a', objects/'libexpat.a/libexpat.a',
                    work/'data/libsodium.a'], check=True)
    archives = external(work)
    if not archives.keys() <= set(names):
        raise ValueError('Unknown DJGPP archive')
    support = [work/'watt/lib/libwatt.a',work/'thrlib/libpthread.a',work/'support/libsupport.a']
    if {p.name for p in support} != SERVICES or SERVICES & set(names):
        raise ValueError('Unexpected runtime archives')
    rows = []
    for src in [*archives.values(), *support]:
        dest = objects/src.name/src.name
        dest.parent.mkdir(parents=True, exist_ok=True)
        count = object_count(src.name,src.read_bytes())
        with (out/(src.name+'.log')).open('w') as log:
            strong = symbols([src],log)
        if not strong:
            raise ValueError(f'No global definitions in {src}')
        shutil.copyfile(src,dest)
        if src.name in archives:
            rows.append(dict(archive=src.name,units=count,compiled=count,strong=len(strong),
                             status='archive_verified',reason=''))
    return rows
