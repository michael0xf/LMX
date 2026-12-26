"""Compare the bytes written by the SAME kernel tool in five process layouts."""
import os
from pathlib import Path
import platform
import shutil
from cases import (parser, load, select, batch, prepare, generated, command,
                   env, run, correct, sha, Case)

# Padding belongs to the output directory only. All input pathnames are identical.
LAYOUTS = [(1,False,None),(25,True,None),(57,False,'libjemalloc.so.2'),
           (89,True,'libjemalloc.so.2'),(145,False,'libtbbmalloc_proxy.so.2')]


def translate(a,src,layout):
    length,fixed,allocator=layout
    d=src.parent
    out=d/('p'*length)
    e=env(a.root)
    cmd=command(a.tool,src,out)
    if fixed:
        cmd=['setarch',platform.machine(),'-R',*cmd]
    if allocator:
        e['LD_PRELOAD']=allocator
    r=run(cmd,d,e)
    if b'cannot be preloaded' in r.stderr or b'setarch:' in r.stderr:
        raise RuntimeError(r.stderr.decode(errors='replace')[:300])
    data={'exit':r.returncode}
    if r.returncode:
        data['refusal']=(r.stdout+r.stderr).decode(errors='backslashreplace')
    else:
        data.update({name:sha(out/name) for name in ('lmx.c','lmx.lmx')})
    return data,out


def compare(a,c,src,variants):
    answers=[]
    again=None
    for layout in variants:
        data,out=translate(a,src,layout)
        if c.expected.startswith('two:') and not data['exit'] and not again:
            again=generated(a,c,src.parent,out)
        answers.append(data)
        shutil.rmtree(out)
    ok=all(correct(c,v['exit'],v.get('refusal','')) for v in answers)
    diffs={str(i):v for i,v in enumerate(answers) if v!=answers[0]}
    report=dict(status='DIFF' if diffs else 'PASS' if ok else 'WRONG',
                baseline=answers[0],different=diffs,runs=len(answers))
    if again:
        report['generated']=compare(a,*again,variants)
        if report['generated']['status']!='PASS':
            report['status']='SECOND'
    return report


def case(a,c,d):
    if c.name=='@letters':
        # SljitUnit is in the tests of 221. Make the ordinary closure see it.
        folder=d/'tests'
        folder.mkdir()
        for f in (a.root/'lmx-dev/kernel-3/tests').glob('*.lm2'):
            if f.name!=c.file:
                (folder/f.name).symlink_to(f)
        template=Path(__file__).resolve().parents[2]/'fifth/typed-head/tests'/c.file
        shutil.copy(template,folder)
        src=prepare(a,c,d,folder/c.file,True)
        return compare(a,c,src,[(i,False,None) for i in range(1,25)]+LAYOUTS)
    return compare(a,c,prepare(a,c,d),LAYOUTS)


if __name__=='__main__':
    p=parser(__doc__)
    p.add_argument('--letters',action='store_true')
    a=p.parse_args()
    if Path('/proc/sys/kernel/randomize_va_space').read_text().strip()=='0':
        p.error('ASLR unavailable')
    rows=select(a,load(a.root))
    if a.letters:
        rows=[Case('@letters','typed_head_letters.lm2',r'TypedHeadLetters\run','0','packages: sljit;')]
    raise SystemExit(batch(a,rows,case))
