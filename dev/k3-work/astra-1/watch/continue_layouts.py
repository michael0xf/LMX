"""One writer, one case at a time, checkpoint after every case. Linux."""
import collections
import fcntl
import json
import os
from pathlib import Path
import sys
import tempfile
import time

import cases
import layouts
import quiet


def save(path, obj):
    tmp = path.with_suffix('.new')
    with tmp.open('w', encoding='utf8') as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
        f.write('\n')
        f.flush()
        os.fsync(f.fileno())
    tmp.replace(path)
    fd = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def read(path):
    return json.loads(path.read_text())


def announce(*args):
    print(time.strftime('%F %T'), *args, flush=True)


def check_import(src, facts, known):
    plan = read(src/'plan.json')
    if any(plan[k] != facts[k] for k in ('tool','table')):
        raise ValueError(f'Input mismatch at {src}')
    names = set(plan['cases'])
    if not names.issubset(set(facts['cases'])):
        raise ValueError(f'Unrecognized cases at {src}')
    for line in (src/'attempts.jsonl').read_text().splitlines():
        row = json.loads(line)
        if row['status'] != 'PASS':
            continue
        name = row['case']
        if name not in names or row['runs'] != len(layouts.LAYOUTS) or row['different']:
            raise ValueError(f'Invalid record for {name}')
        if name in known and known[name]['baseline'] != row['baseline']:
            raise ValueError(f'Conflicting records for {name}')
        known[name] = row


def main():
    parser = cases.parser(__doc__)
    parser.add_argument('--previous', type=Path, action='append', default=[])
    parser.add_argument('--batch-size', type=int, default=4)
    parser.add_argument('--seconds', type=int, default=35)
    parser.add_argument('--batches', type=int, default=1)
    a = parser.parse_args()
    if a.jobs != 1 or min(a.batch_size,a.seconds,a.batches) < 1:
        parser.error('Use one job and positive limits')
    if int(Path('/proc/sys/kernel/randomize_va_space').read_text()) == 0:
        parser.error('ASLR disabled')
    a.out.mkdir(exist_ok=True, parents=True)
    lock = (a.out/'run.lock').open('a')
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        announce('another batch owns this output directory')
        return 75
    rows = cases.select(a, cases.load(a.root))
    facts = dict(tool=cases.sha(a.tool), table=cases.sha(a.root/'tools/lmx_dev/acceptance_cases.tsv'),
                 image=cases.sha(a.tool.with_suffix('.lmx')),
                 cases=[r.name for r in rows], jobs=1, shard=a.shard,
                 layouts=[list(x) for x in layouts.LAYOUTS], driver=cases.sha(Path(layouts.__file__)),
                 adapter=cases.sha(Path(cases.__file__)))
    plan = a.out/'plan.json'
    if plan.exists() and facts != read(plan):
        parser.error('plan changed; keep the original inputs or use a fresh output')
    if not plan.exists():
        save(plan, facts)
    done = a.out/'cases'
    done.mkdir(exist_ok=True)
    known = {}
    for src in a.previous:
        check_import(src, facts, known)
    for c in rows:
        path = done/(c.name+'.json')
        if path.exists():
            old = read(path)
            if c.name != old['case'] or old['runs'] != len(layouts.LAYOUTS):
                raise ValueError(f'Invalid checkpoint {path}')
            known[c.name] = old
        elif c.name in known:
            save(path,known[c.name])
    def summary():
        counts = collections.Counter(x['status'] for x in known.values())
        left = [c.name for c in rows if c.name not in known]
        info = dict(time=time.strftime('%FT%T%z'), total=len(rows), finished=len(known),
                    remaining=len(left), next=left[:1], counts=dict(counts), oom=quiet.kills())
        save(a.out/'progress.json',info)
        if not left:
            save(a.out/'results.json',[known[c.name] for c in rows])
        return info
    announce('start',summary())
    original = cases.run
    def checked(*args,**kwargs):
        if (a.out/'PAUSE').exists():
            raise quiet.Busy('paused by request')
        with quiet.slot(a.out):
            if quiet.kills() != initial:
                raise quiet.Busy('system OOM count changed')
            return original(*args,**kwargs)
    cases.run = layouts.run = checked
    initial = quiet.kills()
    log = (a.out/'attempts.jsonl').open('a',buffering=1)
    for section in range(a.batches):
        batch = [c for c in rows if c.name not in known][:a.batch_size]
        if not batch:
            break
        start = time.monotonic()
        for c in batch:
            if time.monotonic()-start >= a.seconds:
                break
            if (a.out/'PAUSE').exists():
                return 75
            begin = time.monotonic()
            try:
                with tempfile.TemporaryDirectory(dir=a.out, prefix='work-') as tmp:
                    result=layouts.case(a,c,Path(tmp))
                if quiet.kills()!=initial:
                    raise quiet.Busy('system OOM count changed')
            except (quiet.Busy, InterruptedError) as ex:
                announce('deferred', c.name, str(ex))
                return 75
            except Exception as ex:
                announce('error',c.name,repr(ex))
                raise
            result.update(case=c.name,seconds=round(time.monotonic()-begin,3))
            save(done/(c.name+'.json'),result)
            print(json.dumps(result,ensure_ascii=False),file=log)
            known[c.name] = result
            info = summary()
            announce(info['finished'],c.name,result['status'], result['seconds'], 's',quiet.available(),'MiB')
        announce('batch complete', section+1, info['counts'])
        if not info['remaining']:
            break
        if section+1 < a.batches:
            time.sleep(1)
    return int(any(r['status']!='PASS' for r in known.values()))


if __name__=='__main__':
    sys.exit(main())
