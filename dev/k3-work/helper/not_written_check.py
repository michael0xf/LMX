"""Check the code-99 answers of a parser_random run against the list of forms.

usage: python not_written_check.py <parser_random output> [<not-written.lm2>]

A form the Reader does not write yet (code 99) is no fault when its message is a row of the list
(tests/not-written.lm2, column message). Every printed 99 message is counted and named; a message that
is not listed is printed as NOT LISTED and makes the exit code 1 (CORE 0.7: a 99 needs its listed form).
The generator itself never checks the list; this script does, so the test's own gate stays as it is.
"""
import re
import sys
from collections import Counter

DEFAULT_LIST = 'dev/k3-work/helper/kernel-3/tests/not-written.lm2'
PREFIX = 'form not written yet: '


def printed_messages(lines):
    found = []
    for k, line in enumerate(lines):
        if line.startswith(PREFIX):
            found.append(line[len(PREFIX):])
        elif line == 'refusal message' and k + 1 < len(lines) and lines[k + 1].startswith(PREFIX):
            found.append(lines[k + 1][len(PREFIX):])
    return found


def listed_messages(path):
    text = open(path, encoding='utf-8').read()
    return set(re.findall(r'\(\s*"([^"]+)"\s+"', text))


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    out = open(argv[1], 'rb').read().decode('utf-8', 'replace').replace('\x00', '').split('\n')
    listed = listed_messages(argv[2] if len(argv) > 2 else DEFAULT_LIST)
    found = printed_messages(out)
    counts = Counter(found)
    unlisted = sorted(m for m in counts if m not in listed)
    print('code-99 answers printed:', len(found), '| distinct:', len(counts), '| listed forms:', len(listed))
    for m in sorted(counts):
        print('  %-14s %4d  %s' % ('listed' if m in listed else 'NOT LISTED', counts[m], m))
    if unlisted:
        print('RED: %d message(s) not in the list' % len(unlisted))
        return 1
    print('GREEN: every code-99 answer is a listed form')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
