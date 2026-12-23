#!/usr/bin/env python3
"""check_removal.py BASE POST PAIRS (helper, 23 December 2026): plain text checks of a removal, with no reliance on the pair search.

PAIRS: a TSV with group and method (one removed method per line, header first).
For each pair, outside comment lines, in BASE (kernel, tests, tools, html): occurrences of `group\\method` with one backslash, with
two backslashes (a path written inside generated text), and `.method` (a door-like reference); the group name as a string literal in
the kernel and tests (a library lookup can reach the first method of a group); and the same single and double spellings left in POST
(the base with the removal applied). Prints one line per finding; a clean removal prints none."""
import os
import re
import sys


def comment(line):
    return line.lstrip().startswith('#')


def count(root, needle, dirs):
    n = 0
    for d in dirs:
        top = os.path.join(root, d)
        if not os.path.isdir(top):
            continue
        for dirpath, _, names in os.walk(top):
            for name in names:
                p = os.path.join(dirpath, name)
                try:
                    with open(p, 'rb') as f:
                        raw = f.read()
                except OSError:
                    continue
                if b'\0' in raw:
                    continue
                for line in raw.decode('utf-8', errors='replace').split('\n'):
                    if needle in line and not comment(line):
                        n += 1
    return n


def main():
    base, post, pairs_path = sys.argv[1:4]
    code_dirs = ['lmx-dev/kernel-3/kernel', 'lmx-dev/kernel-3/tests', 'tools/lmx_dev']
    doc_dirs = ['html']
    with open(pairs_path, encoding='utf-8') as f:
        rows = [line.rstrip('\r\n').split('\t') for line in f][1:]
    findings = 0
    for row in rows:
        if len(row) < 2:
            continue
        g, m = row[0], row[1]
        single = g + '\\' + m
        double = g + '\\\\' + m
        door = '.' + m
        for label, needle, dirs in (('double-backslash call', double, code_dirs), ('single-backslash call', single, code_dirs),
                                    ('door-like reference', door, code_dirs + doc_dirs)):
            n = count(base, needle, dirs)
            if n:
                findings += 1
                print('%s in base: %s (%d lines)' % (label, needle, n))
        n = count(post, single, code_dirs) + count(post, double, code_dirs)
        if n:
            findings += 1
            print('still in post (after the removal): %s\\%s (%d lines)' % (g, m, n))
        lit = '"' + g + '"'
        if count(base, lit, ['lmx-dev/kernel-3/kernel', 'lmx-dev/kernel-3/tests']):
            findings += 1
            print('group named by a string literal in kernel or tests: %s' % g)
    print('removed pairs checked: %d; findings: %d' % (len(rows), findings))


if __name__ == '__main__':
    main()
