# S3A-EXPECTATIONS — every reference line the classifier change touches (12 December 2026)

Written from the files, before the classifier exists and before any run of it. The reference files are those the
driver compares (the FIXTURES of `check_kernel_draft.py`); every line below carries file:line in today's
reference, was — becomes, and the rule. The commit of this file is the proof of the time.

## static-reference.txt — three lines change

| file:line | was | becomes | the rule |
| --- | --- | --- | --- |
| static-reference.txt:5945 | `  sk1<?>` | `  sk1<[n0]int>` | the counter `[a + 1]` is a word (a variable) — list 3, the template; К52 item 4: the enumeration prints the template name without substitution |
| static-reference.txt:5989 | `  sk5<?>` | `  refused E20 1 21` | the counter `1.5 * 2` folds to a static value of a floating type — list 2, refused before any Structure; К52 item 3; the slot as the file's other declaration-position E20s (checked against sk16 `[1.5]int` and sk14 `[-1]int`) |
| static-reference.txt:6119 | `  sk7<?>` | `  sk7<[n0]int>` | the counter `[two\go(1 2)]` is a call — list 3, the template; the same К52 item 4 |

Byte-identical BY NAME — the sixteen computed-axis rows (the defined-integer folds go today-path, list 1):
s8_product :5286 (`sq<[6]int>`), s8_sizeof :5330, s8_priority_and_group :5374, s8_priority_without_group
:5418, s8_two_axes :5462, s8_second_axis :5506, s8_shift_and_or :5550, s8_unsigned :5594, s8_longlong :5638,
s8_comparison :5682, s8_negation :5726, s8_nested_groups :5770, s8_pointer_array :5814 (`sa2<[4]@int>` — the
written form keeps `[2 * 2]`), s8_zero_extent :5858 (`s0<[0]int>`), s8_priority_of_a_sign_is_an_extent :7305,
s8_zero_by_difference :7218. And: the E18 rows — s8_division_by_zero :6787, s8_shift_by_the_width :6830,
s8_overflow :6873, s8_second_axis_is_refused :6916, s8_group_of_an_undefined :6959 (refused at the build
before any Structure — the verdict and slot as today); the E20 rows — s8_negative_extent :7002,
s8_negative_literal_extent :7045 (`[-1]` → −1, a defined integer, list 1), s8_negative_second_axis :7088,
s8_floating_extent :7131 (`[1.5]int` — one unsigned token, noninteger — E20 as today); the literal rows —
s8_literal_as_before :5242, s8_zero_extent_is_a_type :7174; the square-form rows —
s8_two_expressions_in_an_axis :5990 (E17), s8_a_slice_in_an_axis :6033 (E21); s8_priority_of_no_sign :7262
(B10). Rule for all: К52 by value — the three lists of the corrected REPORT-S3A §1.7.

## typing-reference.txt — five cases change, the rest byte-identical

| file:line | was | becomes | the rule |
| --- | --- | --- | --- |
| typing-reference.txt:8607 | `  [a + 1]int:<?>` | `  [a + 1]int:<[n0]int>` | the counter is a word — list 3, the template; К52 item 4 (without substitution); the declaration line prints `head:<TYPE>` with the angle brackets (the reference's print form, :5437) |
| typing-reference.txt:8611 | `  z<?>` | — (byte-identical: the declared name inside a listing of a tree declaration prints `<?>` today; the place carries the template TYPE where it is USED, not in the listing of its own name) | the listing form stays |
| typing-reference.txt:8653 | `  [r]int:<?>` | `  [r]int:<[n0]int>` | `r` is an ordinary variable (`double: r 1.5`) — the counter is a word: list 3, the template; К52 item 3's E20 is for a STATIC value of a floating type; whether a counter of a floating TYPE should be refused at compile by its type alone is S3b, recorded as such |
| typing-reference.txt:8656 | `  z<?>` | — (byte-identical: the same listing form) | the listing form stays |
| typing-reference.txt:8701 | `  [n]int:<?>` | `  [n]int:<[n0]int>` | `n` is a `size_t` variable — a word, list 3, the template |
| typing-reference.txt:8704 | `  z<?>` | — (byte-identical: the same listing form) | the listing form stays |

Byte-identical by name: :8605 and :8610 — `list frame [a + 1]int` and the typed head `  (+ a<int> 1<int>)<int>`
(listings of the written source and of the head's own typing — the classifier changes neither); :8703 `list
head n<size_t>`; the refusal rows — :7153 `[1 / 0]int: z` and :7237 `[2147483647 + 1]int: z` (E18 at the
build, list 2 — no Structure, the verdict and slot as today), :8746 `[p]int: z` (`refused E21 1 22 0` — the
square form refuses before the counter is read), :8830 `[q]int: z` (`refused E21 1 22 0`, the same),
:8872 `[int]int: z` (E15); the refuse_extent_* rows — E18 :7113/:7155/:7197/:7239, E21 :8706/:8748/:8790,
E15 :8832 (the refusals stay at typing on the fields, the slots are the declaration slots).

## expression-reference.txt — no line changes

:3350–3356 (`[a + 1]int: z`: `  [a + 1]int:` :3352, `list frame [a + 1]int` :3355, `  z` :3356) — the
expression enumeration carries no types, so the classifier's new type prints nowhere; byte-identical.
:3705 (`[a b]int: z`, E17) and :3750 (`[nothere + 1]int: z`, the word refuses at binding before any type) —
byte-identical. The rule: the expression reference prints no TYPE, so the template name cannot appear in it.

## binding-reference.txt — no line changes

The word-counter declaration cases :1056 (`[k]int: z`), :1064 (`[kk]int: z`), :1070 (`[z]int: z`), :1108 and
:1117 (`[k]int: arr`) — the binding verdicts (the declaration binds, the counter's word binds as a word) are
untouched by the classifier; byte-identical. The `[k]f` occurrence cases (path_occurrence_word and the rest)
— the occurrence square is no declaration head; byte-identical. The rule: the classifier changes the TYPE a
declaration receives, not what Binding binds.

## forms-reference.txt, header-p0-expected.txt, lexer-reference.txt, parser-set-reference.txt,
parser-stream-reference.txt, parser-output-reference.txt, printer-sources.txt, lower-reference.txt,
lower-run-reference.txt, translation-* — no line changes

No declaration head with an expression counter exists in any of them (the sweep: every `]T:`-form head, every
`@(n)`/`[](n)`-form head, every counter that is not one number). The `<?>` lines of forms and header-p0 are
unknown-type contexts the classifier does not reach (no declaration head under them). lower-reference.txt:937
`p[a + 1] := 2` is an index square on a variable, not a declaration head — byte-identical. parser-set keeps
:2528/:2612/:2786/:6330 and the old `[](2)@(3)` OVERRIDE byte-identically. The rule: the classifier runs at
the type construction of declarations; these references hold none.

## The new cases appended (each with the expected record lines, written from §1.2–1.4 before the run)

The typing enumeration's declaration line prints the written spelling, then the type; the place line prints
the place and its type. For a template the type is the template name without substitution (К52 item 4).

| source | the declaration line | the place line | the template (the fields in the written order) |
| --- | --- | --- | --- |
| `[n]int: v` | `  [n]int:[n0]int` | `  v<[n0]int>` | `[n0]int` — 1 field `n` |
| `[n]@int: v` | `  [n]@int:[n0]@int` | `  v<[n0]@int>` | `[n0]@int` — 1 field `n` |
| `[n]@(N)T: v` | `  [n]@(N)T:[n0]@(n1)T` | `  v<[n0]@(n1)T>` | `[n0]@(n1)T` — 2 fields `n`, `N` |
| `[n]@[m]T: v` | `  [n]@[m]T:[n0]@[n1]T` | `  v<[n0]@[n1]T>` | `[n0]@[n1]T` — 2 fields `n`, `m` |
| `@(P)[](R)int: v` | `  @(P)[](R)int:@(n0)[](n1)int` | `  v<@(n0)[](n1)int>` | `@(n0)[](n1)int` — 2 fields `P`, `R` |
| `[5][n]T: v` | `  [5][n]T:[5][n0]T` | `  v<[5][n0]T>` | `[5][n0]T` — 1 field `n` (the literal kept) |
| `[](sizes)T: v` | `  [](sizes)T:[](n0)T` | `  v<[](n0)T>` | `[](n0)T` — 1 field `sizes` (the computed rank: the field `rank` carries the marker `expression_size`) |
| `[](n)int: v` | `  [](n)int:[](n0)int` | `  v<[](n0)int>` | `[](n0)int` — 1 field `n`, the same computed rank |
| `[2]@(n)T: v` | `  [2]@(n)T:[2]@(n0)T` | `  v<[2]@(n0)T>` | `[2]@(n0)T` — 1 field `n` (the literal `2` kept, the expression numbered) |
| `[2]@(3)T: v` | the computed form as today | the same as today | no Structure — all counters are literals (the author's criterion); the lines are today's |
| `[](2)@(3)` | the computed form `[][]@@@` as today | — | no Structure (K51 item 9) |

The machine cases of §1.2 (sys\fromLmx → the descriptor check → sys\toLmx) carry the pairs of the table of
REPORT-S3A §1.2 verbatim: `[2]@(n)T` → the name `[2]@(n0)T` and 1 field; `[](2)@(3)` → the type by the
description `[][]@@@`, no Structure; `[2]@(3)T` → no Structure. The identity pair (`[a]@(b)T` and `[c]@(d)T`
— one TYPE, the template `[n0]@(n1)T`) and the family pair (`[n0]int` and `[]int` — different) hold one
record line each in the machine case: `one type` and `different types` respectively, per §1.3.

## The appended typing case of subtask E: the counter boundary

The case `extent_of_a_mixed_word` pins the boundary of the counter rule: a counter with a word is the
template whatever numbers stand in it (`*` a built-in operator, `1.5` a number — the expression holds
records alone, its TYPE is of the floating class, and the counter is still the word `a`).

| source | `list code` (the declaration line) | `list head` | `list frame` |
| --- | --- | --- | --- |
| `[a * 1.5]int: z` | `  [a * 1.5]int:<[n0]int>` | `  (* a<int> 1.5<double>)<double>` | `[a * 1.5]int` + `  z<?>` |

Its pin in `typing_samples.py` is the copy of this row; the reference is regenerated from the pin.

## The four pairs of F1: a counted form and its repeated form are one TYPE

The norm's own sentence, "[](3)int equals [][][]int": each literal counted form and its repeated form
are ONE TYPE (the composition reads from the outermost constructor to the base, by value). The
repeated side was run before any code of F1 (verification-20261212-235300-d0b9471d7e49, the four
texts verbatim). A PLACED declaration prints as one line of `list code` and nothing else; a
`list head` or `list frame` line after it means the declaration stayed a Frame — a difference from
its repeated form, reported, never pinned. Each row holds the counted form and its repeated twin
side by side (the names differ: one level declares a name once). Both lines of a pair carry the
TYPE's spelling on the left too: a declaration whose TYPE the builder knows is PLACED — the record
keeps the TYPE and the declared name, not the written head (the author, 12 December: the type is
computed from type in `{type value}`; the precedents: s8_product prints `sq<[6]int>` for
`[2 * 3]int`, s8_pointer_array prints `sa2<[4]@int>` for `[2 * 2]@int`).

| source | the expected text |
| --- | --- |
| `[](2)int: a` + `[][]int: a2` | `list code` + `  [][]int: a<[][]int>` + `  [][]int: a2<[][]int>` |
| `@(2)int: b` + `@@int: b2` | `list code` + `  @@int: b<@@int>` + `  @@int: b2<@@int>` |
| `[](2)@(3): c` + `[][]@@@: c2` | `list code` + `  [][]@@@: c<[][]@@@>` + `  [][]@@@: c2<[][]@@@>` |
| `[2]@(3)int: d` + `[2]@@@int: d2` | `list code` + `  [2]@@@int: d<[2]@@@int>` + `  [2]@@@int: d2<[2]@@@int>` |

Recorded as out of S3a with no TYPE and no new refusal (the norm names none): a count that is zero,
negative or not an integer; a bare baseless rank `[](2):` with no `@` and no base; a literal array of
sizes (`[]([2 3])Model`); and the baseless computed depth `@(n):` — the norm gives the counted depth
before a base (`@(2)int`) or at the end of an array prefix chain (`[](2)@(3)`, "with an implicit
address base", docs/spec/LMX_semantics.en.md:2911), `@(n)` alone is no TYPE form of its examples
(grammar §30), so the form is not defined by the norm and the draft answers no TYPE and no refusal
(the probe: `@(n): r5` and `@(3): r6` both `<?>`, the declarations stay Frames).

## The six marker cases of F2: the counted forms with a word

Each stays a Frame declaration (S3a builds no Structure yet): the declaration line prints the head
as written and the template name, the place stays `<?>`. The enumeration prints one `list head`
section per SQUARE of a composite head (P3f: each square is a list of its own — an empty square an
empty list, a square with an expression its expression list); an empty square and a group print
nothing, and a head with no square (`@(n)int`: the atom `@`, a group, the base) has no list section
at all. The words are the probe's (`n` size_t, `m` int (Rec's field), `a`, `b` int, `arr` `[4]int` —
an Array in the role of `sizes`); the template names by TYPE-TEMPLATE-STRUCTURE §1. Fields in the
written order.

| source | the expected text |
| --- | --- |
| `[](n)int: v` — template `[](n0)int`, 1 field `n` | `list code` + `  [](n)int:<[](n0)int>` + `list head` + `list frame [](n)int` + `  v<?>` |
| `@(n)int: v` — template `@(n0)int`, 1 field `n`; no square, no list section | `list code` + `  @(n)int:<@(n0)int>` + `list frame @(n)int` + `  v<?>` |
| `[](n)@(m)int: v` — template `[](n0)@(n1)int`, 2 fields `n`, `m` | `list code` + `  [](n)@(m)int:<[](n0)@(n1)int>` + `list head` + `list frame [](n)@(m)int` + `  v<?>` |
| `[n]@(a)int: v` — template `[n0]@(n1)int`, 2 fields `n`, `a`; the square prints `n<size_t>` | `list code` + `  [n]@(a)int:<[n0]@(n1)int>` + `list head` + `  n<size_t>` + `list frame [n]@(a)int` + `  v<?>` |
| `@(a)[](b)int: v` — template `@(n0)[](n1)int`, 2 fields `a`, `b`; both squares empty | `list code` + `  @(a)[](b)int:<@(n0)[](n1)int>` + `list head` + `list frame @(a)[](b)int` + `  v<?>` |
| `[](arr)int: v` — template `[](n0)int`, 1 field `arr` | `list code` + `  [](arr)int:<[](n0)int>` + `list head` + `list frame [](arr)int` + `  v<?>` |
| `[](2)@(n)int: v` — the mixed form: the literal rank and the computed depth; template `[](2)@(n0)int`, 1 field `n` | `list code` + `  [](2)@(n)int:<[](2)@(n0)int>` + `list head` + `list frame [](2)@(n)int` + `  v<?>` |

The mixed form pins the rule whole: every row the template walk makes carries the template — the
pointer helper, both array builders, the two marker branches (`[](2)@(n)int` → `<[](2)@(n0)int>`,
`@(2)[](n)int` → `<@(2)[](n0)int>`, `[](n)@(2)int` → `<[](n0)@(2)int>`, `[2]@(n)int` →
`<[2]@(n0)int>`; the probe verification-20261213-010240-fd354cf50091).

The tie of the counted form is reachable for POINTERS only: `@@@@` and `@(4)` are four and four, and
at equality the counted one wins. There is no tie at the axes — `[](2)` is five characters, `[][]`
is four — so the shorter form, the repeated one, is always the axes' answer at two (`[][]@@@`).

## The machine case and its own probe

The machine case (`tests/s3a_machine.lm2`, the receipt verification-20261213-025550-97d07c56ee29,
21 of 21 entries) carries its own small probe — the words `a`, `b`, `n`, `m`, `arr` it needs, not
the typing probe — and a PAIR IS ONE MODULE: both declarations of a pair stand in the same `run:`
body, because the identity of TYPEs is a fact of one arena and two sources can never be one TYPE.

## The printer entries of F3: the glued spellings

The rows s1/s2 of the marker section are WITHDRAWN: they tested a spelling that is not the form. By
the author's first remark (TYPE-TEMPLATE-STRUCTURE §1.1) a space at that place is not a variant of
writing but the ABSENCE of adjacency, to be diagnosed by the analysis (the slice of adjacency,
S4b); by §2 of the note a separated spelling is neither printed nor read back as the form. The
evidence: the source `[](n) int: v` parses as TWO declarations — the printer prints `[]: n` and
`int: v` (the space ends the head after the group, the counter lost; the receipt
verification-20261213-031002). A counted form is written glued.

The glued spellings round-trip (the note's §2): the canonical text of a glued template form is the
written form itself, and the re-read gives the equal graph.

| source | the printed text |
| --- | --- |
| s1 `[n]int: v` | `[n]int: v` |
| s2 `@(a)[](b)int: v` | `@(a)[](b)int: v` |
| s3 `[5][n]int: v` | `[5][n]int: v` |
| s4 `[](2)@(3): v` | `[][]@@@: v` (placed by the builder's pass of the round trip: the literal counted form is a TYPE by value, a record, and the head is printed as the TYPE) |
| s5 `@@@@int: v` | `@(4)int: v` (the internal name: the tie of pointers, at equality the counted one) |
| s6 `[][][]int: v` | `[](3)int: v` (the internal name: three absent axes, the counted form shorter) |

What the printer case pins for these rows: the ROUND TRIP only (parse → print → re-read → equal
graphs; its counter `square sources printed and read back` grows to 97). The printed text is not
pinned by the case — it has no expected-text lines — the texts above were read once from a probe,
and a difference is a question to the lead, not a pin. The reason of s4: `Builder\arena_root\graph`
is the builder's pass, not a walk only — settle turns a declaration whose head `classify` answers
into a record under the declared name, so a literal counted form (a TYPE by value, F1) prints its
head as the TYPE, while the template forms stay Frames and print as written.

## The mutate-trip entries of (d)

The trip of the stopped S3 branch, ported into the machine case: the counter word renamed to
another word the probe declares (`arr`/`b` — the rows say so; after the bind the replacement needs
no declaration), on the holder of the head whose first slot's name is the counter word, then the
machine's lines asked as in mode 0. The observed order: the rename happens AFTER the builder's pass
and the bind — the attempts to rename before the builder did not run their lines (receipts
verification-20261213-040851 and -040952: no frame found, exit 6) and the walk over the head's parts
before the build faulted (SIGSEGV, receipt verification-20261213-041125). What the trip shows: the
name comes from the FORM (it carries no word — m08 and m09 say the same) and the fields come from
the GRAPH (the renamed slot, not a re-read of the source). The print-and-re-read half of the
stopped branch's trip is the printer corpus's (the rows s1–s4).

| check | the expected line(s) |
| --- | --- |
| t1 the source `[](n)int: v`, the word `n` renamed `arr` after the bind | `name [](n0)int` + `fields 1: arr` (the lines of m08: the renamed graph IS m08's) |
| t2 the source `[n]@(a)int: v`, the word `n` renamed `b` after the bind | `name [n0]@(n1)int` + `fields 2: b, a` |

The c2 inventory (13 December, before the code): the printer spells a TYPE from a descriptor at ONE
place (`Printer\state_value\type`, printer.lm2:537–561, the chain only, never `internal_name`,
which had no users outside types.lm2); the two test helpers spell it the same chain way
(`ExpressionCheck\arena_type_written_used\spelled`, tests/expression.lm2:415–452;
`type_text`, tests/graph_dump.lm2:607+). The census of the corpus and the references finds NO line
whose text would change (every existing form is within three pointers and two absent axes, where
the chain and the internal name agree); s4's `[][]@@@` stays (the repeated form wins at two).
OPEN POINT for S3b: a template TYPE VALUE (the name with the fields substituted) has no input in
S3a — declarations of a template TYPE stay Frames.

## The parser set: the trees of placed declarations

Written before any edit, after the full list 082218 named the three records. The rules in force:
F1 (a literal counted form is a TYPE by value: `@(2)int` = `@@int`, `[](2)int` = `[][]int`), the
ruling of 12 December 21:06 (a declaration whose TYPE the builder knows is PLACED — the tree keeps
the TYPE and the name, not the written head), K51 item 6 (the shortest spelling), K51 item 9
(`[](2)@(3)`: all counters literal — the TYPE by description, one TYPE with `[][]@@@`).

| record | source file | the expected tree |
| --- | --- | --- |
| P1 | 288 `tests/parser/current/prefix_type_literal_count_named.lmx` (`@(2)int: ptr`, `[](2)int: matrix`) | `structure fields=2` + `frame head="@@int" body=structure fields=1` + `atom "ptr"` + `frame head="[][]int" body=structure fields=1` + `atom "matrix"` |
| P2 | 293 `tests/parser/current/prefix_type_reference_arrays.lmx` | ONE line changes from the old override: `frame head="[](2)@(3)" body=structure fields=1` becomes `frame head="[][]@@@" body=structure fields=1` (+ `atom "arr"`); every other line stands — the four calls `u([]@)`, `s([5]@)`, `n([](2)@(3))`, `r([][]@@@)` keep their written squares (calls, not declarations) |
| P3 | 766 `tests/parser/current/spacing5_at_5.lmx` (`@(2)int: p`) | `structure fields=1` + `frame head="@@int" body=structure fields=1` + `atom "p"` |

The lesson for the plan: a slice that changes what the builder places must have parser_set in its
affected set.

## The machine cases of F3: the descriptor, the identity, the names

One case of its own, driver-registered, the shape of `tests/arrays.lm2`; the output format follows the
S4A convention (a header, one section per check, the exact lines). Two rules: the descriptor of a
declaration is asked as typing asks it — the machine calls
`Builder\arena_head_status_template_to_ref_lmx\classify` on the declaration's Frame head (the
declaration is not placed in S3a, K51 item 8) and reads
`Types\arena_type_to_ref_lmx\template_name` and the Structure the descriptor's template slot holds;
the counted-form names are asked of `Types\arena_type_to_ref_lmx\internal_name` directly, never of
the enumeration's `spelled`. The words are the probe's (`n` size_t, `a`, `b` int, `m` int (Rec's
field), `arr` `[4]int`); the bases are `int` — a Structure of the program has no TYPE record in the
draft, and a template head over one answers 0 with the status 0, `<?>`, no refusal.

| check | the exact expected line(s) |
| --- | --- |
| m01 `[2]@(n)int: v` | `name [2]@(n0)int` + `fields 1: n` |
| m02 `[n]int: v` | `name [n0]int` + `fields 1: n` |
| m03 `[n]@int: v` | `name [n0]@int` + `fields 1: n` |
| m04 `[n]@(a)int: v` | `name [n0]@(n1)int` + `fields 2: n, a` |
| m05 `[n]@[b]int: v` | `name [n0]@[n1]int` + `fields 2: n, b` |
| m06 `@(a)[](b)int: v` | `name @(n0)[](n1)int` + `fields 2: a, b` |
| m07 `[5][n]int: v` | `name [5][n0]int` + `fields 1: n` |
| m08 `[](arr)int: v` | `name [](n0)int` + `fields 1: arr` |
| m09 `[](n)int: v` | `name [](n0)int` + `fields 1: n` |
| m10 `[2]@(3)int: v` | `name none` (all counters literal — the TYPE by description) |
| m11 `[](2)@(3): v` | `internal [][]@@@` (no template: the TYPE by description, placed since F1; each run too short for the counted form) |
| p1 `[a]@(b)int: x` + `[n]@(m)int: y` | `one type` (equal templates `[n0]@(n1)int` — one descriptor) |
| p2 `[n]int: x` vs `[]int: y` | `different types` |
| p3 `[](2)int: x` + `[][]int: y` | `one type` (by description, F1) |
| n1 `@@@int: x` | `internal @@@int` |
| n2 `@(3)int: x` | `internal @@@int` (the same TYPE as n1) |
| n3 `@(10)int: x` | `internal @(10)int` |
| n4 `@@@@int: x` | `internal @(4)int` (equal length, fewer parts — the counted one) |
| n5 `[][][]int: x` | `internal [](3)int` |
| n6 `[3][3]int: x` | `internal [3][3]int` (a run of literal sizes has no counted form — another description) |
| g1 the marker axis: the descriptor of `[n]int: v` | `marker [n0]int: product 1 unknown 1` (after the §1.8.3 fix: `read` 0, the marker counted into `missing`, no size axes so the factor stays 1) |
| s1 the printer case, spaced source `[](n) int: v` | `printed: [](n)int: v` |
| s2 the printer case, spaced source `@(a) [](b)int: v` | `printed: @(a)[](b)int: v` |

The canonical text of a form has its parts glued (TYPE-TEMPLATE-STRUCTURE §2 "Печать"); whether the
printer prints so today is what the run tells — if it does not, the printer change is F3's work, not
a row to fit.

**Open points of the machine section.** (1) A template head over a Structure of the program
(`@(a)Rec: v` and the like): the author's sixth remark (`@(n)struct`) stands as the requirement; the
draft has no TYPE record for a Structure of the program, and the further part of types is the
author's design in progress (his words of 12 December, 15:38); nothing of it is started here; such a
head answers 0 with the status 0, `<?>`, no refusal. (2) The rank forms carry the marker in `rank`
with no axes; `Arrays\arena_description_product_unknown\read` refuses them at its shape guard today
(arrays.lm2:15–16) — whether the rank forms are answered too is F3's open point. (3) The parser keeps
`@` as a word slot of its own before a square (`@[a]int` is the atom `@` and the square `[a]int`) or
takes it into the terminal of the square it follows (`[a]@int` is one square with the terminal
`]@int`) — both spell their template right (`@[n0]int`, `[n0]@int`; the F2 probe of the lead,
verification-20261213-003826-6b80f8b8f1cc, prints also `[5]@(a)int` → `<[5]@(n0)int>`,
`[a]@(2)int` → `<[n0]@(2)int>`, `[a]@[b]int` → `<[n0]@[n1]int>`, `@[a]@(b)int` →
`<@[n0]@(n1)int>`, `[5][a]int` → `<[5][n0]int>`).

## When written and the state of the runs

Written from the reference files of the item-2 tree (`wip/helper-s3a` at
`433cd6a0e`) — before the classifier exists and before any run of it. The full list in flight on
`433cd6a0e` is the item-2 baseline: by this table every reference in its receipt must be byte-identical
(the item-2 state changes no reference line — the fields it adds are read by no row yet).
