"""Build the two explicit Node backends from the project's Linux object inventory.

Only the selected .a inputs are force-loaded. The dependency group supplies
other referenced objects as needed. No Linux .a is copied into the WASI ABI.
"""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
VENDOR = ROOT/'third_party/lmx_c99_compact/vendor'
SCIENCE = 'hdf5 hdf5_hl lmx_matio netcdf pnetcdf'.split()
SYSTEM = ('SDL3 apr-1 aprutil-1 lmx_bundle_gb lmx_cute_sound lmx_cute_sync '
          'lmx_extras_tinyfiledialogs lmx_extras_whereami lmx_graphics_sokol '
          'lmx_isocline lmx_kann lmx_klib_posix lmx_klib_threads lmx_media_miniaudio '
          'lmx_sljit lmx_sys_tinycthread lmx_xlsxio_write').split()
NETWORK = ('cares event_core event_extra event_pthreads curl lmx_cute_net lmx_sys_dyad '
           'lmx_sys_enet lmx_klib crypto ssl mbedcrypto mbedtls sodium everest p256m '
           'mbedx509 ssh2 bson2 mongoc2 lmx_pq lmx_db_hiredis lmx_db_trilogy').split()


def run(*args, **kwargs):
    subprocess.run(args, check=True, **kwargs)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def symbols(path, dynamic=False):
    lines = subprocess.check_output(['nm', *(['-D'] if dynamic else []), '-g', '--defined-only',
                                     path], text=True, stderr=subprocess.PIPE).splitlines()
    return {fields[-1].split('@')[0] for line in lines if len(fields := line.split()) == 3
            and fields[-2] in ('T', 'W', 'D', 'B', 'R', 'V')}


def install(abi, inputs):
    out = abi/'host'
    out.mkdir(exist_ok=True)
    manifest = json.loads((inputs/'contents.json').read_text())
    required = (ROOT/'tools/full/archives.txt').read_text().splitlines()
    if manifest['target'] != 'linux-x86_64' or set(manifest['present']) != set(required):
        raise ValueError('Incomplete Linux inventory')
    all_inputs = [inputs/name for name in required]
    linked = {}
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        for name in ('package.json','package-lock.json'):
            shutil.copyfile(HERE/name, work/name)
        run('npm','ci','--ignore-scripts','--no-fund','--no-audit',cwd=work)
        for name in ('package.json','index.js','LICENSE.txt','build/koffi/linux_x64/koffi.node'):
            path = Path('node_modules')/'koffi'/name
            (out/path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(work/path, out/path)
        obj = work/'system.o'
        run('cc','-std=gnu11','-O2','-fPIC','-I',VENDOR,'-I',VENDOR/'sdl3/include',
            '-c', HERE/'system.c','-o',obj)
        for group, names in [('host', SYSTEM + NETWORK),('science',SCIENCE)]:
            lib = out/('liblmx_' + group + '.so')
            chosen = [inputs/('lib' + n + '.a') for n in names]
            run('cc','-shared','-Wl,-z,defs,-Bsymbolic-functions,-soname,' + lib.name,
                '-Wl,--whole-archive',*chosen,'-Wl,--no-whole-archive',*([obj] if group=='host' else []),
                '-Wl,--start-group',*all_inputs,'-Wl,--end-group',
                '-lm','-ldl','-lcrypt','-lpthread','-l:libuuid.so.1','-l:libOpenGL.so.0',
                *(['-l:libmpi.so.40'] if group=='science' else []),'-lresolv','-o',lib)
            run('strip','--strip-unneeded',lib)
            public = symbols(lib, True)
            for path in chosen:
                matched = symbols(path) & public
                if not matched:
                    raise ValueError(f'{path.name}: no exported symbol in {lib}')
                linked[path.name] = {'image':lib.name, 'exports':len(matched), 'sourceSHA256':sha(path)}
    for source in HERE.glob('*.mjs'):
        shutil.copyfile(source, out/source.name)
    inventory = {'platform':'linux-x64','archives':linked,
                 'sha256':{p.relative_to(out).as_posix():sha(p) for p in sorted(out.rglob('*'))
                           if p.is_file() and p.suffix in ('.so','.node')}}
    (out/'host.json').write_text(json.dumps(inventory,indent=2,sort_keys=True)+'\n')
    print('Node Linux bindings:',len(linked),'libraries in two images')


if __name__ == '__main__':
    install(Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve())
