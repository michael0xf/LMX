#!/usr/bin/env python3
# census_table.py OUTDIR TABLE LAST [--write-last] (helper, 27 December 2026; the census of sys.translate, sonnet's task for opus before each release).
# One line per case of the acceptance's results in OUTDIR (name, class, refusal form), the classes as dev/k3-work/cloud-opus/census/sum.py names them:
# right, WRONG, refused by sys.translate, refused by the emitter, over the limit, other. Written into TABLE. Compared with LAST (the table of the
# previous census, last.tsv beside this script): the changed classes (was -> now), the new and the missing names, and the counts of right.
# Exit 1 if a case is WRONG, or if there are fewer right cases than in LAST; 0 otherwise. With --write-last, LAST is rewritten from this table.
import glob
import io
import os
import re
import sys

args = sys.argv[1:]
# --subset: the run had names given (census.sh passes it then): the comparison is with those names only; a name of last.tsv that was not run is not
# missing (27 December, sonnet). --write-last with --subset is refused with words: only a census of all the cases writes last.tsv
subset = '--subset' in args
write_last = '--write-last' in args
positional = [a for a in args if not a.startswith('--')]
if len(positional) != 3:
    print('census_table: OUTDIR TABLE LAST [--subset] [--write-last] are the arguments')
    sys.exit(2)
out, table, last = positional
if write_last and subset:
    print('census_table: --write-last is refused with names: only a census of all the cases writes last.tsv (run it without names)')
    sys.exit(2)


def read(path):
    try:
        return io.open(path, encoding='utf-8', errors='replace').read()
    except OSError:
        return ''


rows = {}
for f in sorted(glob.glob(os.path.join(out, '*', 'result.tsv'))):
    d = os.path.dirname(f)
    name = os.path.basename(d)
    cols = read(f).rstrip('\n').split('\t')
    result = cols[1] if len(cols) > 1 else ''
    run = read(os.path.join(d, 'run.out'))
    err = read(os.path.join(d, 'run.err'))
    form = ''
    if result == 'PASS':
        klass = 'right'
    elif result.startswith('PREPARE'):
        # the preparation refused the case by itself: its words are the result. Never among wrong, never among no code (opus, 27 December)
        klass = 'not prepared'
        form = result[len('PREPARE'):].strip()[:130]
    elif 'exit 124' in result:
        klass = 'over the limit'
    elif 'SLJIT-OTHER' in run:
        klass = 'WRONG'
        m = re.search(r'SLJIT-OTHER (.*)', run)
        form = 'answer ' + (m.group(1) if m else '?')
    elif 'SLJIT-REFUSED' in run:
        klass = 'refused by sys.translate'
        m = re.search(r'SLJIT-REFUSED (.*)', run)
        form = (m.group(1) if m else '?')[:130]
    elif 'SLJIT-NOCODE' in run:
        klass = 'refused by the emitter'
        found = sorted(set(re.findall(r'a form is not written yet: (.*) in \S+', err)))
        form = (found[0] if found else '?')[:130]
    else:
        klass = 'other'
        form = result[:90]
    rows[name] = (klass, form.replace('\t', ' ').replace('\n', ' '))

# due (sonnet, item 36; opus): due.tsv beside this script lists the cases that are refused on purpose, one per line: name TAB form TAB rule.
# A refusal of the same form is right here, written as 'due: FORM'; a refusal of another form, or a WRONG, or another class, stays as it is and is
# said as 'due differs: NAME'; a case that is right is said as 'due no longer refused: NAME'. last.tsv is not touched by this.
due_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'due.tsv')
due = {}
for line in read(due_path).splitlines():
    cols = line.split('\t')
    if len(cols) >= 2 and cols[0] and not cols[0].startswith('#'):
        due[cols[0]] = cols[1]
due_notes = []
for name in sorted(due):
    if name not in rows:
        continue
    klass, form = rows[name]
    if klass == 'right':
        due_notes.append('due no longer refused: %s' % name)
    elif klass in ('refused by sys.translate', 'refused by the emitter') and form == due[name]:
        rows[name] = ('right', 'due: ' + form)
    else:
        due_notes.append('due differs: %s' % name)

with io.open(table, 'w', encoding='utf-8', newline='\n') as handle:
    for name in sorted(rows):
        klass, form = rows[name]
        handle.write('%s\t%s\t%s\n' % (name, klass, form))

counts = {}
for klass, _ in rows.values():
    counts[klass] = counts.get(klass, 0) + 1
print('census of %d cases: %s' % (len(rows), ', '.join('%d %s' % (v, k) for k, v in sorted(counts.items(), key=lambda kv: -kv[1]))))
print('table: %s' % table)
for note in due_notes:
    print(note)

bad = 0
if counts.get('WRONG', 0):
    bad += 1
    print('WRONG: %s' % ' '.join(sorted(n for n, (k, _) in rows.items() if k == 'WRONG')))

if not os.path.exists(last):
    print('no last.tsv beside the script (no earlier census to compare with): nothing is compared')
else:
    before = {}
    for line in io.open(last, encoding='utf-8', errors='replace').read().splitlines():
        cols = line.split('\t')
        if len(cols) >= 2:
            before[cols[0]] = (cols[1], cols[2] if len(cols) > 2 else '')
    total_before = len(before)
    if subset:
        before = {n: v for n, v in before.items() if n in rows}
    changed = [(n, before[n][0], rows[n][0]) for n in sorted(rows) if n in before and before[n][0] != rows[n][0]]
    new = sorted(n for n in rows if n not in before)
    gone = [] if subset else sorted(n for n in before if n not in rows)
    print('compared with %s (%d cases%s)' % (last, len(before), (', only the names run, of the %d in it' % total_before) if subset else ''))
    for n, was, now in changed:
        print('  changed: %s: %s -> %s' % (n, was, now))
    if new:
        print('  new: %s' % ' '.join('%s (%s)' % (n, rows[n][0]) for n in new))
    if gone:
        print('  missing: %s' % ' '.join('%s (was %s)' % (n, before[n][0]) for n in gone))
    right_before = sum(1 for v in before.values() if v[0] == 'right')
    right_now = sum(1 for v in rows.values() if v[0] == 'right')
    print('  right: before %d, now %d' % (right_before, right_now))
    if right_now < right_before:
        bad += 1
        print('  FEWER RIGHT than before')

if write_last:
    io.open(last, 'w', encoding='utf-8', newline='\n').write(io.open(table, encoding='utf-8').read())
    print('last.tsv rewritten from this table: %s' % last)

sys.exit(1 if bad else 0)
