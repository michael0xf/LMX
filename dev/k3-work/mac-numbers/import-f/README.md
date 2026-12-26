# The source of an `import` is an address

`apply.py KERNEL` lays the edit over a kernel folder (the three files builder, walk, layout); it stops if a block it replaces is not there.

## Not yet by the rule

The first word of an operand is to be looked for only among what stands above (LMX_semantics :899, :908). At the import's OWN level it is so. At OUTER levels it is not: a Structure
declared at the root after the importing module is still found. By a scan of the sources in the recipe's order (25 December), 48 of 130 bare `import: @X` in the kernel and the
libraries name a root Structure declared after the import: 42 `layout`, 5 `MixData`, 1 `MixDirectory`. It is the same matter as item 15 of `work_plan.md` (the kernel's modules
do not stand in the order of their dependencies) and is decided there once for all names, not for import alone (opus, 25 December).
