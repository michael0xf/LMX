# i386 acceptance tests made machine-computed (for opus; astra-1's `machines/acceptance-i386.md`, base 18faae8e54)

`apply_i386_tests.py TESTS_DIR` changes six tests of `lmx-dev/kernel-3/tests` by anchors (six edits, each old text exactly once; a second run refuses):

| test | change | expectation on every machine |
| --- | --- | --- |
| sizeof_pointed | returns `sizeof(pointed) - sizeof(@)` | 0 (the acceptance row changes from 8 to 0: `ACCEPTANCE-I386-ROWS.tsv`) |
| interpreter_sizeof | case 6 expects `sizeof(size_t)`, not `8ULL` | the machine's size of `size_t` |
| interpreter_check | the size sum 8080804 is computed by the same formula on the machine | 8080804 on 64 bits, 4040404 on 32 |
| memory | `checkpoint` fills the open block by the existing `arena_to_size_t\fill(arena)` before its mark (refusal 21) | 0 |
| ownership | the room steps by `sizeof(@)` (13 allocations need 13 × sizeof(@) bytes: 13 refusals on each machine; the test wants at least 8) | 0 |
| stack_left | the stack of 20 levels is at least `20U * sizeof(@)` below the top (one return address per level); one comment line says why (opus confirmed the threshold) | 0 |

Seventh test, `apply_i386_leak.py` (for the next part; the six lie in 222 already): `interpreter_turns_hold` takes its first measure after the third turn
(was the second), on every machine, with one comment line; the measure after the fortieth turn is unchanged; the expectation stays 0 (astra-1's
last section of acceptance-i386.md, f36c47f951).

OPEN (opus: leave them, name them here): the five float expressions of `interpreter_check` that TinyCC rounds differently on i386 (astra-1's note:
lines 166, 170, 187, 203 give 100000001 where 100000000 is expected; line 177 gives 300000011 where 300000000 is expected). The stage of the rounding is
not set. These five stay red on i386 under TinyCC; the other cases of the test are machine-computed.

Run on the base product (64 bits): the six tests, in the window (`build/mac-haiku/i386-tests/out-*`, the runner is `build/mac-haiku/i386-tests-run.sh`):
the result is pending in the queue. On i386 helper runs the same tests.
