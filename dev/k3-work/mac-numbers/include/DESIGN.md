# `include: "x.lm2"` of a source of LMX — how it is to be laid (mac-numbers, 25 December; not written yet)

Ground: the author, «include … он только в кадре открывает доступ», «каждый файл как корень по своему имени», «первый переход — точка, дальше косые черты»;
`dev/k3-actors/fable/INCLUDE-IS-A-PACKAGE-20261224.md` (its last sections of 25 December); opus, 25 December: the file is the Structure of its name, in the
frame of the file that includes it and for that file alone; each file's graph is built once, the rings of wwm are the judges.

Today: `kernel/unit.lm2` answers «an include of a file is not written yet». The tool already reads a file as its own document into a Structure of its name
(`Tool\arena_root_folder_name_to_int\framed`, a package of one file).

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
