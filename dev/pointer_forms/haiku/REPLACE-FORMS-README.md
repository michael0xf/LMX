# REPLACE-FORMS: the phase-B mass replacement, dry run (haiku, 1 Dec 2026)

Request: FABLE-OPUS-POINTER-FORMS-20261201-01, phase B (Opus), with Opus's decisions 0 to 4 and the decisions (a) to (e)
of 1 Dec 2026 (section 2). Source: `main` as read by the script (the commit is in the report's header line).

## Files

- `replace_forms.py`: the script. `--selftest` runs 67 fixtures. The default run rebuilds a dry copy in
  `build2/haiku-pf-dry` (not versioned) and writes the reports here.
- `REPLACE-FORMS-REPORT.md`: counts per rule and per folder, flags by class, kept forms, the remaining capitalised
  words (section 10), idempotence.
- `REPLACE-FORMS-FLAGGED.tsv`: every flag by class and word, with the first place it occurs (path and line number).
- `REPLACE-FORMS-TYPES.tsv`: every concrete type word with its source; the one removed name; the per-file decisions.
- `CAPWORD-DECISIONS.tsv`: decision (c), one row per file and word: the decision, the number of flagged uses, the
  basis, and the line numbers of the declaration, the first use and a comment.

The withdrawn spellings are not written in these files (Opus, 1 Dec). A line is identified by its path and line
number; its text is in `main` at that path. The rules below describe each withdrawn form in words and show the norm
form it becomes.

## 1. Rules

Counts are lines changed; applications are rule firings (the same line can fire more than one rule).

| rule | converts (in words) | becomes (norm form) | lines; applications |
|---|---|---|---:|
| R1 | a mark after the type name of a declaration | `@T: name v`, `@@T: name v` | 20536; 27986 |
| R2 | a mark after a type inside a cast | `(cast: (@T) x)`, also inside a constant cast | 16227; 17971 |
| R2b | two-argument cast with a type, a void or a double mark | `(cast: (@T) x)`, `(cast: (@) x)`, `(cast: (@@T) x)` | 937; 1178 |
| R3 | a mark inside sizeof | `sizeof(@T)` | 263; 264 |
| R4 | a mark on a result type at depth 0 of a fn: or sub: head | `@T` | 695; 695 |
| R5 | a type after the name, a value follows | `@T: name v` | 2001; 2001 |
| R6 | a type after the name, statement end | `@T: name` | 131; 131 |
| R7 | a formal with a type after the name | `(@T: p)` | 723; 1245 |
| R8 | a result type at depth 0 of a head | `@T`; void gives `@` | 395; 395 |
| R9 | void after the name | `@: name v` | 1614; 1684 |
| R10 | a grouped base: a type in parentheses before a mark, or in a group after a prefix | `@@T: n`, `[]T: n`, `@T`, `[]T`, `@` | 19; 19 |
| R11 | a group after a prefix holding a type and a name | `@T: n`, `[]T: n` | 68; 73 |
| R12 | a type before the name, single mark | `@T: name v` | 197; 304 |
| R12v | void before the name, single mark | `@: name v` | 18; 18 |
| R5d | R5 for a double mark | `@@T: name v` | 167; 167 |
| R6d | R6 for a double mark | `@@T: name` | 0; 0 |
| R7d | R7 for a double mark | `(@@T: p)` | 45; 50 |
| R9d | R9 for a double mark | `@@: name v` | 275; 295 |
| R12d | a type before the name, double mark | `@@T: name v` | 15; 15 |
| R12dv | void before the name, double mark | `@@: name v` | 2; 2 |
| R12tv | void before the name, triple mark | `@@@: name` | 0; 0 |

A group after a prefix is kept only as a count: rank or depth digits or arithmetic (`[](2)T`, `@(3)T`), a size word
(`[](N)T`, `[](sizes)T`), or one address path. Kept forms are counted in the report (section 4): 1017 value expressions
after a name, 252 lowercase values, 107 role words (value, Model, Resource), 6 rank or depth groups, 4 size groups.

Value after a removed void: a word after a removed void type is a value. It is held out of the type rules while its
line is rewritten, so the next pass does not read it as a type (rules R9, R12v and their double forms).

## 2. The decisions of 1 Dec and how each is implemented

- (a) A type before the name, the type on the list: R12. Void before the name: R12v (the void is dropped; the value
  after the name is held from the type rules).
- (b) Double mark: a type before the name, the type on the list: R12d; void before the name: R12dv; void after the name:
  R9d; triple mark with void before the name: R12tv (`@@@: name`). For a type after the name of a double mark, the rules
  of the single mark are applied (R5d, R6d, R7d); this is my reading of (b) and needs Opus's confirmation (section 7).
- (c) Capitalised words after a single name: per-file decisions in `CAPWORD-DECISIONS.tsv`. 141 (file, word) pairs in
  92 files, all decided as types. Evidence: 62 formal types (a formal holds no value), 47 types before a value, 32
  type-only declarations. 137 of the 141 have a declaration line for the word in their file. 4 do not (`Missing`,
  section 7). A decided word is a type in its own file only; the script adds it while that file is
  rewritten, and its other uses in that file follow the same rules.
- (d) A name that the in-scope sources call as a function is not a type. One name is removed this way: `c.CloseHandle`
  (its calls stay values). The rule is general, so the table records any further removal.
- (e) Converted output never contains a group after a prefix that is not a count. The check counts balanced
  parentheses, so nested groups are caught. A line whose converted form would keep such a group is left unchanged and
  flagged (23 lines).

## 3. Lists (concrete type words)

The list is derived from the declarations, as before: the profile rows; the kernel's C struct names from the L1 headers;
the kernel L2 postfix type positions, declaration heads with a `c.X` type, and `c.sizeof` arguments; the declaration
heads `T: name` of the in-scope L2 sources (capitalised, or `c.X`). Role words (value, Model, Resource) are kept.
A name the sources call as a function is removed (d). The per-file decisions (c) are added only in their file.
`REPLACE-FORMS-TYPES.tsv` gives the source of each word.

## 4. Flags (not changed; a person decides)

Occurrences and distinct words, from `REPLACE-FORMS-FLAGGED.tsv`.

| class | occurrences; words | decides it |
|---|---:|---|
| a mark, three marks, on a type (not in the table) | 2141; 17 | question 1 |
| capitalised word first, a name or a type? | 132; 25 | question 7 (`Hw` 65, `Hc` 12, `Hv` 9, `Hb` 7) |
| group after or before a prefix, word not on the list | 78; 22 | a type to add, or a value (`c.L2TestAllocVTable` 28) |
| `c.X` word not on the concrete list | 52; 12 | question 8 (`c.void` 19, `c.LmxScalarType9` 12) |
| postfix type not on the concrete list | 51; 3 | question 6 (`c.void` 48, `c._Bool` 2) |
| triple prefix (not in the table) | 40; 13 | question 1 |
| line left unchanged: a non-count group would remain | 23; 1 | the group (e) |
| type before the name, no name follows it | 19; 10 | a rule for a type alone (not in the table) |
| two-argument cast, word not on the list | 16; 5 | a type to add (`c.LmxScalarType9`) |
| result type in a head, word not on the list | 5; 3 | a type to add |
| mark in another context (not in the table) | 1; 1 | the context |

Lines flagged: 1435 (report section 2).

## 5. Remaining capitalised words

Report section 10 lists them with their counts: `Hw` 65, `c.L2TestAllocVTable` 28, `c.LmxScalarType9` 23, `Hc` 12, `R` 10,
`Hv` 9, `Hb` 7, `Hp` 5, `c.LmxScalarType31` 4, `c.Member139Steps` 4, `Hf` 4, and more.

## 6. Checks

- Self-test: 67 fixtures, 0 failures (the void protection, the double mark, the nested group, the flag labels).
- Idempotence: the second run changes 0 lines in 0 files (report section 8).
- Converted output: 0 of the 35484 changed lines keeps a group after a prefix that is not a count (checked by reading
  the changed lines of the run back).
- Groups still in the converted files on unchanged, flagged lines: 60.
- Decisions file: 141 rows, 92 files, all `type`; each row names its declaration and first use by line number.
- Not run: the build and the byte-equality check. They come after phase A, when the tools accept the new forms.

## 7. Questions for Opus

1. A mark on a type with three marks (2141 occurrences, 17 words, mostly the kernel's `c.LmP0Node`): the table has no
   row. Does the norm have a three-mark form? If yes, R1 extends to three marks; if not, these stay flagged.
2. The double-mark rules R5d, R6d, R7d and R9d apply the single-mark rules to a double mark (a type after the name, and
   void after the name). I read (b) that way. Confirm, or name the rule.
3. Scope: 43 of the 92 decided files (62 of the 141 pairs) are archived witness programs under `steps/witnesses`. They
   are converted in this run. Confirm they are in scope; otherwise their pairs become `kept`.
4. `Missing`: four files under `selfbuild/tests/graph` use it as the type of a reference (in a formal or a type-only
   declaration) and do not declare it in the file. Confirm that it is a type declared elsewhere; otherwise it is a value
   and its four pairs stay.
5. Model declarations: some test models are declared as a root untyped reference holding a group (for example `Any`
   and `Mark`, `Empty`, `Fielded`). The converted formals name them as types. Does the new norm declare models this way?
   If not, these files need a model rule.
6. `c.void` (48 postfix, 17 `c.X`, 2 results): the C door's void. Is it the universal base (as `void` is), or a type?
7. Capitalised word first (132; `Hw` 65): a name before the type or the type's role? Decide the rule, or accept them as
   flagged.
8. `c.X` words not on the list (`c.LmxScalarType9` and others): they are declared outside the in-scope sources. Decide
   whether they are types.

## 8. How to run

```
python -I dev/pointer_forms/haiku/replace_forms.py --selftest
python -I dev/pointer_forms/haiku/replace_forms.py      # rebuilds build2/haiku-pf-dry and writes the reports here
```

The script reads the tracked files of `main` through `git cat-file`; the working tree does not change its result.
Writes go only to `build2/haiku-pf-dry` (removed and rebuilt each run), to `dev/pointer_forms/haiku/` (the reports),
and to `build2/haiku-pf-lines.tsv` (every changed and flagged line; not versioned, and it contains the text of the
lines, so it is not committed).
