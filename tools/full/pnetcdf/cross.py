"""Generate the local MPI-IO source list for the 64-bit Full cross builds."""
from pathlib import Path
import sys

from prepare import SRC, sources


def units(out, target):
    out.mkdir(parents=True, exist_ok=True)
    files = sources(out, target)
    (out / 'sys').mkdir(exist_ok=True)
    (out / 'sys/errno.h').write_text('#include <errno.h>\n')
    if target == 'x86_64-w64-mingw32':
        # Same seekable-file backend as the NT build. Drive letters never
        # denote an MPI filesystem and MinGW may omit the quota errno.
        posix = SRC / 'drivers/common/error_posix2nc.c'
        text = posix.read_text().replace('case EDQUOT:', '#ifdef EDQUOT\n        case EDQUOT:').replace(
            'return NC_EQUOTA;', 'return NC_EQUOTA;\n        #endif')
        (out / posix.name).write_text(text)
        files[files.index(posix)] = out / posix.name
        fs = SRC / 'drivers/ncmpio/ncmpio_fstype.c'
        (out / fs.name).write_text(fs.read_text().split('#if !defined(S_ISLNK)')[0] +
            '\nint ncmpio_FileSysType(const char *name) { return PNC_FS_UFS; }\n')
        files[files.index(fs)] = out / fs.name
    return files


if __name__ == '__main__':
    print(';'.join(map(str, units(Path(sys.argv[1]), sys.argv[2]))))
