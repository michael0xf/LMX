# The start of a product: what one second is (helper, 23 December 2026)

For Opus and fable_pc. The product: data_rows, the clean change of `owed` and `plain` (product 2 of the tree own-clean over
HEAD bc1f9b928): C 879 552 bytes, sha16 d6d88396daa90c89; its text `lmx.lmx` 2 961 565 bytes (the kernel's text and the
program's three lines). Measured in one window with the machine busy (load 6.1), so the shares are proportions; the times
are not quiet times.

Base of the measures: the tree own-clean was HEAD bc1f9b928 with my whole `builder.lm2` and `graph.lm2` copied in, so it held
head_known and the record fill as well as owed and plain. Main has since joined head_known and the fill (commit c1a19fc8d).
The owed and plain change is NOT shared: it does not make the text simpler, and the start does not move with it (section 1).
No check tree on HEAD was built for it; the window for it was cancelled.

## 1. The pairs (the answer to the change)

User time, base binary and then clean binary back to back, five pairs (GNU time):

| pair | base, s | clean, s | clean / base |
| ---: | ---: | ---: | ---: |
| 1 | 1,69 | 1,50 | 0,89 |
| 2 | 1,43 | 1,33 | 0,93 |
| 3 | 1,26 | 1,38 | 1,10 |
| 4 | 1,46 | 1,41 | 0,97 |
| 5 | 1,39 | 1,39 | 1,00 |

Mean ratio 0,97: about 3 % less, inside the spread of the pairs (±10 %). No measurable change of the start.

## 2. What the second is (self samples, five runs, 1 523 samples at 5 ms, 16 frames; each sample by its innermost function)

| category | self % |
| --- | ---: |
| names (name index, address and text lookups, arena rows) | 33,8 |
| reading the text (Text, Scan, Reader: the characters of the 2,96 MB text) | 23,3 |
| records (value type, bytes, alignment) | 8,2 |
| types (characters, structure, bytes of the TYPEs) | 7,0 |
| memory and arena | 5,5 |
| operations (signs, list names) | 5,3 |
| building (Builder, Graph, Imprint, Stub) | 4,0 |
| other | 1,6 |

Full table: `run/start-profile/full-table.txt` (151 functions with samples).

## 3. How often the start asks (calls per distinct cell; 22 816 cells given to the record fill at the start)

- name by address (`Names_name_index_address_find`): 2 808 757 calls, 123 per cell;
- name by address (`Names_arena_address_lookup`): 2 267 313, 99 per cell;
- name index by text (`Names_name_index_text_find`): 1 562 577, 68 per cell;
- value type (`Records_value_type_of`): 7 393 265, 324 per cell;
- TYPE characters and structure (`Types_arena_to_ref_lmx_characters`, `_structure`): 4 301 377 and 4 383 309, about 190 per cell;
- text, per character (`Text_value_is_sign`, `Text_value_is_word_byte`): 2 472 577 and 2 423 574: about 0,8 calls per byte of the text.

## 4. What the program asks after the start

Counts taken at a checkpoint just before the program runs (`R0_R0_R0`), and at the end: the difference is 13 calls of
`Records_value_type_of`, 4 of `Types_item_bytes`, and 4 `Message_item` tests. No new cell is asked: 22 816 distinct cells at
the checkpoint and 22 816 in total. The one large count of the run is 24 604 frees (`Memory_address_free`): the run releases
structures of the start. So the program asks essentially nothing of the graph; the whole cost of its run is the start.

## 5. Reading

- The start builds the whole graph from the text (2,96 MB). How many cells that is, is not measured here (22 816 are the cells
  the record fill was asked for; the graph's own cell count is a separate count).
- The change removed one TYPE test per call of `owed` (the test that `head` made inside). `plain` keeps its one test, moved out
  of `head`. The names are 34 % of the second and the name lookups stay: no effect on the start, as the pairs show.
- The second is the same kind of repeated question as the translation: about 120 name lookups and about 300 TYPE reads for every
  cell that the start asks. The next step for the start is names and TYPEs asked once per cell (the list of the cell's facts,
  made once), not the builder's test.

## 6. Not measured

The cell count of the built graph; the share of names by caller (a caller-edge count would give it); the start of a text that is
not the kernel's (to see the cost of the text alone); quiet times (the load was 5 to 6).
