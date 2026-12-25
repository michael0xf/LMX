# signsonce (speed, 25 December): the table of signs is made once per arena

It was made anew for every Structure written (92 k of 97 k tables in a translation of the kernel), each sign interned
twice: 9.3 M of 19.2 M `Names intern`, 3.3 % of a translation. Now its rows stay behind the root cell `signs_cache`,
emptied by `Names forget` (collection, revert, join); callers get a heap copy as before and free it.

fable_pc's conditions:
- the cell's comment states the contract of its neighbours;
- makers of roots: `Types arena open` zeroes the whole record and makes the cell; the copy into a child arena
  (types.lm2) makes the arena's own empty cell, as for `names_index`. No other place allocates KernelRootFields
  (message.lm2 and collection.lm2 only check its length, ownership.lm2 zeroes a donor's);
- proof by count: every table given out compared with one made anew, **97 027 asks, 0 mismatches**;
- drops: collection is exercised by `interpreter_standing`, `collect_current`, `collect_waits`; join by `join_index`,
  `ownership`; **no row that I know reverts after a refused `sys.fromLmx` and then reads text in the same arena**.

Generations equal, the tool's lmx.lmx and C the same, 175 of 175 cases. Quiet window, user s of in204c, three runs:
base 23.3 21.6 21.9, with it 22.7 21.1 20.0.
