# REPLACE-FORMS: the phase-B mass replacement, dry run (haiku, 1 Dec 2026)

Request: FABLE-OPUS-POINTER-FORMS-20261201-01, phase B (Opus). Decisions 0 to 4 (30 Nov); decisions (a) to (e) and
answers 1 to 8 (1 Dec); the answers (a) to (e) of the last round (1 Dec). Source: `main` at 2858d1797, as read by the
script (the report's header line).

## Files

- `replace_forms.py`: the script. `--selftest` runs 77 fixtures. The default run rebuilds a dry copy in
  `build2/haiku-pf-dry` (not versioned) and writes the reports here.
- `REPLACE-FORMS-REPORT.md`: counts per rule and per folder, flags by class, kept forms, the remaining capitalised
  words (section 10), idempotence.
- `REPLACE-FORMS-FLAGGED.tsv`: every flag by class and word, with the first place it occurs.
- `REPLACE-FORMS-TYPES.tsv`: every concrete type word with its source; the removed names; the per-file decisions.
- `CAPWORD-DECISIONS.tsv`: one row per file and word after a single name (decision, count, basis, line numbers).
- `CAPNAME-DECISIONS.tsv`: one row per file and word first in a line (decision, second-word kinds, visible declaration).
- `TYPEPOS-DECISIONS.tsv`: per-file decisions for a word in a result position or in a group after a mark.

The withdrawn spellings are not written in these files (Opus, 1 Dec). A line is identified by its path and line
number; its text is in `main` at that path. The rules below show the norm forms only.

## 1. Scope

2530 tracked `.lm2` and `.lm3` files. Excluded: `dev/` (decision 4); `docs/`; derived examples (`tests/*examples`);
`steps/handoff` (frozen) and `steps/witnesses` (HISTORY, answer 3: nothing in the tree is changed, only the dry copy);
history-named paths (67 files). Held: the `c.array` lines (21 lines).

## 2. Rules

Counts are lines changed; applications are rule firings. A mark count is any count (answer 1).

| rule | converts (in words) | becomes (norm form) | lines; applications |
|---|---|---|---:|
| R1 | a mark after the type name of a declaration, at any count | `@T: name v`, `@@T: name v`, `@@@T: name v` | 21637; 29110 |
| R2 | a mark after a type inside a cast, at any count | `(cast: (@T) x)`, also inside a constant cast | 17292; 19036 |
| R2b | two-argument cast with a type, a void or a mark | `(cast: (@T) x)`, `(cast: (@) x)` | 874; 1103 |
| R3 | a mark inside sizeof | `sizeof(@T)` | 263; 264 |
| R4 | a mark on a result type at depth 0 of a fn: or sub: head | `@T` | 698; 698 |
| R5 | a type after the name, a value follows | `@T: name v` | 1541; 1541 |
| R6 | a type after the name, statement end | `@T: name` | 98; 98 |
| R7 | a formal with a type after the name | `(@T: p)` | 473; 967 |
| R8 | a result type at depth 0 of a head | `@T`; void gives `@` | 140; 140 |
| R9 | void after the name | `@: name v` | 1163; 1201 |
| R10 | a grouped base: a type in parentheses before a mark, or in a group after a mark | `@@T: n`, `[]T: n`, `@T`, `[]T`, `@` | 10; 10 |
| R11 | a group after a mark holding a type and a name, with an optional value after the name | `@T: n`, `[]T: n`, `@T: n v` | 86; 95 |
| R12 | a type before the name, single mark | `@T: name v` | 202; 309 |
| R12v | void before the name, single mark | `@: name v` | 18; 18 |
| R5d | R5 at a double mark (and at any depth) | `@@T: name v` | 153; 153 |
| R6d | R6 at a double mark | `@@T: name` | 0; 0 |
| R7d | R7 at a double mark | `(@@T: p)` | 33; 38 |
| R9d | R9 at a double mark (and at any depth) | `@@: name v` | 214; 234 |
| R12d | a type before the name, double mark | `@@T: name v` | 15; 15 |
| R12dv | void before the name, double mark | `@@: name v` | 2; 2 |
| R13 | a digit count after a single mark (a depth count in a group after the mark): N marks | `@@T` for N = 2 | 0; 0 |

A group after a mark is valid when it is a count (rank or depth digits, arithmetic, a size word, one address path), a
lowercase name (a compact Frame, or a count name such as `[](grid)`; Opus (c)), or a count group nested in a count
group. Every other group after a mark is flagged, and a line that would keep one is left unchanged.

Kept forms (report section 4): 2923 untyped references, 862 value expressions after a name, 127 lowercase values, 34
role words (value, Model, Resource), 7 lowercase names in a group after a mark, 7 type-like words that name a reference
(the universal form, see (d)), 6 rank or depth groups, 4 size groups.

A word after a removed void type is a value. It is held out of the type rules while its line is rewritten, so the next
pass does not read it as a type.

## 3. Decisions and answers

- Decisions 0 to 4 (30 Nov): the grouped base is withdrawn (R10, R11); two-argument casts and results convert (R2b, R8);
  lowercase words after a name are values; capitalised words off the list stay flagged; heads are in scope; `dev/` is out.
- (a) A type before the name, on the list: R12 and R12d. Void before the name: R12v and R12dv.
- (b) Double mark: R12d, R12dv, R9d, and R5d, R6d, R7d (confirmed, answer 2).
- (c) Capitalised words after a single name: `CAPWORD-DECISIONS.tsv`. 92 pairs in 56 files: 88 `type` (each declared in
  its own file: 49 formals, 22 types before a value, 17 type-only declarations), 4 `value` (`Missing`).
- (d) A name the sources call as a function is not a type: `c.CloseHandle` is removed.
- (e) A group after a mark that is not valid is never in converted output; such a line stays unchanged and flagged.

Answers 1 to 8 (Opus, 1 Dec):

1. Three marks: the same rules at any count (R1 to R9d, R12).
2. R5d, R6d, R7d and R9d: confirmed at any depth.
3. `steps/witnesses` is HISTORY: out of scope (43 files, 62 pairs).
4. A word used as a type in a file that does not declare it: searched across the tracked tree. `Missing` (4 pairs) is
   declared nowhere in scope, so it stays a value.
5. `@: Any ()` is valid: the declarations are left; their uses are decided by (c).
6. `c.void` is the universal base: a `c.void` with marks leaves only the marks. No such form is left in code.
7. A capitalised word first: `CAPNAME-DECISIONS.tsv`: 39 pairs, 2 `type` (`InA` and `InB`: declared in their own file and
   followed by a name), 37 `value`. `Hw` (15 uses) stays.
8. A `c.X` word in a type position joins the list: 35 words. The positions: a mark after it, a cast, a type after a name,
   a result, a group before a mark holding only the type, and a group after a mark holding only the type or the type and
   a name (the group converts to the base, so the word is in the base position).

Answers (a) to (e) of the last round (Opus, 1 Dec):

- (a) The 37 name-first values stay, `Hw` included.
- (b) A group after a mark is only a count. The four `c.X` words (`c.L2TestAllocVTable`, `c.L2TestOp`, `c.L2CallOp`,
  `c.L2ForeignPair`) join the list only through a group form that converts to the base. Checked: no `c.X` word is left
  inside a group after a mark in the converted code.
- (c) Lowercase names in a group after a mark are valid and kept (`phase_cell`, `withZero`, `value`, `grid`, `rn_shadow`,
  `room_tag_cell`). A capitalised group word is a type only where it converts to the base; `Foo` has no declaration in
  the visible tree (its file `l2src/tests/unit_unknown_type.lm2` tests an undeclared type), so it stays flagged.
- (d) `@: R`, `@: S`, `@: Alias S`: a reference named by a type-like word, with a value or nothing after it, is the
  universal form and is kept.
- (e) `GArgs` as a result: declared in its own file (`selfbuild/tests/dyn/whole_arguments.lm2`, line 31), so the result
  converts there (`TYPEPOS-DECISIONS.tsv`). `c.LmxScalarABI`: its line is `selfbuild/src/l2src/lmx_graph.lm2:1517` (a
  withdrawn postfix mark inside a second group in a cast); the text is at that line in `main`.

One rule was extended by me and needs Opus's confirmation: R11 also converts a group after a mark that holds a type, a
name and a value. The type moves in front of the name, and the value stays after it, as in the two-part form.

## 4. Flags (not changed; a person decides)

| class | occurrences; words | decides it |
|---|---:|---|
| capitalised word first, the universal form | 51; 26 | answer (a) of the last round: values (`Hw` 15, `Hv` 6, `Hb` 3, `Banana` 2) |
| group after a mark, word not valid | 6; 5 | `Foo` 2 (undeclared, see (c)); calls and parenthesised names: `getSizes()` 1, `(initSizes)` 1, `(getSizes())` 1, `getDepth()` 1 |
| capitalised word after a name, value | 4; 1 | `Missing` (answer 4) |
| mark in another context | 1; 1 | `c.LmxScalarABI` at `selfbuild/src/l2src/lmx_graph.lm2:1517` |

Lines flagged: 61 (report section 2). Lines changed: 35181 in 520 files.

## 5. Remaining capitalised words

Report section 10: `Hv` 6, `Missing` 4, `Hb` 3, `Banana` 2, `Hq` 2, `Hf` 2, `Hi` 2, `Foo` 2, and single occurrences. `Hw` (15) is in section 3 of the report.

## 6. Checks

- Self-test: 77 fixtures, 0 failures (each rule; the held value after a removed void; any count of marks; the depth
  count; `c.void`; the lowercase group; the universal form; a nested group that must stay unchanged).
- Idempotence: the second run changes 0 lines in 0 files (report section 8).
- Changed lines keeping a group after a mark that is not valid: 0 of 35181 (read back from the changed rows).
- Groups still in the converted files on held or flagged lines: 5.
- Postfix marks left in code: none. The matches left are inside C string literals, which the script does not change.
- `c.X` words left inside a group after a mark: none.
- Decision files: `CAPWORD-DECISIONS.tsv` and `CAPNAME-DECISIONS.tsv` regenerated from the current `main` and identical
  to the committed versions.
- Not run: the build and the byte-equality check. They come after phase A.

## 7. Open points for Opus

1. The group calls and parenthesised names in section 4 (`getSizes()`, `(initSizes)`, `(getSizes())`, `getDepth()`):
   count expressions that are calls. Not in your list; they stay flagged. Decide.
2. `Foo` (2 uses, undeclared): stays flagged as in (c). Confirm.
3. The R11 extension with a value after the name (section 3). Confirm.
4. `c.LmxScalarABI` at `selfbuild/src/l2src/lmx_graph.lm2:1517`: the postfix mark sits in a second group inside a cast.
   Its form needs a rule, or the line is a hand fix.

## 8. How to run

```
python -I dev/pointer_forms/haiku/replace_forms.py --selftest
python -I dev/pointer_forms/haiku/replace_forms.py      # rebuilds build2/haiku-pf-dry and writes the reports here
```

The script reads the tracked files of `main` through `git cat-file`; the working tree does not change its result. The
per-file decisions are read from `CAPWORD-DECISIONS.tsv`, `CAPNAME-DECISIONS.tsv` and `TYPEPOS-DECISIONS.tsv` in this
folder. Writes go only to `build2/haiku-pf-dry` (removed and rebuilt each run), to this folder (the reports), and to
`build2/haiku-pf-lines.tsv` (every changed and flagged line; not versioned, because it holds the text of the lines).
