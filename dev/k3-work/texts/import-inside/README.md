# import-inside (232): what an imported module imports itself is no second bearer of its names

LMX_semantics 5.4.1: `import(@A)` takes the constant declarations of the root of A; the names of A's own `import` are A's frame. In 231 `PlanB: import: @GridA` with a `filter` of its own, imported by
Probe, was refused at `filter\set()`: «the name is declared more than once at this level» (the LMX Commander: NcGpsUi, NcGpsPlan, NcGrid).
Cause: walk.lm2 `state_holder_name_own_to_int\doubled_found` asked the level where the found Structure stands for a second bearer, though the look had not passed that level: it came there by an
`import:` line. Mend: a level that is not above the place of the look is not asked.

`python3 apply.py KERNEL`, over 231 (c2409cf9d). Six programs, two of them real ambiguities that stay refused.
State (29 December, macOS, together with copy-empty, import-inside first): three generations equal, C 5661e364bed2fe19, 48, pointers clean; own rows 17 of 17 of both parts; the interpreter's twins
right as far as asked. With the later copy-empty: C 6a5c96e81fc0ca3e, 19 of 19. Neighbours are being asked by mac-haiku.
The six modules (MixJournal, MachinePair, TreeChannel, MixGuard, MixPins, MixRoster) are no case of it: each has a name of its own beside a DIRECTLY imported one (`State`, `setup`, `session`, `start`,
`pair`), so their refusal is right and the full names stay (mac-haiku, by the texts of c2409cf9d; to be confirmed by a translation).
Owed, refused in 230 too: `(i)name\step` of a name that only `import:` lines give, «An occurrence `(i)name` of a name that no local declares is not written yet in a method».
