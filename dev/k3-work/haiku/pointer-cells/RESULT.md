# Pointer places that change under ROOT-CALL-WRITE point 1 (haiku, 24 December 2026)

**The rule counted below was withdrawn by fable_pc on 24 December 2026.** The builder already makes the record for `name :@Model 0` and for a
DATA `name :@T @path` (its steps `owed` and `aimed`), and a TYPE name that an `import:` brings and that is a C record of the layout stays a
declaration by fable_pc's ruling of 23 December. So the numbers below count the wider rule as it was first stated; they are not a change to
make. The graph census that was to check part 1 is stopped.

Rule counted (as Opus and fable_pc state it): every pointer place, any level (`@`, `@@`, `@KernelLmx`, `@char`, `@byte`...), whose initializer is
`0` (0, 0U, 0UL, 0L) or the address of a Structure, `@( ... )`, becomes ONE record with an address, no longer a declaration. The address is
also tested against the groups of the sources read: `inside` = yes when its first path segment names a group of the same set.
Two columns: DATA (a field of a group, or a top-level declaration) and CODE (a local of a method body).

Method: `census.mjs` reads the SOURCES with the highlighting parser (`lmx-dev/js-parser`, the same grammar; `parseSource` gives the statements
by indentation). A group header is a capitalized name with a colon alone on its line, a method header a lowercase name with a colon alone; a
declaration `name :@Type init` is DATA inside a group and CODE inside a method. Checked on `sample-census.lm2` (known answer: DATA 4, CODE 2).

**This is a count over the sources, not yet over the kernel's graph.** The program in the style of `parent_cells.lm2` (Opus's request) is the
next step; it needs the graph cell fields for a declaration's type and initializer checked first (`walk\kind`, `walk\type`, `walk\value`).

| tree | pointer declarations | DATA rule | CODE rule | name bytes (DATA / CODE) |
| --- | --- | --- | --- | --- |
| kernel, join199 worktree (working files; HEAD 64535c2d5, 30 uncommitted paths) | 12,671 | 43 (zero 43) | 502 (zero 501, address naming a group 1) | 396 / 3,409 |
| kernel, main (e143fb76b) | 12,433 | 43 (zero 43) | 497 (zero 496, address 1) | 396 / 3,380 |
| parser_service (join199 tests) | 21 | 0 | 1 (address) | 0 / 6 |
| executor (join199 tests) | 86 | 0 | 2 (address) | 0 / 15 |
| sqlite_methods (programs) | 24 | 0 | 0 (all 24 have other initializers) | 0 / 0 |

Kernel join199, CODE rule rows by declared type: `@KernelLmx` 335, `@char` 44, `@@` 33, `@` 25, `@byte` 17, `@P0Document` 7, `@LowerText` 7, `@ExchangeWait` 5, the rest fewer.

Size, estimated (not built):
- The graph text (4.2 MB; 4,215,441 bytes in the owner-case build) prints a record as `{@T init}` (the kernel's own comments in builder.lm2 say so:
  `name :@Model 0` becomes `{@Model 0}`). A declaration prints as `name :@T init`. Per changed declaration the difference is the length of the name
  if the name leaves the text: the rule rows of join199 have 3,805 name bytes in all, 0.09 % of 4.2 MB. If the name stays, the difference is
  about zero (a few bytes per row, at most about 1 KB for 545 rows).
- The ready C: not measured. It needs the C that the builder writes for a declaration against the one for a record; that exists only after part 1.

Comparison with finder's catalogue (`dev/k3-work/finder/POINTER-CELLS.tsv`, main): its kernel rows (about 130 by its own file column) are in my
rule set for main, 128 of them by file and line. My rule set has 412 more: 388 CODE locals and 24 DATA fields. finder's catalogue does not list
method locals such as `builder.lm2:211 declared :@KernelLmx 0`. The two lists are different in scope, not in the rows they share.

Not answered here: which readers of a local declaration do not accept the record form (as for `i :int 0`). That needs the readers of the
501 kernel locals with a zero initializer; the list is in census-kernel-join199.tsv (where = CODE, initializer = zero).

Files: census.mjs (the census), census-kernel-join199.tsv, census-kernel-main.tsv, census-parser_service.tsv, census-executor.tsv,
census-sqlite_methods.tsv (one row a declaration: file, line, where, groups, method, name, type, initializer, address_names_a_group, init_text),
sample-census.lm2 and sample-census.tsv (the check).
