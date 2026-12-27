#!/usr/bin/env python3
# lit_twins.py (haiku, 27 December 2026): the twins of the literal rows, the literal put under a name, as Opus asked: a row is right when its
# twin with the text under a name gives the expected value; if the twin is refused too, the row asks a form that is not written, and it must
# read the graph another way (d :lmx, or d :@lmx with the same operand). Each twin runs on both roads through check.run_one (DIRECT and
# LETTER), the same as lit_probe.py. TOOL and CC come from the environment (the 225 tool). Usage (WSL, from the repository root):
#   TOOL=/tmp/k3-haiku-225-tool/lmx CC=... python3 -B dev/k3-work/haiku/lit226/lit_twins.py
import os
import sys
from pathlib import Path

REPO = Path('/mnt/c/Nyasha_Planet/LMX')
BOOKS = REPO / 'dev/k3-work/astra-web/books'
os.chdir(REPO)
sys.path.insert(0, str(BOOKS))
import check  # noqa: E402  (reads TOOL and CC from the environment)

TWINS = [
    ('tw_declared_lmx', 1, r'''Probe:
    return: int
    run:
        t :[]char "A:\n    x :int 5\n"
        d :lmx sys.fromLmx(t)
        return: length(d)
'''),
    ('tw_declared_pointer', 1, r'''Probe:
    return: int
    run:
        t :[]char "A:\n    x :int 5\n"
        d :@lmx sys.fromLmx(t)
        return: length(d)
'''),
    ('tw_argument', 1, r'''Measure:
    v :@lmx
    return: int
    count:
        return: length(v)
Probe:
    return: int
    run:
        t :[]char "A:\n    x :int 5\n"
        return: Measure\count(sys.fromLmx(t))
'''),
    ('tw_argument_lmx_formal', 1, r'''Measure:
    v :lmx
    return: int
    count:
        return: length(v)
Probe:
    return: int
    run:
        t :[]char "A:\n    x :int 5\n"
        return: Measure\count(sys.fromLmx(t))
'''),
    ('tw_argument_declared_operand', 1, r'''Measure:
    v :lmx
    return: int
    count:
        return: length(v)
Probe:
    return: int
    run:
        t :[]char "A:\n    x :int 5\n"
        d :lmx sys.fromLmx(t)
        return: Measure\count(d)
'''),
    ('lit_argument_lmx_formal_literal', 1, r'''Measure:
    v :lmx
    return: int
    count:
        return: length(v)
Probe:
    return: int
    run:
        return: Measure\count(sys.fromLmx("A:\n    x :int 5\n"))
'''),
    ('tw_zero_byte', 3, r'''Bytes:
    text :[]char
    return: int
    count:
        return: length(text)
Probe:
    return: int
    run:
        t :[]char "A\0B"
        return: Bytes\count(t)
'''),
]


def main():
    total = 0
    failed = 0
    for name, expected, source in TWINS:
        for road, root in (('DIRECT', check.DIRECT), ('LETTER', check.LETTER)):
            result = check.run_one(source, root, False)
            verdict = 'PASS' if result.strip() == str(expected) else 'FAIL'
            total += 1
            failed += verdict == 'FAIL'
            print(name + ' | ' + road + ' | ' + verdict + ' | got: ' + result + ' | expected ' + str(expected), flush=True)
    print('=== ' + str(total - failed) + ' of ' + str(total) + ' PASS (both roads, twins)', flush=True)
    return 0


if __name__ == '__main__':
    sys.exit(main())
