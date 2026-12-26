"""Generate the separate named-string control outside the library, then translate it."""
import csv
from pathlib import Path
import re
import subprocess
import sys

from probe import ks


def main(tool, output):
    here = Path(__file__).resolve().parent
    with (here/'methods.tsv').open() as f:
        groups = {r['method'].split('\\')[0] for r in csv.DictReader(f, delimiter='\t')
                  if r['status'] == 'C'}
    graph = '\n'.join((ks.SRC/(n+'.lmx')).read_text() for n in ks.ORDER)
    lines = []
    count = 0
    for line in graph.splitlines():
        if re.match(r'^\w+:', line):
            group = line.split(':')[0]
        literal = re.fullmatch(r'( +)throw: MapFailure\(("[^"]*")\)', line)
        if literal and group in groups:
            count += 1
            name = f'whyNamed{count}'
            lines.append(f'{literal[1]}{name} :[]char {literal[2]}')
            line = f'{literal[1]}throw: MapFailure({name})'
        lines.append(line)
    if count != 18:
        raise SystemExit('Sources differ from the 223 control')
    output = output.resolve()
    output.mkdir(parents=True)
    (output/'examples').mkdir()
    (output/'bin').mkdir()
    (output/'examples/map.lm2').write_text('\n'.join(lines) + '\n')
    (output/'recipe.lm2').write_text(ks.RECIPE)
    return subprocess.call([tool.resolve(), output/'recipe.lm2', output, here/'named.lm2',
                            output/'bin'], cwd=output)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit('named.py TOOL NEW_DIRECTORY')
    sys.exit(main(*map(Path, sys.argv[1:])))
