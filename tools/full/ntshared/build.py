"""Link and audit the NT4 x86 Full package after tools/full/nt/build.py."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import zipfile

from optional import APIS, generate

HERE = Path(__file__).resolve().parent
FULL = HERE.parent
ROOT = HERE.parents[2]
NT = ROOT/'dev/k3-work/astra-web/x86/nt'
COMPACT = ROOT/'third_party/lmx_c99_compact'
PREFIX = 'i686-w64-mingw32-'
CC = PREFIX+'gcc-posix'
ARCHIVES = (FULL/'archives.txt').read_text().splitlines()
REQUIRED = set((FULL/'required-exports.txt').read_text().splitlines())
PROBE = {'LZ4_versionNumber', 'ZSTD_versionNumber', 'mz_zip_validate_file_archive',
         'sqlite3_libversion_number'}
EXTRA = {'kopen', 'kclose', 'SSL_CTX_new', 'OpenSSL_version_num', 'curl_version',
         'PQlibVersion', 'trilogy_error', 'ncmpi_inq_libvers'}
PAIR = {'lmx_mpi_pair','lmx_mpi_world','ncmpi_put_vara_int_all','ncmpi_get_vara_int_all'}
DLL = 'lmx_full.dll'
IMPLIB = 'liblmx_full.dll.a'
TARGET = ['-march=i686','-D_WIN32_WINNT=0x0400','-DWINVER=0x0400']
LINK = ['-static','-s','-Wl,--major-os-version,4,--minor-os-version,0,--major-subsystem-version,4,'
        '--minor-subsystem-version,0,--no-insert-timestamp,--stack,67108864']
LIBS = ['-l'+lib for lib in ('winpthread atomic ws2_32 crypt32 advapi32 gdi32 user32 dnsapi secur32 '
        'iphlpapi shell32 winmm shlwapi setupapi uuid imm32 ole32 oleaut32 version comdlg32 rpcrt4 cfgmgr32').split()]
SUPPORT = ['support/clients.o','support/compat.o','support/fatfs.o','support/tick.o']
DYNAMIC = ['support/tick.o',IMPLIB]
STATIC = [*SUPPORT,'-Wl,--start-group',*ARCHIVES,'-Wl,--end-group',*LIBS]
OS_LIBS = set(('advapi32 comdlg32 gdi32 imm32 kernel32 oleaut32 rpcrt4 shell32 user32 version '
               'winmm ws2_32 msvcrt ole32').split())
LATE = {name for functions in APIS.values() for name in functions} | set(
    'GetFileSizeEx SetFilePointerEx GetTickCount64 InitializeCriticalSectionEx '
    'InitializeCriticalSectionAndSpinCount BCryptGenRandom SystemFunction036 InitOnceExecuteOnce '
    'GetLocaleInfoEx getaddrinfo freeaddrinfo getnameinfo WSAPoll GetModuleHandleExW '
    'FindFirstVolumeW FindNextVolumeW FindVolumeClose _strtoi64 _strtoui64'.split())


def run(*args):
    # Store cross-link maps only in the CI work directory for diagnosing
    # PE offsets reported by the Windows runner. They never enter the ZIP.
    if os.environ.get('RUNNER_TEMP') and args[0] == CC and '-o' in args:
        image = Path(args[args.index('-o') + 1])
        if image.suffix in ('.dll','.exe'):
            folder = Path(os.environ['RUNNER_TEMP'])/'nt-maps'
            folder.mkdir(exist_ok=True)
            args = (*args, '-Wl,-Map,'+str(folder/(image.name+'.map')))
    subprocess.run(args, check=True)


def output(*args):
    return subprocess.check_output(args, text=True, errors='replace')


def prepare(stage, tmp):
    # Link all six collection-level DB clients with the TLS-enabled MongoDB build.
    build = tmp/'build'
    run('cmake','-G','Ninja','-S',HERE,'-B',build,'-DCMAKE_SYSTEM_NAME=Windows',
        '-DCMAKE_SYSTEM_PROCESSOR=i686',f'-DCMAKE_C_COMPILER={CC}',f'-DSTAGE={stage}',
        '-DCMAKE_BUILD_TYPE=MinSizeRel','-DCMAKE_POLICY_VERSION_MINIMUM=3.5',
        '-DCMAKE_C_FLAGS='+' '.join(TARGET))
    run('cmake','--build',build,'--target','nt_clients','--parallel',os.getenv('JOBS','4'))
    for lib in ('libmongoc2.a','libbson2.a'):
        shutil.copyfile(build/'out'/lib,lib)
    Path('support').mkdir(exist_ok=True)
    run(PREFIX+'ld','-r','-o',SUPPORT[0],'--whole-archive',build/'out/libnt_clients.a','--no-whole-archive')
    # The original Compact exclusive lock used 0 and 1. Full also tracks
    # reader counts, so a writer must leave nonzero states unchanged.
    src = (NT/'full/compat.c').read_text()
    previous = 'while(InterlockedExchange(p,1))'
    if src.count(previous)!=1:
        raise ValueError('Review Compact SRW compatibility binding')
    (tmp/'compact-compat.c').write_text(src.replace(previous,'while(!__sync_bool_compare_and_swap(p,0,1))'))
    (tmp/'optional.h').write_text(generate())
    for name in ('ff.h','diskio.h'):
        shutil.copyfile(COMPACT/'vendor/fatfs/source'/name,tmp/name)
    shutil.copyfile(COMPACT/'extensions/storage_extra/config/ffconf.h',tmp/'ffconf.h')
    for src, obj in zip([HERE/'compat.c',FULL/'native/fatfs.c',FULL/'nt/tick.c'], SUPPORT[1:]):
        run(CC, '-std=gnu11','-Os','-march=i686','-I',tmp,'-c',src,'-o',obj)


def build_tests(stage, tmp, require_l2):
    Path('check').mkdir(exist_ok=True)
    shutil.copyfile(HERE/'test.c','check/test.c')
    with zipfile.ZipFile('check/probe.zip','w') as z:
        z.writestr(zipfile.ZipInfo('probe.txt'),b'LMX')
    # Exercise the same offline TLS handshake as the WASI archive and reactor.
    run(CC,*TARGET,'-Os','-I',stage/'tls/include','-Dmain=lmx_tls_check','-c',
        COMPACT/'vendor/openssl/example.c','-o',tmp/'tls-check.o')
    for mode, libs in [('static',STATIC), ('dynamic',['-DTEST_DLL',*DYNAMIC])]:
        run(CC,*TARGET,*LINK,'-Os','-DLMX_TLS_CHECK','check/test.c',tmp/'tls-check.o',
            '-o',f'check/nt-{mode}.exe',*libs)
    run(CC,*TARGET,*LINK,'-Os','-I',stage/'mpi',FULL/'nt/test-pair.c',*DYNAMIC,'-o','check/nt-pair-dll.exe')
    Path('static.rsp').write_text('\n'.join(LINK+STATIC)+'\n')
    Path('dynamic.rsp').write_text('\n'.join(LINK+DYNAMIC)+'\n')
    translated = stage/'l2/lmx.c'
    if not require_l2 and not translated.exists():
        return False
    run(sys.executable,NT/'adapt.py',translated,tmp/'nt-l2.c')
    run(CC,*TARGET,'-Icheck/l2/include','-include',NT.parent/'abi.h','-include',NT/'files.h',
        '-DSLJIT_CONFIG_AUTO=1','-DSLJIT_SINGLE_THREADED=1','-DMINIZ_NO_ZLIB_APIS',
        '-DMINIZ_NO_ZLIB_COMPATIBLE_NAMES','-std=gnu99','-O0','-c',tmp/'nt-l2.c','-o',tmp/'l2.o')
    for stem, libs in [('nt-l2',DYNAMIC),('nt-l2-static',STATIC)]:
        run(CC,*TARGET,*LINK,tmp/'l2.o',*libs,'-o',f'check/l2/{stem}.exe')
        shutil.copyfile('check/l2/lmx.lmx',f'check/l2/{stem}.lmx')
    return True


def inspect(path, expected=()):
    data = output(PREFIX+'objdump','-p',path)
    if 'file format pei-i386' not in data or any(
        not re.search(r'^'+name+r'\s+'+value+r'\s*$',data,re.M)
        for name,value in [('MajorOSystemVersion','4'),('MinorOSystemVersion','0'),
                           ('MajorSubsystemVersion','4'),('MinorSubsystemVersion','0')]):
        raise ValueError(f'{path}: check PE32 NT4 header')
    imports = {}
    for section in data.split('DLL Name: ')[1:]:
        lines = section.split('\n\n',1)[0].splitlines()
        name = lines[0].strip().lower()
        names = {line.split()[-1] for line in lines[1:] if re.match(r'^\s*[0-9a-fA-F]+\s+',line)}
        if name!=DLL and (name.removesuffix('.dll') not in OS_LIBS or names & LATE or
                          any('SRWLock' in s or 'ConditionVariable' in s for s in names)):
            raise ValueError(f'{path}: check {name} imports: {sorted(names & LATE)}')
        imports.setdefault(name,set()).update(names)
    if 'kernel32.dll' not in imports or (DLL in imports)!=bool(expected) or set(expected)-imports.get(DLL,set()):
        raise ValueError(f'{path}: incorrect dynamic bindings {imports.get(DLL)}')
    exports = set()
    if path==DLL:
        table = data.split('[Ordinal/Name Pointer] Table',1)[1].split('\n\n',1)[0]
        exports = {line.split()[-1] for line in table.splitlines() if line.lstrip().startswith('[')}
    return exports, {lib: sorted(names) for lib,names in imports.items()}


def audit(l2):
    exports, imports = inspect(DLL)
    inspect('check/nt-static.exe')
    inspect('check/nt-dynamic.exe',PROBE|EXTRA)
    inspect('check/test-pair.exe')
    inspect('check/nt-pair-dll.exe',PAIR)
    if l2:
        inspect('check/l2/nt-l2.exe',PROBE)
        inspect('check/l2/nt-l2-static.exe')
    symbols = {a:set() for a in ARCHIVES}
    for line in output(PREFIX+'nm','-A','-g','--defined-only','-P',*ARCHIVES).splitlines():
        name, _, entry = line.partition('.a')
        fields = entry.rsplit(': ',1)[-1].split()
        if len(fields)>=2 and fields[1] in ('T','D','R','B','C'):
            symbols[name+'.a'].add(fields[0].removeprefix('_'))
    counts = {a:len(names & exports) for a,names in symbols.items()}
    absent = [lib for lib,n in counts.items() if not n or n!=len(symbols[lib])]
    required = REQUIRED|PROBE|EXTRA|PAIR
    missing = sorted(required-exports)
    if absent or missing:
        raise ValueError(f'Incomplete exports: {absent}, missing: {missing}')
    Path('check/exports.txt').write_text('\n'.join(sorted(exports))+'\n')
    report = dict(ok=True, full=True, linked=True, image=DLL, sha256=hashlib.sha256(Path(DLL).read_bytes()).hexdigest(),
                  archives=len(counts), libraries=counts, exports=len(exports), missing=absent,
                  requiredExports=sorted(required), missingExports=missing, missingStrong=[],
                  imports=imports, l2Linked=l2)
    Path('report.json').write_text(json.dumps(report, indent=2)+'\n')
    inventory = json.loads(Path('inventory.json').read_text())
    inventory.update(full=True, shared=report, binary=DLL, sha256=report['sha256'])
    for row in inventory['libraries']:
        name = row['library']
        if name in ('libmongoc2.a','libbson2.a'):
            row.update(path=name, members=len(output(PREFIX+'ar','t',name).splitlines()), strong=len(symbols[name]))
    Path('inventory.json').write_text(json.dumps(inventory,indent=2)+'\n')
    shutil.copyfile(FULL/'nt/README.md','README.md')
    items = sorted(str(p) for p in Path('.').rglob('*') if p.is_file() and str(p)!='contents.json')
    Path('contents.json').write_text(json.dumps(dict(target='windows-nt4-x86',present=ARCHIVES,
                                                     missing=[],files=items),indent=2)+'\n')
    print('PE32 Full:',len(counts),'archives,',len(exports),'exports, SHA256',report['sha256'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('abi',type=Path)
    parser.add_argument('--work',required=True,type=Path)
    parser.add_argument('--require-l2',action='store_true')
    args = parser.parse_args()
    guest = os.environ.get('NT4_DLLS')
    if guest:
        guest = Path(guest).resolve(strict=True)
    stage = args.work.resolve()
    tmp = stage/'shared'
    tmp.mkdir(parents=True,exist_ok=True)
    os.chdir(args.abi)
    if len(set(ARCHIVES))!=198 or any(not Path(a).is_file() for a in ARCHIVES):
        raise ValueError('Expected 198 static archives. Run nt/build.py first.')
    prepare(stage,tmp)
    run(CC,'-shared',*TARGET,*LINK,*SUPPORT,'-Wl,--whole-archive',*ARCHIVES,
        '-Wl,--no-whole-archive,--export-all-symbols,--add-stdcall-alias,--no-gc-sections,--out-implib,'+IMPLIB,
        '-o',DLL,*LIBS)
    audit(build_tests(stage,tmp,args.require_l2))
    if guest:
        run(sys.executable, NT/'check-exports.py', guest, DLL, *sorted(Path('check').rglob('*.exe')))


if __name__=='__main__':
    main()
