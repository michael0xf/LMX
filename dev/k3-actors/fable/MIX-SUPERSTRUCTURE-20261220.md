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

## 2. What the base does with a mark it meets, and that is right

- A mark that stands as a statement or as an operand is refused with a note: `statement_mark`, `operand_mark`,
  `operand_string_mark` in the walk. The base reads the kind of the cell and stops.
- The Reader refuses eleven forms of Mix as «form not written yet» (Haiku's list,
  [P0-FALLBACK-FORMS](../../k3-work/haiku/P0-FALLBACK-FORMS.md), part 2), and two forms of the base only where a mark
  stands inside them. Nobody adds a form of Mix to the Reader (the lead).
- `sys.toLmx` and `sys.fromLmx` keep no formatting by default; their proof compares cells, names, values and
  comments (the lead).

## 3. Who checks a page that holds Mix meanwhile

**Decided by the lead.** The old parser leaves `kernel/` as planned. The syntax checker keeps its built binary, as it
is pinned now, for the pages that hold Mix; its sources stay in the history of git by the commit in the pin. No base
file stays for it. If Mix is wanted from the new line sooner, that is the first user of the superstructure.

## 4. Open, for the day it is built

1. How a mark is attached to a node and to a position inside an atom: the author's sentence says where, not by what
   record. I did not design it.
2. What `sys.toLmx` writes of the marks: `html/LMX_semantics.en.md:2832` says "Mix marks are placed at their defined
   source anchors". With formatting not kept by default, that sentence belongs to the superstructure, and is to be
   read with the author before it is built.
3. The hook the base leaves: one, small, and removable. Which one, is decided with the design of point 1.
