import json
import subprocess
import tempfile
from pathlib import Path

from tools.lmx_dev.runner import machine_lock

root = Path.cwd()
work = root / 'build2/sol-grammar-base-taj2874w'
out = Path(tempfile.mkdtemp(dir=work, prefix='depth-accept-'))
old = work / 'dynamic-head-stage02/graph-dynamic-head-03/graph_trans-prod.exe'
new = work / 'depth-stage01/graph-depth-tokens/graph_trans-prod.exe'
config = json.loads((root / 'build2/lmx_dev/config.json').read_text(encoding='utf-8'))
assignment = [
    '  structure fields=3', '    atom "a"', '    atom "b"', '    atom "c"', '  atom ".:"',
    '  frame head="f" body=structure fields=0'
]
compare = ['  atom "a"', '  atom ".="', '  atom "b"']
required = {
    'group-spaced': ('(a b c) .: f()', assignment),
    'group-tight': ('(a b c).:f()', assignment),
    'ordinary-tight': ('a.:f()', ['  atom "a"', '  atom ".:"', '  frame head="f" body=structure fields=0']),
    'bounded-tight': ('(a b).:(b a)', ['  structure fields=2', '    atom "a"', '    atom "b"', '  atom ".:"', '  structure fields=2', '    atom "b"', '    atom "a"']),
    'compare-bounded-tight': ('a.=(b)', ['  atom "a"', '  atom ".="', '  structure fields=1', '    atom "b"']),
    'compare-spaced': ('a .= b', compare),
    'compare-tight': ('a.=b', compare),
}
historical = {
    'plain-assignment': 'target:= source',
    'signature': 'Target:: Description',
    'empty-head': '(): value',
    'decimals': '1. + 2\n.5 + 1',
    'comment-literal': 'mark: ".: .=" # .: .=',
    'qualified-c': 'c.field(x)',
}
defer = {'numeric-compare': '2.=3', 'depth-explicit': '2.(3)+4'}
failures = []

def probe(expr, name, graph, label):
    source = out / (name + '.lmx')
    if not source.exists():
        source.write_text(expr + '\n', encoding='utf-8', newline='\n')
    proc = subprocess.run([graph, '0', 'entry', '0', '--', 'p0', source], cwd=out, capture_output=True, timeout=15)
    data = proc.stdout + proc.stderr
    (out / (name + '.' + label + '.log')).write_bytes(data)
    return proc.returncode, [line for line in data.decode('utf-8', 'replace').splitlines() if not line.startswith('l2_eternal_driver:')]

with machine_lock(Path(config['lock']), list(map(Path, config['busy_markers']))):
    for name, (text, want) in required.items():
        answer = probe(text, name, new, 'new')
        ok = answer[0] == 0 and answer[1][1:] == want
        print(name, ok, answer, flush=True)
        if not ok:
            failures.append(name)
    for name, text in historical.items():
        before = probe(text, name, old, 'old')
        after = probe(text, name, new, 'new')
        ok = before == after
        print(name, ok, flush=True)
        if not ok:
            failures.append(name)
    for name, text in defer.items():
        print(name, probe(text, name, new, 'new'), flush=True)
print('FAILED', failures, out, flush=True)
raise SystemExit(bool(failures))