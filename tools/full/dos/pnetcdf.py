"""Build the common PnetCDF code for a single FreeDOS process."""
import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import runpy
import subprocess
import sys

COMMON = Path(__file__).resolve().parents[1] / 'pnetcdf'


def build(out):
    recipe = runpy.run_path(str(COMMON / 'prepare.py'))
    src = recipe['SRC']
    out.mkdir(parents=True,exist_ok=True)
    files = recipe['sources'](out,'i586-pc-msdosdjgpp') + [COMMON / 'runtime.c']
    if len({p.stem for p in files}) != len(files):
        raise ValueError('Duplicate PnetCDF unit')
    # FAT has neither quotas nor stale NFS handles. dirname() is used
    # only in the optional Lustre driver, which is not compiled on DOS.
    fixes = {
        'error_posix2nc.c': ('        case EDQUOT:\n            return NC_EQUOTA;', ''),
        'ncmpio_create.c': ('#include <libgen.h>', ''),
        'ncmpio_fstype.c': ('err && (errno == ESTALE) && retry_cnt++ < MAX_ESTALE_RETRY', '0'),
    }
    for i,path in enumerate(files):
        if path.name in fixes:
            text = path.read_text()
            original, replacement = fixes[path.name]
            if text.count(original) != 1:
                raise ValueError('Review DOS source changes for '+path.name)
            files[i] = out/path.name
            files[i].write_text(text.replace(original,replacement))
    args = [os.getenv('CC','i586-pc-msdosdjgpp-gcc'), '-march=i386', '-std=gnu11', '-Os',
            '-DHAVE_CONFIG_H', '-I', COMMON, '-I', out, '-I', src/'include',
            '-I', src/'drivers/include', '-I', src/'drivers/ncmpio', '-I', src/'drivers/common']

    def compile_one(path):
        obj = out / (path.stem + '.o')
        subprocess.run([*args, '-c', path, '-o', obj],check=True)
        return obj

    archive = out/'libpnetcdf.a'
    archive.unlink(missing_ok=True)
    with ThreadPoolExecutor(max_workers=int(os.getenv('JOBS', '4'))) as pool:
        objects = list(pool.map(compile_one,files))
    subprocess.run([os.getenv('AR','i586-pc-msdosdjgpp-ar'),'rcs',archive,*objects],check=True)
    print('Built',archive,len(objects),'translation units')


if __name__ == '__main__':
    build(Path(sys.argv[1]).resolve())
