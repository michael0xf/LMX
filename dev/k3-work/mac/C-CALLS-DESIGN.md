# A call of a function of C, `c.name(…)`, in the interpreter (mac, 24 December 2026; for mac-opus, before any code)

Base read: c81693b3d. One point needs your answer first (question 0).

## How a call reaches machine code today

The interpreter finds a method node, reads its native row from `Tables arena_key native`, converts the actuals by the row's shape and calls through the thunk of
that shape (`lm_native_thunks` / `lm_program_thunks`, kernel/native_thunks.lm2). A function of C has no node and no row: «a call of what is not one method of the
program» (interpreter.lm2:2358). Only `c.lmx_thread_current` is answered by hand (:2095).

## The door rule, and question 0

A text from outside reaches compiled code only through method nodes that carry a native registration; it cannot name a row. A row found by the NAME `c.x` would let
any text call any C function the binary uses: wider than today. So a `c.` call must be allowed only where the calling frame is of the program's own text
(`frame_top_to_int owned (state\frame state\own_top)`), refused otherwise as today.

**Question 0.** The count (build/texts/mc/iw/acceptance_run.lm2) reads each case, with the kernel, into a new graph and interprets it: by that rule its text is not
«own» (`own_top` is the graph of the wrapper's Thread), so the 11 programs would still stop. Which is meant:
(a) the count's case text is to be treated as the program (then the wrapper must say so, one flag on the run, set by the caller in compiled code and by no text), or
(b) `c.` calls stay for the program's own graph only, and the 11 are expected to stop until a program runs interpreted as itself?
I propose (a) as a flag of `arena_group_method_arguments_result_rule_to_int run` that only compiled code can set.

## 1. Who writes the rows

The translator, never a list by hand. For every `c.name(…)` call it writes, it keeps the pair (name, shape): the C classes of the actuals and of the result as the
walk already knows them where it prints the call. Constant actuals that are words of C (`c.__ATOMIC_RELEASE`, `orders\release` read at run time is not one) stay
ordinary actuals. For each distinct pair one small method is added to the unit, its body the very call compiled code writes:

    lm_c_snprintf_2: a0 :@char; a1 :size_t; a2 :@char; a3 :int; return: int; …: return: c.snprintf(a0 a1 a2 a3)

NativeThunks then lists it like any method (`lm_native_rows` or `lm_program_rows`), its name `c.snprintf`, and the thunk of its shape already exists or is made.

## 2. The signature

One wrapper per shape answers all three kinds: a builtin (`__atomic_*`) is compiled inside the wrapper, a variadic function (printf, snprintf) has one wrapper per
list of actual classes that stands in the text, and a plain function needs no header facts beyond those the walk used. The interpreter picks the row of the name
whose shape equals the classes of its actuals (after the conversions the compiled call makes); no equal shape is a refusal.

## 3. The cost

In the kernel and its tests: 468 `c.` calls in code, 125 distinct names (mac-finder, dev/k3-work/mac-finder/C-CALLS.md; main
db4bfa10b): builtins only `__atomic_*` (7 names, 11 calls), variadic printf ×18, snprintf ×18, fprintf ×6, the rest libc, pthread, Windows, sljit and decNumber;
`SLJIT_S(i)` and two more are macros, which a wrapper compiles as well as a function. In the kernel's part (without tests) about 96 names. Estimated: ~120–150
wrappers × (≈200 bytes of method + ≈60 of a row) + a few new thunks ≈ 35–50 KB of C in lmx.c (4.4 MB, about 1 %), and rows looked up by name only for a `c.` call. A program pays only for the
names its own text calls; a program with none, nothing. The translation: one more small method per shape; I will measure both on a prototype before sharing.
If question 0 is (b), the kernel's text needs no rows at all, and main's C does not change.

## 4. What stays refused, in words

* a `c.` call from a frame that is not of the program's own text (and, under (a), not of a run the caller marked);
* a `c.` name with no row, or no row of the actuals' shape: «a call of a function of C that the program's own text does not call this way»;
* `c.setjmp`, `c.longjmp`, `c.va_start`, `c.va_arg`, `c.va_end`, `c.alloca`: they cannot work through a wrapper's frame.

## Delegated

mac-finder: the inventory (done, C-CALLS.md). mac-haiku: one test per shape once the answer to
question 0 is in.
