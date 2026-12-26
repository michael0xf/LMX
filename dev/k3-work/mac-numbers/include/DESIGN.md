# `include: "x.lm2"` of a source of LMX (mac-numbers, 25 December; written, for opus to lay)

Ground: the author, «include … он только в кадре открывает доступ», «каждый файл как корень по своему имени», «первый переход — точка, дальше косые черты»;
`dev/k3-actors/fable/INCLUDE-IS-A-PACKAGE-20261224.md` (its last sections of 25 December); opus, 25 December: the file is the Structure of its name, in the
frame of the file that includes it and for that file alone; each file's graph is built once, the rings of wwm are the judges.

## What is here, and how it is laid

- `apply.py KERNEL`, after `../import-f/apply.py KERNEL`: edits builder, walk, unit, unit_declarations and lays `tool_include.lm2` into tool.lm2 (`BASE` says the base).
- `tools/lmx_dev/prepare_case.sh`: takes the folder `<case>.inc` beside a case (the sources it includes; the folder `test` is read flat, so they are not joined with it).
- `kernel-3/tests/include_*.lm2` and their `.inc` folders; `ACCEPTANCE-ROWS.tsv` (the last row REPLACES the row `include_file` of the table).
- Proof over 218 with import-f: generations equal; 14 of 14 include rows (the old row `include_file` apart); 100 of 101 neighbours (the one is `include_file`); 5 of 5 by the
  interpreter; main's C byte for byte; translate calls 2362.46 -> 2353.81 M. Not tried: a store into an included place.

## A package folder of several files (`packages: wwm`)

Where the folder has `NAME.lm2` among several and that file declares no root Structure `NAME` of its own (the form before the author's rule), the tool reads that file alone
as the package `NAME`; every other file of the folder is laid by the `include:` that names it (a file of a package is taken by its own name: `include: "Tiny.lm2"`, then
`Tiny.X`; `NAME.Tiny` is refused, «the package has no such member»). An include back to `NAME.lm2` is the package itself. A folder whose `NAME.lm2` still wraps itself in
`NAME:` (wwm today) is joined as before, so this side can be laid before wwm's lines. Packages `packages/ringpack` (a ring back to the package file) and `packages/tinypack`
are the rows' own. NOT YET: a framed package sees the program's root `include:` lines as its own (only a laid file ends the climb); the catalogue shows a package of several
files as it did.

## Laying (the tool)

1. After the program's file is read, the `include:` cells whose text ends in `.lm2` are followed: those of the root, those inside Structures, and those of
   each file laid. A path is relative to the file that writes it.
2. A file is laid once, by its path, as a framed document appended after the program's cells; a ring ends because a file already laid is not read again.
   The arena keeps where they start (`included_from`, beside `system_end`).
3. Two paths with one file name are refused by words.

## Names (F, the one resolution, and the translator through it)

4. A name without the dot never finds a laid file (as a program does not see the kernel's names without the dot).
5. `parts.member` finds the file `parts` only where an `include` of it is visible: from the asking place upward, the `include:` cells of each level. A laid
   file's own top ends the climb: its includer's includes are not its own. The program's root includes are seen by the program's code.
6. `import: parts.*` and `import: @parts.Parser` resolve their first word the same way (the source of an `import` is already asked from its place).
7. The `include` cell stays as written; nothing of the file is put into the including Structure; `sys.toLmx` prints the cell.

## Rows, known beforehand

`parts.limit` (a variable of the file's root) and `parts.const\size`; `parts.Parser\read` (a method); an input named `parts` beside `parts.limit` (never
hidden); bare `limit` and bare `parts` not found; `import: parts.*` gives the bare names; two files of one name refused; a file not included is not reached
by the dot from a file that does not include it; a ring `a` ↔ `b` laid once; the same by the interpreter.

## Not in the first share

A store into an included place refused by the words of immutable data (to be asked of what a package does today). A package of several files (`packages: wwm`)
is still joined: wwm's ten files become ten files that include one another, with `wwm.lm2` as the endpoint — to be fitted when the include stands.

## `import:` in a method body (after the include and wwm; agreed by opus and fable_pc, 25 December)

Three lines: a source known at translation opens its names from that line to the end of the block (never above it, nothing outside an `if:`); a source that is a
value of the run: the compiled road refuses, saying that compiled L2 looks up no names at run and the interpreter does (not «not written yet»); nothing is written
into the graph, on both roads. Rows from fable_pc: (a) only the ROOT constant declarations are opened (a Structure's name, a `const` place, `name :: signature`),
no mutable place, nested names are not lifted out of an imported Structure (LMX_semantics :2937); (b) one name from two sources, or from a source and an own
declaration of the block, is refused until the prefix is written; (c) the refusal of the second line says why.
