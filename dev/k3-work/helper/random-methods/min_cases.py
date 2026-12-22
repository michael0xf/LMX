#!/usr/bin/env python3
"""min_cases.py (helper, 22 December 2026): the shortest forms behind the refusal «an operation with no value» of the random
check (RandS1Method06). One translation of fifth's check, its cases replaced by small statements; each case carries the value
the builder computes (C semantics for these values). Module InterpreterMinCheck. The run returns the number of failed cases:
exit 0 means every small form agrees with the builder; the messages of a failing case name it.

usage: min_cases.py CHECK_FILE OUT_TEST
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_methods import compose, lmx_string, CHECK_MODULE_OF_FIFTH  # noqa: E402

MODULE = 'InterpreterMinCheck'

# (statements as one() takes them, the builder's value)
CASES = [
    ('return: (7 & 0)', 0),
    ('return: (0 / 2)', 0),
    ('return: ((7 & 0) / 2)', 0),
    ('return: (8 / 2)', 4),
    ('return: (7 & 3)', 3),
    ('return: ((-7) & (-1))', -7),
    ('return: ((-7) & 0)', 0),
    ('return: (7 | 8)', 15),
    ('return: (6 ^ 3)', 5),
    ('return: (7 % 2)', 1),
    ('return: ((-7) / 2)', -3),
    ('return: ((-7) % 2)', -1),
    ('x :int 7\n        return: (x & 0)', 0),
    ('x :int 7\n        p :int (x & 0)\n        return: (p / 2)', 0),
    ('x :int 7\n        p :int (x & 0)\n        return: p', 0),
]


def main():
    check_path, out_test = sys.argv[1], sys.argv[2]
    run_cases = []
    for statements, expected in CASES:
        run_cases.append('        failed := failed + %s\\text_value_rule_to_int\\one(%s, %d, 0, "", 0, 0)'
                         % (MODULE, lmx_string(statements), expected))
    check_lines = [line.replace(CHECK_MODULE_OF_FIFTH, MODULE)
                   for line in open(check_path, encoding='utf-8').read().splitlines()]
    test = compose(MODULE, check_lines, run_cases, [])
    with open(out_test, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(test) + '\n')
    print('written: %s (module %s, %d cases)' % (out_test, MODULE, len(CASES)))


if __name__ == '__main__':
    main()
