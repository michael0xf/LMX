"""Shared Linux acceptance adapter. Inputs are the unchanged flat kernel and its table."""
import argparse
import concurrent.futures as cf
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess as sp
import tempfile
import time


@dataclass(frozen=True)
class Case:
    name: str
    file: str
    entry: str
    expected: str
    note: str


def load(root):
    table = root/'tools/lmx_dev/acceptance_cases.tsv'
    rows = [Case(*line.split('\t', 4)) for line in table.read_text().splitlines()
            if line.strip() and not line.startswith('#')]
    if (not rows or len({c.name for c in rows}) != len(rows)
            or any(not re.fullmatch(r'[a-zA-Z0-9_-]+', c.name) for c in rows)):
        raise ValueError('invalid or duplicate acceptance names')
    return rows


def parser(description):
    p = argparse.ArgumentParser(description=description)
    for name in ('root', 'tool', 'out'):
        p.add_argument('--'+name, type=lambda s: Path(s).resolve(), required=True)
    p.add_argument('--jobs', type=int, default=1)
    p.add_argument('--shard', default='0/1', help='zero-based I/N, table order')
    p.add_argument('cases', nargs='*')
    return p


def select(a, rows):
    i,n = map(int,a.shard.split('/'))
    if not 0 <= i < n or a.jobs < 1:
        raise ValueError('require 0 <= I < N and jobs >= 1')
    names = set(a.cases)
    if names - {r.name for r in rows}:
        raise ValueError(f'unknown cases: {sorted(names - {r.name for r in rows})}')
    chosen = [c for c in rows if not names or c.name in names][i::n]
    if not chosen:
        raise ValueError('empty selection')
    return chosen


def sha(file):
    with file.open('rb') as h:
        return hashlib.file_digest(h, 'sha256').hexdigest()


def env(root):
    return dict(os.environ, LMX_CASE_WAY='short',
                LMX_LIBRARIES=str(root/'third_party/lmx_c99_compact/vendor'),
                LMX_PACKAGES=str(root/'lmx-dev/libraries'))


def run(cmd, cwd, e, timeout=180):
    try:
        r = sp.run(cmd, cwd=cwd, env=e, capture_output=True, timeout=timeout)
    except sp.TimeoutExpired as ex:
        raise RuntimeError('timeout: '+str(cmd[0])) from ex
    if r.returncode in (-9, 137) or b'Killed signal terminated program' in r.stderr:
        raise InterruptedError(str(cmd[0]))
    return r


def prepare(a,c,d,file=None,kernel=False):
    src = d/'s'
    k = a.root/'lmx-dev/kernel-3'
    e = env(a.root)
    m = re.match(r'packages: ([^;]+);',c.note)
    e.update(LMX_CASE_PACKAGES=m[1] if m else '', LMX_CASE_KERNEL='1' if kernel else '',
             LMX_CASE_CLOSURE='', LMX_DEV_TOOLS=str(a.root/'tools/lmx_dev'))
    r = run(['sh',a.root/'tools/lmx_dev/prepare_case.sh',k,src,file or k/'tests'/c.file,c.entry],d,e)
    if r.returncode:
        raise RuntimeError('prepare '+str(r.returncode)+' '+r.stderr.decode(errors='replace')[:300])
    return src


def command(tool,src,product):
    product.mkdir()
    return [tool,src/'recipe.lm2',src,src/'program.lm2',product]


def correct(c,code,words):
    if not c.expected.startswith('refused:'):
        return code == 0
    count,_,named = c.expected[8:].partition(' ')
    before,sep,where = named.rpartition(' in ')
    msg = ' '.join(x for x in words.splitlines() if not x.startswith('tool: exit'))
    msg = ' '.join(msg.split())
    if code != int(count) or code == 14:
        return False
    if sep and '\\' in where:
        return before in msg and ' in '+where+' ' in msg+' '
    return named in msg


def compile_c(a,d,product,flags,compiler='gcc'):
    # Read both the tool's target and the per-test package metadata, as in the native driver.
    sh = r"""
set -e
. "$1/tools/lmx_dev/target_row.sh"
. "$1/tools/lmx_dev/packages.sh"
row="$2/lmx.build"
if grep -q '\.sources=' "$3/lmx.build" 2>/dev/null; then row="$3/lmx.build"; fi
lmx_target "$row" ""
packages_apply "$4/s.packages"
p=$3
shift 4
exec "$@" $CFLAGS -o "$p/lmx" "$p/lmx.c" $LMX_CSOURCES $LIBS
"""
    return run(['sh','-c',sh,'build',a.root,a.tool.parent,product,d,compiler,*flags],d,env(a.root),300)


def generated(a,c,d,product,flags=()):
    r = compile_c(a,d,product,flags)
    if r.returncode:
        raise RuntimeError(r.stderr.decode(errors='replace')[:400])
    built=d/'built'
    built.mkdir()
    e = env(a.root)
    e.update(LMX_KERNEL_TEST_ROOT=str(a.root),LMX_KERNEL_TEST_CASE=c.name,
             LMX_KERNEL_TEST_OUT=str(built),LMX_KERNEL_TEST_MODULES=modules(a.root))
    r=run([product/'lmx'],d,e)
    if r.returncode:
        raise RuntimeError('generator exit '+str(r.returncode))
    return second(a,c,built,d)


def second(a,c,built,d):
    _,name,entry,expected=c.expected.split(':')
    shutil.copy(a.root/'lmx-dev/kernel-3/tests'/name,built)
    later=d/'second'
    later.mkdir()
    nextcase=Case(c.name,name,entry,expected,c.note)
    return nextcase,prepare(a,nextcase,later,built/name,'/' not in c.file)


def modules(root):
    return ';'.join(str(p.relative_to(root)) for part in ('kernel','tests')
                    for p in sorted((root/'lmx-dev/kernel-3'/part).glob('*.lm2')))


def batch(a,rows,worker):
    start=time.monotonic()
    a.out.mkdir(parents=True,exist_ok=False)
    facts=dict(tool=sha(a.tool),table=sha(a.root/'tools/lmx_dev/acceptance_cases.tsv'),
               cases=[c.name for c in rows],shard=a.shard,jobs=a.jobs)
    (a.out/'plan.json').write_text(json.dumps(facts,indent=2)+'\n')
    def one(c):
        t=time.monotonic()
        try:
            with tempfile.TemporaryDirectory(dir=a.out) as tmp:
                result=worker(a,c,Path(tmp))
        except InterruptedError as ex:
            result=dict(status='137',error=str(ex))
        except Exception as ex:
            result=dict(status='ERROR',error=str(ex))
        result.update(case=c.name,seconds=round(time.monotonic()-t,3))
        return result

    last={}
    with (a.out/'attempts.jsonl').open('w',buffering=1) as log:
        def record(row):
            last[row['case']]=row
            print(json.dumps(row,ensure_ascii=False),file=log)
            if len(last)%20==0 or row['status']!='PASS':
                print(len(last),len(rows),row['case'],row['status'],flush=True)
        with cf.ThreadPoolExecutor(a.jobs) as pool:
            for f in cf.as_completed([pool.submit(one,c) for c in rows]):
                record(f.result())
        for c in rows:
            if last[c.name]['status']=='137':
                record(one(c))  # no other job of this batch is running
    final=[last[c.name] for c in rows]
    failed=sum(r['status']!='PASS' for r in final)
    (a.out/'results.json').write_text(json.dumps(final,indent=2,ensure_ascii=False)+'\n')
    print(f'{len(final)} cases, {failed} non-green, {time.monotonic()-start:.1f}s',flush=True)
    return int(bool(failed))
