#!/usr/bin/env python3
"""five_cases.py BASE (helper, 23 December 2026): the acceptance test files of the trial that use a group holding a changed method.

The groups are the parents of the six methods of the 6-method trial (head_index, buffer_count_precision_value,
state_holder_key_to_int, key_to_int, text_count_to_int, arena_slot_to_int); a test file that writes `group\\` for one of them is a
case of the five files (conversion_index, memory, unit, unit_check, walk_text). Prints the test files and their groups.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import removal_trial as rt  # noqa: E402

GROUPS = ['head_index', 'buffer_count_precision_value', 'state_holder_key_to_int', 'key_to_int', 'text_count_to_int',
          'arena_slot_to_int']


def main():
    base = sys.argv[1]
    tests = os.path.join(base, 'lmx-dev', 'kernel-3', 'tests')
    for name in sorted(os.listdir(tests)):
        if not name.endswith('.lm2'):
            continue
        with open(os.path.join(tests, name), 'rb') as f:
            text = f.read().decode('utf-8', errors='replace')
        found = [g for g in GROUPS if re.search(r'(?<![A-Za-z0-9_])' + re.escape(g) + r'\\', text)]
        if found:
            print('%s\t%s' % (name, ' '.join(found)))


if __name__ == '__main__':
    main()
