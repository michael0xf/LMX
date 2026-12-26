# i386 acceptance tests made machine-computed (for opus; astra-1's `machines/acceptance-i386.md`, base 18faae8e54)

`apply_i386_tests.py TESTS_DIR` changes six tests of `lmx-dev/kernel-3/tests` by anchors (six edits, each old text exactly once; a second run refuses):

| test | change | expectation on every machine |
| --- | --- | --- |
| sizeof_pointed | returns `sizeof(pointed) - sizeof(@)` | 0 (the acceptance row changes from 8 to 0: `ACCEPTANCE-I386-ROWS.tsv`) |
| interpreter_sizeof | case 6 expects `sizeof(size_t)`, not `8ULL` | the machine's size of `size_t` |
| interpreter_check | the size sum 8080804 is computed by the same formula on the machine | 8080804 on 64 bits, 4040404 on 32 |
| memory | `checkpoint` fills the open block by the existing `arena_to_size_t\fill(arena)` before its mark (refusal 21) | 0 |
| ownership | the room steps by `sizeof(@)` (13 allocations need 13 × sizeof(@) bytes: 13 refusals on each machine; the test wants at least 8) | 0 |
| stack_left | the stack of 20 levels is at least `20U * sizeof(@)` below the top (one return address per level) | 0 |

Not in this change: the five float expressions of `interpreter_check` that TinyCC rounds differently (astra-1: the stage is not set), and the
choice of the `stack_left` threshold: the language promises the call stack, not the size of a frame (`docs/spec/LMX_semantics.en.md:2600`);
I read the promise as one return address per level (`sizeof(@)`). opus to confirm.

Run on the base product (64 bits): the six tests, in the window (`build/mac-haiku/i386-tests/out-*`, the runner is `build/mac-haiku/i386-tests-run.sh`):
the result is pending in the queue. On i386 helper runs the same tests.
