# REPLACE-FORMS: the phase-B mass replacement, dry run (haiku, 1 Dec 2026)

Request: FABLE-OPUS-POINTER-FORMS-20261201-01, phase B (Opus). Decisions 0 to 4 (30 Nov); decisions (a) to (e) and
answers 1 to 8 (1 Dec); answers (a) to (e) of the last round; answers 1 to 3 on ee89c2e53 (1 Dec). Source: `main` at
2858d1797, as read by the script (the report's header line).

## Files

- `replace_forms.py`: the script. `--selftest` runs 81 fixtures. The default run rebuilds a dry copy in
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
| R2 | a mark after a type inside a cast, at any depth of type groups (answer 1 on ee89c2e53) | `(cast: (@T) x)`, `(cast: (const: (@T)) x)` | 17293; 19037 |
| R2b | two-argument cast with a type, a void or a mark | `(cast: (@T) x)`, `(cast: (@) x)` | 874; 1103 |
| R3 | a mark inside sizeof | `sizeof(@T)` | 263; 264 |
| R4 | a mark on a result type at depth 0 of a fn: or sub: head | `@T` | 698; 698 |
| R5 | a type after the name, a value follows | `@T: name v` | 1541; 1541 |
| R6 | a type after the name, statement end | `@T: name` | 98; 98 |
| R7 | a formal with a type after the name | `(@T: p)` | 473; 967 |
| R8 | a result type at depth 0 of a head | `@T`; void gives `@` | 140; 140 |
| R9 | void after the name | `@: name v` | 1163; 1201 |
| R10 | a grouped base: a type in parentheses before a mark, or in a group after a mark | `@@T: n`, `[]T: n`, `@T`, `[]T`, `@` | 10; 10 |
| R11 | a group after a mark holding a type and a name, with a value after the name (answer 2 on ee89c2e53) | `@T: n`, `[]T: n`, `@T: n v` | 86; 95 |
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
count expression (a name, or a call with no arguments, possibly in parentheses; answer 3 on ee89c2e53), a lowercase name
(a compact Frame, or a count name such as `[](grid)`; Opus (c)), or a count group nested in a count group. Every other
group after a mark is flagged, and a line that would keep one is left unchanged.

Kept forms (report section 4): 2923 untyped references, 862 value expressions after a name, 127 lowercase values, 34
role words (value, Model, Resource), 7 lowercase names in a group after a mark, 7 type-like words that name a reference
(the universal form, see (d)), 6 rank or depth digits in a count group, 4 size groups. The count expressions of answer 3
are valid groups and are not flagged (4 occurrences).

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

Answers 1 to 8 (Opus, 1 Dec): three marks take the same rules at any count; R5d, R6d, R7d, R9d confirmed; steps/witnesses
is out of scope (HISTORY); a word used as a type in a file that does not declare it is searched in the whole tracked tree
(`Missing` is declared nowhere, so it stays a value); `@: Any ()` is valid (uses decided by (c)); `c.void` is the
universal base (a `c.void` with marks leaves only the marks); a capitalised word first is decided per file
(`CAPNAME-DECISIONS.tsv`: 2 types, `InA` and `InB`, 37 values); a `c.X` word in a type position joins the list (35 words).

Answers (a) to (e) of the last round (Opus, 1 Dec): the name-first values stay, `Hw` included; the four `c.X` words join
the list only through group forms that convert to the base (no `c.X` word is left in a group after a mark); lowercase
names in a group after a mark are valid and kept; `@: R`, `@: S` and `@: Alias S` are the universal form and are kept;
`GArgs` as a result converts in its own file (declared at line 31 of `selfbuild/tests/dyn/whole_arguments.lm2`,
`TYPEPOS-DECISIONS.tsv`).

Answers 1 to 3 on ee89c2e53 (Opus, 1 Dec):

1. The postfix-cast rule applies at any depth of type groups. The cast context accepts nested groups, so a type inside a
   const group inside a cast converts in place: `selfbuild/src/l2src/lmx_graph.lm2:1517` now reads with the mark in front of
   the type inside the group. A nested fixture is in the self-test.
2. R11 with a value is confirmed: a group after a mark holding a type, a name and a value becomes the type in the head,
   then the name, then the value.
3. The call and parenthesised-name groups (`getSizes()`, `(initSizes)`, `(getSizes())`, `getDepth()`) are count
   expressions: valid, kept, and no longer flagged.

## 4. Flags (not changed; a person decides)

| class | occurrences; words | decides it |
|---|---:|---|
| capitalised word first, the universal form | 51; 26 | answer (a) of the last round: values (`Hw` 15, `Hv` 6, `Hb` 3, `Banana` 2) |
| capitalised word after a name, value | 4; 1 | `Missing` (answer 4) |
| group after a mark, capitalised word not declared | 2; 1 | `Foo`: undeclared in the visible tree (`l2src/tests/unit_unknown_type.lm2`); (c) of the last round: it stays flagged |

Lines flagged: 56 (report section 2). Lines changed: 35182 in 520 files.

## 5. Remaining capitalised words

Report section 10: `Hv` 6, `Missing` 4, `Hb` 3, `Banana` 2, `Hq` 2, `Hf` 2, `Hi` 2, `Foo` 2, and single occurrences. `Hw` (15) is in
section 3 of the report.

## 6. Checks

- Self-test: 81 fixtures, 0 failures (each rule; the held value after a removed void; any count of marks; the depth
  count; `c.void`; the lowercase group; the universal form; the count expressions; the nested cast).
- Idempotence: the second run changes 0 lines in 0 files (report section 8).
- Changed lines keeping a group after a mark that is not valid: 0 of 35182 (read back from the changed rows).
- Groups still in the converted files on held or flagged lines: 1 (`Foo`).
- Postfix marks left in code: none. The matches left are inside C string literals, which the script does not change.
- `c.X` words left inside a group after a mark: none.
- Decision files: `CAPWORD-DECISIONS.tsv` and `CAPNAME-DECISIONS.tsv` regenerated from the current `main` and identical
  to the committed versions.
- Not run: the build and the byte-equality check. They come after phase A.

## 7. Open points for Opus

None open from this round. The 51 name-first values (answer (a)) and `Foo` (answer (c)) stay as decided. A check of the
converted line `lmx_graph.lm2:1517` is for Sonnet's consumer (answer 1).

## 8. How to run

```
python -I dev/pointer_forms/haiku/replace_forms.py --selftest
python -I dev/pointer_forms/haiku/replace_forms.py      # rebuilds build2/haiku-pf-dry and writes the reports here
```

The script reads the tracked files of `main` through `git cat-file`; the working tree does not change its result. The
per-file decisions are read from `CAPWORD-DECISIONS.tsv`, `CAPNAME-DECISIONS.tsv` and `TYPEPOS-DECISIONS.tsv` in this
folder. Writes go only to `build2/haiku-pf-dry` (removed and rebuilt each run), to this folder (the reports), and to
`build2/haiku-pf-lines.tsv` (every changed and flagged line; not versioned, because it holds the text of the lines).
