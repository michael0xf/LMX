"""Serial HDF5, HDF5 HL, MAT and NetCDF for a 32-bit DJGPP DPMI process."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import importlib.util
import os
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
VENDOR = ROOT / 'third_party/lmx_c99_compact/vendor'
CC = os.getenv('CC','i586-pc-msdosdjgpp-gcc')
AR = os.getenv('AR','i586-pc-msdosdjgpp-ar')


def configure(work):
    # Reuse the serial source groups and static filter configuration. Only
    # the generated configuration inputs are shared with the WASI recipe.
    path = ROOT / 'tools/embedded/wasi/science/build.py'
    spec = importlib.util.spec_from_file_location('formats',path)
    fmt = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fmt)
    fmt.SIZES.update(TIME_T=4, OFF_T=4, LONG_DOUBLE=12)
    fmt.headers(work)
    parts = fmt.groups(work)
    file = work/'H5pubconf.h'
    file.write_text(re.sub(r'^#define H5_HAVE_(?:CLOCK_GETTIME|FSEEKO|PREADWRITE|TM_GMTOFF) .*$', '',
                           file.read_text(),flags=re.M))
    (work/'H5system.c').write_bytes((VENDOR/'hdf5/src/H5system.c').read_bytes())
    file = work/'derror.c'
    file.write_text(file.read_text().replace('for wasm32-wasi','for DJGPP'))
    # DOS defaults to text I/O, which translates CRLF and treats ^Z as EOF.
    sec = VENDOR/'hdf5/src/H5FDsec2.c'
    adapted = work/sec.name
    text = sec.read_text()
    if text.count('HDopen(name, o_flags,') != 1:
        raise ValueError('Unexpected HDF5 sec2 open call')
    adapted.write_text(text.replace('HDopen(name, o_flags,','HDopen(name, o_flags | O_BINARY,'))
    units = parts['libhdf5.a'][0]
    units[units.index(sec)] = adapted
    return parts


def build(out):
    work = out/'config'
    work.mkdir(parents=True,exist_ok=True)
    parts = configure(work)
    cc = [CC,'-march=i386','-std=gnu11','-Os','-DNDEBUG','-fno-strict-aliasing',
          '-I',HERE/'include','-I',VENDOR/'zlib','-include',HERE/'support/math_dos.h']
    failed = []
    with ThreadPoolExecutor(max_workers=int(os.environ.get('JOBS','4'))) as pool:
        for name, (units,flags) in parts.items():
            folder = out/name[:-2]
            folder.mkdir(exist_ok=True)
            archive = out/name
            archive.unlink(missing_ok=True)
            if len(set(p.stem for p in units))!=len(units):
                raise ValueError('Duplicate unit in '+name)
            def compile_one(source):
                obj = folder/(source.stem+'.o')
                with obj.with_suffix('.log').open('wb') as log:
                    extra = ['-include',ROOT/'dev/k3-work/astra-web/x86/dos/threads/pthread.h'] if source.name == 'H5system.c' else []
                    result = subprocess.run([*cc,*flags,*extra,'-c',source,'-o',obj],stdout=log,stderr=subprocess.STDOUT)
                if result.returncode:
                    return None
                return obj
            objects = list(pool.map(compile_one,sorted(units)))
            bad = objects.count(None)
            print(name,len(objects)-bad,'of',len(objects),flush=True)
            if bad:
                failed.append(name)
            else:
                subprocess.run([AR,'rcs',archive,*objects],check=True)
    if failed:
        raise SystemExit('Build errors: '+', '.join(failed))


if __name__ == '__main__':
    build(Path(sys.argv[1]).resolve())
