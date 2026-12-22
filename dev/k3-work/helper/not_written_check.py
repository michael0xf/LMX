"""Check the code-99 answers of a parser_random run against the list of forms.

usage: python not_written_check.py <parser_random output> [<not-written.lm2>]

parser_random prints, in every run, a table: for each message the Reader answers 99 with, the number of
valid sources behind it ("valid sources:" then the number, then the message). This script prints one row
for each form of the list (tests/not-written.lm2, column message), with that number (0 when the run did
not reach the form), and one row for each message of the table that the list does not have.

A form the Reader does not write yet is no fault while its row is in the list (a debt with a name). A
message the list does not have is RED: exit code 1. The sum of the table must equal the count of the
code-99 answers that the run prints in its summary ("not yet written, code 99"); otherwise RED too.
"""
import re
import sys

DEFAULT_LIST = 'dev/k3-work/helper/kernel-3/tests/not-written.lm2'
SUMMARY_99 = 'not yet written, code 99 (counted apart; not a mismatch)'
PREFIX = 'form not written yet: '


def table_rows(lines):
    """The pairs (count, message) of the form table: a line 'valid sources:', the count, the message."""
    rows = []
    for k, line in enumerate(lines):
        if line == 'valid sources:' and k + 2 < len(lines):
            count = lines[k + 1].strip()
            if count.isdigit():
                rows.append((int(count), lines[k + 2]))
    return rows


def summary_99(lines):
    for k, line in enumerate(lines):
        if line == SUMMARY_99 and k + 1 < len(lines) and lines[k + 1].strip().isdigit():
            return int(lines[k + 1].strip())
    return None


def listed_messages(path):
    text = open(path, encoding='utf-8').read()
    return re.findall(r'\(\s*"([^"]+)"\s+"', text)


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    lines = open(argv[1], 'rb').read().decode('utf-8', 'replace').replace('\x00', '').split('\n')
    listed = listed_messages(argv[2] if len(argv) > 2 else DEFAULT_LIST)
    rows = table_rows(lines)
    counts = {}
    for n, msg in rows:
        msg = msg[len(PREFIX):] if msg.startswith(PREFIX) else msg
        counts[msg] = counts.get(msg, 0) + n
    total = sum(counts.values())
    summary = summary_99(lines)
    red = False
    print('forms of the list: %d | messages in the run: %d | answers 99 in the table: %d | in the summary: %s'
          % (len(listed), len(counts), total, summary))
    for msg in listed:
        print('  %5d  listed      %s' % (counts.get(msg, 0), msg))
    for msg in sorted(counts):
        if msg not in listed:
            red = True
            print('  %5d  NOT LISTED  %s' % (counts[msg], msg))
    if summary is not None and summary != total:
        red = True
        print('RED: the table sums to %d, the summary says %d' % (total, summary))
    if red:
        print('RED')
        return 1
    print('GREEN: every code-99 answer is a listed form, and the table agrees with the summary')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
