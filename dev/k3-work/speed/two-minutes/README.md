# Why a 15-line root_owner program takes two minutes (231; counts of 29 December; speed)

1. Ask: «does this group take that owner's place as a hidden formal» (`hidden taken`) → `doubtful brought` → `gathered(owner)`: 92 % of the translation.
2. `gathered` = the closure of the methods that read the owner's places: `takers` over the owner, then every reading method's calls.
3. `reach\calls(reading)` is a recursive tree walk of the method's body; 2.08 M calls of it, 0.58 M `written`, 0.52 M `add`, top callers: the closure's `active called` (102 618).
4. Each step asks a cell's kind: `arena_place field` 1.0 G calls, of them 540 M fill it again; then `arena_slot lookup` (126 G instr) under it.
5. The answers per owner are memoised (act table kind 5) and per method (`called`, kind 1); the walk of a NON-method reader is not.
6. A memo of direct callees per node already exists (`ctx_info` expand: `ctx_edges`), used by `reach from` only.
7. Keep: the closure reads those edges instead of walking `calls(reading)` again; and ask `written` once a node.
8. How many different answers `hidden taken` gives and how often it is asked: NOT counted (needs a run).
9. Expected effect: not estimated; the walk is the bulk of the 92 %, the lookups go with it.
10. The place is shared with the root places of 232 (`taken/apply.py`); correctness first: any memo must keep the answer independent of the order of asking.
