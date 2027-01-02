#!/usr/bin/env python3
"""Build and audit the Windows Full DLL. Run after ports.sh windows-x64."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shlex
import subprocess
import sys
from types import SimpleNamespace
import zipfile

from link import cache_entries

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import audit as binary_audit
VENDOR = HERE.parents[2] / 'third_party/lmx_c99_compact/vendor'
# The same native calls as the L2 smoke client. This probe checks actual
# import-library linkage on a cross host, not runtime behavior.
CLIENT = '''#include <sqlite3/sqlite3.h>
#include <lz4/lib/lz4.h>
#include <zstd/lib/zstd.h>
#define MINIZ_NO_ZLIB_COMPATIBLE_NAMES
#define MINIZ_NO_ZLIB_APIS
#include <miniz/miniz.h>
int main(void) {
    return sqlite3_libversion_number() != SQLITE_VERSION_NUMBER ||
           LZ4_versionNumber() != LZ4_VERSION_NUMBER ||
           ZSTD_versionNumber() != ZSTD_VERSION_NUMBER ||
           !mz_zip_validate_file_archive("sample.zip", 0, NULL);
}
'''
CALLS = {'sqlite3_libversion_number', 'LZ4_versionNumber', 'ZSTD_versionNumber',
         'mz_zip_validate_file_archive'}


def probe(root, result):
    output = root / 'dll'
    cache = cache_entries(root)
    cc, nm, ar, objdump, strip, ninja = [cache['CMAKE_'+name] for name in
                                        ('C_COMPILER', 'NM', 'AR', 'OBJDUMP', 'STRIP', 'MAKE_PROGRAM')]
    tokens = shlex.split(subprocess.check_output(
        [ninja, '-t', 'commands', '-s', 'full_inventory.exe'], cwd=root, text=True))
    manifest = (HERE.parent / 'archives.txt').read_text().splitlines()
    selected = {}
    for s in tokens:
        if s.endswith('.a') and not s.startswith('-'):
            lib = (root / s).resolve()
            if root in lib.parents and lib.name in manifest and lib.is_file():
                selected[lib.name] = s
    result.update(archives=len(selected), missing=sorted(set(manifest) - selected.keys()))
    if not selected:
        raise ValueError('No target archives')
    system = [s for s in tokens if s.startswith(('-l', '-L'))]

    def run(*cmd):
        with (output / 'build.log').open('a') as log:
            print(shlex.join(map(str, cmd)), file=log, flush=True)
            subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT, cwd=root, check=True)

    objects = []
    for port in ('fatfs', 'lwip'):
        obj = 'dll/'+port+'.o'
        run(cc, '-std=c99', '-Os', '-DSODIUM_STATIC', '-Icollection/libsodium-stage/include',
            '-Icollection/extensions/storage_extra/fatfs_profile', '-c', HERE / (port+'.c'), '-o', obj)
        objects.append(obj)
    clients = root / 'win-clients.txt'
    include_clients = clients.is_file() and {'liblmx_db_trilogy.a', 'liblmx_pq.a'} <= selected.keys()
    if include_clients:
        run(ninja, '-j', '4', 'win_clients')
        objects.extend(clients.read_text().splitlines())
    binary = 'dll/unstripped/lmx_full.dll'
    implib = 'dll/liblmx_full.dll.a'
    run(cc, '-shared', *objects, '-Wl,--whole-archive', *selected.values(),
        '-Wl,--no-whole-archive', '-Wl,--no-gc-sections', '-Wl,--export-all-symbols',
        '-Wl,-Map,dll/link.map', '-Wl,--out-implib,'+implib, '-o', binary, *system)
    result['linked'] = True

    def imports(path):
        rows = subprocess.check_output([objdump, '-p', path], cwd=root, text=True)
        return sorted(set(re.findall(r'DLL Name:\s+(\S+)', rows))), rows

    result['imports'], _ = imports(binary)
    # Check the separately supplied PostgreSQL client against its import
    # library. That import library cannot provide any static core members.
    for token in tokens:
        if Path(token).name != 'libpq.dll.a':
            continue
        implib_path = (root / token).resolve(strict=True)
        pq = implib_path.parents[1] / 'bin/libpq.dll'
        exported = binary_audit.exports(SimpleNamespace(objdump=objdump), pq, 'PE')
        declared = {s[6:] for s in binary_audit.symbols(nm, implib_path, 'PE', inputs=True)
                    if s.startswith('__imp_')}
        result['prebuiltLibpq'] = dict(sha256=hashlib.sha256(pq.read_bytes()).hexdigest(),
                                        namedExports=len(exported), importStubs=len(declared),
                                        imports=imports(pq)[0], missing=sorted(declared-exported),
                                        extra=sorted(exported-declared))
        if not declared or exported != declared:
            raise ValueError('Prebuilt libpq ABI mismatch')
        break
    run(strip, '--strip-unneeded', '-o', 'dll/lmx_full.dll', binary)
    required = CALLS | {'bson_new', 'XML_ParserCreate', 'sodium_init', 'zlibVersion', 'lmx_ea_memset'}
    required.update(('kopen', 'kclose', 'knet_open', 'lmx_mpi_pair', 'ncmpi_create', 'ncmpi_open',
                     'ncmpi_put_vara_int_all', 'ncmpi_get_vara_int_all'))
    if include_clients:
        required.update(('lmx_mysql_open', 'lmx_postgresql_open', 'lmx_mongodb_open', 'lmx_remote_open'))
    for name, symbol in [('libxml2.a', 'xmlReadMemory'), ('libssl.a', 'SSL_new'),
                         ('libcrypto.a', 'OpenSSL_version'), ('liblmx_klib_threads.a', 'kt_for'),
                         ('libevent_pthreads.a', 'evthread_use_pthreads')]:
        if name in selected:
            required.add(symbol)
    (output / 'api.txt').write_text(''.join(s+'\n' for s in sorted(required)))
    (output / 'inputs.txt').write_text(''.join(s+'\n' for s in [*selected.values(), *objects]))
    run(sys.executable, '-B', HERE.parent / 'audit.py', '--binary', binary, '--after',
        'dll/lmx_full.dll', '--map', 'dll/link.map', '--inputs', 'dll/inputs.txt',
        '--output', 'dll/audit.json', '--required-exports', 'dll/api.txt',
        '--nm', nm, '--objdump', objdump, '--ar', ar)
    audit = json.loads((output / 'audit.json').read_text())
    for key in ('objects', 'mapped', 'strong', 'exports', 'missingExports', 'sectionsMatch', 'exportsMatch'):
        result[key] = audit[key]
    result['missingStrong'] = audit['missing']
    (output / 'client.c').write_text(CLIENT)
    run(cc, '-std=c99', '-I'+str(VENDOR), 'dll/client.c', implib, '-o', 'dll/client.exe')
    dlls, text = imports('dll/client.exe')
    if 'lmx_full.dll' not in dlls or not all(re.search(r'\b'+name+r'\b', text) for name in CALLS):
        raise ValueError('Missing linked client imports')
    with zipfile.ZipFile(output / 'sample.zip', 'w', zipfile.ZIP_DEFLATED) as archive:
        archive.writestr('sample.txt', b'LMX Full native import check.')
    result.update(linkedClientImports=sorted(CALLS), ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('build', type=Path)
    root = parser.parse_args().build.resolve(strict=True)
    output = root / 'dll'
    (output / 'unstripped').mkdir(parents=True, exist_ok=True)
    for name in ('build.log', 'audit.json', 'unstripped/lmx_full.dll', 'lmx_full.dll', 'client.exe'):
        (output / name).unlink(missing_ok=True)
    result = dict(ok=False, linked=False, executed=False)
    try:
        probe(root, result)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        result['error'] = str(exc)[:300]
        log = output / 'build.log'
        if log.is_file():
            # A failed whole-archive linker command may span many kilobytes.
            # Surface actual diagnostics in both the job and its inventory.
            lines = log.read_text(errors='replace').splitlines()
            causes = [line for line in lines if re.search(
                r'undefined reference|multiple definition|cannot find|error:|too many exports', line, re.I)]
            if causes:
                result['error'] = causes[0][:500]
            for line in (causes[:24] or lines[-12:]):
                print(line[:600], file=sys.stderr)
    inventory = root / 'inventory.json'
    report = json.loads(inventory.read_text())
    if result['ok']:
        result['image'] = 'lmx_full.dll'
        result['sha256'] = hashlib.sha256((output / result['image']).read_bytes()).hexdigest()
        report.update(binary=result['image'], sha256=result['sha256'])
    result['full'] = bool(result['ok'] and not result['missing'] and not result['missingStrong'])
    report.update(full=result['full'], shared=result)
    inventory.write_text(json.dumps(report, indent=2)+'\n')
    (output / 'report.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result))
    return 0 if result['ok'] else 1


if __name__ == '__main__':
    sys.exit(main())
