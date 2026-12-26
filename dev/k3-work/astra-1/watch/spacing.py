"""Supplement the five recorded translations with one reproducible malloc layout."""
import fcntl
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile

import cases
import layouts
from inspect_layouts import same_diagnostic_at_source
import quiet
from continue_layouts import announce, read, save


def spaced(a, c, src, reference, seed):
    out = src.parent / ('g' * 113)
    cmd = cases.command(a.tool, src, out)
    with tempfile.TemporaryFile() as marker:
        fd = marker.fileno()
        e = dict(cases.env(a.root), LD_PRELOAD=str(a.gaps),
                 LMX_LAYOUT_REPORT=str(fd), LMX_LAYOUT_SEED=str(seed))
        r = subprocess.run(cmd, cwd=src.parent, env=e, capture_output=True,
                           pass_fds=(fd,), timeout=180)
        marker.seek(0)
        report = marker.read()
    if r.returncode in (-9, 137):
        raise InterruptedError(c.name)
    if len(report) != 4 or not int.from_bytes(report,sys.byteorder):
        raise RuntimeError('no allocation report for ' + c.name)
    data = {'exit': r.returncode}
    if r.returncode:
        data['refusal'] = (r.stdout+r.stderr).decode(errors='backslashreplace')
    else:
        data.update({name: cases.sha(out/name) for name in ('lmx.c','lmx.lmx')})
    status = 'PASS' if data == reference['baseline'] else 'DIFF'
    row = dict(status=status, seed=seed, calls=int.from_bytes(report,sys.byteorder),
               observed=data)
    # The compiler can print the full input filename in a diagnostic. If the
    # previous temporary root alone changed, repeat all five layouts right here.
    # No part of the six current answers is dropped or normalized.
    if status=='DIFF' and same_diagnostic_at_source(reference['baseline'],data,str(src)):
        control=layouts.compare(a,c,src,layouts.LAYOUTS)
        row.update(same_source=control,src=str(src),comparison_layouts=layouts.LAYOUTS)
        if control['status']=='PASS' and control['baseline']==data:
            row['status']='PASS'
    if c.expected.startswith('two:') and not r.returncode:
        later, next_src = cases.generated(a,c,src.parent,out)
        row['generated'] = spaced(a,later,next_src,reference['generated'],seed)
        if row['generated']['status'] != 'PASS':
            row['status']='SECOND'
    return row


def main():
    p=cases.parser(__doc__)
    p.add_argument('--gaps', type=lambda s:Path(s).resolve(),required=True)
    p.add_argument('--reference',type=Path,required=True)
    p.add_argument('--limit',type=int,default=4)
    a=p.parse_args()
    if a.jobs != 1 or a.limit < 1:
        p.error('one job and a positive limit required')
    source = read(a.reference/'plan.json')
    if source['table'] != cases.sha(a.root/'tools/lmx_dev/acceptance_cases.tsv') or \
       source['tool'] != cases.sha(a.tool) or source['image'] != cases.sha(a.tool.with_suffix('.lmx')):
        p.error('input mismatch')
    a.out.mkdir(exist_ok=True, parents=True)
    lock=(a.out/'run.lock').open('a')
    try:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    except BlockingIOError:
        return 75
    plan = dict(source=source, gaps=cases.sha(a.gaps),layout=113)
    if (a.out/'plan.json').exists():
        if plan != read(a.out/'plan.json'):
            p.error('changed translator, source plan or allocation fixture')
    else:
        save(a.out/'plan.json',plan)
    done=a.out/'cases'
    done.mkdir(exist_ok=True)
    start=quiet.kills()
    ran=0
    for c in cases.select(a,cases.load(a.root)):
        path=done/(c.name+'.json')
        baseline=a.reference/'cases'/path.name
        if path.exists() or not baseline.exists(): continue
        if (a.reference/'PAUSE').exists(): return 75
        ref=read(baseline)
        if ref['case'] != c.name or 'baseline' not in ref:
            p.error('bad reference '+str(baseline))
        seed=int(hashlib.sha256(c.name.encode()).hexdigest()[:8],16)
        try:
            with quiet.slot(a.out), tempfile.TemporaryDirectory(dir=a.out) as d:
                if quiet.kills()!=start: raise quiet.Busy('system OOM change')
                src=cases.prepare(a,c,Path(d))
                result=spaced(a,c,src,ref,seed)
                if quiet.kills()!=start: raise quiet.Busy('system OOM change')
        except (quiet.Busy, InterruptedError) as ex:
            announce('defer',c.name,str(ex))
            return 75
        result.update(case=c.name,reference=cases.sha(baseline))
        save(path,result)
        announce(c.name,result['status'],result['calls'])
        ran+=1
        if ran>=a.limit: break
    return 0


if __name__=='__main__':
    sys.exit(main())
