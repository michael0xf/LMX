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
