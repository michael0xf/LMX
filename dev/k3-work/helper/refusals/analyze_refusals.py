#!/usr/bin/env python3
"""analyze_refusals.py (helper, 23 December 2026): the discrepancy list for sonnet's request on the continuation of SYS-TRANSLATE-REFUSALS-1.

Inputs (all written by the run driver and the programs, nothing adjusted here):
  run/graph-c34/refusals_<letter>.out   the printed details of each program: a case line `<case> <N>` and, under it, the lines of the row:
                                        `  errors <count>`, `  first number <fault>`, `  first rule <rule>`, or `  no graph 0`,
                                        `  no translation 0`, `  l1 not zero 0`;
  run/graph-c34/ref118-results.txt      the eight programs, one run line each (translate, build, run: the run is the count of rows that
                                        do not answer so);
  run/graph-c34/ref118-tool.txt         the same 118 files as ordinary rows: the tool's own answer (translate exit) and its words.
Output: run/graph-c34/ref118-discrepancies.txt: one line per discrepancy, grouped; plus a count of rows per outcome.

Expectation (the table's): a row with refused:N expects the first error of its translation to carry the number N.
A discrepancy for sys.translate: the first number is not N, the rule is 0, no errors, or no answer (graph, translation, l1).
A discrepancy for the tool: its exit is not N, or its preparation failed (the file is not in its tree).
"""
import glob
import os
import re
import sys

G = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'run', 'graph-c34')
G = os.path.normpath(G)
LINE = re.compile(r'^(\S+) (\d+)\s*$')


def blocks_of(path):
    out, cur = [], None
    if not os.path.exists(path):
        return out
    for raw in open(path, encoding='utf-8', errors='replace'):
        line = raw.rstrip('\n').replace('\r', '')
        if not line.strip():
            continue
        if not line.startswith(' '):
            m = LINE.match(line)
            if m:
                cur = {'case': m.group(1), 'n': int(m.group(2)), 'lines': []}
                out.append(cur)
                continue
        if cur is not None and line.startswith(' '):
            cur['lines'].append(line.strip())
    return out


def judge(block):
    """the outcome of one row from its printed lines: (ok, text)."""
    lines = block['lines']
    n = block['n']
    for l in lines:
        if l.startswith('no graph'):
            return False, 'sys.translate: no graph (the source is not read as LMX)'
        if l.startswith('no translation'):
            return False, 'sys.translate: no translation'
        if l.startswith('l1 not zero'):
            return False, 'sys.translate: the L1 unit has an error of its own'
    count = number = rule = None
    for l in lines:
        m = re.match(r'^errors (\d+)$', l)
        if m:
            count = int(m.group(1))
        m = re.match(r'^first number (-?\d+)$', l)
        if m:
            number = int(m.group(1))
        m = re.match(r'^first rule (-?\d+)$', l)
        if m:
            rule = int(m.group(1))
    if count is None:
        return False, 'sys.translate: no line of errors printed'
    if count == 0:
        return False, 'sys.translate: 0 errors (the source translates)'
    if number != n:
        return False, 'sys.translate: first number %s, expected %d (errors %d, rule %s)' % (number, n, count, rule)
    if rule == 0:
        return False, 'sys.translate: first number %d but rule 0 (errors %d)' % (number, count)
    return True, 'ok (errors %d, first %d, rule %d)' % (count, number, rule)


def main():
    lines_out = []
    total, bad_total = 0, 0
    # A: sys.translate, per row
    lines_out.append('A. sys.translate (the eight programs), rows that do not answer as the table expects:')
    seen = set()
    for path in sorted(glob.glob(os.path.join(G, 'refusals_*.out'))):
        letter = os.path.basename(path)[len('refusals_'):-len('.out')]
        for b in blocks_of(path):
            total += 1
            seen.add(b['case'])
            ok, text = judge(b)
            if not ok:
                bad_total += 1
                lines_out.append('  %s (%s) N=%d: %s' % (b['case'], letter, b['n'], text))
    # rows that printed nothing at all (a program that crashed before its row)
    todo = os.path.join(G, '..', 'work', 'refused_todo.tsv')
    if os.path.exists(todo):
        expected = [l.split('\t') for l in open(todo, encoding='utf-8').read().splitlines()[1:]]
        for case, fname, entry, exp in expected:
            if case not in seen:
                bad_total += 1
                lines_out.append('  %s N=%s: sys.translate: no printed row (the program did not reach it)' % (case, exp.split(':')[1]))
    lines_out.insert(1, '  rows judged: %d' % total)
    # the programs themselves
    res = os.path.join(G, 'ref118-results.txt')
    if os.path.exists(res):
        lines_out.append('B0. the eight programs as tool runs (translate, build, run):')
        for l in open(res, encoding='utf-8', errors='replace'):
            l = l.rstrip('\n').replace('\r', '')
            if l.startswith('refusals_'):
                lines_out.append('  ' + l[:200])
    # C: the tool, per row
    tool = os.path.join(G, 'ref118-tool.txt')
    if os.path.exists(tool):
        lines_out.append('C. the tool (sonnet412), the 118 files as ordinary rows: rows whose exit is not the table\'s N:')
        n_ok = n_bad = 0
        for l in open(tool, encoding='utf-8', errors='replace'):
            l = l.rstrip('\n').replace('\r', '')
            if not l.strip():
                continue
            m = re.search(r'expected=refused:(\d+)', l)
            t = re.search(r'translate=(\S+)', l)
            if m and t and t.group(1) == m.group(1):
                n_ok += 1
                continue
            n_bad += 1
            case = l.split(' ')[0]
            words = l.split('words:', 1)[1].strip()[:160] if 'words:' in l else l[:160]
            lines_out.append('  %s expected N=%s, tool: %s; words: %s' % (case, m.group(1) if m else '?',
                                                                       t.group(1) if t else 'none', words))
        lines_out.insert(0, 'tool rows matching the table: %d, not matching: %d' % (n_ok, n_bad))
    lines_out.insert(0, 'sys.translate rows not matching the table: %d of %d' % (bad_total, total))
    text = '\n'.join(lines_out) + '\n'
    with open(os.path.join(G, 'ref118-discrepancies.txt'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    sys.stdout.write(text)


if __name__ == '__main__':
    main()
