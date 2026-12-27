#!/usr/bin/env python3
# lit_probe.py (haiku, 26 Dec 2026): the rows of ROWS.tsv on both roads, through check.py's own run_one:
# the translator road (DIRECT: the Tool, then TinyCC, then the program) and the interpreter road (LETTER).
# The expected value is the value of Probe\run; a crash of the program shows as a word, not as the value.
# Usage (WSL, from the repository root; TOOL and CC in the environment, as run_lit226.sh sets them):
#   python3 -B dev/k3-work/haiku/lit226/lit_probe.py dev/k3-work/haiku/lit226/ROWS.tsv
import os
import sys
from pathlib import Path

REPO = Path('/mnt/c/Nyasha_Planet/LMX')
BOOKS = REPO / 'dev/k3-work/astra-web/books'
os.chdir(REPO)
sys.path.insert(0, str(BOOKS))
import check  # noqa: E402  (reads TOOL and CC from the environment)


def main(rows_file):
    rows_path = Path(rows_file).resolve()
    base = rows_path.parent
    total = 0
    failed = 0
    for line in rows_path.read_text(encoding='utf-8').splitlines():
        if not line.strip():
            continue
        cells = line.split('\t')
        name, program, expected = cells[0], cells[1], cells[3]
        source = (base / program).read_text(encoding='utf-8')
        for road, root in (('DIRECT', check.DIRECT), ('LETTER', check.LETTER)):
            result = check.run_one(source, root, False)
            verdict = 'PASS' if result.strip() == expected.strip() else 'FAIL'
            total += 1
            failed += verdict == 'FAIL'
            print(name + ' | ' + road + ' | ' + verdict + ' | got: ' + result + ' | expected ' + expected, flush=True)
    print('=== ' + str(total - failed) + ' of ' + str(total) + ' PASS (both roads)', flush=True)
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
