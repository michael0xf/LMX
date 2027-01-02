"""Generate the FreeDOS linker response and redistribution notices from the verified code."""
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED, ZipInfo

from stage import notices
from verify_freedos import EXPECTED, SERVICES, require

SERVICES_IN_ORDER = ['libsupport.a', 'libpthread.a', 'libwatt.a']


def extras(aliases, work):
    require(set(SERVICES_IN_ORDER) == SERVICES, 'Review the DJGPP link order')
    libraries = sorted(set(EXPECTED) - {'libz.a'}) + ['libz.a'] + SERVICES_IN_ORDER
    require({name for name in aliases if name.endswith('.a')} == set(libraries),
            'Incomplete FreeDOS library input')
    files = ['ABI/FULL/' + aliases[name] for name in libraries]
    rsp = ['-Wl,--start-group', *files, '-Wl,--end-group', '-lm', '-lemu']
    notice_dir = work / 'notices'
    notices(notice_dir)
    licenses = BytesIO()
    with ZipFile(licenses, 'w', compression=ZIP_DEFLATED) as archive:
        for src in sorted(notice_dir.rglob('*')):
            if src.is_file():
                item = ZipInfo(src.relative_to(notice_dir).as_posix())
                archive.writestr(item, src.read_bytes(), compress_type=ZIP_DEFLATED)
    guide = """FreeDOS Full C libraries for DJGPP 2.05

ABI/FULL/FILES.TXT maps each DOS filename to its original archive name.
The 198 libraries and their three runtime dependencies use i386 COFF.
The service archives are libsupport.a, libpthread.a and libwatt.a.
To link an existing DJGPP object from the LMX directory, run

    gcc app.o @abi/full.rsp -o app.exe

Use the appropriate vendor headers and target configuration for app.o.
If several libraries define the requested symbol, put the selected archive
before @abi/full.rsp. Use CWSDPMI to run the resulting program.
The cooperative scheduler uses LMX_DOS_FULL_THREADS=1. Configure Watt-32
for TCP/IP. Random data requires RANDOM$ (NOISE386.SYS). PnetCDF uses one
local rank. Sokol uses the SDL3 software renderer and DOS CPU programs.

See ABI/LICENSES.ZIP for the collection notices and sources index.
The build recipes, target headers and individual C clients are in
https://github.com/michael0xf/LMX/tree/main/tools/full/dos
"""
    return {'LMX/ABI/FULL.RSP': ('\r\n'.join(rsp)+'\r\n').encode('ascii'),
            'LMX/ABI/FULL.TXT': guide.replace('\n', '\r\n').encode('ascii'),
            'LMX/ABI/LICENSES.ZIP': licenses.getvalue()}
