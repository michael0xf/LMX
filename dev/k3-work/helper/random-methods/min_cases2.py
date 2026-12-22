#!/usr/bin/env python3
"""min_cases2.py (helper, 22 December 2026): the shortest forms of the bitwise operations with a negative operand (seed 3 of
the random check refused | ^ & >> with negative operands; the control of seed 3 refused & with a negative right operand).
One translation of fifth's check, its cases replaced by small statements; each case carries the value the builder computes
(two's complement). Four positive controls must agree; the negative ones show what the interpreter refuses. Module
InterpreterMinCheck2. The run returns the number of failed cases (exit 0 only when every case agrees).

usage: min_cases2.py CHECK_FILE OUT_TEST
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_methods import compose, lmx_string, CHECK_MODULE_OF_FIFTH  # noqa: E402

MODULE = 'InterpreterMinCheck2'

# (statements as one() takes them, the builder's value)
CASES = [
    ('return: (7 & (-1))', 7),
    ('return: ((-1) & 7)', 7),
    ('return: (7 | (-1))', -1),
    ('return: ((-1) | 7)', -1),
    ('return: (7 ^ (-1))', -8),
    ('return: ((-1) ^ 7)', -8),
    ('return: ((-7) | 0)', -7),
    ('return: (0 | (-7))', -7),
    ('return: ((-7) ^ 0)', -7),
    ('return: (0 ^ (-7))', -7),
    ('return: ((-7) | (-1))', -1),
    ('return: ((-7) ^ (-1))', 6),
    ('return: ((-8) >> 1)', -4),
    ('return: (~7)', -8),
    ('return: (~(-7))', 6),
    ('return: ((-1) << 1)', -2),
    ('return: (3 << 2)', 12),
    ('return: (8 >> 1)', 4),
    ('return: (3 | 4)', 7),
    ('return: (3 ^ 5)', 6),
    ('return: (6 & 3)', 2),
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
