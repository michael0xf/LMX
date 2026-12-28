# The calls of `Names\arena_bytes_count\intern`: what is done with each result (haiku, 28 December 2026)

Tree: `refs/opus/graph3p`, files under `lmx-dev/kernel-3/kernel/`. For work_plan item 54 («поиск пишет»).

## What is here

- `catalog.tsv`: one row per occurrence of the call text in walk.lm2, interpreter.lm2, unit.lm2, and in builder.lm2 (inside `marked`).
  Columns: file, line, method, call, result_use (the code after the call, shortened), class, reason, finder_class (the class the
  finder gave by its own rules, for comparison).
- `counts.txt`: counts by file and class, the unclear rows by kind of reason, and the callee classes.
- `callees.tsv`: the methods that the results are passed to, with their class and the evidence (line and text).
- `catalog-finder.tsv`, `counts-finder.txt`, `callees-finder*.tsv`: the finder's tables as they came (the three rounds).
- `classify.py`: the classes of the rows from the callee table; `context_uses.py`: the bound name and its later uses;
  `check_catalog.py`: the check of the catalogue against the tree (every row holds the call; no call is missed).

## The classes

- **find**: the result is only compared (`=`, `!=`, `<`, `>`), or it is looked up (passed to a method that only looks up, or whose
  only write is text written out), so no node, cell, name row or field is made with it.
- **intern**: a node, a cell, a name row or a field is made or kept with the result: the value is stored in a field or a state
  (`x\field := name`, `state\wanted := name`), or passed to a method that makes or interns one (MAKE or BOTH in `callees.tsv`).
- **unclear**: the reason is on the row. Most often the result is returned, and the caller's use is not followed.
- **comment**: the call text is in a comment line (two rows in walk.lm2).

## Counts

- 234 call sites and 2 comment lines: walk.lm2 162 calls (164 lines with the text), interpreter.lm2 59, unit.lm2 12,
  builder.lm2 1 (inside `marked`, line 2399). The finder's count of the same text is the same.
- Classes: find 70, intern 125, unclear 39, comment 2.

## Caveats (read before using the classes)

- The numbers 148 (walk) and 62 (interpreter) of the brief are not reproduced by the text search of this tree.
- The rule that writing the name's text out to a text buffer is `find` is ours, applied to a method whose body writes text only
  (`LowerOut\text_lmx_to_int\add`, `LowerOut\text_count_to_int\spaces`); the name makes no row. If the mend counts text output as a
  write, these rows move to unclear.
- `26` rows get their class through a delegate (the evidence says `via`): the finder checked the delegate's body, not the chain.
- `Walk\state_name_to_ref_lmx\path` is BOTH: it interns the parts of the path, not the argument; the rows that pass a name to it
  count as intern for that reason.
- The use of a name is followed for 14 lines after its call; a name with no use in those lines is unclear (7 rows).
- A name that is cast into a local (`x :@char (cast: (@char) name\storage)`) is an alias; the local's later uses are not followed
  (11 rows, unclear).
- 18 results are returned from their method: the class belongs to the caller, which is not part of this catalogue.
- One callee (`Walk\state_kernel_word_to_int\hides`) is not classified by the finder: its row is unclear.
- The class of a method is the finder's reading of its body (its line and text are in `callees.tsv`). The nine methods that were
  UNKNOWN in the first round were read whole in the second round; none is UNKNOWN now.

## Reproduce

    python -I -B dev/k3-work/haiku/intern-places/check_catalog.py dev/k3-work/haiku/intern-places/catalog.tsv
