# Mix as a superstructure (fable_pc, 20 December 2026)

Asked by Opus, so that it waits ready. Nothing here is built now: it is done when the bootstrap is gone, together
with the superstructure (the lead, 20 December). No design of Mix is given; the page says what the base must not
hold, and lists the places that hold it today.

The author, 20 December (verbatim): «форматирование при fromLmx toLmx не сохраняется по дефолту, Mix будет
надстройкой которая цепляется к узлам и к позиции внутри атома, на частичном вычислении выражений как раз проверим как
будет работать редактирование, но пока надо четко отличать базовую функциональность от надстроек даже делаем заделы под
надстройки, чтобы не накодить трудномодифицируемый слишком сложный хардкорный комок»
([the entry](../../../LMX_blog/2026-12-20-base-and-superstructure.md); the rule: `AGENT_RULES.md#base-and-superstructure`).

## 1. A mark belongs on the atom, at a position inside it

**Decided by the lead.** No list of the base holds a cell of its own for a mark.

Today a mark inside a string stands as a cell after the literal, of the kind `Printer\field\string_mark`
(`kernel/printer.lm2:35`), in the same list as the actuals of a call or the cells of a declaration. So every base
consumer of such a list has to pass it over, and one that forgets counts a mark as an actual. The grammar does not
ask for that cell: "Mix marks inside a string belong to that string and remain in its text. Their positions are
counted in characters" (`html/LMX_grammar.en.md:692`). The text of the string holds the mark already.

The places that pass the cell over, or read it, today (searched by the name of the kind; lines of main, and method
names for the walk, whose working copy moves):

| File | Where |
| --- | --- |
| `kernel/walk.lm2` | `advance` (the count of the actuals), `bind_write` (the pass over the actuals), `declaration` and `initial` (the count of the cells of a declaration) |
| `kernel/printer.lm2` | `:256`, `:328`, `:357`, `:1290`, `:1298`; the kind itself is told at `:1163`, from the record, and declared at `:35` |
| `kernel/binding.lm2` | one line; the file is old road and leaves before |

When the superstructure exists, the Reader makes no such cell, and these tests go. A search of `kernel/` for
`string_mark` must then find nothing.

## 2. What the base does with a mark it meets

**Corrected on 20 December by the author's question.** I had written here that the Reader's refusal of the forms
of Mix «is right», and the lead had ordered that nobody add a form of Mix to the Reader. The author: «"новый парсер
отвергает формы Mix;" -- что в этом правильного?». Nothing is. A text with marks is valid LMX by the grammar
(`html/LMX_grammar.en.md`, sections 19 and 20, and 2.8.3), and a parser that refuses a valid text does not read the
language. «Superstructure» says where the meaning of a mark lives, not that the base may refuse to read it. The
author ruled on one of these forms already on 10 December: a mark inside a word is cut out, `fo{# c}r` is the atom
`for`; the Reader refuses even that («a Mix mark inside a word …», `kernel/reader.lm2`).

So the line between base and superstructure, as I now read it (**D**, to be confirmed by the author before it is
built):

- **Base, the provision.** The Reader reads every form of the grammar, marks included: it finds where a mark begins
  and ends, takes it out of the atom or the line it stands in, and keeps what the hook needs, the node and the
  position inside the atom. The atom, the list and the graph are then as if the mark were not written.
- **Superstructure.** What a mark means, how its ranges overlap, how it is shown, how `sys.toLmx` writes it back.

**The author's decision, the same evening:** «Там довольно сложная грамматика вокруг MIX --во всех старых парсерах
она работала, надо ее переносить». So the reading of Mix is carried over into the Reader from the old parsers, where
it worked: a port, not a new design. Its sources are the old parser of the kernel (`kernel/parser.lm2`,
`kernel/fields.lm2`, the marks of `kernel/scan.lm2`) and its reference outputs in `tests/`; the old parser does not
leave until the Reader gives the same result for these forms.

The eleven refusals of Haiku's list ([P0-FALLBACK-FORMS](../../k3-work/haiku/P0-FALLBACK-FORMS.md), part 2) and the
two base forms refused only where a mark stands inside them are therefore unfinished reading, not a correct answer.

What stays right: a mark that stands where the base needs a statement or an operand is no statement and no operand
(`statement_mark`, `operand_mark` in the walk); and `sys.toLmx` and `sys.fromLmx` keep no formatting by default.

## 3. Who checks a page that holds Mix meanwhile

The lead decided that the old parser leaves `kernel/` as planned and that the syntax checker keeps its pinned
binary for the pages that hold Mix. By section 2 that decision is open again: with the old parser gone and the
Reader refusing marks, the new line cannot read a valid text of the language. **For the lead and the author:** the
Reader reads the forms of Mix before the old parser leaves.

## 4. Open, for the day it is built

1. How a mark is attached to a node and to a position inside an atom: the author's sentence says where, not by what
   record. I did not design it.
2. What `sys.toLmx` writes of the marks: `html/LMX_semantics.en.md:2832` says "Mix marks are placed at their defined
   source anchors". With formatting not kept by default, that sentence belongs to the superstructure, and is to be
   read with the author before it is built.
3. The hook the base leaves: one, small, and removable. Which one, is decided with the design of point 1.
