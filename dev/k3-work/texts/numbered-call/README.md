# `(i)name(...)`, a call of an occurrence of a bare name, for 230

`python3 -I apply.py KERNELFOLDER` (walk.lm2, interpreter.lm2), after import-code.

Rule: LMX_semantics.en.md :377 («When a name repeats, select the occurrence explicitly») and :1184. The number is taken at the nearest level that has the name: among the members of the group and of the groups above it, or among what the `import:` lines of that level expose, source after source in the order written. An `import:` of the method itself is nearer than its group.

- Translator: the word is written as the path to the same method, `Owner\(i)read()`, with the actuals of the call as they stand; the path was known already.
- Interpreter: asks the same search and calls the method found.

Proof (k234, over the stack of 229 with merge-held, dispatch and import-code): generations 2 and 3 equal, C 56351fd0bf7d741b, 48 graph prototypes, strict pointers clean. Six rows in ACCEPTANCE-ROWS.tsv, the five numbers the same by both roads.

Owed, refused by words:
- a constant by its number from an import, `(1)k`;
- such a call as a statement of its own, not asked yet;
- `import: @(A\G)` where G holds methods: refused by the translator with or without a number, while `A\G\(1)read()` answers.
