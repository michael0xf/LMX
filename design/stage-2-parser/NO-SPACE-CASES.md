# No-space cases: where adding or removing a space changes the parse

Status: catalogue for the author's review. Nothing in the parser or in the grammar is changed by this file. Every
case below is marked **today's parse kept until the author's review**.

Scope: the spacing families and cases of the parser corpus (`tests/parser/current`, records added on 8 December 2026
under «spacing families») and the grammar sections they cite. Work plan: stage 2, commit c87cc1681.

Not run: the corpus runner (`tools/run_parser.py`) needs a `printTree` executable that this checkout does not provide,
so no tree below is confirmed by a run. Parser code is quoted from `lmx-dev/kernel-draft/kernel/fields.lm2`; whether the
built parser matches that code is not checked here.

## How to read an entry

- **A** and **B** are the two sources; they differ only in spacing.
- **Tree A** and **Tree B** are the expected trees in the corpus dump format, without the `##` annotations.
  **kept** means the tree is recorded in `tests/parser/current/expectations.json` (the record is named). **derived**
  means it follows from the grammar, from the parser code cited, or from a recorded shape; no run has confirmed it.
- **Rule** names the grammar section that makes A and B differ, or the open question.
- **Meaning** says whether the difference carries meaning in the data grammar (a structural form that any data uses)
  or exists only for the language (a token, operator, number spelling, profile or gateway).

## Entries

### NS-01 — a call head needs its parenthesis directly after it

- A: `f(a)`
  ```
  structure fields=1
    frame head="f" body=structure fields=1
      atom "a"
  ```
  Tree A: derived (the Frame shape of `assign_call_comma_fields`).
- B: `f (a)`
  ```
  structure fields=2
    atom "f"
    structure fields=1
      atom "a"
  ```
  Tree B: derived. Code: the call-head test needs `(` directly after the head (`fields.lm2`, the `text[i] = '('`
  branch). A standalone group keeps its Structure (`paren_sole_unwraps`: `f: (x)` gives a Structure with one field).
- Rule: grammar 13 (whitespace separates fields; nesting requires parentheses or a compact Frame).
- Meaning: **data grammar** (a compact Frame against two separate fields).
- Status: **today's parse kept until the author's review.**

### NS-02 — a colon directly after its head

- A: `a:b`
  ```
  structure fields=1
    frame head="a" body=structure fields=1
      atom "b"
  ```
  Tree A: derived. Code: a colon head is recognised only when `:` directly follows the head and is not `::` or `:=`
  (`fields.lm2`, the colon-head test).
- B: `a : b`
  ```
  structure fields=3
    atom "a"
    atom ":"
    atom "b"
  ```
  Tree B: derived. Code: any other `:` with no head before it is an atom (`fields.lm2`, the `?` and `:` branch).
  Nearest recorded shape: `assign_colon_space_equal_refused` (exit 0) keeps a spaced colon as the atom `:`, here after a
  group rather than a name.
- Rule: grammar 10 (a colon admits a bare head). The grammar does not state the spacing after the colon; the family
  `spacing_colon_1` uses `x:a @ b` and is filed under this entry for that reason.
- Meaning: **data grammar** (the colon is a structural delimiter).
- Status: **today's parse kept until the author's review.** Family `spacing_colon_1` (marked NS-02).

### NS-03 — the assignment token split by a space

- A: `(a b c) := f()` — tree: kept, `assign_group_call_spaced` (exit 0).
  ```
  structure fields=3
    structure fields=3
      atom "a"
      atom "b"
      atom "c"
    atom ":="
    frame head="f" body=structure fields=0
  ```
- B: `(a b c) : = f()` — tree: kept, `assign_colon_space_equal_refused` (exit 0; the record keeps a tree despite its
  name).
  ```
  structure fields=4
    structure fields=3
      atom "a"
      atom "b"
      atom "c"
    atom ":"
    atom "="
    frame head="f" body=structure fields=0
  ```
- Rule: grammar 11 (`:=` opens no short form). The corpus records `a:=b` and `a := b` each as one atom `:=` (kept:
  `assign_kept_frame_glued`, `assign_kept_frame_spaced`).
- Meaning: **language** (the assignment operator is a language token).
- Status: **today's parse kept until the author's review.** Families `spacing_assign_*` and `spacing_group_assign_*`
  (marked NS-03).

### NS-04 — a disabled Frame against a comment

- A: `#Draft: a b` — tree: kept, `hash_glued_draft_body`.
  ```
  structure fields=1
    frame head="#Draft" body=structure fields=2
      atom "a"
      atom "b"
  ```
- B: `# Draft: a b` — the line is a comment. Tree B: derived; no fields.
- Rule: grammar 9 (`#` followed by a space, a tab or the line end starts a comment; `#` written immediately before a
  structure disables it).
- Meaning: **data grammar** (comment and disable are structural forms).
- Status: **today's parse kept until the author's review.**

### NS-05 — a disabled group against a comment

- A: `#(a b)` — tree: kept, `hash_glued_group` (`frame head="#" body=structure fields=2`).
- B: `# (a b)` — a comment; tree B: derived, no fields.
- Rule: grammar 9 (as NS-04).
- Meaning: **data grammar**.
- Status: **today's parse kept until the author's review.**

### NS-06 — adjacent ordinary strings with and without a space

- A: `x: "a" "b"` — tree: kept, `quotes_adjacent_separate` (two atoms in the Frame `x`).
- B: `x: "a""b"` — refused: a closing ordinary quote must be followed by a field boundary (grammar 6). Tree B: derived
  (a refusal; the diagnostic is not recorded).
- Rule: grammar 6 (adjacent ordinary string literals are separated by a space; a closing quote is followed by a field
  boundary).
- Meaning: **language** (ordinary string literals follow the C profile).
- Status: **today's parse kept until the author's review.** Families `spacing_string_*` (marked NS-06).

### NS-07 — an index after a name, with and without a space

- A: `x: a[i]` — tree: kept, `t233_e06_index_name`.
  ```
  structure fields=1
    frame head="x" body=structure fields=4
      atom "a"
      atom "["
      atom "i"
      atom "]"
  ```
- B: `x: a [i]` — tree: derived, equal to A. Code: the square branch at `fields.lm2` (the `here = '['` test) depends on
  the character before `[` only when it is `)`, so `a [i]` takes the same branch as `a[i]`. Not run.
- Rule: grammar 28 (a square region that names no matrix operation is an index or a slice of the item before it, with
  or without a space between them).
- Meaning: **language** (the meaning of a square is decided by semantic analysis at compilation or interpretation,
  author, 8 December; whether the spacing changes the parse is the open question).
- Status: **today's parse kept until the author's review.** Families `spacing_index_*` (marked NS-07).

### NS-08 — a decimal against a number and a dot

- A: `x: 1.2` — tree: kept, `depth_kept_number_dot_digit` (`atom "1.2"`).
- B: `x: 1 .2` — tree: derived, two atoms `1` and `.2` in the Frame `x` (grammar 4: `.5` is a decimal form; whitespace
  separates neighbouring numeric fields).
- Rule: grammar 4.
- Meaning: **language** (number spelling, C99 profile).
- Status: **today's parse kept until the author's review.**

### NS-09 — a trailing decimal point against a number and a dot

- A: `x: 1.` — tree: derived, atom `1.` (grammar 4 lists `1.` among the decimal forms).
- B: `x: 1 .` — tree: derived, atoms `1` and `.`. Nearest recorded shape: `depth_kept_dot_with_spaces` (`x: a . b`
  gives the atom `.`).
- Rule: grammar 4 (decimal forms) and grammar 28 (`.(` is the only dot form that binds to what follows).
- Meaning: **language** (number spelling).
- Status: **today's parse kept until the author's review.**

### NS-10 — a C-surface chain against a spaced dot

- A: `x: c.a.b.c` — tree: kept, `depth_kept_c_surface_chain` (`atom "c.a.b.c"`).
- B: `x: c . a` — tree: derived, atoms `c`, `.` and `a` (whitespace ends the token; nearest recorded shape:
  `depth_kept_dot_with_spaces`).
- Rule: grammar 23 (a compact token beginning with `c.` continues to an LMX boundary; whitespace ends the token).
- Meaning: **language** (the C gateway is a profile boundary).
- Status: **today's parse kept until the author's review.**

### NS-11 — the dot modifier, glued against spaced

- A: `x: .(a)` — tree: derived. The Frame `x` has one field, a Frame headed by `.` with one field `a`, the shape of
  `depth_kept_explicit_after_number`.
- B: `x: . (a)` — tree: derived. The Frame `x` has two fields: the atom `.`, then a Structure with one field `a`
  (`paren_sole_unwraps` keeps a group as a Structure).
- Rule: grammar 28 (the modifier is the immediate pair `.(`); grammar 15 (in the ordinary lexical mode the leading zone
  stops before an immediate `.(`).
- Meaning: **language** (the modifier is an operator form).
- Status: **today's parse kept until the author's review.**

### NS-12 — a sign before a number

- A: `x: -1` — tree: not derived. Nearest recorded: `slice_fields` (exit 0) records `values[5:1:-1]`; no spaced form
  is recorded.
- B: `x: - 1` — tree: not recorded.
- Rule: open. Grammar 4 says operator spelling stays in the common token stream according to lexer rules; the author
  decides whether the minus belongs to the number or is an operator token.
- Meaning: **language** (operator or number spelling, if the rule is confirmed).
- Status: **today's parse kept until the author's review.**

### NS-13 — the path separator, glued against spaced

- A: `node\payload := 10` — tree: not recorded (no exit-0 corpus record has a backslash between two identifiers) and
  not derived here; the sections read do not state the path token.
- B: `node \ payload := 10` — tree: not recorded, not derived.
- Rule: grammar 22 (field and index chains bind tighter than prefix operators). Whether the spaced separator changes
  the chain is open.
- Meaning: **language** (field access is a language form).
- Status: **today's parse kept until the author's review.**

### NS-14 — an index after a call, glued against spaced

- A: `f(a)[i]` — tree: not recorded. Code: the square branch is not taken when `[` directly follows `)`
  (`fields.lm2`, the `text[i - 1] != ')'` test), so the bracket is not returned as a separate field here. The attached
  form was not read further.
- B: `f(a) [i]` — tree: derived. The square branch is taken, so `[`, `i` and `]` are separate atoms after the Frame
  `f` (`frame head="f" body=structure fields=1`, then `atom "["`, `atom "i"`, `atom "]"`).
- Rule: grammar 28 (the index has the same meaning with or without a space). The attachment after `)` is a parser
  rule, not a grammar rule.
- Meaning: **language** (the index reading is semantic, author, 8 December).
- Status: **today's parse kept until the author's review.**

## Families that touch these entries

The spacing families are records in `tests/parser/current/expectations.json` with the history «added by Opus, 8 Dec,
spacing families». Each family has one canonical record, and every variant carries that record's tree as its
expectation. The canonical trees are the recorded trees of the named records, copied as they stand; they are not
re-derived from the grammar in this pass. A variant whose expectation depends on an open entry carries the field
`catalogue` with that identifier.

| Family | Variants | Canonical record | Catalogue |
| --- | --- | --- | --- |
| comma | 3 | `assign_call_comma_fields` | — |
| semicolon | 2 | `assign_call_semicolon_segments` | — |
| double_colon | 3 | `double_colon_data` | — |
| index | 2 | `t233_e06_index_name` | NS-07 |
| depth | 2 | `depth_kept_explicit_after_number` | — |
| indent | 2 | `blank_03_blank_is_spaces_and_tabs` | — |
| blank | 2 | `blank_06a_indent_after_blank_one_level` | — |
| comment | 2 | `group_comment_lines` | — |
| string | 2 | `quotes_adjacent_separate` | NS-06 |
| assign | 3 | `assign_kept_frame_spaced` | NS-03 |
| group_assign | 2 | `assign_group_call_spaced` | NS-03 |
| mix | 2 | `mix_brace_keeps_structure` | — |
| colon | 1 | `t233_f14_spaced_both_sides` | NS-02 |
| empty_square | 1 | `t233_d17_empty_square_space` | — |

Which family variants fail today was not run. The marks show which catalogue question a failure would belong to.
