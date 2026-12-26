"""Paired checks for the typed-head example. Both sources use identical paths."""
from pathlib import Path
import re
import shutil
import sys
import tempfile

import cases
import layouts
import quiet
from continue_layouts import save, read, announce


def main():
    p=cases.parser(__doc__)
    p.add_argument('--first', type=int, default=1)
    p.add_argument('--count', type=int, default=4)
    a=p.parse_args()
    if not 1<=a.first<=24 or a.jobs!=1 or a.count<1:
        p.error('Use one job and lengths 1..24')
    a.out.mkdir(exist_ok=True, parents=True)
    template=Path(__file__).resolve().parents[2]/'fifth/typed-head/tests/typed_head_letters.lm2'
    c=cases.Case('@letters',template.name,r'TypedHeadLetters\run','0','')
    text=template.read_text()
    # Equal byte lengths. One aligned, eight-byte address cannot end in A/B/C/a/b/c.
    mapping=dict(zip('HPXhpx','ABCabc'))
    changed,n=re.subn(r'^([HPXhpx])(?=:)',lambda m:mapping[m[1]],text,flags=re.M)
    if n!=6 or sum(a!=b for a,b in zip(text,changed))!=6:
        p.error('expected six single-letter structures')
    fingerprint=dict(template=cases.sha(template), tool=cases.sha(a.tool),
                     image=cases.sha(a.tool.with_suffix('.lmx')),mapping=mapping)
    plan=a.out/'plan.json'
    if plan.exists():
        if read(plan)!=fingerprint:
            p.error('control or input changed')
    else:
        save(plan, fingerprint)
    initial=quiet.kills()
    with tempfile.TemporaryDirectory(dir=a.out) as name:
        folder=Path(name)/'tests'
        folder.mkdir()
        for f in (a.root/'lmx-dev/kernel-3/tests').glob('*.lm2'):
            if f.name!=c.file: (folder/f.name).symlink_to(f)
        (folder/c.file).write_text(text)
        with quiet.slot(a.out):
            src=cases.prepare(a,c,Path(name),folder/c.file,True)
        staged=src/'test'/c.file
        if staged.is_symlink() or staged.resolve().parent != src/'test' or staged.read_text()!=text:
            raise ValueError('unexpected staged input')
        for length in range(a.first,min(25,a.first+a.count)):
            path=a.out/f'length-{length:02d}.json'
            if path.exists(): continue
            answers={}
            for kind,source in [('original',text),('control',changed)]:
                staged.write_text(source)
                with quiet.slot(a.out):
                    if quiet.kills()!=initial: raise quiet.Busy('system OOM change')
                    data,out=layouts.translate(a,src,(length,False,None))
                if quiet.kills()!=initial: raise quiet.Busy('system OOM change')
                answers[kind]=data
                shutil.rmtree(out)
            save(path,dict(length=length,src=str(src),out=str(out),**answers))
            announce('letters',length,answers['original']['exit'],answers['control']['exit'])
    return 0


if __name__=='__main__':
    try:
        sys.exit(main())
    except (quiet.Busy,InterruptedError) as ex:
        announce('deferred',str(ex))
        sys.exit(75)
