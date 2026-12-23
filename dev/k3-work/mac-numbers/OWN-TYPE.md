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

Read by me so far (the rest comes from mac-finder):

- :148 «An application can express additional requirements on a primitive as an ordinary Structure and supply that model
  explicitly. One primitive can be checked against several models. Its TypeRef continues to identify the canonical
  primitive description.»
- :150 «A description distinguishes **meaning** from **machine representation**. … Representation specifies width,
  signedness, range, and target spelling.»
- :152 «A profile describes these properties with fields such as `cell`, `semantic`, `numeric`, `integer`, `floating`,
  `reference`, `opaque`, `width`, `signed`, `range`, `spelling`, and `convert`. The profile chooses the names.»
- :211 «Descriptions can be composed with ordinary `merge`. … Fields describing width, range, or spelling do not create
  arithmetic operations by themselves: those operations are callable expressions.»

:148 speaks of a model OVER a primitive, which keeps the primitive's TypeRef. In what I have read, no sentence says that
a Structure of the program makes a NEW primitive cell; that is the thing `decimal` would need.
