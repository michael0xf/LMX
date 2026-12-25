мера: эмиттер достигнут тестовой дорогой (L1 текстом, прочитан второй раз), это не дорога работающего приложения.

# SLJIT census, 25 December (sonnet; main b308e67dc, `tests/sljit_emit.lm2`, plain entry `method\compile`)

Census run: haiku's `sljit-census` over 680 acceptance rows. A method is (the text of its module, its path), counted once however many programs carry it.
**2688 methods, 397 written (15 %).** The kernel's modules give nothing: each alone is refused by `sys.translate`. One text failed (`disabled_places`).

## By the first unwritten form, and whether an application's road would meet it too

The application's own road to C already reads its L1 back with the one Reader (`kernel/translator.lm2:155-188`, then `L1Unit`). So the graphs the emitter gets
from the test road are the graphs an application has. What differs is the ENTRY the census called: the plain `method\compile`, which has no linker.

| first refusal | methods | would an application meet it |
| --- | --- | --- |
| entry: a TYPE of a formal or of the result | 650 | yes |
| `cast` | 648 | yes |
| local declaration | 604 | yes |
| call by translator label | 289 | in part: a call inside the unit is refused only because the plain entry has no linker (the draft links them, `docs/runtime_server/sljit/links.lm2`); a call of a compiled kernel method is met |
| entry: more than 4 formals | 20 | no: the plain entry's limit (the draft takes 68) |
| `/`, `%`, `<<` | 8 each | no: the plain ABI (`n[4] = 0`) refuses division and variable shifts, the guarded one writes them |
| `var++`, `++var`, `--var`, `lm_cx_x` | 6-8 each | not checked |

## Everything a method needs, not only the first thing (a sample: every fourth text)

190 texts, 103 of them with methods, 1035 methods, 160 written. L1 dumped by a copy of the census that prints `sys.translate`'s `l1` (`census/dump.sh`);
needs read from the text by `census/needs.py`. The count agrees with the census on every written method (none of the 160 shows a need); 30 unwritten ones show
none (operators and the like). It reads text, so it is an estimate of what would open, not a measure.

| added | unwritten methods opened (of 875) | share of a program's methods written, each program weighing one (now 18 %) | programs written whole (now 4 of 103) |
| --- | --- | --- | --- |
| integer widths (`char uchar short uint size_t longlong ulonglong`) | 197 (of them 165 in one test, `family_types`) | 22 % | 5 |
| pointer TYPEs | 16 | 21 % | 4 |
| calls inside the unit | 57 | 25 % | 12 |
| widths + calls inside the unit | 261 | 30 % | 13 |
| widths + pointers + calls inside the unit | 388 | 36 % | 16 |
| pointers + calls of compiled methods + string literals | 214 | 37 % | 16 |
| widths + pointers + both calls + strings | 690 | 61 % | 43 |
| the same + record fields + `sizeof` | 754 | 85 % | 75 |
| the same + reals | 809 | 89 % | 81 |

`needs.py` also prints a greedy order by methods: widths (+227, counting methods that need widths alone or nothing), then calls inside the unit with pointer
TYPEs (+191), then calls of compiled methods with strings (+302), reals (+53), record fields (+33), `sizeof` (+33).

## What I take (first slice)

**Integer widths in the emitter.** One family of TYPEs, the most methods for the fewest forms, no change of the kernel, needed by every later step, and each
width is proved against C by the existing way of `sljit_int`. Its limit, said plainly: most of the gain is one conversion test; by whole programs it moves 4 to 5.
`cast` alone is not it: casts to pointer TYPEs open nothing without calls out.

**The road of the application is not a condition of this slice** (the L1 graphs exist there). What an application lacks is design slice 1: the emitter in the
kernel's build and the arena's native row. No form count moves that; it can be taken whenever Opus wants the design's order instead.

**After widths, in this order:** the linker for calls inside the unit (4 to 12 whole programs on its own); then design slice 3 (pointers, calls of compiled
methods by their rows, string literals, record fields), which is where programs open in number (16 to 75).

## The first slice, done (the same 190 texts, the same count)

мера: эмиттер достигнут тестовой дорогой (L1 текстом, прочитан второй раз), это не дорога работающего приложения.

**160 → 362 methods written of 1035 (15 % → 35 %), none lost; programs written whole 4 → 4** (103 with methods). In the gain: the integer widths, and `x++` on a
local, which the emitter refused for `int` too (the L1 writes its operand in a group, `(x)++`).

What is in `tests/sljit_emit.lm2`: every integer TYPE by the kernel's own marks (signed or unsigned, its bytes); 1 and 2 bytes have their own kinds, so
`move` gives the sized, extending instruction wherever a value is loaded or stored, and `plain` answers where only «is it an int» is asked; the TYPE of an
operation is `Static`'s (`made`, `arithmetic`); unsigned compare, shift, division and remainder. A pointer to an element of 1 or 2 bytes is still refused.

Proof: `tests/sljit_widths.lm2` (16 methods, every pair of 17 edge values: C = interpreter = SLJIT, plain ABI), `sljit_int` and `sljit_wide` unchanged. Division,
remainder and variable shifts exist only in the guarded ABI: checked there by a scratch module over the draft's live road (290 pairs, C = interpreter = SLJIT); it
is not a case of the table. That check found one fault of mine (a compound assignment of 2 bytes set its old value aside with the sized move).

The runtime draft (`docs/runtime_server/sljit`): on main its check does not translate (`SljitEmit\cell_of\real` is named `floating` since the TYPE `real`); the
three files with that call are renamed in this share. Its compound check fails on main the same with either emitter (`interpreter gap counts(0 0) = 0 expected 20`);
with it skipped, every other check of the draft says the same with my emitter as with main's. Built with the pinned TinyCC (its README says GCC).

## With the calls inside a unit (the same 190 texts, kernel 212, each method compiled as a unit: `SljitUnit`)

мера: эмиттер достигнут тестовой дорогой (L1 текстом, прочитан второй раз), это не дорога работающего приложения.

**407 of 1035 methods written (39 %; 160 before the widths, 362 with them), none lost. Programs written whole: 10 of 103** (4 before; the table above said 13 for
widths with calls). A program's methods written, each program weighing one: 27 %. Short of whole: by one method 40 programs, by two 22, by 3-5 16, by more 15.
What stops those one or two short first: a local declaration (36), a cast (16), a call of a compiled method or of a method the unit does not take (16).

## Slice 3, step 1: pointer TYPEs (the same 190 texts)

мера: эмиттер достигнут тестовой дорогой (L1 текстом, прочитан второй раз), это не дорога работающего приложения.

**416 of 1035 methods (407 before), whole programs 10 of 103 as before; none lost.** What stops the programs one or two methods short now: a call of a compiled
method (65), pointer locals 4, casts 0. Also mended: a formal written as a declaration (`x :@KernelLmx`, the way `lm0_graph` stands) was skipped by the plain
entry while the C function takes it; it is taken now. Still not taken: two names in one pointer formal (`@T: x y`).

## Slice 3, step 2: compiled methods by their rows, string literals (the same 190 texts)

мера: эмиттер достигнут тестовой дорогой (L1 текстом, прочитан второй раз), это не дорога работающего приложения.

**Whole programs 10 → 24 of 103 (4 before all of this); methods 416 → 567 of 1035.** The first form that stops each of the other 79 programs (and how many
have it at all): a record field `x\field` 24 (32); address-of `@` 18 (22); a call still refused 15 (25); a local declaration 8 (13); the plain entry's
formals or result 5 (14). Next: record fields (step 3 of SLJIT-SLICE3.md), offsets from the L1 unit's `struct:` blocks.

Mended on the way: a row table is walked by the struct the C prints (`c.lm_native_row`), not the kernel's mirror, and a row with no path is skipped (both
crashed the census on 8 texts).
