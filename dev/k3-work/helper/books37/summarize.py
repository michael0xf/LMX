#!/usr/bin/env python3
"""summarize.py (helper, 23 December 2026): the table and the summary by forms for coder's request, the 37 book programs refused with 15
on d91c2a732, run on the tool of the same kernel (f472c8b6b) by the acceptance tool.

Input: a folder with one sub-folder per case (copied from the acceptance's output folder: tool.out, tool.err, result.tsv) and the list of
the names (one name per line). Output: RESULT.md beside this script (or the path given as the second argument).

  summarize.py <folder of cases> [<list file>] [<result file>]

For each program: the tool's exit (the last line `tool: exit K` of tool.out or tool.err) and the first line of its words (the first line
that is not a `tool:` line). Forms: the words `a form is not written yet: <form> in <entry>`; the form is the text between the prefix and ` in `.
Mail forms (post, ask, answer, timeout, undelivered, unanswered, receive, send, as whole words of the form) are counted apart, as coder asked.
"""
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
PREFIX = 'a form is not written yet: '
MAIL = {'post', 'ask', 'answer', 'timeout', 'undelivered', 'unanswered', 'receive', 'send'}


def read_lines(path):
    try:
        with open(path, encoding='utf-8', errors='replace') as f:
            return [l.rstrip('\r\n') for l in f]
    except FileNotFoundError:
        return []


def tool_facts(folder):
    lines = read_lines(os.path.join(folder, 'tool.out')) + read_lines(os.path.join(folder, 'tool.err'))
    exit_code = None
    for l in lines:
        m = re.match(r'^tool: exit (\d+)\s*$', l)
        if m:
            exit_code = int(m.group(1))
    words = ''
    for l in lines:
        s = l.strip()
        if s and not s.startswith('tool:'):
            words = s
            break
    if exit_code is None:
        # a program the tool translated prints no `tool: exit` line; the acceptance's result says PASS (exit 0) for it
        for l in read_lines(os.path.join(folder, 'result.tsv')):
            if '\tPASS' in l:
                exit_code = 0
                break
    return exit_code, words


def form_of(words):
    if not words.startswith(PREFIX):
        return None
    rest = words[len(PREFIX):]
    m = re.match(r'^(.*) in \S+$', rest)
    return (m.group(1) if m else rest).strip()


def is_mail(form):
    tokens = set(re.findall(r'[a-z]+', form.lower()))
    return bool(tokens & MAIL)


def main():
    cases_dir = sys.argv[1]
    list_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'list.txt')
    out_path = sys.argv[3] if len(sys.argv) > 3 else os.path.join(HERE, 'RESULT.md')
    names = [l.strip() for l in read_lines(list_path) if l.strip()]
    rows = []
    for name in names:
        folder = os.path.join(cases_dir, name)
        if not os.path.isdir(folder):
            rows.append((name, None, 'no folder: the case did not run', None))
            continue
        exit_code, words = tool_facts(folder)
        if exit_code == 0:
            status = 'translated'
        elif exit_code is None:
            status = 'no tool exit recorded'
        else:
            status = 'refused'
        rows.append((name, exit_code, words or '(no words)', form_of(words) if words else None, status))

    forms = Counter()
    mail = Counter()
    for r in rows:
        if len(r) >= 5 and r[4] == 'refused' and r[3]:
            (mail if is_mail(r[3]) else forms)[r[3]] += 1

    with open(out_path, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# The 37 book programs on the tool of the kernel f472c8b6b (helper, 23 December 2026)\n\n')
        f.write('Programs: the 37 refused with 15 on d91c2a732 (dev/k3-work/texts/books/run-d91c2a732.txt). Tool: the accepted third generation\n')
        f.write('of the same kernel (j159 tree, kernel equal to f472c8b6b). Run by the acceptance tool (tools/lmx_dev/acceptance_by_tool_wsl.sh).\n\n')
        f.write('## Per program\n\n| program | tool exit | first line of the tool\'s words |\n| --- | --- | --- |\n')
        for r in rows:
            name, code = r[0], r[1]
            words = r[2]
            f.write('| %s | %s | %s |\n' % (name, '-' if code is None else code, words.replace('|', '\\|')))
        f.write('\n## Summary by forms (the forms the programs hold, most first)\n\n')
        total_forms = sum(forms.values())
        f.write('Programs held by a form (not mail): %d\n\n' % total_forms)
        for form, n in forms.most_common():
            f.write('- %d: %s\n' % (n, form))
        f.write('\n## Mail forms, apart (waiting for fifth)\n\n')
        total_mail = sum(mail.values())
        f.write('Programs held by a mail form: %d\n\n' % total_mail)
        for form, n in mail.most_common():
            f.write('- %d: %s\n' % (n, form))
        others = [r for r in rows if len(r) >= 5 and r[4] == 'refused' and not r[3]]
        f.write('\n## Refusals that are not forms\n\n')
        for r in others:
            f.write('- %s: exit %s, %s\n' % (r[0], r[1], r[2]))
        ok = [r[0] for r in rows if len(r) >= 5 and r[4] == 'translated']
        f.write('\n## Translated (no refusal)\n\n%s\n' % (', '.join(ok) if ok else '(none)'))
    print('rows: %d | forms: %d programs in %d forms | mail: %d | other refusals: %d | translated: %d'
          % (len(rows), total_forms, len(forms), total_mail, len(others), len(ok)))


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main()
