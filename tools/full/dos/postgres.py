"""Build the pinned PostgreSQL client and its frontend dependency closure for DJGPP."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from types import SimpleNamespace
import importlib.util
import os
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
KIT = ROOT/'third_party/lmx_c99_compact'
PG = KIT/'vendor/postgresql'
THREAD = ROOT/'dev/k3-work/astra-web/x86/dos/threads'
JOBS = int(os.environ.get('JOBS', '4'))
CC, AR, NM = [os.environ[key] for key in ('CC', 'AR', 'NM')]
spec = importlib.util.spec_from_file_location('libpq', KIT/'extensions/postgresql/cmake/build_libpq.py')
pq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pq)


def configure(work, watt, threads, openssl):
    # Reuse the audited client-only configure input. PostgreSQL's server
    # templates do not include DOS. Probe the actual DJGPP headers and linker.
    args = SimpleNamespace(source=PG, build=work, cc=CC, ar=AR,
                           ranlib='i586-pc-msdosdjgpp-ranlib', host=None, windres=None,
                           posix_host='i586-pc-msdosdjgpp', cflags='-Os -std=gnu99 -march=i386',
                           shell='/bin/bash', openssl_include=str(openssl/'include'),
                           openssl_libdir=str(openssl))
    original = pq.run_logged

    def logged(command, cwd, log, env):
        env['LIBS'] = f'{watt}/lib/libwatt.a {threads}/libpthread.a'
        env['CPPFLAGS'] = (f'-I{THREAD} -DLMX_DOS_FULL_THREADS=1 -D_STRUCT_TIMESPEC '
                           f'-DWATT32_NO_OLDIES -I{watt}/inc ' + env['CPPFLAGS'])
        original([*command, '--with-template=linux'], cwd, log, env)

    pq.run_logged = logged
    try:
        pq.configure(args)
    except SystemExit as exc:
        # The host recipe requires ISO C99. The DJGPP headers expose
        # POSIX declarations only in GNU C mode.
        if str(exc) != 'Upstream configuration did not retain strict C99':
            raise
    finally:
        pq.run_logged = original
    if args.cflags not in (work/'src/Makefile.global').read_text():
        raise ValueError('Wrong PostgreSQL compiler flags')


def prepare(work):
    def view(name, *edits):
        src = PG/'src'/name
        dest = work/'src'/name
        text = src.read_text()
        for pattern, repl in edits:
            text, count = re.subn(pattern, repl, text, flags=re.M)
            if not count:
                raise ValueError(f'Review {name}: {pattern}')
        if dest.is_symlink():
            dest.unlink()
        dest.write_text(text)

    # Default to a TCP connection. Watt-32 has no local socket files.
    view('include/pg_config_manual.h', (r'^#define DEFAULT_PGSOCKET_DIR  "/tmp"$',
                                       '#define DEFAULT_PGSOCKET_DIR ""'))
    # Exclude server file syncing, SQL grammar and system locale discovery.
    view('common/Makefile', (r'^\s*(?:keywords|file_utils)\.o [^\n]*\n', ''))
    view('port/Makefile', (r'^\s*pg_localeconv_r\.o [^\n]*\n', ''))
    # DJGPP has a process locale. Its non-C locale names carry the
    # codeset after a dot. Let PostgreSQL look that up in its own table.
    view('port/chklocale.c', ('^#include <langinfo.h>$', ''),
         (r'^\s*locale_t\s+loc;', ''),
         (r'^#ifndef WIN32\n\s*loc = newlocale[\s\S]*?\n#endif',
          """    const char *codeset = strrchr(ctype, '.');
    if (!codeset || !codeset[1]) return -1;
    sys = strdup(codeset + 1);"""))
    view('interfaces/libpq/fe-print.c',
         (r'^\s*if \(pq_block_sigpipe[\s\S]*?sigpipe_masked = true;', ''),
         (r'^\s*if \(sigpipe_masked\)\n\s*pq_reset_sigpipe[^;]+;', ''))
    # The Watt-32 frontend has no process SIGPIPE or child processes.
    view('interfaces/libpq/legacy-pqsignal.c', ('^#ifndef WIN32$', '#if 0'))
    view('interfaces/libpq/fe-secure.c', ('^#ifndef WIN32$', '#if 0'), (r'^#if !defined\(WIN32\)$', '#if 0'))
    view('port/pqsignal.c', (r'^#if !\(defined\(WIN32\) && defined\(FRONTEND\)\)$', '#if 0'))
    view('port/pgsleep.c', ('#include <time.h>', '#include <time.h>\n#include <unistd.h>'),
         (r'\t\tstruct timespec delay;[\s\S]*?nanosleep\(&delay, NULL\);', '\t\tusleep(microsec);'))
    view('port/strerror.c', (r'^(\s*case (E[A-Z0-9]+):\n\s*return "E[A-Z0-9]+";)$',
                             r'#ifdef \2\n\1\n#endif'))
    for name in ['port/path.c','interfaces/libpq/fe-connect.c','interfaces/libpq/fe-auth.c']:
        view(name, (r'(\s*)rc = getpwuid_r\((\w+(?:\(\))?), [^;]+;', r'\1pw = getpwuid(\2);\1rc = pw ? 0 : errno;'))


def build(work):
    prepare(work)
    roots = []
    candidates = []
    for folder, target in [('common', 'libpgcommon_shlib.a'), ('port', 'libpgport_shlib.a'), ('interfaces/libpq', 'libpq.a')]:
        cwd = work/'src'/folder
        subprocess.run(['make', '-s', '-j'+str(JOBS), target, 'SHLIB_PREREQS='], cwd=cwd, check=True)
        objs = pq.archive_objects(AR, cwd/target)
        (roots if target == 'libpq.a' else candidates).extend(objs)
    with ThreadPoolExecutor(max_workers=JOBS) as pool:
        table = dict(zip(roots + candidates, pool.map(lambda obj: pq.symbols(NM, obj), roots+candidates)))
    chosen = set(roots)
    while True:
        unresolved = set.union(*(table[obj][1] for obj in chosen)) - set.union(*(table[obj][0] for obj in chosen))
        more = {obj for obj in candidates if table[obj][0] & unresolved} - chosen
        if not more:
            break
        chosen.update(more)
    if len({p.name for p in chosen}) != len(chosen):
        raise ValueError('Duplicate PostgreSQL object names')
    archive = work/'liblmx_pq.a'
    archive.unlink(missing_ok=True)
    subprocess.run([AR, 'rcsD', archive, *sorted(chosen)],check=True)
    exports = {line.split()[0] for line in (PG/'src/interfaces/libpq/exports.txt').read_text().splitlines()
               if line.strip() and not line.startswith('#')}
    missing = {'_'+name for name in exports} - pq.symbols(NM, archive)[0]
    if missing:
        raise ValueError(f'Missing PostgreSQL client symbols: {missing}')
    print('libpq:',len(chosen),'objects,',len(exports),'exports')


if __name__ == '__main__':
    out, watt, threads, openssl = (Path(arg).resolve() for arg in sys.argv[1:])
    configure(out, watt, threads, openssl)
    build(out)
