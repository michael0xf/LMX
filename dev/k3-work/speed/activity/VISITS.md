# How often the walk enters a cell (speed, 25 December; tool of 211, in204c; visits.py, visits.sh)

212 methods of Walk and Unit that take a slot: **38.0 M entries over 449 774 distinct cells, 85 per cell in the mean.** An
entry of a helper is not a pass; per method:

| method | entries | cells | per cell | why |
| --- | ---: | ---: | ---: | --- |
| `node_slot_size_to_int_piece supplied` | 8.64 M | 95 k | 91 | asks «is this slot under the piece root» by walking the root's whole tree at each ask (a search, quadratic) |
| `slot_limit_into_to_int headed` | 3.07 M | 38 k | 80 | a name is looked for by reading the earlier cells of its list again for every name asked |
| `known_cell_block_into_to_int` | 1.27 M | 19 k | 67 | the same search, the hits |
| `slot_to_int_kept` | 1.18 M | 17 k | 68 | |
| `slot_name_to_ref_lmx exposed` | 1.13 M | 88 | 12 800 | the `import` operands of a level, read again at every name that reaches that level |
| `written_group_to_ref_lmx` | 0.95 M | 13 k | 71 | |
| `Unit slot_to_int method` | 0.76 M | 3.6 k | 208 | |
| `grouped_to_ref_ref left` | 3.35 M | 226 k | 15 | a helper under many of the others |
| `slot_out_to_int_type` | 1.63 M | 233 k | 7 | the walk of an expression itself |
| `slot_text_to_int_node` | 0.45 M | 235 k | 1.9 | the walk that writes |

**Reading:** the walk that writes enters a cell about twice, the typing of an expression about seven times. The tens and
hundreds are **searches done again** (a name in a list, a slot under a root, an import), not passes of the walk for
effects, needs or headers. So the 10 s lie in searches that could be kept or indexed, more than in passes.
