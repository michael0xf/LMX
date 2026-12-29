"""Add a block trace to the exact assembly measured by count.py."""
from pathlib import Path
import json
import re
src=Path("counted.s").read_text().splitlines(True)
out=[]
meta=[]
fn=''
first=False
starts=ends=0
for i,line in enumerate(src):
    if re.match('^[a-zA-Z_][a-zA-Z_0-9]*:$',line):
        fn=line.strip()[:-1]
        first=True
    m=re.fullmatch(r'\taddq \$(\d+), meter_total\(%rip\)\n',line)
    if m:
        k=len(meta)
        n=int(m[1])
        j=i+2
        # The previous counter also times the resolver and modifiers. A
        # closing sample immediately before ret is instrumentation.
        block=[]
        while len(block)<n:
            if src[j].startswith('\tpushfq'):
                assert src[j+5].startswith('\tpopfq')
                j+=6
            else:
                block.append(src[j].strip())
                j+=1
        meta.append([fn,n,first,block[-1],i+1])
        first=False
        # Flags have been saved by count.py. Skip meter_total outside the trial.
        out.extend(["\tcmpb $0, recording(%rip)\n", "\tje 99f\n", line,
                    "\tpushq %rax\n", "\tmovq used_blocks(%rip), %rax\n",
                    "\tcmpq $3000000, %rax\n", "\tjae 98f\n",
                    f"\tmovl ${k}, history(,%rax,4)\n", "98:\n",
                    "\tincq used_blocks(%rip)\n", "\tpopq %rax\n","99:\n"])
        continue
    out.append(line)
    if line.strip()=='movq\t%rax, baseline(%rip)':
        out.append('\tmovb $1, recording(%rip)\n')
        starts+=1
    elif line.strip()=='movq\tmeter_total(%rip), %rsi':
        out.append('\tmovb $0, recording(%rip)\n')
        ends+=1
assert starts==ends==2,(starts,ends)
Path('trace.s').write_text(''.join(out))
Path('blocks.json').write_text(json.dumps(meta))
