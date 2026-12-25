# mac-numbers: state, 23 December 2026

Numbers that C does not have: `decimal`, `real`, big integers, `**`. Task: [START.md](START.md). Design:
[fable_pc's sheet](../../k3-actors/fable/NUMBERS-LIBRARY-20261223.md). The Windows session's notes:
[../numbers/README.md](../numbers/README.md).

**Where it stands (the evening of 23 December).**

- Slice 0, the three probes, is done on the Mac; (a) also on Linux and win32. What follows below is its report.
- **Slice 1 of `Decimal` waits for one thing:** a C TYPE as the result of a method, which examples writes (opus). No face
  through `out :@c.decQuad` is written meanwhile (fable_pc).
- `**` of `int`, `double`, `ldouble` by an integer power: [libraries/numbers/power.lm2](lmx-dev/libraries/numbers/power.lm2),
  its test ran on the Mac, exit 0.
- The values of `decimal` by decNumber's C functions, ten checks known beforehand:
  [tests/decimal_values.lm2](lmx-dev/libraries/numbers/tests/decimal_values.lm2) (mac-haiku), ran on the Mac, exit 0.
- The rows of the three tables, as content: [TABLES.md](TABLES.md). The kernel has no place for them yet.
- **For opus to merge:** [tools/](tools/) (the scripts read `sources:`, a case names them in `<test>.sources`),
  `lmx-dev/libraries/` and [ACCEPTANCE-ROWS-numbers.tsv](ACCEPTANCE-ROWS-numbers.tsv). Not run in WSL.

A test of the library on the Mac, from the root of the checkout:

```sh
python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 1 "mac-numbers: test" -- \
    sh dev/k3-work/mac-numbers/lmx-dev/libraries/numbers/tests/run.sh \
    dev/k3-work/mac-numbers/lmx-dev/libraries/numbers/tests/power_check.lm2 NumbersPowerCheck build/mac-numbers/power
```

## (a) TinyCC builds the C of decNumber: yes

`decContext.c decQuad.c decNumber.c decimal128.c`, each with `-Wimplicit-function-declaration -Werror`, without and
with `-Wall`, `-c`: exit 0 and no message.

- Mac, TinyCC 0.9.28rc (AArch64), run here: 8 of 8.
- Linux LP64 and win32, TinyCC 0.9.27, run by `haiku` in WSL on c07bed1ec: 16 of 16.

## (b) A recipe names the C sources of a library: the field travels, the scripts must read it

A new field `sources: "decContext.c" "decQuad.c"` in a row of `targets:` is written by the tool into `lmx.build`
(`mac.sources=decContext.c decQuad.c`), with no change of the kernel. `tools/lmx_dev/target_row.sh` reads only
`switches` and `libraries`; the copy in [tools/](tools/) reads `sources` too. A recipe names the files from the folder of
the libraries (`decnumber/decQuad.c`), which the caller gives in `LMX_LIBRARIES`.

## (c) A place of a C TYPE by value

All programs are in [probes/](probes/). From the root of the checkout, one command runs the first eight:

```sh
python3 -B dev/k3-work/texts/window/window.py run --jobs 1 --minutes 4 "mac-numbers: probes" -- \
    sh dev/k3-work/mac-numbers/probes/run_probes.sh build/mac-numbers/probes
```

Run on 301aeab24, the tool of its seed. «Ran» means built by TinyCC on the Mac and executed.

| Program | What it asks | Observed |
| --- | --- | --- |
| `place_local` | `timespec` (16 bytes) as a local, copied by `:=` | ran, exit 0 |
| `place_input` | `timespec` as an input by value | ran, exit 0 |
| `place_result` | `return: c.timespec` | **not translated**: `call_result make` |
| `place_result_ptr` | `return: @c.timespec` | **not translated**: `call_result take` |
| `control_result_ptr_int` | the same form with `@int` | ran, exit 0 |
| `place_sum` | `s :c.decQuad a + b` | translated; TinyCC refuses `decQuad s = a + b;`: «invalid operand types» |
| `place_dec` | `decQuad` as two inputs and the result | **not translated**: `call_result make` |
| `place_dec_ptr` | `decQuad` inputs by value, the sum through `@c.decQuad` | ran, exit 0: `0.10 + 0.20` is `0.30` |

So: locals and inputs stand. A result whose TYPE is a C TYPE does not, by value or by pointer. The refusal is in
`walk.lm2` at :8719 (`state\stepped != 0`), set by `state_group_to_ref_lmx\result` (:8374) where the walk knows no TYPE
for the description (read, not traced by a run). An operator on two such places is printed as written and only the C
compiler refuses it, so for signs (slice 4) `decimal` has to be a TYPE the kernel knows.

## A find beside the probes

`probes/array_to_c.lm2`: `text :[8]char "abc"` handed bare to `c.strcmp` is printed as `strcmp(text, "abc")`, where
`text` is the Array's header (`KernelLmx *`); the tool takes it and TinyCC refuses («incompatible pointer type»).
`@text[0]` gives the bytes. I found no sentence that says what a `c.` function gets from an Array; not judged here.

## Not run

Probes (b) and (c) on Linux and win32. Nothing of the interpreter.

## Names

The kernel names no field, local, method or Structure by a word that has become a TYPE (`real`, `decimal`, `bigint`): every place of such a name marks the word as met, and then each sign of the whole program is typed. A field of the kernel named `real` cost 6.4 % of the calls of a translation of the kernel (measured 25 December, slice 2 of `real`; `dev/k3-work/mac-numbers/tools/rename_real_word.py` renames them). A new TYPE word means the same pass over the kernel's names before it is shared.

## `import: @sys.platform`, not `import: sys.platform.*` (25 December, the author)
`.*` stands only after the name of a package (`import: math.*`); a Structure inside a package is opened by its address, `import: @sys.platform`, `@db.sqlite\code` (LMX_blog/2026-12-25-import-star-is-for-a-package.md). `spelling/` keeps the old walk for the history: only its `sys` and `platform` were taken (216). `import-at/` was the first try with a walker of its own; `import-f/` replaces it.

## The source of an `import` is an address (`import-f/`, over coder's F)
One function answers it for F, the builder and the translator: `Builder\arena_operand_owner_to_ref_lmx\source`. `apply.py KERNEL` lays the edit over a kernel folder (it stops if a block it replaces is not there). The first word is a package with the dot, else the nearest declaration back and up; at the operand's own level the declarations, then what the imports written ABOVE its line expose (semantics 15.3.2); each word after `\` is a Structure of the one before. A program's bare `@K` does not reach a kernel Structure without the dot.
An outer level is asked in full, its own `import:` too, by the builder's pass as well (`import_at_outer*`): without that the pass bound `p :@T 0` to the root's `T` that the import hides.
NOT WRITTEN: an `import:` statement in a method's body, with any source (`import_at_outer_body.lm2`, no row: «A call of a callable reached by a step is not written yet in this position. import»).
A call of a name that no import supplies is refused by the translator as «A call of a method reached through a path is not written yet», not as an undeclared name.

## wwm (waits for import and include on F)
Rings of its ten files: wwm↔peer, wwm↔exchange, route→fields→peer→wwm→route. A ring is the case that shows whether each file's graph is built once. 15 lines `import: @MixData|@MixDirectory` become `import: @store.MixData|@directory.MixDirectory`.
