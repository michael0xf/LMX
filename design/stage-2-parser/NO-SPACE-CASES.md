# No-space cases: where adding or removing a space changes the parse

Status: catalogue for the author's review. Nothing in the parser or in the grammar is changed by this file. Every
case below is marked **today's parse kept until the author's review**.

Scope: the spacing families and cases of the parser corpus (`tests/parser/current`, records added on 8 December 2026
under «spacing families») and the grammar sections they cite. Work plan: stage 2, commit c87cc1681.

## How to read an entry

- **A** and **B** are the two sources; they differ only in spacing.
- **Tree A** and **Tree B** are the expected trees in the corpus dump format, without the `##` annotations.
  **kept** means the tree is recorded in `tests/parser/current/expectations.json` (the record is named). **derived**
  means it follows from the grammar and the recorded shapes, and no run has confirmed it.
- **Rule** names the grammar section that makes A and B differ (or is the open question).
- **Meaning** says whether the difference carries meaning in the data grammar (a structural form that any data uses)
  or exists only for the language (a token, operator, number spelling, profile or gateway).

## Entries

### NS-01 — a compact call against a group after the head

- A: `f(a)`
  ```
  structure fields=1
    frame head="f" body=structure fields=1
      atom "a"
  ```
  Tree A: derived (the shape is the one recorded for `assign_call_comma_fields`).
- B: `f (a)`
  ```
  structure fields=2
    atom "f"
    structure fields=1
      atom "a"
  ```
  Tree B: derived.
- Rule: grammar 13 (whitespace separates fields; nesting requires parentheses or a compact Frame); grammar 10 (the
  compact form is glued to its head).
- Meaning: **data grammar**. The compact Frame is a structural form of the data.
- Status: **today's parse kept until the author's review.**

### NS-02 — a colon glued to a bare head, against a spaced colon

- A: `a:b`
  ```
  structure fields=1
    frame head="a" body=structure fields=1
      atom "b"
  ```
  Tree A: derived.
- B: `a : b`
  ```
  structure fields=3
    atom "a"
    atom ":"
    atom "b"
  ```
  Tree B: kept in the shape of `assign_colon_space_equal_refused` (a colon with no head before it is an atom).
- Rule: grammar 10 (a colon admits a bare head, glued to it).
- Meaning: **data grammar**. The colon is a structural delimiter.
- Status: **today's parse kept until the author's review.** Families `spacing_colon_1` (marked NS-02).

### NS-03 — the assignment token split by a space

- A: `(a b c) := f()` — tree: kept, `assign_group_call_spaced`.
  ```
  structure fields=3
    structure fields=3
      atom "a"
      atom "b"
      atom "c"
    atom ":="
    frame head="f" body=structure fields=0
  ```
- B: `(a b c) : = f()` — tree: kept, `assign_colon_space_equal_refused`.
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
- Rule: grammar 2 and 21 (`:=` is the named-argument and assignment operator, one token); grammar 11 (`:=` opens no
  short form).
- Meaning: **language**. The assignment operator is a language token.
- Status: **today's parse kept until the author's review.** Families `spacing_assign_*` and `spacing_group_assign_*`
  (marked NS-03); `a:=b` and `a := b` have the same tree (kept, `assign_kept_frame_glued` and `assign_kept_frame_spaced`).

### NS-04 — a disabled Frame against a comment

- A: `#Draft: a b` — tree: kept, `hash_glued_draft_body`.
  ```
  structure fields=1
    frame head="#Draft" body=structure fields=2
      atom "a"
      atom "b"
  ```
- B: `# Draft: a b` — the line is a comment. Tree B: derived, `structure fields=0`.
- Rule: grammar 9 (`#` followed by a space, a tab or the line end starts a comment; `#` written immediately before a
  structure disables it).
- Meaning: **data grammar**. Comment and disable are structural forms.
- Status: **today's parse kept until the author's review.**

### NS-05 — a disabled group against a comment

- A: `#(a b)` — tree: kept, `hash_glued_group`.
  ```
  structure fields=1
    frame head="#" body=structure fields=2
      atom "a"
      atom "b"
  ```
- B: `# (a b)` — a comment. Tree B: derived, `structure fields=0`.
- Rule: grammar 9 (as NS-04).
- Meaning: **data grammar**.
- Status: **today's parse kept until the author's review.**

### NS-06 — adjacent string literals with and without a space

- A: `x: "a" "b"` — tree: kept, `quotes_adjacent_separate`.
  ```
  structure fields=1
    frame head="x" body=structure fields=2
      atom ""a""
      atom ""b""
  ```
- B: `x: "a""b"` — refused. A closing ordinary quote must be followed by a field boundary (grammar 6). Tree B: derived
  (refusal; the diagnostic text is not recorded).
- Rule: grammar 6 (adjacent ordinary string literals are separated by a space; a closing quote is followed by a field
  boundary).
- Meaning: **language**. Ordinary string literals follow the C profile (grammar 6).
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
- B: `x: a [i]` — the grammar gives the same meaning (grammar 28). The recorded tree for B does not exist. The family
  `spacing_index_1` expects tree A for it.
- Rule: grammar 28 (a square region that names no matrix operation is an index or a slice of the item before it, with
  or without a space between them).
- Meaning: **language**. The meaning of a square is decided by semantic analysis at compilation or interpretation
  (author, 8 December); whether the spacing changes the parse is the open question.
- Status: **today's parse kept until the author's review.** Families `spacing_index_*` (marked NS-07).

### NS-08 — a decimal number against a number and a dot

- A: `x: 1.2` — tree: kept, `depth_kept_number_dot_digit` (`atom "1.2"`).
- B: `x: 1 .2` — derived: `frame head="x" body=structure fields=2`, `atom "1"`, `atom ".2"`.
- Rule: grammar 4 (decimals `1.5` and `.5`; whitespace separates neighbouring numeric fields).
- Meaning: **language** (number spelling, C99 profile).
- Status: **today's parse kept until the author's review.**

### NS-09 — a trailing decimal point against a number and a dot

- A: `x: 1.` — derived: atom `1.` (grammar 4: `1.` remains a decimal unless `.(` follows).
- B: `x: 1 .` — derived: atoms `1` and `.` (grammar 14: a dot after spaces is an ordinary atom).
- Rule: grammar 4 and 14.
- Meaning: **language** (number spelling).
- Status: **today's parse kept until the author's review.**

### NS-10 — a door name against a spaced dot

- A: `x: c.a.b.c` — tree: kept, `depth_kept_c_surface_chain` (`atom "c.a.b.c"`).
- B: `x: c . a` — derived: atoms `c`, `.`, `a`.
- Rule: grammar 23 (a compact token beginning with `c.` continues to an LMX boundary; whitespace ends the token).
- Meaning: **language**. The C and Python gateways are a profile boundary (grammar 23).
- Status: **today's parse kept until the author's review.**

### NS-11 — the dot modifier, glued against spaced

- A: `x: .(a)` — derived by the recorded shape of `1 .(3)`: `frame head="x" body=structure fields=1`, then
  `frame head="." body=structure fields=1` with `atom "a"`.
- B: `x: . (a)` — derived: `frame head="x" body=structure fields=2`, `atom "."`, then a group with `atom "a"`.
- Rule: grammar 28 (the immediate pair `.(` always starts a modifier); grammar 15 (in the ordinary lexical mode the
  leading zone stops before an immediate `.(`).
- Meaning: **language**. The modifier is an operator form.
- Status: **today's parse kept until the author's review.**

### NS-12 — a sign before a number

- A: `x: -1`
- B: `x: - 1`
- Tree: not derived. The rule for a sign before a number is not located in grammar 4 or 21 as read so far; the
  author decides whether the minus is part of the number or an operator token.
- Rule: open (grammar 4: operator spelling remains in the common token stream according to lexer rules).
- Meaning: **language** (operator or number spelling), if the rule is confirmed.
- Status: **today's parse kept until the author's review.**

### NS-13 — the path separator, glued against spaced

- A: `node\payload := 10` — tree: kept, in the body of `blank_01_factory` (atoms `node`, `\`, `payload`, `:=`, `10`).
- B: `node \ payload := 10` — not recorded. Grammar 22 binds field and index chains tighter than prefix operators;
  whether the spaced separator changes the chain is open.
- Rule: grammar 22 (paths and index chains).
- Meaning: **language** (field access is a language form).
- Status: **today's parse kept until the author's review.**

### NS-14 — an index after a call, glued against spaced

- A: `f(a)[i]` — the parser attaches a square that follows `)` without a space (fields.lm2:225). Tree: derived.
- B: `f(a) [i]` — the square is a separate field. Tree: derived.
- Rule: grammar 28 gives the same meaning with or without a space; the attachment is a parser rule, not a grammar
  rule. This is the open question of NS-07 for a call result.
- Meaning: **language** (the index is a semantic reading, author, 8 December).
- Status: **today's parse kept until the author's review.**

## Families that touch these entries

The spacing families are records in `tests/parser/current/expectations.json` with the history «added by Opus, 8 Dec,
spacing families». Each family has one canonical expectation (copied from the recorded canonical record named in its
authority) and its variants expect the same tree. A family variant that today's parser does not reproduce records the
target; the field `catalogue` marks the entries it touches:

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

Which family variants fail today was not run: the corpus runner (`tools/run_parser.py`) needs a `printTree` executable
that this checkout does not provide. The marks show which catalogue question a failure would belong to.
