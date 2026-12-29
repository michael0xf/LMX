"""Repeat the previous quarantine set, including the new launch, map and mail cases."""
from pathlib import Path
import re
import sys

table, previous = map(Path, sys.argv[1:])
names = [s.split('\t')[0] for s in table.read_text().splitlines() if s and not s.startswith('#')]
if len(names) != len(set(names)):
    raise SystemExit('duplicate acceptance row')
want = {s.split('\t')[1] for s in previous.read_text().splitlines()[1:]}
include = re.compile(
    r'interp|^(debug_|post_|answer_|mail|executor|endturn|collect_|root_turn|bell$|'
    r'record_|deadline|sljit_places|two_threads$|yield_each_|finally_catch_once$|'
    r'finally_stop_far$|exchange_loop$|turn_|instance_(deep|grown|listed_bare)$|'
    r'book_(35|38|53|118|119|121|126)_|conv_add_row|common_types|typeat_|aimed_)'
)
want.update(name for name in names if include.search(name))
if want - set(names):
    raise SystemExit(f'missing rows {sorted(want - set(names))}')
priority = ['record_turn', 'record_turn_letter', 'record_twice', 'post_main', 'debug_slice',
            'debug_breaks', 'debug_pause', 'debug_elements', 'debug_matrix', 'debug_recursive',
            'debug_map', 'operator_read_interp', 'merge_held_twice', 'merge_retain_beside']
print('\n'.join(priority + sorted(want - set(priority))))
