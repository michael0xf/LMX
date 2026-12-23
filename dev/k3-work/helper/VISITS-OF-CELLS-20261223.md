# Who visits the cells of a container, and what each visit asks (helper, 23 December 2026)

Asked by Opus, while the coder's cycle runs: the ten loops of the walk that go over all cells of a container, how often each
runs on head-e2, and which of their questions a list made once per container would hold (names and kinds, and what else).

**Data.** The tree: main at 3635e48b2 (the walk with the names list). Runs are the calls of the method that holds the loop,
from the counting build of the clean tree on head-e2 (`run/measure-head-e2-counts-clean.txt`, one translation, 429 781 cells
read). The visits of one run equal the length of the container or block it walks; that length was not counted, so visits
per loop are not measured here (a loop counter is the next measure). Lines are those of `lmx-dev/kernel-3/kernel/walk.lm2`
at 3635e48b2.

## 1. The ten loops

| # | method (group\method) | walk.lm2 | runs on head-e2 | what each visit asks of the cell | answered by the names list (PlaceName)? |
| ---: | --- | --- | ---: | --- | --- |
| 1 | state_slot_limit_to_int\headed | 2577, 2606 | 1 544 168 | the declared name of every member of a block (`Walk\state_member_to_ref_lmx\declared`: an atom, or the name at the left of `:=`); a second pass over the same members for the wanted name below the limit | partly: role 3 holds the declared names of the members of gate Frames only; the block of an arbitrary head is not listed |
| 2 | state_holder_at_to_int\cell | 6153, 6170 | 1 245 011 | per cell of the level: its name (`Names\arena_slot\lookup`) and its field; for an `os:` Structure, every branch cell is FILLED and its name and kind read, then the cells of the chosen branch: name and field | names and kinds of the level's own cells: yes. The branch cells of an `os:` frame: only if that frame is a holder with a list (it is not today) |
| 3 | state_door_to_ref_lmx\layout | 6898 | 986 392 | per member of a holder: name = the tail word and field = frame | yes (name and kind) |
| 4 | state_block_to_int\assigned | 6868 | 986 166 | per member of a block: its field (must be a frame) and its name against the words of the door's path | yes if the block is a holder with a list; a head's block is not one today |
| 5 | arena_named_to_ref_ref\found | 809 | 931 275 | per cell of a body: a FILL of the cell (`Graph\cell_asked\fill`: name, type, family, kind, head), then the kind and the name of a frame | name and kind: yes. The fill's value, type, family and head: no. This is the loop that fills every visit |
| 6 | state_frame_to_int\declaring | 6057 | 819 988 | per cell of a frame: its name and field, and two word tests on the frame cells. Before the loop, one TYPE question on the frame's label (`classify`) | name and kind of the cells: yes. The TYPE question on the label: no (it is asked once per run, not per cell) |
| 7 | state_slot_name_to_ref_lmx\exposed | 6013 | 621 192 | per cell of an owner, when the name index is not there: name and field | yes (name and kind) |
| 8 | state_holder_at_to_int\import_cell | 6199 (inner loop through exposed) | 612 703 | per cell of an imported block, through `exposed` (item 7 again): name and field | yes, if the imported block is a holder with a list |
| 9 | state_slot_to_int\lacking | 4979 | 342 358 | per operand cell of an operation: its field (skip or not) | yes (kind) |
| 10 | state_step_modified_to_int\passed_over | 710 | 233 191 | per cell of a holder: its name, whether it is a modifier word, its field, and for a modifier frame the `held` test | yes (name, kind; the modifier test is a word of the name) |

Sum of the runs of the ten: about 8,5 million runs.

## 2. What a list made once per container would hold, and what it would not

Holds now (role 1 and role 2 of PlaceName, made in one pass without any TYPE question): for each cell of a holder, its name,
its kind (the fill's kind: record, declaration, frame, atom, literal, group, composite, ...), its owner and position, and for
a Frame that heads a place its head and levels. Role 3: the declared names of the members of gate Frames.

Missing for the ten loops:
- **Declared names of the members of every frame** (items 1 and 4): the list holds them only for gate Frames. Extending
  role 3 to every block is a one-pass change; the cost is one `declared` call per member of every block of the holder.
- **Disabled cells**: role 2 leaves them out; items 3, 6, 7, 9 and 10 do not look at `disabled` and see them. Role 1 keeps
  them for occurrence. A loop reading the list must take the flag from it, not from the list's absence.
- **The fill's facts** (value, type, family, head): item 5 fills each visit and reads the head of a declaration only as
  "is it a declaration". The list holds the kind, which is the same answer; the value, type and family are not held.
- **Nested blocks** (items 2 and 8): the branch cells of an `os:` frame and the cells of an imported block are not holders,
  so there is no list for them.
- **TYPE questions per frame** (items 1 and 6): `classify` of a head or a label. Those are asked per frame, not per cell:
  the list does not answer them and does not need to.
- **Side counters** (`state\member_cells`, `state\level_cells`, `state\named`): item 1 and item 2 count their visits in state.
  A reader that takes the list must count the same visits, or the counters must be shown to be unused.

So five of the ten (items 3, 6, 7, 9, 10) ask only what the list holds, with the disabled flag taken from the list; item 2 is
covered for the level's own cells only; two (items 1, 4) need the declared names of all blocks; one (item 5) needs the fill's
record facts; one (item 8) needs the imported block to be a holder.

## 3. What would the next step be, and what is not measured

The fills (39,4 million on head-e2, about 92 per cell of 430 thousand) are most likely the visits of the loops above: item 5
(a fill per cell of every body it reads) and item 2 (the branch cells of `os:` frames) fill in their visit, and the list
builds fill once per cell of each holder. This is a reading of the code, not a measure: the share of fills per loop is what
the next measure must give. The builder change (`head_known`) only shortens the work of each fill; it does not reduce their number.

Not measured: the visits per loop (the container length of each run), and the share of fills per loop. Two measures would
give them: a loop counter in the instrumented build (per loop, not per method), or a sampled run whose callers of
`Graph_cell_asked_fill` are counted by the samples (the sampler's callers tool). Either is one translation.

Proposed order (for fable_pc and Opus): (a) role 3 for every block, with the disabled flag kept, measured by the counts of
items 1 and 4; (b) the loops reading the list instead of the cells, five first (items 3, 6, 7, 9, 10), then item 2 for the
level's own cells, each proved by the check build as before; (c) the fill's record facts into the list, for item 5, once the
sampler says it is worth it.
