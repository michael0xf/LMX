#!/usr/bin/env python3
# strip_root_lines.py (mac-haiku, 27 December 2026): copy a twin without the root run lines NAME\method() of its program.
# Usage: python3 -B strip_root_lines.py SOURCE TARGET
# A root run line has no indentation and is one call with empty brackets, for instance AstraKernelStatus\run(). The compiled
# program runs such a line before the driver asks the interpreter, and the LM3 runner runs it too (checked on 27 December 2026),
# so the copy used by tw_mine.sh must not keep the program's own lines. The driver that tw.sh appends ends with its own start
# line (RuleDriver\start()), which must stay: so the LAST root run line of the file is kept and every earlier one is removed.
# The counts go to stderr.
import pathlib
import re
import sys

ROOT_RUN = re.compile(r'^[A-Za-z_]\w*\\\w+\(\)[ \t]*$')


def main():
    source, target = (pathlib.Path(p) for p in sys.argv[1:3])
    lines = source.read_text(encoding='utf-8').split('\n')
    calls = [i for i, line in enumerate(lines) if ROOT_RUN.match(line)]
    drop = set(calls[:-1])
    kept = [line for i, line in enumerate(lines) if i not in drop]
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text('\n'.join(kept), encoding='utf-8', newline='\n')
    print(f'root run lines: {len(calls)}, removed {len(drop)} (program lines), kept '
          f'{len(calls) - len(drop)} (the last one, the driver start)', file=sys.stderr)


if __name__ == '__main__':
    main()
