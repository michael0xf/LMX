# coder: the rows whose verdict changed between two runs of the graph fixture set, each joined with its uses of the
# receiver `call` (call-sites.tsv of call_sites.py: name, line, form, statement, in_helper_inventory).
#   python -I classify_changed.py COMPARE_TSV CALL_SITES_TSV
import io
import sys
from collections import Counter

compare, inventory = sys.argv[1:3]
sites = {}
for line in io.open(inventory, encoding='utf-8').read().splitlines()[1:]:
    if not line.strip():
        continue
    cells = line.split('\t')
    sites.setdefault(cells[0], []).append((int(cells[1]), cells[3]))
changed = []
kinds = Counter()
for line in io.open(compare, encoding='utf-8', errors='replace').read().split('\n'):
    if not line:
        continue
    cells = line.split('\t')
    kinds[cells[1]] += 1
    if cells[1] != 'equal':
        old = cells[2].replace(' | ', ' ').replace('interp=', 'i:').replace('native=', ' n:').replace('forced=', ' f:')
        new = cells[3].replace(' | ', ' ').replace('interp=', 'i:').replace('native=', ' n:').replace('forced=', ' f:')
        changed.append((cells[0], old, new, sites.get(cells[0], [])))
print('verdicts:', dict(kinds))


def green(text):
    return 'i:PASS' in text


turned_red = [c for c in changed if green(c[1]) and not green(c[2])]
turned_green = [c for c in changed if not green(c[1]) and green(c[2])]
print('changed rows: %d | green -> not green: %d | not green -> green: %d | not green on both: %d | without a use of call: %d'
      % (len(changed), len(turned_red), len(turned_green), len(changed) - len(turned_red) - len(turned_green),
         sum(1 for c in changed if not c[3])))
for title, group in (('GREEN -> NOT GREEN', turned_red), ('NOT GREEN -> GREEN', turned_green),
                     ('NOT GREEN ON BOTH', [c for c in changed if not green(c[1]) and not green(c[2])])):
    print('== %s (%d)' % (title, len(group)))
    for name, old, new, held in sorted(group):
        summary = '; '.join('%s @%d' % (statement, site) for site, statement in held) if held else '(no use of call)'
        print('%s\n   old: %s\n   new: %s\n   call: %s' % (name, old[:140], new[:140], summary[:260]))
