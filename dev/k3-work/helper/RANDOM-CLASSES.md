# parser_random: the differing records, by class and cause

Run: `parser_random` on `origin/main` 301a07c66 with the generator `dev/k3-work/helper/kernel-3/tests/parser_random.lm2`
(the only change is the numeral mend in section 0). Output: 146 pairs, `FAIL exit 1`. Each pair is one case whose
expected graph and read graph differ. Record numbers are the pair order in that output (0-based).

Reproduce: run `tools/lmx_dev/fast_check_wsl.sh NAME TREE - parser_random` on the tree, take
`generations/acceptance/parser_random/run.out`, then `python tools/lmx_dev/random_classes.py run.out` (it uses
`tools/lmx_dev/random_pairs.py`). The counts below are that script's output.

## 0. Fixed in this run: numeral spelling (28 pairs, now 0)

A free numeral is named by its spelling as written (html/LMX_semantics.en.md:199). The generator wrote the canonical
form instead: `4.3e+02` for `43e+1`, `0.5` for `.5`, `0.25` for `.25`, `5e+02` for `.5e3`, `0x49ff` for `0x49fF`,
`345LL` for `345ll`, `1.3e+20L` for `13E19L`. The Reader read the spelling, which is in the source in all 28 pairs. The generator
is wrong. The expectation moved by :199 in two places of `parser_random.lm2`: the dot-led forms (`dotnumber`) print
their spelling, and `numspell` drops the canonical digits and prints the text of the numeral. Each change names :199
in a comment beside it. Diff against main: 16 lines.

## Classes

| class | pairs | by cause |
| --- | ---: | --- |
| group field count | 84 | operator 67, pointer 4, vertical body 6, typed declaration 6, index 1 |
| atom against group or frame | 51 | pointer 49, vertical body 2 |
| frame head | 2 | pointer 1, colon 1 |
| group against frame (not in the list of classes) | 9 | operator 8, path 1 |

Causes: operator 75, pointer 54, vertical body 8, typed declaration 6, path 1, index 1, colon 1. Total 146.

## 1. An operator written as a flat atom: 75 pairs. The generator is wrong.

The generator writes a spaced binary sign, or a prefix sign, as a plain atom among the fields. The Reader makes it an
operation Structure with the sign as its head.

By sign: `-` 33 (family 11); `:=` 13 (family 12); `:=` together with a flat `\` 14 (family 11, see section 3);
`+` 6 (family 12); `*` 6 (families 4 and 13); `=` 1 (family 5); `::` 1 (family 13); prefix `!` 1 (family 1).

Sentences:
- LMX_grammar.en.md:134: «Unary and binary operations are Structures headed by their operator, with one and two operands respectively.»
- LMX_grammar.en.md:730: a unary operation adjoins its operand; a binary operation is separated from both operands by a separator.
- LMX_grammar.en.md:743: the compound signs `:=` and `::` are recognized whole; the operation head keeps its name.
- LMX_grammar.en.md:408: «The sign `:=` forms an assignment expression.»
- LMX_grammar.en.md:406: `subtract(right + 1, left)` takes one computed argument.

Example, family 11, record 12. Source:

```
[1 2]
[1 2] - 3
z
```

Expected, `structure fields=5`: `Square(1 2)`, `Square(1 2)`, `atom "-"`, `atom "3"`, `atom "z"`.
Read, `structure fields=3`: `Square(1 2)`, `frame head="-" body=structure fields=2` (`Square(1 2)`, `atom "3"`), `atom "z"`.

### 1a. `:=` inside a comma segment: a single field stays as it is

Sentence: LMX_grammar.en.md:412: «It ends the current expression. If that expression spans several fields, they form one
anonymous Structure. A single field, including an entire Frame, stays as it is.» Each segment here is one `:=` Frame,
so it is one field and is not wrapped. The Reader matches :412. The generator wraps it in a three-field group.

Record 12#67 (family 12; key family#index of the run before the mend). Source `f(a := 1, b := 2)`.
- Expected: `frame head="f" body=structure fields=2` with two `structure fields=3` groups: `a`, `:=`, `1` and `b`, `:=`, `2`.
- Read: `frame head="f" body=structure fields=2` with two `frame head=":=" body=structure fields=2`: (`a`, `1`) and (`b`, `2`).

Record 12#163 (old run key, family 12). Source `f(a := 1, b)`.
- Expected: `frame head="f" body=structure fields=2`: `structure fields=3` (`a`, `:=`, `1`), then `atom "b"`.
- Read: `frame head="f" body=structure fields=2`: `frame head=":=" body=structure fields=2` (`a`, `1`), then `atom "b"`.

## 2. A pointer glued to a name: 54 pairs. The generator is wrong.

The generator writes `@@name` or `name@` as one atom. The Reader makes one unary Structure per prefix `@` (head `@`),
and a postfix `@` makes head `var@`.

By sign: `@` 41; `@` with a flat `\` 5 (family 7); `var@` 5; `@` with `var@` 3 (family 7). Families: 7 (38), 6 (5),
5 (4), 4 (3), 3 (2), 1 (2).

Sentences:
- LMX_grammar.en.md:152: «Attached prefix `@x` takes an address; attached postfix `x@` dereferences. Both are unary Structures.»
- LMX_grammar.en.md:743: `counter++` has head `var++`; by the same naming `x@` has head `var@`.

Example, family 7, record 70. Source: `@@` followed by a name (random characters).
- Expected, `structure fields=1`: `atom "@@<name>"`.
- Read, `structure fields=1`: `frame head="@" body=structure fields=1` > `frame head="@" body=structure fields=1` > `atom "<name>"`.

## 3. A path step written flat: 1 pair, plus 14 in cause 1. The generator is wrong.

A leading backslash begins a path step, and the path step is one Structure headed `\`.
Sentences: LMX_grammar.en.md:1001 «A backslash begins a separate path step.»; section 6.1 (:1083): `S\field\method(args)`
is one LMX Structure headed `\`.

Example, family 11, record 1. Source:

```
x := 1
\radix := base
```

- Expected, `structure fields=7`: `atom "x"`, `atom ":="`, `atom "1"`, `atom "\"`, `atom "radix"`, `atom ":="`, `atom "base"`.
- Read, `structure fields=2`: `frame head=":=" body=structure fields=2` (`x`, `1`), and `frame head=":=" body=structure fields=2` (`frame head="\" body=structure fields=1` (`radix`), `base`).

The same flat `\` occurs in the 14 cause-1 pairs with `:=`; record 1 is the smallest of them. Family 7 has one record with a path alone (record 54).

## 4. An index suffix after a call: 1 pair (record 19, family 7). The generator is probably wrong; the head name is open.

Sentence: LMX_grammar.en.md:991–993 (section 5.5): «An index suffix starts immediately after the expression it indexes.»
The Reader makes the call `e()` with the square `[...]` a Structure headed `var[]`. The generator writes the call and the
square as two fields. The docs I searched give no sentence for the head `var[]`, so the head name stays open.

Example, family 7, record 19 (long source; the line that matters is `n: <name>e()[<content>]`, random characters).
- Expected: `frame head="B…n" body=structure fields=3`: `frame head="<name>e" body=structure fields=0`, `Square structure fields=2`.
- Read: `frame head="B…n" body=structure fields=2`: `frame head="var[]" body=structure fields=3` (`frame head="<name>e"`, …).

## 5. A vertical body: a deeper line written as its own group: 8 pairs (family 9). OPEN.

Example, family 9, record 84. Source:

```
a
n:
    b
    c
d
```

- Expected: `frame head="n" body=structure fields=2`: `atom "b"`, `atom "c"`.
- Read: `frame head="n" body=structure fields=2`: `atom "b"`, `structure fields=1` (`atom "c"`).

The Reader wraps `c`, which is on the same indentation as `b`. Candidates: :424 «Fields in a vertical body continue across
lines. To keep the next field from continuing an expression, end the expression with a comma.» and :459 «A deeper line
after a scalar opens an anonymous Structure field.» :459 does not obviously apply, because `c` is not deeper than `b`.
Open for fable_pc from the page.

## 6. A typed declaration with a comma: 6 pairs (family 13). The Reader matches :412; the generator is wrong (to confirm).

Example, family 13, record 28. Source:

```
Structured:
    value :int, other :int
```

- Expected: `frame head="Structured" body=structure fields=1`: one `frame head="int" body=structure fields=2` (`value`, `other`).
- Read: `frame head="Structured" body=structure fields=2`: `frame head="int" body=structure fields=1` (`value`), and `frame head="int" body=structure fields=1` (`other`).

By :412 the comma ends the first declaration, which is a single field, so it stays as it is; the Reader matches. Whether a
declaration may share its type across a comma is not stated in the grammar (see html/LMX_semantics.en.md:388 and :452,
single declarations). To confirm with fable_pc.

## 7. A colon with a space before it: 1 pair (record 107, family 13). OPEN.

Source `matrix :[]`.
- Expected: `frame head="[]" body=structure fields=1` (`atom "matrix"`).
- Read: `frame head="matrix" body=structure fields=2` (`atom ":"`, an empty `Square`).

Sentences: LMX_grammar.en.md:1005 (5.5.1): «A colon right after a name heads a Frame; a colon with no head on its left … is
an atom.» The space before the colon puts it outside «right after», so the colon is an atom by that sentence, and the
Reader's frame head `matrix` is doubtful. The generator's head `[]` has no sentence either. Open for fable_pc.

## What is next

- Causes 1, 2, 3, 6 are generator expectations. Their mend (write the form the grammar gives, each with its sentence beside it) waits for the word of the lead: it changes 146 pairs.
- Causes 5 and 7 wait for fable_pc.
- The numeral mend is in `dev/k3-work/helper/kernel-3/tests/parser_random.lm2`, based on 301a07c66.
