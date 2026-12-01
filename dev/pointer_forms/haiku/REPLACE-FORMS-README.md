# REPLACE-FORMS: the phase-B mass replacement, dry run (haiku, 1 Dec 2026)

Request: FABLE-OPUS-POINTER-FORMS-20261201-01, phase B (Opus). Decisions 0 to 4 (30 Nov), decisions (a) to (e), and
answers 1 to 8 (1 Dec, Opus). Source: `main` at fa95c868b, as read by the script (the header of the report).

## Files

- `replace_forms.py`: the script. `--selftest` runs 72 fixtures. The default run rebuilds a dry copy in
  `build2/haiku-pf-dry` (not versioned) and writes the reports here.
- `REPLACE-FORMS-REPORT.md`: counts per rule and per folder, flags by class, kept forms, the remaining capitalised
  words (section 10), idempotence.
- `REPLACE-FORMS-FLAGGED.tsv`: every flag by class and word, with the first place it occurs.
- `REPLACE-FORMS-TYPES.tsv`: every concrete type word with its source; the removed names; the per-file decisions.
- `CAPWORD-DECISIONS.tsv`: decision (c): one row per file and word after a single name (decision, count, basis, line
  numbers of the declaration, the first use and a comment).
- `CAPNAME-DECISIONS.tsv`: Opus answer 7: one row per file and word first in a line (decision, second-word kinds,
  visible declaration).

The withdrawn spellings are not written in these files (Opus, 1 Dec). A line is identified by its path and line
number; its text is in `main` at that path. The rules below show the norm forms only.

## 1. Scope

2530 tracked `.lm2` and `.lm3` files. Excluded: `dev/` (decision 4); `docs/`; derived examples (`tests/*examples`);
`steps/handoff` (frozen) and `steps/witnesses` (HISTORY, answer 3: nothing in the tree is changed, only the dry copy);
history-named paths (67 files). Held: the `c.array` lines (21 lines).

## 2. Rules

Counts are lines changed; applications are rule firings. A mark count is any count (answer 1): the same rule at depth
one, two or three.

| rule | converts (in words) | becomes (norm form) | lines; applications |
|---|---|---|---:|
| R1 | a mark after the type name of a declaration | `@T: name v`, `@@T: name v`, `@@@T: name v` | 21637; 29110 |
| R2 | a mark after a type inside a cast | `(cast: (@T) x)`, also inside a constant cast | 17292; 19036 |
| R2b | two-argument cast with a type, a void or a mark | `(cast: (@T) x)`, `(cast: (@) x)` | 874; 1103 |
| R3 | a mark inside sizeof | `sizeof(@T)` | 263; 264 |
| R4 | a mark on a result type at depth 0 of a fn: or sub: head | `@T` | 698; 698 |
| R5 | a type after the name, a value follows | `@T: name v` | 1541; 1541 |
| R6 | a type after the name, statement end | `@T: name` | 98; 98 |
| R7 | a formal with a type after the name | `(@T: p)` | 473; 967 |
| R8 | a result type at depth 0 of a head | `@T`; void gives `@` | 139; 139 |
| R9 | void after the name | `@: name v` | 1163; 1201 |
| R10 | a grouped base: a type in parentheses before a mark, or in a group after a mark | `@@T: n`, `[]T: n`, `@T`, `[]T`, `@` | 3; 3 |
| R11 | a group after a mark holding a type and a name | `@T: n`, `[]T: n` | 85; 94 |
| R12 | a type before the name, single mark | `@T: name v` | 202; 309 |
| R12v | void before the name, single mark | `@: name v` | 18; 18 |
| R5d | R5 at a double mark (and at any depth) | `@@T: name v` | 153; 153 |
| R6d | R6 at a double mark | `@@T: name` | 0; 0 |
| R7d | R7 at a double mark | `(@@T: p)` | 33; 38 |
| R9d | R9 at a double mark (and at any depth) | `@@: name v` | 214; 234 |
| R12d | a type before the name, double mark | `@@T: name v` | 15; 15 |
| R12dv | void before the name, double mark | `@@: name v` | 2; 2 |
| R13 | a depth count after a single mark, `@(N)T` with N a digit: N marks | `@@T` for N = 2 | 0; 0 |

A group after a mark is kept only as a count: rank or depth digits or arithmetic, a size word (`[](N)T`, `[](sizes)T`),
or one address path. Kept forms (report section 4): 2923 untyped references, 862 value expressions after a name,
131 lowercase values, 34 role words (value, Model, Resource), 6 rank or depth groups, 4 size groups.

A word after a removed void type is a value. It is held out of the type rules while its line is rewritten, so the next
pass does not read it as a type.

## 3. Decisions and answers

- Decisions 0 to 4 (30 Nov): the grouped base is withdrawn (R10, R11); the two-argument casts and results convert
  (R2b, R8); lowercase words after a name are values; capitalised words off the list stay flagged; heads are in scope;
  `dev/` is out.
- (a) A type before the name, on the list: R12 (single) and R12d (double). Void before the name: R12v and R12dv.
- (b) Double mark: R12d, R12dv; void after the name: R9d; a type after the name: R5d, R6d, R7d (confirmed, answer 2).
- (c) Capitalised words after a single name: `CAPWORD-DECISIONS.tsv`. 92 pairs in 56 files: 88 `type`, each declared in
  its own file (the uses are 49 formals, 22 types before a value and 17 type-only declarations), and 4 `value`
  (`Missing`, answer 4).
- (d) A name the sources call as a function is not a type: `c.CloseHandle` is removed (its calls stay values).
- (e) A group after a mark that is not a count is never in converted output. Such a line is left unchanged and flagged
  (7 lines). The check counts balanced parentheses.

Answers 1 to 8 (Opus, 1 Dec):

1. Three marks: converted by the same rules at any count. The converted code holds the triple-mark forms of the kernel
   (for example `@@@c.LmP0Node`, about 1100 uses).
2. R5d, R6d, R7d and R9d: confirmed at any depth.
3. `steps/witnesses` is HISTORY: out of scope. Its 43 files (62 pairs) are not in this run.
4. A word used as a type in a file that does not declare it: searched across the tracked tree. `Missing` (4 pairs) is
   declared nowhere in scope (its declarations are in `dev/` sandboxes, and one string literal in `tools/`), so it is a
   value and stays.
5. `@: Any ()` is valid: left as it is; its uses are decided by (c) (`Any` is a type in the formals that name it).
6. `c.void` is the universal base: a `c.void` with marks leaves only the marks, the same as the void type. No such
   form is left in code.
7. A capitalised word first (`@: Hw x`): decided per file (`CAPNAME-DECISIONS.tsv`): 39 pairs, 2 `type` (`InA`, `InB`:
   declared in their own file and followed by a name, so `@InA: x`), 37 `value` (declared nowhere visible, or followed by
   a value or call). `Hw` (15 uses) and the other 36 pairs stay: the universal form, the word names the place.
8. A `c.X` word in a type position is a C door type: added to the list (35 words). The positions: a mark after it, a cast,
   a type after a name, a result, and (my reading) the first word of a group after a mark, `@(c.X n)`. A `c.X` word in a
   value position stays a value.

## 4. Flags (not changed; a person decides)

| class | occurrences; words | decides it |
|---|---:|---|
| capitalised word first, the universal form | 51; 26 | answer 7: `Hw` 15, `Hv` 6, `Hb` 3, `Banana` 2 (value) |
| group after a mark, word not on the list | 31; 15 | `phase_cell` 5, `withZero` 5, `value` 4, `Foo` 2, `room_tag_cell` 2, `grid` 2, `rn_shadow` 2; the rest are calls and sizes |
| type before a name, no name follows it | 7; 3 | `R` 5, `S` 1, `Alias S` 1 |
| line left unchanged: a group that is not a count would remain | 7; 1 | (e): a hand fix |
| capitalised word after a name, value | 4; 1 | `Missing` (answer 4) |
| result type in a head, word not on the list | 1; 1 | `GArgs` |
| mark in another context | 1; 1 | `c.LmxScalarABI` |

Lines flagged: 83 (report section 2).

## 5. Remaining capitalised words

Report section 10: `Hw` 15, `Hv` 6, `R` 5, `Missing` 4, `Hb` 3, `Banana` 2, `Hq` 2, `Hf` 2, `Hi` 2, `Foo` 2, `Hd` 1, `Ww` 1, `Hc` 1.

## 6. Checks

- Self-test: 72 fixtures, 0 failures (each rule; the held value after a removed void; any count of marks; the depth
  count; `c.void`; a nested group that must stay unchanged).
- Idempotence: the second run changes 0 lines in 0 files (report section 8).
- Changed lines keeping a group after a mark that is not a count: 0 of 35172 (read back from the changed rows).
- Groups still in the converted files on held or flagged lines: 30.
- Postfix marks left in the converted code: none. The matches left are inside C string literals, which the script
  does not change.
- Decision files: `CAPWORD-DECISIONS.tsv` 92 rows; `CAPNAME-DECISIONS.tsv` 39 rows. Both regenerated from the current
  `main` and identical to the committed versions.
- Not run: the build and the byte-equality check. They come after phase A, when the tools accept the new forms.

## 7. Open points for Opus

1. Answer 7 leaves 51 occurrences of `Hw`, `Hv` and the others as values. Confirm.
2. The group words in section 4 (`phase_cell`, `withZero`, `value`, `Foo`, `room_tag_cell`, `grid`, `rn_shadow`) are
   groups after a mark holding a name and a value, or a call. None is a type-and-name group. Hand decision.
3. Answer 8 includes the first word of a group after a mark, as a type position. Confirm, or the 2 `c.X` words that
   sit there (`c.L2TestAllocVTable`, `c.L2TestOp`, `c.L2CallOp`, `c.L2ForeignPair`) come back out.

## 8. How to run

```
python -I dev/pointer_forms/haiku/replace_forms.py --selftest
python -I dev/pointer_forms/haiku/replace_forms.py      # rebuilds build2/haiku-pf-dry and writes the reports here
```

The script reads the tracked files of `main` through `git cat-file`; the working tree does not change its result. The
per-file decisions are read from `CAPWORD-DECISIONS.tsv` and `CAPNAME-DECISIONS.tsv` in this folder. Writes go only to
`build2/haiku-pf-dry` (removed and rebuilt each run), to this folder (the reports), and to `build2/haiku-pf-lines.tsv`
(every changed and flagged line; not versioned, because it holds the text of the lines).
