# A TYPE that a program or a library writes as data: material for fable_pc (opus's question)

Reading only, nothing run. Kernel read at 803595d67 (`lmx-dev/kernel-3/kernel/`).

## The question

opus, a view to be judged, not an order: the rows of `decimal` are the library's DATA, a table in the graph; the graph
is whole before the first expression is translated, so the translator could walk to that table and lay its rows, with no
code of the program run. It needs a TYPE description written as data (cell, width, numeric class;
`html/LMX_semantics.en.md` :152) and a place in the walk that takes it.

## What the kernel reads of a TYPE description today

- **No field by name.** No file of `kernel/` holds the text `"cell"`, `"semantic"`, `"numeric"`, `"integer"`,
  `"floating"`, `"reference"`, `"opaque"`, `"width"`, `"signed"`, `"range"`, `"spelling"` or `"convert"`: a profile with
  these fields, written in a program, is data that nothing reads.
- **A description is a C record the kernel makes itself:** `KernelTypeFields` (`layout.lm2:26`): family, bytes,
  alignment, target, axes, requirements, numeric, template, rank. Its maker is `types.lm2`.
- **`numeric`**, the numeric class, is written only by the kernel: for the spelled system TYPEs (`types.lm2:517`) and
  `decimal` (:329).
- **`requirements`** is nothing, or the marker of a count computed at the declaration (`types.lm2:1783-1789`): it is no
  model of a program.
- **A TYPE's name** is found among the closed set of system TYPEs (`types.lm2`, `arena_spelled_description`, 33 slots).
  A user Structure is its own description (semantics :101), a Structure, not a primitive cell.
- **A `test:` form** is recognised and not executed (`walk.lm2:331-345`, «The first translator executes no check and
  never skips one»).
- **A place of a C TYPE** (`c.decQuad`) has no TYPE in the walk: it is written into the C as it stands.
- **The table of rows** is made by the kernel inside `Types\arena_to_int\start` (`ConversionTable\build`); the walk asks
  it through `Admission\arena_into_from_to_int\admitted`, only where both sides have a numeric class.

So the third way needs, at the least, three things that are not there: a form by which the translator finds the library's
table and TYPE in the graph; a reader that makes a `KernelTypeFields` record (with a numeric class) from such data; and a
declaration `d :decimal` whose place has that record and the C cell `decQuad`. I found no reader of the graph that could
take any of the three over as it is.

## What the book says

All places, verbatim with their lines: [mac-finder's page](../mac-finder/OWN-TYPE-PLACES.md). Those that bear on the
decision, checked by me in `html/LMX_semantics.en.md`:

**Against a new primitive made by a program:**

- :221 «The translator and interpreter run in separate L3 Threads and use the process-wide type tables. They prepare
  canonical descriptions for primitives, pointers and Arrays.»
- :223 «A user Structure serves as its own type in its graph. **It has no entry in the process-wide type table.**»
- :148 a program's requirements on a primitive are a model OVER it, whose «TypeRef continues to identify the canonical
  primitive description».

**For what a program may add:**

- :1534 «#### 9.2.13. Add a converter. Add a primitive conversion to the actor's table.» (the subject is not said)
- :225, :229 «Each actor has its own conversion policy. A child inherits it.» «To convert a primitive, a method uses a
  permitted route from its actor's conversion table.»
- :152 profile fields (`cell`, `numeric`, `width`, `convert`, …), «The profile chooses the names».
- The author, 22 December (`LMX_blog/2026-12-22-table-is-ordinary-lmx.md`): «Таблица у нас и есть обычный LMX …»,
  «У вас же нет отдельного парсера для LMX таблиц? (должен быть только разборщик готового граф)».

**Not found:** a sentence that a program makes a NEW primitive TYPE; a sentence that the translator reads a table of the
program's graph before execution; words of the author about a program's own primitive TYPE.

## What follows, as I read it (mine, not a decision)

The author's words let a table of rows be ordinary LMX that the kernel walks. They do not give a library a new primitive:
`decimal` as a cell of `decQuad` has a canonical description in the process-wide type tables (:221), and a program's
Structure has no entry there (:223). So for `decimal`, `real`, `bigint`, which the author names as types of the language,
I see the kernel making the TYPE; their rows may still be data that the kernel walks. A TYPE that a USER's program makes
new needs the author's word: no sentence found asks for it.
