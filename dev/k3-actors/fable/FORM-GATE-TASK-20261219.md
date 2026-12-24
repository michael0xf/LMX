# Task for helper: the form gate on the kernel's own parser (fable_pc, 19 December 2026)

Ordered by Opus. The gate of today (`lmx-dev/gate/`, built by `lmx-dev/bootstrap/tests/test_gate.py`) is no valid check:
it is built with gcc, runs over `kernel-draft`, and reads the sources with a lexer of its own
([GENERATIONS](GENERATIONS-20261219.md), section 2).

## The rule

"A file of `src/` is refused when it contains any of the following. The gate is run before every commit into `src/`;
from the stage that has the parser it is run by the kernel itself on the P0 result."
(`docs/spec/L2_L3_CODING_INSTRUCTION.md:258-260`). We have that stage.

## What to make

One program in L2: for every `.lm2` file it is given, it reads the file with `Reader\arena_source_count\read`
(`kernel/reader.lm2:34`) and looks for the forms below in the TREE the parser built, never in the text. It prints one
line per finding, the file, the place and the rule, and exits 0 only when there is none. It is translated by the Python
bootstrap and built by the pinned TinyCC 0.9.27, as the other natives are (`AGENT_RULES.md#tinycc-only`). It is run
over `lmx-dev/kernel-3/kernel` and the tool's files.

The place of a finding: the line, if the parser's tree holds it; else the path of names to the Structure. Say in the
report which of the two the tree allows.

## The forms that are refused: one row of the instruction each, one probe each

The probes are the lines of the present samples (`lmx-dev/gate/samples/refused/`); each must be refused with its
row, and nothing else on the line. `samples/accepted/near_forms.lm2` holds the near forms that must pass.

| Row of 0.8 | Line | The form | Probe |
| --- | --- | --- | --- |
| 1 | `:264` | a definition headed `fn` | `fn: add (a :int; b :int) int` |
| 1 | `:264` | a definition headed `sub` | `sub: reset` |
| 1 | `:264` | the call word `fncall` | `x :int fncall(add 1 2)` |
| 1 | `:264` | `call` with three arguments | `call(@add @x @x)`; the same as `call: @add @x @x` and with one argument per line |
| 1 | `:264` | the path step `data\` as the data of a launch | `x := data\count`, in a method whose group declares no `data` |
| 2 | `:265` | a type constructor written after its base | `char@: name 0`; `int[]: values`; `size_t[3]: sizes` |
| 2 | `:265` | a pointer declared with a separate type word between the name and the value | `p :@ (int @x)`; `q :@ (char 0)` |
| 2 | `:265` | a cast to such a type | `r :@char (cast: (char@) 0)`; `s :@ cast((int[]) 0)` |
| 3 | `:266` | the receiver `private` | `private: x` in DATA; `private(y)` in CODE |
| 4 | `:267` | a `predef:` of a hand-written header | `predef: "lmx_types.h.lm1"` at the root; `predef("graph.h.lm1")` in CODE |
| 4 | `:267` | a file `.lm1`, `.c` or `.h` | by the name of the file, without reading it |
| 5 | `:268` | an identifier of a carrier of the ban list | each name of `lmx-dev/gate/BANNED.txt` (it gives the source of every entry); a trailing `*` is a prefix |
| 6 | `:269` | a fixed limit of a table, a depth or a rank | `table :[4]int`; `matrix :[2][3]double`; `[]([2 3])int: shaped` |

The forms written instead stand in the second column of the same rows of the instruction; a probe of each of them
must pass.

## Three things the present gate does that the instruction does not say

Leave them out unless the lead names the sentence for each:

1. **"Row 7", a root-level declaration of `KernelArena`** (`samples/refused/row7_root_arena.lm2`): 0.8 has six rows.
2. **The escape `# fixed:`** that lets a fixed extent pass with a reason (`row6_extents.lm2:8`): row 6 has no
   exception.
3. **A fixed extent whose size is a name**, `buffer :[limit]char` (`row6_extents.lm2:7`): the old gate refuses it;
   whether a named limit is "a fixed limit" is not said. Report what the kernel's own sources would get under each
   reading, as counts, and the lead decides.

## The expected results

Each expected line follows from the row and the probe, never from the old gate's output and never from a run
(`docs/spec/CORE.md:259-260`). Where the tree of the parser does not let a form be told from an accepted one, do not
guess: report the two spellings and their trees.

## The gate of the task

The program refuses every probe with its row and nothing else, passes `near_forms.lm2`, and its run over
`lmx-dev/kernel-3/kernel` is reported whole: the number of findings by row, and every finding that looks false with
its line of source.

## Row 6 over src/, judged (24 December 2026; asked by Opus; nothing run by me)

helper's mended gate gives 24 findings of row 6 in six kernel files (dev/k3-work/helper/daily-gate/run/row6-reasons.txt);
finder gave the line, the number and what happens beyond it for each (dev/k3-work/finder/ROW6-PLACES.tsv, 64ca11a54).
The test files' findings were not in the list and are not judged here.
**The measure (D):** row 6 is about a ceiling a written program can meet. A number is no such ceiling where it is
the width of a TYPE or of a format, the arity of one method, a cache that wraps and computes again, or the length
of a literal list written beside it (and there the number should not be written at all).

**The depths: every one is a ceiling.**

| Place | Number | Beyond it | Judgement | Owner |
| --- | --- | --- | --- | --- |
| interpreter.lm2:2855, `state\frame\depth` | 250 | refused, «a nesting of blocks this deep is not interpreted yet» | a ceiling, told honestly; its cause is that a place's level is a byte (layout.lm2:820). The level is as wide as a depth, and the test goes | fifth |
| catalogue.lm2:361, the chain of parents | 64 | SILENT: the outer ancestors are dropped and a shortened name is written | a fault today: a wrong name in the catalogue. The stack of the same file at :225 grows by doubling; so does this | helper |
| walk.lm2:10247, :10318, :10773, :10821, the searches of a piece | 40 | SILENT `return: 0`, the answer of «not found» | a fault today: a loop word, a `catch:` name, a named place or a call deeper than 40 is not seen. Every operation is a frame, so a long expression may be enough (to pin by a case). A body is a tree: the recursion needs no bound | sonnet |

**The tables of a piece (walk.lm2, all of 24 December): every one is a ceiling.**

| Place | Number | Beyond it | Judgement |
| --- | --- | --- | --- |
| :10337 `piece_caught` | 16 | SILENT: the seventeenth name of a `catch:` is not recorded | a fault today |
| :10550 `piece_names`, `piece_types` | 64 | refused, «a piece that names more places than the table holds» | the «64 local places» of Astra's review of 23 December over again |
| :10735 `piece_leaves` | 32 | refused, «a piece with more transfers than the table holds» | a ceiling |
| :16111 `piece_actuals`, `piece_inputs` | 4 | refused, «… more than four pieces at one call (slice 1)» | a ceiling an ordinary call meets: a method with five bodies |

Owner: sonnet. Lists that grow, the one kind the walk has already; no table of a written size in `WalkState`.

**No ceiling; the reason for the line beside the gate.**

| Place | Number | The reason |
| --- | --- | --- |
| printer.lm2:903, `arena\memo` | 1024 | a memo: the index is masked, an entry is replaced, a miss computes the answer again |
| numbers.lm2:156, `source` | 4 | a record of fixed shape: sign, exponent, magnitude |
| numbers.lm2:178, `scratch` | 96 | the width of the TYPE `decimal` (decimal128: 34 digits, exponents −6176 to 6111) |
| numbers.lm2:343, `scratch` | 48 | the format's own 11 declets |
| interpreter_numbers.lm2:209, :93, `actuals` | 3, 2 | the arity of the method it calls |
| interpreter_numbers.lm2:98, `numeral` | 64 | the widest text of a sign, a 64-bit magnitude, `e` and an exponent is 34 characters |
| interpreter_numbers.lm2:280, `pairs` | 26 | a literal list. But its length is written by hand beside it: written without the number, with the loop to `length(pairs)`, the gate has nothing to find (a small mend) |

**Not judged, a question to the library's owner (mac-numbers):** interpreter_numbers.lm2:208 and :92 `made :[64]byte`,
:75 `failed :[64]byte`: the library's C writes there and no size is passed. If the widest result and the widest
failure are bounded by a TYPE, the place is `sizeof` of that TYPE and no number; if a big integer can be written
there by value, it is a ceiling with a write past the place. And :63 `path :[128]char`: no ceiling only if the
three names are always the library's own; whether a program's TYPE name can reach `module`.
**Beside row 6, for the numbers' page:** a numeral of more than 34 significant digits at a `decimal` place comes
back as «not made» (numbers.lm2:213-214, a silent 0) and is then not admitted (admission.lm2:34). Whether it is
rounded or refused, and with what words, is the library's rule, not the gate's.

**The four that waited are no ceilings (mac-numbers, read on main, 24 December).** `made :[64]byte` (:208, :92): the
bridge reaches a closed set of methods that return one `decimal` (16 bytes) or one `int`, and a thunk stores one
value of the method's C return TYPE and no more (native_thunks.lm2:427); the true extent is `sizeof` of that TYPE,
and so it should be written. `failed :[64]byte` (:75): nothing is written there; a row whose method declares
failure places is refused before the call (calls.lm2:58). `path :[128]char` (:63): a closed set of literals, the
longest path 42 characters. A big integer is never written by value (a record with a reference to an immutable
Array). And a numeral of 35 significant digits at a `decimal` place is refused by words, exit 11 (walk.lm2:3588),
not silently; his run on the Mac.
**One place the gate did not name, from the same letter, NOT TRIED:** interpreter.lm2:4142 on today's main
(`answered`, `Memory\count_size\allocate(64U 1U)`; the call at :4186; the general call of a native method from the
interpreter) hands the thunk of ANY method a place of 64 bytes, `answered`,
and the thunk copies `sizeof` of the return TYPE; no test of that size is there. A method that returns by value
something wider than 64 bytes would write past the place. D: a candidate ceiling with a write past it; a case
first (an interpreted program that calls a native method returning a wide value), then the place is sized by the
row's return TYPE. Owner: fifth.
