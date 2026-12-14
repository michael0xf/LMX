# No-space cases: where adding or removing a space changes the parse

Status: catalogue for the author's review. Nothing in the parser or in the grammar is changed by this file. Every
case below is marked **today's parse kept until the author's review**.

**Service bases, 13 Dec.** The author subsequently specified `up.`, `sys.` and `math.` as service bases;
bare `up`, `sys`, `math` and `node` remain ordinary names. `up.` and `math.` may stand alone, and
`sys.` may do so where admissible. In `f(math. other)` the space starts another field; `copy: math.`
uses the standalone base. `up.(1)int\field` is a service selection, whereas `up\var` is an ordinary
path. There is no general dotted-path rule. The cases below retain their original P0 evidence, including
`c.*`, `py.*`, quoted forms, decimals, `.:` and `1.(2)`; they are not a run of this later rule.

Scope: the spacing families and cases of the parser corpus (`tests/parser/current`, records added on 8 December 2026
under «spacing families») and the grammar sections they cite. Work plan: stage 2, commit c87cc1681.

Not run: the corpus runner (`tools/run_parser.py`) needs a `printTree` executable that this checkout does not provide,
so no tree below is confirmed by a corpus run; the parser-set check (`ParserSetCheck`) is the run that counts. Parser code is quoted from `lmx-dev/kernel-draft/kernel/fields.lm2`; whether the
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
- Rule: html/LMX_grammar.en.md#separators, "2.3 Fields, segments and missing positions" (whitespace separates fields); html/LMX_grammar.en.md#bounded, "2.5 Boundaries inside parentheses and square brackets" (nesting requires parentheses), or html/LMX_grammar.en.md#frames, "2.1 Compact, short and vertical forms" (a compact Frame).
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
- Rule: html/LMX_grammar.en.md#frames, "2.1 Compact, short and vertical forms": the colon creates a head-and-body form, whatever the head spelling. The grammar does not state the spacing after the colon; the family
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
- Rule: html/LMX_grammar.en.md#operators, "3.2 Operator tokens" (`:=` opens no short form). The corpus records `a:=b` and `a := b` each as one atom `:=` (kept:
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
- Rule: html/LMX_grammar.en.md#comments, "2.7 Comments and disabled source" (`#` followed by a space, a tab or the line end starts a comment; `#` written immediately before a
  structure disables it).
- Meaning: **data grammar** (comment and disable are structural forms).
- Status: **today's parse kept until the author's review.**

### NS-05 — a disabled group against a comment

- A: `#(a b)` — tree: kept, `hash_glued_group` (`frame head="#" body=structure fields=2`).
- B: `# (a b)` — a comment; tree B: derived, no fields.
- Rule: html/LMX_grammar.en.md#comments, "2.7 Comments and disabled source" (as NS-04).
- Meaning: **data grammar**.
- Status: **today's parse kept until the author's review.**

### NS-06 — adjacent ordinary strings with and without a space

- A: `x: "a" "b"` — tree: kept, `quotes_adjacent_separate` (two atoms in the Frame `x`).
- B: `x: "a""b"` — refused: a closing ordinary quote must be followed by a field boundary (html/LMX_grammar.en.md#c-strings, "1.4.1 Ordinary quotes"). Tree B: derived
  (a refusal; the diagnostic is not recorded).
- Rule: html/LMX_grammar.en.md#c-strings, "1.4.1 Ordinary quotes" (adjacent ordinary string literals are separated by a space; a closing quote is followed by a field
  boundary).
- Meaning: **language** (ordinary string literals follow the C profile).
- Status: **today's parse kept until the author's review.** Families `spacing_string_*` (marked NS-06).

### NS-07 — an index after a name, with and without a space

- A: `x: a[i]` — tree: the glued square is glued to its head: the Structure named `a[` with the body `i` (the author's rule of 7220d6611).
  ```
  structure fields=1
    frame head="x" body=structure fields=1
      frame head="a[" body=structure fields=1
        atom "i"
  ```
- B: `x: a [i]` — tree: the atom `a` and a free `[`, a Square of its own (the spaced form).
  ```
  structure fields=1
    frame head="x" body=structure fields=2
      atom "a"
      Square structure fields=1
        atom "i"
  ```
- Rule: the author's rule of 7220d6611: `[` behaves like `@` everywhere; a `[` glued after a name is glued to its head (`arr[`), a spaced `[` is free.
- Meaning: **language** (the author's special place, 8 Dec: kept, not split).
- Status: **the author's special place (8 Dec).** The families `spacing_index_*` split by the rule: `spacing_index_1` (`x: a [i]`) keeps the free `[`; `spacing_index_2` (`x: a[ i ]`) and `t233_e06_index_name` (`x: a[i]`) give the head `a[` — today's parse; in the indexing role the gap is diagnosed by the analysis (11 December 2026) and the rule of 12 December states the index written glued. The printed form of the head is to be checked against Sonnet's set run.

### NS-08 — a decimal against a number and a dot

- A: `x: 1.2` — tree: kept, `depth_kept_number_dot_digit` (`atom "1.2"`).
- B: `x: 1 .2` — tree: derived, two atoms `1` and `.2` in the Frame `x` (html/LMX_grammar.en.md#numbers, "1.3 Numbers": `.5` is a decimal form; whitespace
  separates neighbouring numeric fields).
- Rule: html/LMX_grammar.en.md#numbers, "1.3 Numbers".
- Meaning: **language** (number spelling, C99 profile).
- Status: **today's parse kept until the author's review.**

### NS-09 — a trailing decimal point against a number and a dot

- A: `x: 1.` — tree: derived, atom `1.` (html/LMX_grammar.en.md#numbers, "1.3 Numbers" lists `1.` among the decimal forms).
- B: `x: 1 .` — tree: derived, atoms `1` and `.`. Nearest recorded shape: `depth_kept_dot_with_spaces` (`x: a . b`
  gives the atom `.`).
- Rule: html/LMX_grammar.en.md#numbers, "1.3 Numbers" (decimal forms) and html/LMX_grammar.en.md#operation-depth, "5.6 The depth modifier". The author also defines the service bases `up.`, `sys.` and `math.`; they are not a general dotted path.
- Meaning: **language** (number spelling).
- Status: **today's parse kept until the author's review.**

### NS-10 — a C-surface chain against a spaced dot

- A: `x: c.a.b.c` — tree: kept, `depth_kept_c_surface_chain` (`atom "c.a.b.c"`).
- B: `x: c . a` — tree: derived, atoms `c`, `.` and `a` (whitespace ends the token; nearest recorded shape:
  `depth_kept_dot_with_spaces`).
- Rule: html/LMX_grammar.en.md#foreign, "7.3 Dots inside a word" (a compact token beginning with `c.` continues to an LMX boundary; whitespace ends the token).
- Meaning: **language** (the C gateway is a profile boundary).
- Status: **today's parse kept until the author's review.**

### NS-11 — the dot modifier, glued against spaced

- A: `x: .(a)` — tree: derived. The Frame `x` has one field, a Frame headed by `.` with one field `a`, the shape of
  `depth_kept_explicit_after_number`.
- B: `x: . (a)` — tree: derived. The Frame `x` has two fields: the atom `.`, then a Structure with one field `a`
  (`paren_sole_unwraps` keeps a group as a Structure).
- Rule: html/LMX_grammar.en.md#operation-depth, "5.6 The depth modifier" (the modifier is the immediate pair `.(`); html/LMX_grammar.en.md#levels, "2.4 One tree, two vertical notations" (in the ordinary lexical mode the leading zone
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
- Rule: html/LMX_semantics.en.md#assignment-inside-expression, "6.1 Expression grouping and demand" (the precedence table: the Postfix family, with calls, indexing and field access, is above the Prefix family). Whether the spaced separator changes
  the chain is open.
- Meaning: **language** (field access is a language form).
- Status: **today's parse kept until the author's review.**

### NS-14 — a square after a closing bracket, glued against spaced

- A: `f(a)[i]`, B: `f(a) [i]` — one tree: the Frame `f`, then a free `[` with `i`. So are `m[i][j]` and `m[i] [j]`
  (`m[` with `i`, then a free `[` with `j`; record `t233_e11_two_indexes`), and `{a}[1]` and `{a} [1]`.
  ```
  structure fields=2
    frame head="f" body=structure fields=1
      atom "a"
    Square structure fields=1
      atom "i"
  ```
- The author, 8 Dec (`LMX_blog/2026-12-08-square-meaning-at-compile.md`): the words «тут пробел невозмможен» spoke of
  the translator and a context that wants an index, not of the graph: no `][` or `)[` stands in the graph (4e8e837ed).
- Rule: html/LMX_grammar.en.md#bounded, "2.5 Boundaries inside parentheses and square brackets".
- Meaning: **language** (the translator reads such a square as an index where it wants one).
- Status: **no difference; decided by the author (8 Dec).** Checked by `ParserSetCheck` — superseded in the indexing role by the clarification of 11 December 2026 (the gap is diagnosed) and by the rule of 12 December.

### NS-15 — a level dot at column 0 against a dot after indentation

- A: `x:` then the line `. a` (the dot at column 0)
  ```
  structure fields=1
    frame head="x" body=structure fields=1
      atom "a"
  ```
  Tree A: derived; the dot is a level marker (family `spacing3_dotlevel`).
- B: `x:` then the line `    . a` (the dot after four spaces)
  ```
  structure fields=1
    frame head="x" body=structure fields=2
      atom "."
      atom "a"
  ```
  Tree B: derived; the dot after indentation is an ordinary atom.
- C: `y:` then the line `    .b` (the dot after four spaces, the name glued to it)
  ```
  structure fields=1
    frame head="y" body=structure fields=2
      atom "."
      atom "b"
  ```
  Tree C: derived; the dot is the atom `.`, and the name after it is its own atom (record 363, `depth_short_after_indent_refused`, has the same reading in a longer block).
- Rule: html/LMX_grammar.en.md#levels, "2.4 One tree, two vertical notations" (a dot after indentation spaces or tabs is an ordinary atom) and html/LMX_grammar.en.md#levels, "2.4 One tree, two vertical notations" (dots in the canonical leading zone give levels).
- Meaning: **data grammar** (levels are structure).
- Status: **today's parse kept until the author's review.**

### NS-16 — a dotted word against a spaced dot

- A: `x: a.b` — tree: derived, one atom `a.b` (families `spacing3_dotword`, `spacing3_dotchain`).
- B: `x: a . b` — tree: kept, `depth_kept_dot_with_spaces` (atoms `a`, `.`, `b`).
- Rule: html/LMX_grammar.en.md#identifiers, "1.2 Names" (the bare name is whatever the data grammar does not use for its own structure) and html/LMX_grammar.en.md#separators, "2.3 Fields, segments and missing positions" (horizontal whitespace separates fields).
- Meaning: **data grammar** (the space makes separate fields).
- Status: **today's parse kept until the author's review.**

### NS-17 — a sign after a dot, with and without spaces around the sign

- A: `a .+ b` — tree: `structure fields=4`, atoms `a`, `.`, `+`, `b`.
  ```
  structure fields=4
    atom "a"
    atom "."
    atom "+"
    atom "b"
  ```
- B: `a . + b` — the same four atoms (family `spacing4_dotsign`: four variants `a .+ b`, `a . + b`, `a  .+  b`, `a .+b`).
- Rule: `scan_registry_compact_atom_piece` (`scan.lm2`) reads the dot as the atom `.` (only `.:` joins it) and the sign as its own atom; html/LMX_grammar.en.md#separators, "2.3 Fields, segments and missing positions" (horizontal whitespace separates fields) means the spaces change no token.
- Meaning: **data grammar**; the depth meaning of the short form `.+` is compile-time semantics (Opus, 8 Dec).
- Status: **derived; the spacing changes no token.**

### NS-18 — the depth modifier after a name, glued against spaced

- A: `x: a.(1)` — tree: the depth field is a Frame headed by `.`, a field of its own.
  ```
  structure fields=1
    frame head="x" body=structure fields=2
      atom "a"
      frame head="." body=structure fields=1
        atom "1"
  ```
- B: `x: a .(1)` — the same tree (family `spacing4_dotdepth`: three variants, the third `x: a .(  1)`).
- Rule: html/LMX_grammar.en.md#operation-depth, "5.6 The depth modifier" (an immediate `.(` is recognized first as an operator or function modifier) and html/LMX_grammar.en.md#operation-depth, "5.6 The depth modifier" (the modifier is a field of its own and attaches to nothing).
- Meaning: **data grammar**.
- Status: **derived.**

### NS-19 — a quoted token glued to a word or to a dot, against a quoted token after a space

- A: `x: a.`op`` (record 352, `depth_joined_operator_refused`) — refused: code 18, «missing separator before quoted token», at the backtick (1:6). Kept until the author's review (Opus, 8 Dec).
- A′: `x: a`op`` — the same refusal without the dot, at 1:5. No record yet.
- B: `x: a `op`` — two fields, `a` and the exact name `` `op` ``; the space is the separator (html/LMX_grammar.en.md#separators, "2.3 Fields, segments and missing positions").
- Rule: the head loop of the reference P0 (`dev/l2src_sandbox/p0_parser.lm2`, the check for a quoted token inside a head) reports the missing separator at the start of the quoted token; the dot is no separator.
- Meaning: **data grammar** (a quoted token glued to a word is a structure the data grammar cannot read).
- Status: **refused, kept until the author's review.**

## Families that touch these entries

The spacing families are records in `tests/parser/current/expectations.json` with the history «added by Opus, 8 Dec, spacing families» or «added by Haiku, 8 Dec, spacing families». Each family has one canonical record, and every variant carries that record's tree as its expectation. The canonical trees are the recorded trees of the named records, copied as they stand, with one exception: `t233_e06_index_name`, whose tree follows the square rule (commit ce68e6434); its family copies are updated to it. The parser-set check (`ParserSetCheck`) reads `lmx-dev/kernel-draft/tests/parser-set-reference.txt`, which Sonnet's `parser_set_samples.py` builds from `expectations.json`; Sonnet reported that the first 29 spacing records pass there (559 cases, 8 Dec). The growth families (`spacing2_*`, 103 sources in 28 families, commit 46d9150ab) wait for that regeneration. A variant whose expectation depends on an open entry carries the field `catalogue` with that identifier.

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
| dotsign | 4 | `spacing4_dotsign_1` | NS-17 |
| dotdepth | 3 | `spacing4_dotdepth_1` | NS-18 |
| paths | 4 | `spacing4_paths_1` | — |
| at word | 7 | `spacing5_at_1` | NS-22 to NS-25 |
| square glued | 11 | `spacing5_sq_1` | NS-26 to NS-32 |
| path stream | 8 | `spacing5_path_1` | NS-33 to NS-36 |
| conditional | 6 | `spacing5_cond_1` | NS-37 to NS-39 |
| sign atoms | 7 | `spacing5_sign_1` | NS-40 to NS-44 |

Which family variants fail today was not run. The marks show which catalogue question a failure would belong to.

## The author's review so far (8 Dec)

The author's words, verbatim:

> Я пока вижу одно  особое местао: "@type" не разделить потому что "@  type"  значит другое.  "myBool ? 1 : 2" кажется спокойно разбирается по тому же принципу что срез

> Семантический анализ может спокойно склеить @struct / field / field2 и взять адрес у field2

> [N] это разновидность типа [] . Поэтому головы (name) типа "arr[" в дополнению к "[" все же нужны в графе

> " [] " повторяют поведение "@" везде, их таки надо склеивать с головами и прямо так и вносить в граф "arr["

> "@" нет никакого резона вообще выделять, у нас же в парсере для атомов разрешены все символы которые не запрещены!

`@` is no longer a special place (the author, 8 Dec, above): it is a word character, so `@x` is one word and `@ x` is two words.

Under these words:

### NS-20 — `@type` against `@  type`

- A: `x: @type` — one atom `@type`: the prefix `@` glued to its name is one token.
  ```
  structure fields=1
    frame head="x" body=structure fields=1
      atom "@type"
  ```
- B: `x: @  type` — two atoms `@` and `type`; the author: «"@  type" значит другое». `@` is a plain word character (8 Dec); the author's words are in «The author's review so far (8 Dec)» above.
  ```
  structure fields=1
    frame head="x" body=structure fields=2
      atom "@"
      atom "type"
  ```
- Rule: the author's review of 8 Dec (above).
- Meaning: **data grammar** for the spelling; what `@` means is semantics.
- Status: **superseded (8 Dec): `@` is a word character; the trees stay (`@type` one word, `@  type` two words).** Under the rule of 12 December the spaced `@` is not a spelling of the glued form: as a prefix and as address-taking `@` stands glued.

### NS-21 — `@struct\field\field2` as a path with the prefix

- A: `x: @struct\field\field2` — the atoms `@struct`, `\`, `field`, `\`, `field2`; the semantic analysis may glue them as one path and take the address of `field2` (the author, 8 Dec, above).
  ```
  structure fields=1
    frame head="x" body=structure fields=5
      atom "@struct"
      atom "\"
      atom "field"
      atom "\"
      atom "field2"
  ```
- Rule: html/LMX_grammar.en.md#field-paths-and-updates, "6.1 Path steps" (the backslash is an ordinary sign and a path is a stream of atoms; a75de42f3).
- Meaning: **data grammar** (the stream of atoms); **semantics** (the address of `field2`).
- Status: **derived.**

- NS-07 (an index after a name): the author's special place, kept (7220d6611): `a[i]` is the Structure `a[` with the body `i`, and `a [i]` is the atom `a` and a free `[`.
- NS-14 and the chained squares: no difference (the author, 8 Dec, 4e8e837ed): after `)` or `]` a square is a free `[`, with or without a space; the translator decides the index.

### Conditional cases: not special

The author's words above: the conditional reads by the same principle as a slice. Each case below is marked «not special: semantics reads it like a slice» (html/LMX_grammar.en.md#conditional-slice-grammar, "3.5 The ? and : form"):

- `spaced: a ? b : c` (record 269): not special: semantics reads it like a slice.
- `bounded: a?(f:x):(g:y)` (record 269): the group (f:x) directly before the colon is the head of a Frame whose body is (g:y); not special: semantics reads it like a slice (html/LMX_grammar.en.md#paths, "4.1 The head before the colon" and html/LMX_grammar.en.md#conditional-slice-grammar, "3.5 The ? and : form").
- `tight: a?b:c` (record 269): the colon directly after the name `b` makes a Frame head, so `b` is a Frame with the body `c`; not special: semantics reads it like a slice.
- `return: a ? b`, `return: a ? : b`, `return: a ? b :` (records 270 to 272): not special: semantics reads it like a slice.
- `r: flag ? values[2:6]`, `r: flag ? values[alt ? 1] : values[2]`, `r: values[flag ? 1 : : 6]`, `r: values[flag ? 1 :: 2]` (records 276 to 279): not special: semantics reads it like a slice.
- `conditional: values[flag ? 1 : 2 : 6]` over several lines (record 280) and `r: (flag ? 1 : 2)` over several lines (record 282): not special: semantics reads it like a slice.
- `y: a ? (b) : c`, `y: a ? (b c) : d`, `y: a ? ((b)) : c` (records 332 to 334): not special: semantics reads it like a slice.

## New no-space cases of 8 Dec (the rules of the day)

The rules applied here: `@` is a word character (the author, 8 Dec); a square glued after a word is the head `word[` (7220d6611);
a path is a stream of atoms and its last step before a colon heads the Frame (6.1, a75de42f3); a conditional has no pairing, a
spaced colon is an atom, and a colon directly after a name heads a Frame (html/LMX_grammar.en.md#conditional-slice-grammar, "3.5 The ? and : form", f57f91719); a sign is its own atom
(html/LMX_grammar.en.md#identifiers, "1.2 Names"). Squares after `]` or `)` make no difference (NS-14).

### NS-22 — `@x` against `@ x`

- A: `x: @x` — one atom `@x` in the body of x.
- B: `x: @ x` — two atoms `@` and `x`.
- Rule: `@` is a word character, so `@x` is one word and `@ x` is two (the author, 8 Dec) — under the rule of 12 December the spaced `@` is not a spelling of the glued form: as a prefix and as address-taking `@` stands glued, and `f(@ struct)` passes two arguments, or more, where `f(@struct)` passes one.
- Meaning: **data grammar**.
- Status: **derived (8 Dec).**

### NS-23 — `@@x` and `x@y` (the `@` inside a word)

- A: `x: @@x` — one atom `@@x`.
- B: `x: x@y` — one atom `x@y`.
- Rule: `@` is a word character; a word takes every character that is not forbidden (the author, 8 Dec).
- Meaning: **data grammar**.
- Status: **derived (8 Dec).**

### NS-24 — the prefix heads `@(2)int: p` and `@[]int: a`

- A: `@(2)int: p` — the head `@(2)int` printed as its text, with the body `p`.
- B: `@[]int: a` — the head `@[]int` printed as its text, with the body `a`.
- Rule: a prefix composite head keeps its text (as `[]@int` and `[5]T` in 285 and 295); `@` is a word character.
- Meaning: **data grammar**.
- Status: **derived (8 Dec).**

### NS-25 — `a\@b`

- A: `a\@b` — the atoms `a`, `\` and `@b`; the last step is one word.
- Rule: a path is a stream of atoms (6.1); `@b` is one word (8 Dec).
- Meaning: **data grammar**.
- Status: **derived (8 Dec).**

### NS-26 — `arr[i]` against `@arr[i]`

- A: `x: arr[i]` — the head `arr[` with the body `i`.
- B: `x: @arr[i]` — the head `@arr[` with the body `i`: the `@` belongs to the word.
- Rule: a square glued after a word is the head `word[` (7220d6611); `@arr` is one word.
- Meaning: **language** (the index reading is semantic; kept).
- Status: **derived (8 Dec).**

### NS-27 — `arr[i]: x` (a square followed by a colon)

- A: `arr[i]: x` — a Frame whose head is the text `arr[i]` and whose body is `x`.
- Rule: a square glued after a word and followed by a colon is a head, as `a[1]@: p x` (257) (html/LMX_grammar.en.md#paths, "4.1 The head before the colon").
- Meaning: **data grammar**.
- Status: **derived (8 Dec).**

### NS-28 — `a[i]\b` (a square followed by a path step)

- A: `x: a[i]\b` — the head `a[` with the body `i`, then the atoms `\` and `b`.
- Rule: a square glued after a word is its head (7220d6611); the backslash is an ordinary sign (6.1).
- Meaning: **data grammar**.
- Status: **derived (8 Dec).**

### NS-29 — `a\[i]b` against `a\ [i] b`

- A: `x: a\[i]b` — the atoms `a` and `\`, the square `[i]` as the prefix of `b` (a Square structure), and the atom `b`.
- B: `x: a\ [i] b` — the same four fields: a spaced square after a sign is free. The space after `\` stays allowed: the path transitions are kept as a structure, not an atom (the author, 12 December 2026).
- Rule: a square glued before a word stays with the word as a composite-head prefix (7220d6611).
- Meaning: **data grammar**.
- Status: **derived (8 Dec).**

### NS-30 — `#a[i] y`

- A: `#a[i] y` — the head `#a[` with the body `i`, then the atom `y`: two fields at the root.
- Rule: `#` glued to a name is part of the word, as `#Draft` (564); the square glued after the word is its head.
- Meaning: **data grammar**.
- Status: **derived (8 Dec).**

### NS-31 — `[3]int: x` against `[3] int: x`

- A: `[3]int: x` — the head `[3]int` with the body `x`.
- B: `[3] int: x` — a free square `[3]`, then the Frame `int` with the body `x`: two fields at the root. Under the rule of 12 December the parts of a TYPE form stand glued; the gap is missing glue.
- Rule: a prefix square glued before its name is part of the head; the spaced square is free (html/LMX_grammar.en.md#paths, "4.1 The head before the colon", 7220d6611).
- Meaning: **data grammar**.
- Status: **derived (8 Dec).**

### NS-32 — nested `a[b[c]]`

- A: `x: a[b[c]]` — the head `a[` whose body is the head `b[` with the body `c`.
- Rule: a square glued after a word is its head at every level (7220d6611).
- Meaning: **data grammar**.
- Status: **derived (8 Dec).**

### NS-33 — `a\b` against `a \ b` (a path in a body)

- A: `x: a\b`; B: `x: a \ b` — the same three atoms.
- Rule: a path is a stream of atoms; spaces around the backslash make no difference (6.1).
- Meaning: **data grammar**.
- Status: **derived (8 Dec).**

### NS-34 — a path in a call

- A: `f(a\b)`; B: `f(a \ b)` — the Frame `f` with the body of three atoms.
- Rule: a path is a stream of atoms inside any bounded form (6.1).
- Meaning: **data grammar**.
- Status: **derived (8 Dec).**

### NS-35 — a path before a colon

- A: `a\b: x`; B: `a \ b: x` — the atoms `a` and `\`, then the Frame `b` with the body `x`.
- Rule: the last step before a colon heads the Frame (6.1).
- Meaning: **data grammar**.
- Status: **derived (8 Dec).**

### NS-36 — a path with an exact name

- A: a\`x y`; B: a \ `x y` — the atoms `a`, `\` and the exact name `` `x y` `` (one atom).
- Rule: an exact name is one atom; spaces around the backslash make no difference (6.1).
- Meaning: **data grammar**.
- Status: **derived (8 Dec).**

### NS-37 — conditionals: `a?b:c`, `a ? b: c` against `a ?b :c`

- A: `x: a?b:c` and B: `x: a ? b: c` — the colon directly after the name `b` heads the Frame `b` with the body `c`; three body fields.
- C: `x: a ?b :c` — the spaced colon is the atom `:`; five body fields.
- Rule: html/LMX_grammar.en.md#conditional-slice-grammar, "3.5 The ? and : form" (f57f91719): no pairing; a spaced colon is an atom; a colon after a name heads a Frame.
- Meaning: **language**: not special, semantics reads it like a slice.
- Status: **derived (8 Dec).**

### NS-38 — conditionals inside a square and inside a call

- A: `x: values[a?b:c]` — the head `values[` with the body `a`, `?` and the Frame `b`.
- B: `f(a?b:c)` — the Frame `f` with the same three body fields.
- Rule: as NS-37; the colon after a name heads a Frame in a square and in a call alike.
- Meaning: **language**: not special, semantics reads it like a slice.
- Status: **derived (8 Dec).**

### NS-39 — `x: a ? 1 : 2 : 3`

- A: `x: a ? 1 : 2 : 3` — every colon is an atom: seven body fields.
- Rule: html/LMX_grammar.en.md#conditional-slice-grammar, "3.5 The ? and : form": spaced colons are atoms; the semantic analysis pairs them.
- Meaning: **language**: not special, semantics reads it like a slice.
- Status: **derived (8 Dec).**

### NS-40 — `1 +2`

- A: `1 +2` — the atoms `1`, `+` and `2`; no unary atom is formed.
- Rule: a sign is its own atom and a leading sign is an operator atom; spaces only separate fields (html/LMX_grammar.en.md#separators, "2.3 Fields, segments and missing positions"). The author cancelled the formatting idea for unary operators (8 Dec).
- Meaning: **data grammar**.
- Status: **derived (8 Dec).**

### NS-41 — `- x` against `-x`

- A: `- x` — the atoms `-` and `x`.
- B: `-x` — the same two atoms.
- Rule: a leading sign is an operator atom; the space changes nothing.
- Meaning: **data grammar**.
- Status: **derived (8 Dec).**

### NS-42 — `!a`

- A: `!a` — the atoms `!` and `a`.
- Rule: `!` is a sign atom of its own.
- Meaning: **data grammar**.
- Status: **derived (8 Dec).**

### NS-43 — `i--` against `i --`

- A: `i--` — the atoms `i` and `--`.
- B: `i --` — the same two atoms.
- Rule: the double minus is one token; the space changes nothing.
- Meaning: **data grammar**.
- Status: **derived (8 Dec).**

### NS-44 — `a--b`

- A: `a--b` — the atoms `a`, `--` and `b`.
- Rule: the double minus is one token between two words.
- Meaning: **data grammar**.
- Status: **derived (8 Dec).**

### NS-45 — a `#` before a closing parenthesis against a comment in a Mix

- A: `x: a {#)} b` — refused, code 6 at the `#` (kept: `mark_comment_ends_at_brace`; in a call, `x: f(a {#)} b)`,
  `mark_comment_in_call`).
- B: `x: a {# )} b` — the `#` followed by a space starts a comment inside the Mix: the atom `a`, a Mix with no fields and
  the atom `b` (kept: `mark_comment_spaced_at_brace`, `mark_comment_spaced_in_call`).
- Rule: html/LMX_grammar.en.md#comments, "2.7 Comments and disabled source" (a `#` followed by a space starts a comment;
  written immediately before a structure it disables it; `)` starts no structure).
- Meaning: **data grammar**.
- Status: **today's parse kept until the author's review.**

### NS-46 — `.5` at the start of a line against `. 5`

- A: `x:` then the line `.5` (the dot glued to the digit)
  ```
  structure fields=2
    frame head="x" body=structure fields=0
    atom "0.5"
  ```
  Tree A: derived; the number 0.5 at level 0, after the empty Frame (record `dot_five_line_start`).
- B: `x:` then the line `. 5` (a space after the dot)
  ```
  structure fields=1
    frame head="x" body=structure fields=1
      atom "5"
  ```
  Tree B: derived; the dot is a level dot and `5` is a number at level 1 (record `dot_five_spaced_level`). The same level
  with the number .5 is written `..5` (record `dot_five_level_one`).
- Rule: html/LMX_grammar.en.md#numbers, "1.3 Numbers" (the ordinary decimals `1.5`, `.5` and `1.`) and
  html/LMX_grammar.en.md#levels, "2.4 One tree, two vertical notations": a dot directly before a digit starts a number
  wherever it stands, and the leading zone of dots stops before it, as it stops before `.(`.
- Meaning: **data grammar** (the dot is a level or a number) and **language** (number spelling).
- Status: **decided (the author, 9 Dec: «".5" это 0.5», «".5" это для парсера потому что число»).**

### NS-47 — a Mix mark glued inside a word against marks between spaces

- A: `fo{a}{b}r` — the marks stand directly after a byte of a word and directly before another one, so they are cut out of
  the word: one atom `for`, no field for the marks (kept: `levels_mix_word_two_marks_together`; the same for one mark,
  `fo{# c}r`, `levels_mix_word_mark_comment`).
  ```
  structure fields=1
    atom "for"
  ```
- B: `fo{a} {b}r` — a space after the first mark: it stands among the fields after `fo`, and the second is a mark in front of
  `r` (kept: `levels_mix_word_marks_apart`).
  ```
  structure fields=4
    atom "fo"
    MIX structure fields=1
      atom "a"
    MIX structure fields=1
      atom "b"
    atom "r"
  ```
- Rule: html/LMX_grammar.en.md#mix, "2.8.1 Local source and attachment" (marks belong to the current field sequence) with the author's
  decision of 10 Dec 2026 (LMX_blog/2026-12-10-short-form-ends-at-its-level.md): «`fo{# комментарий}r` — одно слово `for`: Mix вырезается
  из слова и в графе не стоит». The lead's rule for it: a mark is cut only when a byte of a word stands directly before the first `{` and
  one directly after the last `}` of marks that follow one another with no space between.
- Meaning: **data grammar** (Mix is part of any document).
- Status: **decided (the author, 10 Dec).**

## What the check holds

`parser_set_samples.py` writes no reference and fails while records of the set that differ only in spaces read
differently and one of them names no entry here, or a record names an entry that is not here.


## Grammar gaps for the author

### Quoted tokens as heads (Opus, 8 Dec)

- The two sources: `x: "s": 1` and `x: "s"(1)`.
- The former P0 (`graph_trans-prod.exe 0 entry 0 -- p0`, run 8 Dec from its src folder, exit 0 for both) gives the same tree for both sources:
  ```
  structure fields=1
    frame head="x" body=structure fields=1
      frame head=""s"" body=structure fields=1
        atom "1"
  ```
- The new parser's trees for these two sources were not run here (the kernel draft is not built on this machine). The parser set has one record with a quoted head, record 118 (`tests/parser/current/string_mark_not_in_head.lmx`, source `"a{b}": c`), expected `frame head=""a{b}"" body=structure fields=1` with the atom `c`. Its authority is the executor's reading: a quoted token in the position of a name is a head, not a string atom, and it has no marks. By that reading the new parser gives the tree of the former P0 for both sources; no record covers `"s"(1)`.
- The EBNF line (`html/LMX_grammar.en.md`, line 1274): `head_base           ::= bare_identifier | exact_identifier`. No quoted literal is a head base in the author's grammar.
- Today's parse is kept until the author's review.

### Square glued before a word (`[2]field`) (Haiku, 8 Dec)

**Author clarifications, 13 Dec.** A TYPE form `[k]field` has target P0 NAME `[n0]field` and a separate editable
expression field for `k`; the name does not contain the source text of `k`. A named occurrence is now written
`(k)field`, with target NAME `(n0)field` and its own expression field. The `)` must touch the name, while a space
after a preceding `\` is not forbidden. P0 does not choose a semantic role. The 11 December form with the final atom `]field` is the representation
implemented and tested in the older tree, not the target; its receipts and the investigation below remain historical.
The expression is retained even when it is a literal: `[4]char` has P0 NAME `[n0]char` and an expression field `4`;
`[]char` has no count field. Builder may subsequently fold a ready count.
The source adjacency and the admissible space after `\` do not change. See the
[template design](../stage-3-translator/TYPE-TEMPLATE-STRUCTURE.md#type-template-rule) and
[parser work item](../../work_plan.md#parser-apart-from-language-20261208).

- The two sources: `[2]field` (glued) and `[2] field` (spaced). Only the spacing rule of 2.5 separates them.
- 2.5 says that a square region «can stand alone, precede a head or follow another item», and that a square glued to a word «belongs to that word», as `@` does. Its examples show the square after the word (`arr[index]`) and the spaced square after a word (`arr [index]`). None shows a square glued before a word without a colon.
- 6.1, for the path `s\[2]field`: «the square region and the name `field` form one step for the translator; in the graph the square stays glued to `field`, as the prefix of a composite head does (4.2)». The text names no tree for that glued square.
- The EBNF: `head ::= { prefix_form } head_base` (line 1296) takes a `square_prefix` (line 1311), and `common_composed_head` (line 1319) keeps the squares glued to a head. A composed head needs its colon: `colon_frame_body ::= head ":"` (line 1278). Without a colon, `bare_atom_body ::= name` (line 1325) covers a bare name only. So `[2]field` without a colon has no source item in the EBNF.
- Missing: the tree of the glued square in A, whether a Square Structure followed by the atom `field`, one atom, or a head with a prefix. Also the tree of the path step `s\[2]field`. The tree of B is derived by analogy with 2.5's `arr [index]`: a Square Structure with the atom `2`, then the atom `field`. No run has confirmed it, and it is not run here.
- Today's parse is kept until the author's review.

### Attached round group after `@` (`@(P)Model`) (Haiku, 8 Dec)

- The source: `@(P)Model: pointer` (4.2), and the same head without its colon, `@(P)Model`.
- 4.2: «An attached round group can follow an `@` or `[]` prefix. It is retained with that prefix», with the example `@(P)Model: pointer`, and «The contents follow the same rules as an ordinary group and can include expressions and nested forms». 4.1 and 2.5: a bounded group can be the complete head before a colon, as in `(Model): p`, and «the group is retained as the complete head».
- The EBNF: `attached_at_prefix ::= "@" bounded_structure` (line 1314) and `head ::= { prefix_form } head_base` (line 1296). The comments at lines 1315–1317 say that prefixes and their attached groups are retained as written and that a bounded head retains its complete group.
- Missing: the dump of the head `@(P)Model` with its retained group. The text does not say whether the head is written as one string (`frame head="@(P)Model"`) or whether the group becomes a field of the Frame. 4.2 shows the head with its body and gives no dump. Also missing: the colon-free form `@(P)Model`, which no source item of the EBNF covers (`bare_atom_body ::= name`, line 1325).
- The same gap covers `[](2)@(3): data` in 4.2: two groups, and no dump is given.
- Today's parse is kept until the author's review.

### Block text as the right operand on the line before (`s :=`) (Haiku, 9 Dec)

- The source, with the block text on the lines after the assignment:
  ```
  s :=
  ===
  text
  ===
  ```
- A line break adds no boundary (2.3, 3384434c3; the line rule of 9a72e0851 is withdrawn): the line `s :=` and the block text are one sequence of fields, `s`, `:=` and the text. The text is the right operand of `:=`: the grouping of expressions, not the parser, decides what an operator takes, and a block text has no level of its own (1.4.3), so it stands next to `:=` as any field would.
- The former P0 reads the same: `:=` at the end of a line is a short form, and the block becomes its body, so the operand is the block.
- The draft has no block texts, so nothing is blocked by this case.
- The gap is closed by the grammar; no author decision is waiting on it.

### NS-48 — a name glued to the closer of a square against the name after a space

- A: `x: a\[i]b` — the `b` stands directly after the `]`, so it is the square's terminal
  `]b` (kept: `spacing5_sq_6`).
  ```
  structure fields=1
    frame head="x" body=structure fields=3
      atom "a"
      atom "\"
      Square structure fields=2
        atom "i"
        atom "]b"
  ```
- B: `x: a\ [i] b` — the `b` stands after a space: it is a field of its own after the square
  (kept: `spacing5_sq_7`).
  ```
  structure fields=1
    frame head="x" body=structure fields=4
      atom "a"
      atom "\"
      Square structure fields=1
        atom "i"
      atom "b"
  ```
- Historical representation recorded on 11 December: the atom `]field` preserved the name's attachment to the
  closer; the name written apart from the square was not part of it. The 13 December target above preserves this
  source distinction in the whole system NAME and expression fields, not by requiring that final atom. The same
  source difference distinguishes `[]@` from `[] @` and `[N]T` from `[N] T`.
