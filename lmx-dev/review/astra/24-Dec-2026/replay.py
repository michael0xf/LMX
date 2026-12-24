"""24 December review. Run from the repository root with a prebuilt kernel tool.

Use a private temporary tree. Print observations so a future fix can change them.
The watch option uses Linux inotify and the preceding review's helper.
"""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
from tools.lmx_dev import catalogue  # noqa: E402


RECIPE = 'recipe:\n    product: "lmx.c"\n    catalogue: "lmx.rows"\n    checks:\n'
PROGRAM = r"""Apples:
    return: int
    count:
        return: 23
Cart:
    return: int
    total:
        return: Apples\count()
Cart\total()
"""


def fixtures(database):
    """Compare every expectation on the sample, then try the same SQL on format 3."""
    docs = ROOT / 'docs/runtime_server'
    folder = docs / 'fixtures/catalogue'
    cols = dict(keys='record_key', callers='caller_key', callees='callee_key',
                evidence='evidence', entries='native_entry', tests='test_key',
                subjects='node_key', names='field_name', targets='value_key',
                ordinals='ordinal', slot_kinds='slot_kind', realparents='realparent_key',
                facts='record_key', status='execution_status', cycle='forward_cycle_reaches_start',
                admission_status='status', unresolved_count='unresolved_relations_in_snapshot')
    sample = sqlite3.connect(':memory:')
    sample.row_factory = sqlite3.Row
    for file in [docs / 'schema/catalogue.sql', folder / 'sample_publication.sql']:
        sample.executescript(file.read_text(encoding='utf-8'))
    cases = json.loads((folder / 'query_cases.json').read_text(encoding='utf-8'))['cases']
    current = sqlite3.connect(database.as_uri() + '?mode=ro', uri=True)
    checks, direct = [], []
    for case in cases:
        key = case['query']
        sql = (folder / 'queries' / (key + '.sql')).read_text(encoding='utf-8')
        rows = sample.execute(sql, case['parameters']).fetchall()
        for name, expected in case['expect'].items():
            if name == 'rows':
                value = len(rows)
            elif name == 'snapshot':
                value = next(r['value_text'] for r in rows if r['record_kind'] == 'snapshot')
            elif name == 'basis':
                value = next(r['value_text'] for r in rows if r['predicate'] == 'basis')
            elif name == 'default_lmx':
                value = next(r['payload_lmx'] for r in rows if r['predicate'] == 'parameter-default')
            else:
                values = [r[cols.get(name, name)] for r in rows]
                value = values if isinstance(expected, list) else values[0]
            checks.append([key, name, expected, value, expected == value])
        try:
            current.execute(sql, case['parameters']).fetchall()
            status = 'executed'
        except sqlite3.Error as error:
            status = str(error)
        direct.append([key, status])
    sample.close()
    current.close()
    return dict(sample=checks, same_sql_on_application=direct)


def prepare(folder, program):
    src, out = folder / 'sources', folder / 'product'
    src.mkdir(parents=True)
    out.mkdir()
    (src / 'recipe.lm2').write_text(RECIPE, encoding='utf-8')
    (src / 'program.lm2').write_text(program, encoding='utf-8')
    return src, out


def translate(tool, src, out):
    return [tool, src / 'recipe.lm2', src, src / 'program.lm2', out]


def query(folder, sql='', action='', **args):
    result = catalogue.query_beside(folder, folder / 'product/lmx', action, args, sql, 0, 25, 5000)
    keys = ['result', 'message', 'stale', 'staleFiles', 'items', 'matched', 'producerSha256']
    return {k: result[k] for k in keys if k in result}


def version_check(folder, rows):
    """Synthetic version change and a failing insert. Both databases are disposable."""
    results = []
    duplicate = next(line for line in rows.splitlines() if line.startswith('N\t'))
    for version in (3, 2):
        db_path = folder / f'try-{version}.sqlite'
        catalogue.build_rows(folder, rows, db_path, 'sources')
        db = sqlite3.connect(db_path)
        db.execute(f'PRAGMA user_version={version}')
        before = db.execute('SELECT count(*) FROM node').fetchone()[0]
        db.close()
        message = None
        try:
            catalogue.build_rows(folder, rows.rstrip('\n') + '\n' + duplicate + '\n', db_path, 'sources')
        except (sqlite3.IntegrityError, ValueError) as error:
            message = str(error)
        db = sqlite3.connect(db_path.as_uri() + '?mode=ro', uri=True)
        after = db.execute('SELECT count(*) FROM node').fetchone()[0]
        finish = db.execute('PRAGMA user_version').fetchone()[0]
        db.close()
        results.append(dict(start=version, before=before, error=message, after=after, finish=finish))
    return results


def trial(tool, folder, name):
    """Replay one of the 24 small translation experiments or one previous microprobe."""
    trials = json.loads((HERE / 'results.json').read_text(encoding='utf-8'))['trials']
    previous = HERE.parent / '23-Dec-2026/results.json'
    probes = json.loads(previous.read_text(encoding='utf-8'))['probes']
    src, out = folder / 'sources', folder / 'product'
    if name in trials:
        row = trials[name]
        src, out = prepare(folder, row['program'])
        recipe = 'recipe:\n'
        if row['packages']:
            recipe += '    packages: draft\n'
            (src / 'draft').mkdir()
            for path in row['packages']:
                source = ROOT / path
                content = source.read_bytes()
                if 'replace_in_copy' in row:
                    old, new = row['replace_in_copy']
                    content = content.replace(old.encode(), new.encode())
                (src / 'draft' / (source.stem + '.lm2')).write_bytes(content)
        (src / 'recipe.lm2').write_text(recipe + '    product: "lmx.c"\n    checks:\n', encoding='utf-8')
    elif name in probes:
        inputs = folder / 'inputs'
        inputs.mkdir()
        program = inputs / (name + '.lm2')
        program.write_text(probes[name]['source'], encoding='utf-8')
        out.mkdir()
        subprocess.run(['sh', ROOT / 'tools/lmx_dev/prepare_case.sh', ROOT / 'lmx-dev/kernel-3',
                        src, program, r'Probe\run'], check=True, env=dict(os.environ, LMX_CASE_WAY='short'))
    else:
        raise SystemExit('unknown case, see trials or probes in results.json')
    code = subprocess.run(translate(tool, src, out), cwd=folder, timeout=180).returncode
    print('tool', code, flush=True)
    if code:
        return
    build = r'''
        . tools/lmx_dev/target_row.sh
        lmx_target "$1/lmx.build" ""
        if test -f "$2/lmx.build"; then lmx_target "$2/lmx.build" ""; fi
        gcc $CFLAGS -I"$PWD/third_party/lmx_c99_compact/vendor/sqlite3" -O0 -o "$2/lmx" "$2/lmx.c" $LIBS
    '''
    cc = subprocess.run(['bash', '-ec', build, 'compile', tool.parent, out], timeout=180).returncode
    print('gcc', cc, flush=True)
    if cc == 0:
        code = subprocess.run([out / 'lmx'], cwd=folder, timeout=120).returncode
        print('program', code if code >= 0 else 128 - code)


def application(tool, folder):
    src, out = prepare(folder, PROGRAM)
    subprocess.run(translate(tool, src, out), check=True, timeout=180, cwd=folder, stdout=sys.stderr)
    product = out / 'lmx'
    data = {}
    for step in ['original', 'editAfter', 'editBefore']:
        if step == 'editAfter':
            (src / 'program.lm2').write_text(PROGRAM.replace('23', '24'), encoding='utf-8')
        if step != 'editAfter':
            try:
                catalogue.build_application(folder, product, 'sources', launched_in=folder)
            except ValueError as error:
                if step != 'editBefore':
                    raise
                data[step] = {'refused': str(error)}
                break
        data[step] = {
            'source_hash': hashlib.sha256((src / 'program.lm2').read_bytes()).hexdigest(),
            'database_hash': query(folder, 'SELECT path, sha256 FROM file'),
            'value': query(folder, "SELECT value FROM node WHERE kind='literal'"),
            'edge': query(folder, action='callees', name=r'Cart\total'),
        }
        if step == 'original':
            data['version_check'] = version_check(folder, (out / 'lmx.rows').read_text(encoding='utf-8'))
            data['fixture'] = fixtures(catalogue.beside_database(product))
            data['current'] = {
                'exact': query(folder, action='definition', name='total'),
                'case': query(folder, action='definition', name='Total'),
                'caller': query(folder, action='callers', name=r'Apples\count'),
                'type': query(folder, "SELECT count(*) AS n FROM node WHERE type='int'"),
                'int_atoms': query(folder, "SELECT count(*) AS n FROM node WHERE name='int'"),
                'order': query(folder, 'SELECT idx,name FROM node WHERE file=1 AND parent=7 ORDER BY idx'),
                'symbol': query(folder, action='symbol', name='total'),
            }
    return data


def watch(tool, folder):
    prev = HERE.parent / '23-Dec-2026/replay.py'
    spec = importlib.util.spec_from_file_location('previous', prev)
    old = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(old)
    for how in ['same', 'plus']:
        work = folder / how
        src, out = prepare(work, 'Count:\n    return: int\n    read:\n        return: 23\nCount\\read()\n')
        old.reopen(translate(tool, src, out), work, src, 'with_rows', how)
        if not (out / 'lmx.rows').is_file():
            continue
        for name in ['lmx.lmx', 'lmx.c', 'lmx.rows']:
            print(name, hashlib.sha256((out / name).read_bytes()).hexdigest())
        print('in graph', b'ExtraForSecondRead' in (out / 'lmx.lmx').read_bytes())
        answer = catalogue.build_application(work, out / 'lmx', 'sources', launched_in=work)
        print('nodes', answer['nodes'], query(work, "SELECT name FROM node WHERE name='ExtraForSecondRead'"))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('tool', type=Path)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--watch', action='store_true')
    group.add_argument('--trial', metavar='NAME')
    args = parser.parse_args()
    os.chdir(ROOT)
    with tempfile.TemporaryDirectory(prefix='lmx-catalogue-') as temp:
        if args.trial:
            trial(args.tool.resolve(), Path(temp), args.trial)
        elif args.watch:
            watch(args.tool.resolve(), Path(temp))
        else:
            print(json.dumps(application(args.tool.resolve(), Path(temp)), ensure_ascii=False, indent=2))
