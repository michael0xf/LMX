"""Build the second NT4 kit from the published MinGW.org kit + pinned static support."""
import argparse
import hashlib
from pathlib import Path
import runpy
import subprocess
import tarfile
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED, ZIP_STORED

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
INPUT = runpy.run_path(str(BASE / 'nt-inputs.py'))
KIT = 'gcc472n2.zip'
SOURCE = 'LMX-x86-tool-sources-r2.zip'
VERSION = '4.7.2-2'
GCC = 'lib/gcc/mingw32/4.7.2/'
# The compiler, its own DLLs, headers, assembler and linker remain from r1.
# Use a single matched set of start files, libgcc, CRT and MinGW extensions.
MINGW = ('crt2.o dllcrt2.o libwinpthread.a libmingw32.a libmingwex.a '
         'libmsvcrt.a libshell32.a libuuid.a libws2_32.a').split()
SUPPORT = ('crtbegin.o crtend.o libgcc.a libgcc_eh.a libatomic.a').split()
HEADERS = ('pthread.h pthread_compat.h pthread_time.h pthread_unistd.h '
           'pthread_signal.h sched.h semaphore.h').split()
OS = ('winpthread atomic ws2_32 crypt32 advapi32 gdi32 user32 dnsapi secur32 '
      'iphlpapi shell32 winmm shlwapi setupapi uuid imm32 ole32 oleaut32 version comdlg32 rpcrt4 cfgmgr32')
CRT = 'mingw32 gcc gcc_eh mingwex msvcrt kernel32'


def response(archives):
    if len(archives) != 198 or len(set(archives)) != 198:
        raise ValueError('Invalid Full library inventory')
    # Binutils 2.28 auto-exports extra CRT symbols and MinGW-w64 12 GUIDs.
    # Keep the published x86 ABI, including the undecorated pthread wrapper.
    hidden = (HERE/'exclude.txt').read_text('ascii').splitlines()
    args = ('-m i386pe --shared -Bstatic -e _DllMainCRTStartup@12 --enable-auto-image-base -s '
            '--major-os-version 4 --minor-os-version 0 --major-subsystem-version 4 '
            '--minor-subsystem-version 0 --no-insert-timestamp --stack 67108864 '
            'support/clients.o support/compat.o support/fatfs.o support/tick.o --whole-archive').split()
    args += archives + ['--no-whole-archive', '--export-all-symbols', '--exclude-symbols='+','.join(hidden),
                        '--add-stdcall-alias','--no-gc-sections']
    args += ['-l'+lib for lib in f'{OS} {CRT} advapi32 shell32 user32 kernel32 {CRT}'.split()]
    return ('\r\n'.join(args)+'\r\n').encode('ascii')


def additions(folder):
    files = {}
    paths = {'usr/i686-w64-mingw32/lib/'+n: 'lib/'+n for n in MINGW}
    paths.update({'usr/lib/gcc/i686-w64-mingw32/14-posix/'+n:
                  ('lib/' if n=='libatomic.a' else GCC)+n for n in SUPPORT})
    paths.update({'usr/share/mingw-w64/include/'+n: 'include/'+n for n in HEADERS})
    for url, size, digest in INPUT['DEBS']:
        deb = folder/'debs'/Path(url).name
        INPUT['check'](deb, size, digest)
        package = deb.name.split('_',1)[0]
        if package in ('gcc-mingw-w64-base','mingw-w64-i686-dev'):
            paths['usr/share/doc/'+package+'/copyright'] = 'LICENSES/'+package+'.txt'
        with subprocess.Popen(['dpkg-deb','--fsys-tarfile',deb], stdout=subprocess.PIPE) as p:
            with tarfile.open(fileobj=p.stdout, mode='r|') as archive:
                for member in archive:
                    key = paths.get(member.name.removeprefix('./'))
                    if not key:
                        continue
                    if key in files or not member.isfile() or not member.size:
                        raise ValueError(member.name)
                    files[key] = archive.extractfile(member).read()
            p.stdout.read()
            if p.wait():
                raise ValueError(deb.name)
    missing = set(paths.values()) - files.keys()
    if missing:
        raise ValueError(sorted(missing))
    return files


def write(filename, files):
    if len({p.lower() for p in files}) != len(files):
        raise ValueError('duplicate case-insensitive paths')
    with ZipFile(filename,'w') as z:
        for path, blob in sorted(files.items()):
            info = ZipInfo(path)
            info.external_attr = 0o100644 << 16
            method = ZIP_STORED if path.endswith(('.xz','.gz','.bz2')) else ZIP_DEFLATED
            z.writestr(info,blob,compress_type=method,compresslevel=6)
    with ZipFile(filename) as z:
        if z.testzip():
            raise ValueError(filename)
    digest = hashlib.sha256(filename.read_bytes()).hexdigest()
    print(filename.name, filename.stat().st_size, digest)
    return digest+'  '+filename.name+'\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs', type=Path)
    parser.add_argument('out', type=Path)
    parser.add_argument('--sources', action='store_true')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    name, size, digest = INPUT['BASE']
    base = args.inputs/name
    INPUT['check'](base,size,digest)
    with ZipFile(base) as z:
        files = {path:z.read(path) for path in z.namelist()}
    files.update(additions(args.inputs))
    inventory = HERE/'archives.txt'
    if not inventory.exists():
        inventory = HERE.parents[5]/'tools/full/archives.txt'
    files['nt4/full.rsp'] = response(inventory.read_text('ascii').splitlines())
    for name in ('check.cmd','demo.c','sqlite.c','threads.c','full.def'):
        files[('' if name=='check.cmd' else 'nt4/')+name] = (HERE/name).read_text('ascii').replace('\n','\r\n').encode('ascii')
    files['README.TXT'] = (f'LMX gcc@windows-i686 {VERSION}\r\nUpstream components:\r\n'.encode('ascii')
                           + files['README.TXT'])
    files['README.TXT'] += (
        '\r\nThe compiler remains GCC 4.7.2.\r\n'
        'This revision includes MinGW-w64 12 and GCC 14 static runtime files.\r\n'
        'Set GCCROOT to this directory and create an empty output folder.\r\n'
        'From here run check.cmd C:\\LMX\\abi\\full C:\\OUT on NT 4.0 SP6a.\r\n'
        'Use absolute paths without spaces. Full supplies its 198 archives.\r\n'
    ).encode('ascii')
    files['SOURCES.TXT'] += ('\r\nStatic runtime sources and build recipe for this revision:\r\n'
                             +INPUT['RELEASE']+SOURCE+'\r\n').encode('ascii')
    rows=write(args.out/KIT, files)
    if args.sources:
        src = {'nt-inputs.py': (BASE/'nt-inputs.py').read_bytes(),
               'ntgcc/archives.txt': inventory.read_bytes()}
        for name in ('package.py','demo.c','sqlite.c','threads.c','check.cmd','exclude.txt','full.def'):
            src['ntgcc/'+name] = (HERE/name).read_bytes()
        for url, length, sha in INPUT['SOURCES']:
            p = args.inputs/'sources'/Path(url).name
            INPUT['check'](p,length,sha)
            src['sources/'+p.name] = p.read_bytes()
        src['BUILD.txt'] = (b'Linux + Python 3.12 + dpkg-deb + curl\n'
                            b'python3 nt-inputs.py . --sources\n'
                            b'python3 ntgcc/package.py . out --sources\n\n'+files['SOURCES.TXT'])
        rows+=write(args.out/SOURCE, src)
    (args.out/'SHA256SUMS').write_text(rows,encoding='ascii')


if __name__ == '__main__':
    main()
