# Where the front learns that `@` touches its operand

By fable_pc for Opus, 16 December 2026. No kernel code was changed.

The evidence is marked. **Recorded**: a test reference of kernel-3 or [at_forms_probe.txt](at_forms_probe.txt), the
output of today's probe. **Ran**: the Python bootstrap on these spellings, today. **Read**: code that I read and did not
run.

## Answer

1. Kernel-3 does not implement K45. After `)` and `]` the adjacency leaves the parser nowhere.
2. The second reading that K45 planned could tell the forms apart. I advise against it, because one graph would get two
   meanings.
3. The parser should put the fact into the graph: an attached postfix `@` after `)` becomes a unary Structure. The
   author's grammar of 14 December already says so.
4. No source of kernel-3 needs this now. Nobody has to write `(@)`, and the self-build does not wait for it.

**A correction.** Ruling A in [RULINGS-1216](RULINGS-1216.md) said that K45 fits `@`. That was wrong. K45 is an agent's
answer about squares. A later text of the author speaks about `@` itself.

## 1. What kernel-3 does today

- While the parser reads, the fact is one byte. `squared` looks at `text[i - 1U]` (`fields.lm2:533`).
- After a word the fact enters the graph as a name, `a[` (`fields.lm2:907`).
- After `)` and `]` it is lost. A field keeps its value, its name and flags, but not its place in the text
  (`layout.lm2:112`).
- The parser service returns the graph alone. Only a refusal has a line and a column (`parser_service.lm2:110–125`).
- The analysis does not ask for the fact. Binding opens any square (`binding.lm2:1204`), and Expression makes an index
  of any free square after a value (`expression.lm2:1047–1052`).
- Recorded: `x := (a) [1]` is an index (`expression-reference.txt`, case `free_square`).
  [BRACKET_SUBPARSER §8](../../../docs/spec/BRACKET_SUBPARSER.en.md) wants a diagnosis of the missing glue there.

The second reading is only a plan ([SQUARES-ADJACENCY §5](../../../design/stage-3-translator/SQUARES-ADJACENCY.md)). I
found no code for it in kernel-3.

## 2. Could the second reading serve `@`?

It could. The byte before `@` is `)` in `(x)@` and in `g(f(x)@)`. It is a space in `(x) @` and in `g(f(x), @)`. Three
things speak against it.

1. **One graph, two meanings.** A graph from a letter or from a program has no text. Compiled from a file,
   `g(f(x), @)` would have two arguments. The same graph, interpreted without its text, would have one.
2. **The contract.** "The analysing passes receive complete Structures and never scan source text."
   ([BRACKET_SUBPARSER §1](../../../docs/spec/BRACKET_SUBPARSER.en.md))
3. **The cost.** The second reading was chosen for errors only
   ([POSITIONS §3](../../../lmx-dev/old/redesign/sonnet/parser-port/POSITIONS.md)). Here the answer chooses a role, so
   every build would read every source twice. The kernel has 99 files, 2.25 MB. The caller would also have to keep the
   text until Binding. I found no recorded time of the native parser, so I give no figure in seconds.

## 3. The design

### What the documents say

- [Grammar §1.2](../../../html/LMX_grammar.en.md#identifiers), the author's commit `c2ae59ed5` of 14 December: "attached
  postfix `x@` dereferences. Both are unary Structures. `@ x` and `x @` are not those forms."
- [docs/spec grammar](../../../docs/spec/LMX_grammar.en.md), line 100: "A unary operation is stored as a Structure
  headed by its operator with one operand".
- [work_plan.md](../../../work_plan.md), line 456: "Парсер сохраняет примыкание и граф выражений до определения роли и
  вычисления."

### The rule for the parser

A run of `@` after a `)` is a postfix if two things hold:

1. the `)` closes a group or a call that is a field of its list (`Fields\then\field`, `fields.lm2:341` and `778`);
2. `base_follows` (`scan.lm2:361`) finds nothing glued after the run.

This needs bytes and no roles. The first condition keeps TYPE heads apart: in `[](2)@(3)` the count group is a part of a
prefix chain (`Fields\then\part`, `fields.lm2:519`). All 1140 glued `@` after `)` in `kernel/*.lm2` meet the second
one: a space, a line end, `)`, `,` or `]` follows. `(x)@[i]` and `(x)@(y)` keep today's trees in this step. The kernel
sources have neither.

Each `@` of the run makes one Structure. Its head is the postfix `@`, and its only field is the item before it.

| Written | Tree today (recorded) | Tree after the change |
| --- | --- | --- |
| `(x)@` | Two fields: the group, the atom `@` | One field: the postfix Structure over the group |
| `(x) @` | The same two fields | Two fields: the group, the atom `@` |
| `g(f(x)@)` | `g` with two fields | `g` with one field |
| `g(f(x), @)` | The same two fields | `g` with two fields |

After a word and after a square nothing changes. `x@` and `]@` already hold the fact.

### The places to change

All of this is read and not tried.

1. **Parser.** `bounded_ended` (`fields.lm2:868`), after it has added a group or a call.
2. **Binding.** The new head opens its operand as a value. The special rule for the word `@` (`binding.lm2:769–785`)
   becomes simple: before `\` it is the prefix, anywhere else the type.
3. **Expression.** The new Structure makes the same node `suffix` (`expression.lm2:985`).
4. **Typing and lowering.** They keep that node. Only the test of the sign's name changes (`typing.lm2:248`,
   `lower.lm2:730` and `951`, `lower_call.lm2:167`).
5. **Printer.** It prints the operand and a glued `@`.
6. **A step of a path.** `S\f(x)@` becomes `S`, `\` and the postfix over `f(x)`. Binding has to find the member under
   the postfix. This is the delicate place. The kernel sources have no postfix `@` after a call.

The bootstrap needs no change. It already refuses `(x) @` (ran).

### Smaller forms that I rejected

- The parser writes a separate `@` as `(@)`. This changes data: `P: (a b) @` would get a group as its second field.
- A group without a head around `(x)@`. A handwritten `((x) @)` would have the same tree.
- A last field `)@` inside the brackets, like `]@`. It would add a field to the actuals of a call. SQUARES-ADJACENCY
  also calls that terminal form the old tree.

## 4. The same loss in other forms

The bootstrap checks adjacency (`_touches`, `syntax.py:440`). Kernel-3 does not, so the two translators disagree:

| Written | Bootstrap (ran) | Kernel-3 (recorded) | The rule |
| --- | --- | --- | --- |
| `f(a -b)` | Two arguments | One, the difference (`call_one_sum`) | Two |
| `a -b` | Refused | The difference (`minus_binary`) | Two values |
| `(x) @` | Refused | The tree of `(x)@` | A value and a type |
| `(a) [1]` | Refused | An index (`free_square`) | Missing glue |
| `(i) field` | Refused, and `(i)field` too | The tree of `(i)field` | Two fields |

The rule for the first two rows is the author's, of today: «Унарные операторы примыкают всегда. Двусторонние всегда с
пробелом» ([record](../../../LMX_blog/2026-12-16-unary-adjoins-binary-separator-continues.md)). One row of the grammar
still states the former reading: "`f(a -b)` | One expression, the difference" (`html/LMX_grammar.en.md:407`,
`docs/spec/LMX_grammar.en.md:502` and the Russian twins). It should show `f(a - b)`.

**Our sources are safe.** I counted in `kernel/*.lm2` and `tests/*.lm2`:

| Form | Places |
| --- | --- |
| A separate `@` after `)` | 0 |
| A separate `[` after `)` or `]` | 0 |
| A sign glued to its right operand after a value | 0 |
| The same sign after a TYPE, as in `(cast: (size_t) -1)` | 134; both translators read it as unary |

## 5. When

Not now. I would make it one slice with the occurrence form `(i)field`. The parser loses the same byte in the same
method there: `(i)field` and `(i) field` give one tree (recorded), and §7 of the bracket contract wants one Structure
with the head `(i)field`. The signs and the index after `)` can follow by the same rule.

## 6. What only the author can settle

How does the Structure show the side of the sign? [Grammar §3.2](../../../html/LMX_grammar.en.md#operators) says: "The
operation head retains its name and its body retains one or two operands. Thus `counter++` has head `++` and one field
`counter`." By this rule two opposite operations have one tree, the head `@` with the field `p`:

```lmx
@p
p@
```

The first is the address of `p`. The second is the value under `p`.

[Semantics §14.2](../../../html/LMX_semantics.en.md#compound-assign) already names the two sides of an update:
`` `++var`(x) `` and `` `var++`(x) ``. I propose the same for `@`. The prefix keeps the head `@`, because `@(p)` has it
today. The postfix gets the head `` `var@` ``.

The question can wait until the slice starts.
