# Reader list for after the switch (haiku)

Forms that the kernel-3 Reader refuses and that the lead has placed on this list. Nothing here is fixed in the Reader; the
writer tests keep the expected C of each form. Source of the refusals: coder's test `dev/k3-work/coder/kernel-3/tests/pair.lm2`,
which reads each text by `Reader\arena_source_count\read` and `Builder\arena_root\graph` on main 373c0153a, each text in a body.

## Valid forms the Reader must read (top first)

- `[2 * 2][3]int: sm` and `[2 * 2]@int: sa2`: the head of a typed block with squares. The first is "a word glued after a closing
  bracket", the second "an @ glued on both sides". Eighteen cases of Sonnet's `tests/extents.lm2` wait here, with their answers.
- `x :[2 * 3]int` (and `m :[2 3]int`): a local whose TYPE goes on after its squares. The Reader reads the TYPE to the first blank,
  so a blank inside the square ends it (reader.lm2:1308: "a declaration whose TYPE goes on after its squares in another form").
  Sonnet's extents wait for this one.
- `items[index](0)` and `items[index]: 0`: a call with an indexed callee; the short form bounds the body of any head ("The same
  nesting rules apply to every head", html/LMX_grammar.en.md:327). The statement test (`tests/l1_emit_stmt.lm2`) has no check for
  them: they return with the Reader's form (the Reader refuses both today: `READ no unit`).
- `h: a[1](2)` and `h: (a + b)(1)`: "a bracket glued to what is no word" (the lead).

## Refused today, with the Reader's message (coder's list)

- A declaration whose TYPE is not a plain word: `h: f :int() 1`; `h: f :int(a int) 1`; `h: x :int[3] 0`; `h: x :@[2]int 0`;
  `h: x :@[N]Lib\T 0`; `h: y :type(sample) 0`.
- A declaration whose TYPE goes on after its squares in another form: `h: q :[](3)int 0`; `h: x :[n]@(m)T 0`; `h: m :[2 3]int 0`.
- A declaration whose TYPE does not begin with a word: `h: s :"text"`; `h: f :() 1`; `h: f :(a :int, b) a + b`.
- A quoted text glued to what follows it: `h: `a b`\c``; `h: `a``b``.
- A dot that no word holds: `h: a(1).b`.
- A word glued after a closing bracket: `Point :: [2]int`.
- An expression that the rules of the operations refuse: `h: - - a`.

The eighteen further texts in coder's test are meant negatives and are not on this list.

## Seen in the writer tests on the switch

- The dereference target: `\ (f\p) := 3,` is the old spelling (a leading backslash starts from lexical scope); the case is
  `(f\p)@ := 3,` (the postfix `@`), expected `(*(f->p)) = 3;`.
- `return: (cast: (int) (2.5 * 4.0))`: the Reader folds the product during construction (html/LMX_semantics.en.md:179), so the
  writer prints `10.0`. The case uses a double formal (`x * 4.0`); `float_fold` keeps the folded value as a case of its own.
- `@int: item @base[1]`: the value is a cell of a typed block that is no name. The writer dropped it in silence. The case is
  `@int: item := @base[1]`; a check for the refusal of the unnamed cell is to be written (the writer refuses it with its place).

## The reader-refused forms at the form gate battery, 21 December (helper)

The form gate battery (dev/k3-work/helper/kernel-3/tests/fg_probes, 36 per-line probes + the gate
samples) on main 20cb89948. The reader of this state refuses these lines with code 99 "form not
written yet" — the spelling is not written in the reader, it is not a row of 0.8:

| Line | The reader's words | Per the spec |
| --- | --- | --- |
| `char@: name 0` | a dereference glued before a bracket or a colon | rightly refused: the row 2 constructor after its base |
| `int[]: values` | a question mark or a colon glued to what is next to it | rightly refused, row 2 |
| `size_t[3]: sizes` | a question mark or a colon glued to what is next to it | rightly refused, row 2 |
| `one :[1U]char` | a declaration whose TYPE goes on after its squares in another form | spec-valid (near_forms holds it); the suffix `U` after the bracket is not written |
| `buffer :[limit]char` | a declaration whose TYPE goes on after its squares in another form | spec-valid: a named extent is obtained at run (html 2.7); not written |
| `[]([2 3])int: shaped` | a bracket glued to what is no word | spec-valid: the prefix form of the 0.8 table; not written |
| `***` raw text block (near_forms line 1) | a block text or a raw comment | spec-valid; the whole near_forms.lm2 does not read today |
| `. . sub(reset)` (row1 sample, line 17) | a level dot | the grammar has the level dots (LMX_grammar.en.md:433, :527: leading dots set levels); this form is not written yet |

The same battery, for the gate side: every refused probe fires its row (row 1 seven probes, row 2
four, row 3 two, row 4 two, row 6 six); the clean probes pass (`p :@ (bytes + 1)`, a method named
`call`, `created :@ (cast: (@) slot2)`, `value :@ (bytes + i * width)` among them); the kernel run
is 115 files, 115 clean, 0 findings. The whole-file runs that the reader refuses: ref-row1 at the
level-dot line, ref-row2 at `char@:`, ref-row6 at `[]([2 3])int:`, near_forms at the `***` block —
the other lines of those files are covered by the per-line probes.

## Moved to the helper

- The TYPE of a folded number (coder's 19 texts, kinds R, I, S): Opus's word of 20 December 2026: fold.lm2 and static.lm2 belong to helper. The forms of reading (the Reader's own refusals above) stay here.

## From coder: the Reader's facts, with their cases

Coder's facts of 20 December 2026 (its scratch probe through both routes; the pair is fromLmx(toLmx(root)) = root on the Reader's graph). Coder offers the 155 differing graphs by file on request.

A. A number the fold finished keeps the TYPE the fold gave it; the canonical spelling read alone gives another (html/LMX_semantics.en.md:181). Owner: helper (the TYPE of a folded number, see above).
 1. a real computed (15): n_0062 `1.5 + 2.5`, n_0063 `1 + 2.5`, n_0096 `0.1 + 0.2`, n_0097 `0.1 * 3`, n_0098 `0.5 + 0.25`, n_0099 `1.5 * 2`, n_0100 `1 / 4.0`, n_0101 `1e3 / 8`, n_0103 `0.5 - 0.5`, n_0105 `(0.5 + 0.25) * 4`, n_0106 `1e20 * 10`, n_0107 `0.000001 / 10`, n_0108 `0.00001 * 1.25`, n_0109 `0.0000001 * 1.25`, n_0110 `1e20 * 15`. The result is a record decimal, open16 (16 bytes); its name read alone (`4.0`, `0.30000000000000004`, ...) is a real of 8 bytes. By :181 it is a double in C99.
 2. an open integer computed (2): n_0078 `1 << 63`, n_0081 `18446744073709551615 - 1`: a record decimal, open8; its name alone (`9223372036854775808`) is a literal spelling.
 3. the least long long (2): n_0075 `-9223372036854775807LL - 1`, n_0087 `9223372036854775807LL + 1LL`: the fold gives a record decimal, open of 8 bytes, named `-9223372036854775808`; read alone, that name is a negation (a Structure) of `9223372036854775808LL`.
 The 13 numerals that wait (the lead's rule): n_0032 `1U + 2`, n_0033 `1 + 2L`, n_0035 `2147483647 + 1LL`, n_0037 `1 - 2U`, n_0041 `1LL << 40`, n_0044 `1ULL << 63`, n_0045 `18446744073709551615ULL + 1ULL`, n_0055 `~0U`, n_0084 `-1 + 2U`, n_0085 `-1 < 1U`, n_0086 `0 - 1U`, n_0089 `4294967296 + 1LL`, n_0090 `'a' + 1U`.

B. Case 124 of the parser set (s_0124): `x: "a\{b}c"`. The Reader gives an atom with the quotes in its name and a mark of a string (kind 8). The writer refuses it: a name with a string mark is no word of the base grammar. Question for the Reader: what does it make of a backslash and a brace inside a string? Owner: Reader.

C. A prefix square operation inside brackets. The grammar (html/LMX_grammar.en.md 957-964): inside a square region with no open short form, a semicolon divides the region into anonymous Structures, and nested brackets can also show those boundaries. `A [+: 1:0; reduce := min] B` reads. Coder's text for its graph, `A` / `[(+: 1:0), (reduce := min)]` / `B`, is refused with code 99: a question mark or a colon glued to what is next to it. In brackets every spelling is refused: `(+: 1, :, 0)`, `(+:(1, :, 0))`, `(+: 1:0)`, `(+: 1 : 0)`. Owner: Reader.

D. The dotted fence: `--- # a` / `. --- # b` / `. . # c` / `. . y`. The Reader's answer: form not written yet, a level dot. The old parser reads it. Owner: Reader.

E. The old route (Parser\arena_source_count\parse with Builder) against the Reader, on the 1250 sources of the printer gate (1096 read by both): the graphs differ in 155.
 - An operation: the old parser leaves `x + 1` as the atoms `x`, `+`, `1` (also `>`, `%`, `::`, `:=`); the Reader makes `+{x 1}`.
 - `@name` (t233_a26_compact_ref): the old parser gives one atom `@name`; the Reader gives `@{name}`.
 - A headless form (`2 + 2` under a fence), and a declared name (`q :[2]Point`): the old route gives a Structure `q{ { :| [ } }`.
 The Reader refuses 484 of the 1250; among them 37 with a mark of Mix outside a string (coder's writer refuses those too) and case 124. Owner: Reader (the difference is the Reader's graph, the writer follows it).
