# Own time of a translation of f15eab394 by its own shared tool (24 December, load 15: 95 s user; shares, not seconds). profile-f15eab394.txt, prof.py.
1. The name of a slot (Names slot lookup -> address lookup -> row find -> index find): 14.8 + 6.2 + 1.9 + 1.4 = 24% own. 114.9 M asks; asked by cell_asked_fill,
   modified passed_over, named_to_ref_ref found, spread. A direct-mapped memory (slot -> record), good while the arena's `binds` stand: hits 1k 77%, 8k 89.4%,
   64k 92%, 512k 92%; 0 wrong answers in 105 M hits (hits.py, a simulation over the real run).
2. value_type_of 5.7% own, no caller above 1.1% (field 1.1, name_to_ref inline 0.9, modifier 0.7, admission number 0.6, named_declared 0.6).
3. lmx_text_to_int among 5.5%: type_word under slot_limit_into headed 2.0, node_slot_size_piece 1.4 (mended in join201).
4. field 3.9%; NativeThunks name->number by text comparison 4.2% (text_to_int_shaped, text_text_to_int_ordered under write); words_among 1.7% (platform_name).

## Tried and dropped (24 December, night): the name before the kind

In declares_result and two loops of group_name_to_int_piece the cell's name asked before its kind, and no kind asked of a
cell that is no Structure in node_slot_size_to_int_piece: fills 14.75 M -> 12.74 M, but asks of a slot's name 86.3 M ->
94.1 M. The kind has its memo (arena\memo, 1024 entries) and a hit there asks no name, so the name first is the dearer
order. Not shared. Call sites of cell_asked_fill: Printer field 6.4 M of 14.7 M (callers.py, callers.sh).

## The memo of the kind stays at 1024 entries (measured 25 December, translation of f15eab394 by 59632aa69)

Fills 1k 18.5 M, 8k 13.2 M, 64k 11.6 M, the output the same; peak RSS +3.5 MB (8k), +12.5 MB (64k); the seconds say
nothing (load 12). 1-2 % by my guess for a rule on the size, so none (Opus agreed).

## What one ask of a slot's name costs (25 December, tool d68226d63, in204; probes.py, probes.sh)

122.5 M asks of the address table: hits 118.9 M look at 1.53 places, misses 3.6 M at 2.72; mean 1.56, worst 193;
1.7 % of asks look at seven places or more. Own samples of the chain: index find 14.1 %, lookup 5.7, row_find 1.6,
to_ref_name_index 1.4: the three wrappers are 8.7 % with a call for the hash besides.

## Seconds in a quiet window (25 December, 05:32-05:35; quiet.sh; load 3 -> 1)

One translation of in204b, user s, three runs each in turn: tool of 207 24.0 / 23.7 / 23.0; 207 with among2 and thunks
21.7 / 21.5 / 21.3; tool of 208 23.7 / 23.4 / 23.6. The loaded figures of the night (80 s) were three times these.
