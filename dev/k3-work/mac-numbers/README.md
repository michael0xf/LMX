# mac-numbers: state, 23 December 2026

Numbers that C does not have: `decimal`, `real`, big integers, `**`. Task: [START.md](START.md). Design:
[fable_pc's sheet](../../k3-actors/fable/NUMBERS-LIBRARY-20261223.md). The Windows session's notes:
[../numbers/README.md](../numbers/README.md).

**Where it stands:** slice 0 (the three probes) is done on the Mac; (a) also on Linux and win32. No library code yet.
Slice 1 waits for one decision: the kernel does not take a C TYPE as the result of a method.

## (a) TinyCC builds the C of decNumber: yes

`decContext.c decQuad.c decNumber.c decimal128.c`, each with `-Wimplicit-function-declaration -Werror`, without and
with `-Wall`, `-c`: exit 0 and no message.

- Mac, TinyCC 0.9.28rc (AArch64), run here: 8 of 8.
- Linux LP64 and win32, TinyCC 0.9.27, run by `haiku` in WSL on c07bed1ec: 16 of 16.

## (b) A recipe names the C sources of a library: the field travels, the scripts must read it

A new field `sources: "decContext.c" "decQuad.c"` in a row of `targets:` is written by the tool into `lmx.build`
(`mac.sources=decContext.c decQuad.c`), with no change of the kernel. `tools/lmx_dev/target_row.sh` reads only
`switches` and `libraries`: the scripts would have to read `sources`. The row does not say where the files stand; the
probe adds the folder and `-I` itself.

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
