"""Build serial scientific format libraries as a separate WASI reactor."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
VENDOR = HERE.parents[3] / 'third_party/lmx_c99_compact/vendor'
ZIG = os.environ.get('ZIG', 'zig')
CC = [ZIG, 'cc', '-target', 'wasm32-wasi', '-Oz', '-std=gnu11', '-DNDEBUG',
      '-fno-lto', '-fno-strict-aliasing', '-mexception-handling', '-mllvm', '-wasm-enable-sjlj',
      '-D_WASI_EMULATED_SIGNAL', '-D_WASI_EMULATED_MMAN', '-D_WASI_EMULATED_PROCESS_CLOCKS',
      '-D_GNU_SOURCE', '-I', VENDOR/'zlib']
SIZES = dict(BOOL=1, CHAR=1, SHORT=2, INT=4, UNSIGNED=4, LONG=4, LONG_LONG=8, FLOAT=4,
             DOUBLE=8, LONG_DOUBLE=16, SIZE_T=4, SSIZE_T=4, TIME_T=8, OFF_T=8, VOID_P=4, PTRDIFF_T=4)
INTS = {f'{u}int{b}_t': b//8 for b in (8,16,32,64) for u in ('', 'u')}


def defines(values):
    return ''.join(f'#define {key} {value}\n' for key, value in values.items())


def have(words, prefix='HAVE_'):
    return defines({prefix+word:1 for word in words.split()})


def sizes(values, prefix='SIZEOF_'):
    return defines({prefix+key:value for key,value in values.items()})


def headers(work):
    fast = {name.upper().replace('INT', word): n for name,n in INTS.items()
            for word in ('INT', 'INT_FAST', 'INT_LEAST')}
    hdf5 = """#pragma once
#define H5_PACKAGE "hdf5"
#define H5_PACKAGE_STRING "HDF5 2.3.0"
#define H5_PACKAGE_VERSION "2.3.0"
#define H5_VERSION "2.3.0"
#define H5_PACKAGE_BUGREPORT "help@hdfgroup.org"
#define H5_DEFAULT_PLUGINDIR ""
#define H5_INCLUDE_HL 1
#define H5_SIZEOF__FLOAT16 0
#define H5_WANT_DATA_ACCURACY 1
#define H5_WANT_DCONV_EXCEPTION 1
"""
    hdf5 += have("""ATTRIBUTE CLOCK_GETTIME DIRENT_H FILTER_DEFLATE FSEEKO GETTIMEOFDAY
        LIBM PREADWRITE TM_GMTOFF STDINT_H STDBOOL_H SYS_STAT_H SYS_TIME_H UNISTD_H ZLIB_H""",'H5_HAVE_')
    (work/'H5pubconf.h').write_text(hdf5+sizes({**SIZES, **fast}, 'H5_SIZEOF_'))
    shutil.copyfile(VENDOR/'hdf5/src/H5build_settings.off.c.in', work/'H5build_settings.c')
    matio = (VENDOR/'matio/cmake/matio_pubconf.cmake.in').read_text()
    for var,val in {'MAJOR':'1', 'MINOR':'6', 'PATCH':'0'}.items():
        matio = matio.replace('@matio_VERSION_'+var+'@',val)
    matio = matio.replace('@matio_VERSION@','1.6.0')
    matio = matio.replace('#cmakedefine MAT_FT_DEFAULT @MAT_FT_DEFAULT@','#define MAT_FT_DEFAULT MAT_FT_MAT5')
    matio = re.sub(r'#cmakedefine01 (MATIO_HAVE_\w+)', r'#define \1 1', matio)
    for name in INTS:
        matio = matio.replace(f'#cmakedefine _mat_{name} @_mat_{name}@',f'#define _mat_{name} {name}')
    (work/'matio_pubconf.h').write_text(matio)
    (work/'matioConfig.h').write_text("""#define MATIO_PLATFORM "wasm32-wasi"
#define PSNIP_SAFE_NO_FIXED 1
#define STDC_HEADERS 1
#define MAT73 1
""" + sizes(SIZES) + have('''FSEEKO FTELLO FLOAT_H HDF5 INTMAX_T INTTYPES_H LIBM LONG_DOUBLE LONG_LONG_INT
    PTRDIFF_T SNPRINTF STDARG_H STDDEF_H STDINT_H STDLIB_H STRINGS_H STRING_H SYS_STAT_H SYS_TYPES_H
    UINTMAX_T UINTPTR_T UNISTD_H UNSIGNED_LONG_LONG_INT VA_COPY VSNPRINTF STRCASECMP ZLIB''') +
        defines({'HAVE_MAT_'+key.upper():1 for key in INTS}))
    nc = (VENDOR/'netcdf/include/netcdf_meta.h.in').read_text()
    options = dict(netCDF_VERSION_MAJOR=4, netCDF_VERSION_MINOR=10, netCDF_VERSION_PATCH=1,
                   NC_VERSION_NOTE='', NC_VERSION='4.10.1', NC_DISPATCH_VERSION=5, NC_HAS_DISKLESS=1,
                   NC_HAS_CDF5=1, NC_HAS_HDF5=1)
    (work/'netcdf_dispatch.h').write_text((VENDOR/'netcdf/include/netcdf_dispatch.h.in').read_text().replace('@NC_DISPATCH_VERSION@','5'))
    (work/'netcdf_meta.h').write_text(re.sub(r'@(\w+)@',lambda m:str(options.get(m[1],0)),nc))
    (work/'config.h').write_text("""#pragma once
#define VERSION "4.10.1"
#define PACKAGE_VERSION "4.10.1"
#define PACKAGE_NAME "netCDF"
#define NETCDF_ENABLE_CDF5 1
#define USE_DISKLESS 1
#define USE_HDF5 1
#define USE_NETCDF4 1
#define NETCDF_ENABLE_HDF5 1
#define NC_DISPATCH_VERSION 5
#define STDC_HEADERS 1
#define NETCDF_PLUGIN_SEARCH_PATH ""
#define _S_IREAD 0400
#define _S_IWRITE 0200
#define DEFAULT_CHUNK_SIZE 4194304
#define DEFAULT_CHUNKS_IN_CACHE 10
#define DEFAULT_CHUNK_CACHE_SIZE 16777216
#define DEFAULT_CHUNK_CACHE_PREEMPTION 0.75
#define CHUNK_CACHE_NELEMS 1009
#define CHUNK_CACHE_PREEMPTION 0.75
#define CHUNK_CACHE_SIZE 16777216
""" + sizes(dict(SIZES, ULONGLONG=8, LONGLONG=8, UCHAR=1, VOIDSTAR=4, VOIDP=4,
                UINT=4, UNSIGNED_INT=4, UNSIGNED_LONG_LONG=8, UNSIGNED_SHORT_INT=2, USHORT=2))
        + have('''STDINT_H STDLIB_H INTTYPES_H STDIO_H SYS_STAT_H TIME_H SYS_TIME_H SYS_TYPES_H
        UNISTD_H FCNTL_H STRINGS_H STRING_H STRDUP SNPRINTF STRCASECMP STRTOLL STRTOULL
        STDBOOL_H SSIZE_T MODE_T MEMMOVE PTRDIFF_T UINTPTR_T UINT64_T GETTIMEOFDAY FLOAT_H DIRENT_H STDDEF_H'''))


def groups(work):
    h = VENDOR/'hdf5/src'
    # No dlopen and no time zone switching in WASI. HDF5's static filters
    # remain enabled. Unavailable plugins follow HDF5's normal not-found path.
    def adapt(path, changes):
        text = path.read_text()
        for key, replacement in changes:
            if text.count(key) != 1:
                raise ValueError(f'Unexpected source in {path.name}: {key}')
            text = text.replace(key, replacement)
        (work/path.name).write_text(text)
    adapt(h/'H5PLpkg.h', [('dlopen(S, RTLD_LAZY | RTLD_LOCAL)', 'NULL'),
                         ('dlsym(H, N)', 'NULL'), ('dlclose(H)', '((void)(H))'),
                         ('HERROR(H5E_PLUGIN, H5E_CANTGET, "can\'t dlopen:%s", dlerror())', '((void)0)')])
    for unit in ('H5PLint.c','H5PLplugin_cache.c'):
        shutil.copyfile(h/unit, work/unit)
    adapt(h/'H5system.c', [('        tzset();','        /* WASI uses UTC. */')])
    def staged(path):
        return work/path.name if (work/path.name).is_file() else path
    hl = VENDOR/'hdf5/hl/src'
    m = VENDOR/'matio/src'
    n = VENDOR/'netcdf'
    common = ['-I',work]
    hflags = common + ['-I',h,'-I',h/'H5FDsubfiling','-I',hl]
    adapt(m/'mat.c', [('if ( NULL != mkdtemp(dir_buf) )', 'if ( 0 == mkdir(dir_buf, 0700) )'),
                      ('#include "matio_private.h"', '#include "matio_private.h"\n#include <sys/stat.h>')])
    adapt(n/'libdispatch/derror.c', [('" of "__DATE__" "__TIME__" $"', '" for wasm32-wasi"')])
    ncflags = hflags + ['-I', n/'libsrc4', '-I', n/'libhdf5', '-I', n/'include',
                        '-I', n/'libsrc', '-I', n/'libdispatch', '-DHAVE_CONFIG_H', '-include', 'ncconfigure.h']
    nc3 = 'v1hpg putget attr nc3dispatch nc3internal var dim ncx lookup3 ncio memio posixio'.split()
    dispatch = (n/'libdispatch/CMakeLists.txt').read_text().split('if(BUILD_V2)')[0]
    units = re.findall(r'\b(\w+\.c)\b', re.sub(r'#.*','',dispatch))
    # Three HDF5 registry tables reference these class descriptors.
    classes = {'H5EAtest', 'H5FAtest', 'H5B2test'}
    base = [staged(s) for s in h.glob('*.c') if not s.name.endswith('test.c') or s.stem in classes]
    native = [staged(n/'libdispatch'/s) for s in set(units)] + [n/'libsrc'/(s+'.c') for s in nc3]
    native += [p for p in (n/'libhdf5').glob('*.c') if p.name != 'H5FDhttp.c']
    native += [p for p in (n/'libsrc4').glob('*.c') if p.name != 'nc4filters.c']
    return {
        'libhdf5.a': (base + [work/'H5build_settings.c'], hflags),
        'libhdf5_hl.a': (list(hl.glob('*.c')), hflags),
        'liblmx_matio.a': ([staged(s) for s in m.glob('*.c')] + [VENDOR/'matio/snprintf/snprintf.c'],
                           hflags + ['-I', m]),
        'libnetcdf.a': (native + [n/'liblib/nc_initialize.c'], ncflags)
    }


def build(abi, work):
    zlib = abi/'libz.a'
    if not zlib.is_file():
        raise ValueError('Missing WASI libz.a in staged ABI')
    headers(work)
    parts = groups(work)
    cc = [*CC, f'-ffile-prefix-map={VENDOR}=vendor', f'-ffile-prefix-map={work}=config',
          f'-ffile-prefix-map={HERE}=science']
    env = dict(os.environ, SOURCE_DATE_EPOCH='946684800')
    symbols = runpy.run_path(str(HERE.parent/'build.py'))['symbols']
    exports = {'malloc', 'free', 'lmx_hdf5', 'lmx_mat', 'lmx_netcdf'}
    inventory = {}
    with ThreadPoolExecutor(max_workers=min(4, os.cpu_count() or 1)) as pool:
        for name, (units, flags) in parts.items():
            folder = work/name[:-2]
            folder.mkdir()

            def compile_unit(path):
                obj = folder/(path.stem+'.o')
                subprocess.run([*cc, *flags, '-c', path, '-o', obj], env=env, check=True)
                return obj

            if len({p.stem for p in units}) != len(units):
                raise ValueError('Duplicate unit in ' + name)
            objects = list(pool.map(compile_unit, sorted(units, key=lambda p: p.name)))
            subprocess.run([ZIG, 'ar', 'rcs', work/name, *objects], check=True)
            public = symbols(work/name)
            shutil.copyfile(work/name, abi/name)
            inventory[name] = len(public)
            exports.update(public)
            print('WASI science:', name, len(public), 'symbols', flush=True)
    rsp = work/'exports.rsp'
    rsp.write_text(''.join(f'-Wl,--export={s}\n' for s in sorted(exports)))
    image = work/'science.wasm'
    subprocess.run([*cc, *parts['liblmx_matio.a'][1], '-I', VENDOR/'netcdf/include',
                    '-mexec-model=reactor', '-Wl,--stack,2097152', '-Wl,--export-table', '-Wl,--growable-table',
                    '@'+str(rsp), HERE/'vector.c', *(work/n for n in parts), zlib, '-lm', '-lc', '-lsetjmp',
                    '-lwasi-emulated-mman', '-lwasi-emulated-signal', '-lwasi-emulated-process-clocks',
                    '-o', image], env=env, check=True)
    info = dict(sha256=hashlib.sha256(image.read_bytes()).hexdigest(), archives=inventory)
    out = abi/'science'
    out.mkdir(exist_ok=True)
    (out/'science.json').write_text(json.dumps(info, indent=2)+'\n')
    for source in [image, HERE/'index.mjs', HERE/'check.mjs', HERE/'README.md']:
        shutil.copyfile(source, out/source.name)
    for path in ('hdf5/LICENSE', 'netcdf/COPYRIGHT', 'matio/COPYING', 'matio/LICENSES/LicenseRef-snprintf.txt',
                 'zlib/LICENSE'):
        shutil.copyfile(VENDOR/path, out/(path.replace('/', '-') + ('' if path.endswith('.txt') else '.txt')))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path, help='staged abi/full with libz.a')
    with tempfile.TemporaryDirectory(prefix='lmx-science-') as tmp:
        build(parser.parse_args().folder.resolve(), Path(tmp))
