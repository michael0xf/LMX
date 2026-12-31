"""Create optional tool ZIPs outside the checkout. Never add them to LMX kits."""
import hashlib
import re
import sys
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED, ZIP_STORED

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(HERE.parent))
from dos.full.standalone import standalone

base, guest_nt, guest_dos, mpy, abi = map(Path, sys.argv[1:])
dest = base / 'tools'
dest.mkdir(exist_ok=True)
source_name = 'LMX-x86-tool-sources-r1.zip'
url = "https://github.com/michael0xf/LMX/releases/download/lmx-downloads/"
common = Path('/usr/share/common-licenses')
source_note = ("Sources, build instructions and notices are provided with these tools.\r\n"
               + url + source_name + "\r\n")
rows = []


def put(z, name, content, compression=ZIP_DEFLATED):
    info = ZipInfo(name)
    info.external_attr = 0o100644 << 16
    if isinstance(content, Path):
        content = content.read_bytes()
    if isinstance(content, str):
        content = content.encode('utf-8')
    z.writestr(info, content, compression, compresslevel=6)


def tools(files, name, version, dos, asset, entry, license_name):
    platform = 'freedos-i386' if dos else 'windows-i686'
    files['SOURCES.TXT'] = source_note
    seen = set()
    short = r'[A-Za-z0-9_$~-]{1,8}(?:\.[A-Za-z0-9_$~-]{1,3})?'
    assert entry in files and re.fullmatch(short, asset)
    file = dest / asset
    with ZipFile(file, 'w') as z:
        for leaf, content in sorted(files.items()):
            if (not leaf or leaf.lower() in seen or '\\' in leaf or ':' in leaf
                    or any(x in ('', '.', '..') for x in leaf.split('/'))):
                raise ValueError(leaf)
            if dos and any(not re.fullmatch(short, x) for x in leaf.split('/')):
                raise ValueError(leaf)
            # FreeDOS mkdir needs a short path even with valid 8.3 components.
            # Test the staging directory in the nested Full loader too.
            if dos:
                parent = leaf.rpartition('/')[0]
                root = 'C:/LMX/COMPACT/DATA/M/'
                # The permanent version directory is longer than BUSY/M.
                if len(root + 'M1234567.890/' + parent) > 63:
                    raise ValueError('FreeDOS staging path too long: ' + leaf)
            seen.add(leaf.lower())
            put(z, leaf, content)
    with ZipFile(file) as z:
        if z.testzip() or not z.read(entry).startswith(b'MZ'):
            raise ValueError(file)
    sha = hashlib.sha256(file.read_bytes()).hexdigest()
    rows.append('\t'.join([platform, name, version, asset, str(file.stat().st_size),
                           sha, entry, license_name]))
    print(name, version, platform, len(files), file.stat().st_size, flush=True)


def names(folder):
    for p in sorted(folder.rglob('*')):
        if p.is_symlink():
            raise ValueError(p)
        if p.is_file():
            yield p.relative_to(folder).as_posix(), p


def licenses(files):
    for kind in ['GPL-2', 'GPL-3', 'LGPL-2.1', 'LGPL-3']:
        files['LICENSES/' + kind.replace('.', '') + '.TXT'] = common / kind


nt = {p: f for p, f in names(guest_nt)
      if p.split('/')[0] in ('include', 'lib', 'libexec', 'bin', 'doc')
      and p not in ('bin/ld.exe', 'bin/as.exe')}
nt['bin/as.exe'] = base/'newbin/gas/as-new.exe'
nt['bin/ld.exe'] = base/'newbin/ld/ld-new.exe'
licenses(nt)
nt['README.TXT'] = ("MinGW.org GCC 4.7.2-1 for Windows i686. GPLv3+ and GCC runtime exception.\r\n"
                    "GNU binutils 2.28 (as and ld) rebuilt without NLS for NT 4.0.\r\n"
                    "GMP, MPFR, MPC, mingwrt, w32api and zlib retain their own terms.\r\n"
                    "Use bin on PATH. See LICENSES and SOURCES.TXT for notices and source.\r\n")
nt['LICENSES/RUNTIME.TXT'] = base/'runtime.txt'
nt['LICENSES/ZLIB.TXT'] = base/'zlib.txt'
tools(nt, 'gcc', '4.7.2', False, 'gcc472n1.zip', 'bin/gcc.exe', 'GPL-3.0-or-later + notices')

# DOS GCC's long-name optional SIMD and localisation directories are not
# required for the 386 C99 Tool. Do not let unzip silently rename collisions.
dos = {}
for p, f in names(guest_dos):
    key = p.lower()
    if (key in ('djgpp.env','copying','copying.lib','copying.dj','readme.1st',
                'bin/gcc.exe','bin/as.exe','bin/ld.exe','bin/cpp.exe','bin/cwsdpmi.exe',
                'bin/emu387.dxe','bin/stubify.exe','libexec/gcc/djgpp/9/cc1.exe',
                'lib/gcc/djgpp/9/libgcc.a','lib/gcc/djgpp/9/libgcov.a')
            or key.startswith(('include/', 'lib/gcc/djgpp/9/include/', 'lib/ldscripts/'))
            or (key.startswith('lib/') and key.count('/') == 1)):
        if all(re.fullmatch(r'[\w-]{1,8}(?:\.[\w-]{1,3})?', part, re.ASCII)
               for part in p.split('/')):
            dos[p.upper()] = f
dos['LICENSES/GCC.TXT'] = guest_dos/'gnu/gcc-9.30/readme.DJGPP'
licenses(dos)
dos['LICENSES/CWSDPMI.TXT'] = (base/'cwsdpmi.doc')
dos['README.TXT'] = ("DJGPP GCC 9.3.0, binutils 2.35.1, DJGPP 2.05 and CWSDPMI r7.\r\n"
                     "C99 kit for LMX on 8.3 FAT. No LTO or optional SIMD headers.\r\n"
                     "Set DJGPP to DJGPP.ENV, PATH to BIN and use a writable TEMP.\r\n"
                     "The original copyright notices and corresponding sources are available\r\n"
                     "at the same release, as listed in SOURCES.TXT.\r\n")
tools(dos, 'gcc', '9.3.0', True, 'gcc930d1.zip', 'BIN/GCC.EXE', 'GPL-3.0-or-later + notices')

py = base/'Python-2.4.4'
ntpy = {'python.exe':base/'pyobjs/python.exe','python24.dll':base/'pyobjs/python24.dll',
        'libs/python24.lib':base/'pyobjs/python24.lib', 'include/pyconfig.h':py/'PC/pyconfig.h',
        'LICENSE.TXT':py/'LICENSE', 'lmx24.pyd':base/'pymod/lmx24.pyd',
        'embed.exe':base/'pymod/embed.exe','check.py':abi/'python24/check.py',
        'LMX-LICENSE.txt':ROOT/'LICENSE',
        'README.TXT':("CPython 2.4.4 i686, built from PSF sources for NT 4.0 with MinGW.\r\n"
                      "MinGW uses the Win32 functions in posixmodule.c and a local case compare.\r\n"
                      "Includes the built-in modules, pure Python library and LMX bindings.\r\n"
                      "Optional third-party extensions and Tk are not included.\r\n"
                      "Use only trusted local Python programs on this legacy runtime.\r\n")}
for p, f in names(py/'Lib'):
    if p.endswith('.py') and not set(p.split('/')) & {'test','tests','idlelib','lib-tk','plat-mac'} and not p.startswith('plat-'):
        ntpy['Lib/'+p] = f
for p, f in names(py/'Include'):
    if p.endswith('.h'):
        ntpy['include/'+p] = f
tools(ntpy, 'python', '2.4.4', False, 'py244nt1.zip', 'python.exe', 'PSF-2.0 + notices')

mp = base/'mpy.exe'
mp.write_bytes((mpy/'LMXMP.EXE').read_bytes())
standalone(mp, (base/'cwsdstub.exe').read_bytes())
dospy = {'PYTHON.EXE':mp, 'CHECK.PY':mpy/'CHECK.PY', 'README.TXT':mpy/'README.TXT',
         'LICENSE.TXT':base/'micropython-1.24.1/LICENSE', 'LMX.TXT':ROOT/'LICENSE',
         'NOTICES.TXT':mpy.parents[1]/'COMPACT/NOTICES.TXT', 'CWSDPMI.TXT':base/'cwsdpmi.doc'}
tools(dospy, 'python', '1.24.1', True, 'py1241d1.zip', 'PYTHON.EXE', 'MIT + notices')
(dest/'tools.tsv').write_text('\n'.join(rows)+'\n')
