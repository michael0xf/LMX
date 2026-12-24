# TEMPORARY — временная обвязка для проверки черновика Mix.
"""Optional cross-check. The viewer itself never runs Node."""
import subprocess
import sys

from document import DRAFT
from engine import Engine, ROOT


SITE = r'''
import {highlightSource} from "./lmx-dev/js-parser/highlight.mjs";
import fs from "node:fs";
const text = fs.readFileSync(0, "utf8");
const roles = {plain:" ", name:"n", head:"h", number:"m", door:"d", signature:"g",
               call:"f", operator:"o", punctuation:"p", string:"s", comment:"c"};
const ink = highlightSource(text).map(({start, end, kind}) =>
    roles[kind].repeat([...text.slice(start, end)].length));
process.stdout.write(ink.join(""));
'''


def compare(engine, label, text):
    diagnostic, actual = engine.syntax(text)
    if diagnostic != (0, 0, 0):
        raise ValueError(f'{label}: Reader {diagnostic}')
    expected = subprocess.check_output(
        ['node', '--input-type=module', '-e', SITE], cwd=ROOT,
        input=text.encode('utf-8')).decode('ascii')
    if len(expected) != len(text) or len(actual) != len(text):
        raise ValueError(f'{label}: incomplete coverage')
    for pos, (native, site) in enumerate(zip(actual, expected)):
        if native != site:
            line = text.count('\n', 0, pos) + 1
            column = pos - text.rfind('\n', 0, pos)
            raise ValueError(f'{label}:{line}:{column} {native!r} != {site!r}')
    return len(actual)


if __name__ == '__main__':
    files = [DRAFT.parent / 'http' / 'address.lm2']
    files.extend(sorted(p for p in DRAFT.iterdir() if p.suffix in {'.lm2', '.lm3', '.lmx'}))
    with Engine(sys.argv[1]) as engine:
        total = sum(compare(engine, p.name, p.read_bytes().decode('utf-8-sig')) for p in files)
        compare(engine, 'unicode', 'Demo:\r\n    ёж :int 5 # 😀\r\n    ёж **= 2\r\n')
    print(f'LMX and site agree on {len(files)} files, {total} characters + Unicode/CRLF sample')
