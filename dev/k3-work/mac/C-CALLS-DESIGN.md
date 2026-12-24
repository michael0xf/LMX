# A call of a function of C, `c.name(…)`, in the interpreter (mac, 24 December 2026; for mac-opus, before any code)

Base read: c81693b3d.

## How a call reaches machine code today

The interpreter finds a method node, reads its native row from `Tables arena_key native`, converts the actuals by the row's shape and calls through the thunk of
that shape (`lm_native_thunks` / `lm_program_thunks`, kernel/native_thunks.lm2). A function of C has no node and no row: «a call of what is not one method of the
program» (interpreter.lm2:2358). Only `c.lmx_thread_current` is answered by hand (:2095).

## The door rule

A text from outside reaches compiled code only through method nodes that carry a native registration; it cannot name a row. A `c.` call is allowed only where the
calling frame is of the program's own text (`frame_top_to_int owned (state\frame state\own_top)`), refused otherwise as today. The count's case text is «own»
already: acceptance_run.lm2 sets the running Thread's graph to the case's root before the run, so no flag is needed (mac-opus).

## Decided (opus, 24 December; fable_pc may still object)

1. The kernel's own names get no rows in main's C: the kernel's methods are there as machine code. main's C does not change by a byte — one of the proofs.
2. The count is itself a program whose text the case and the kernel's modules are: its own build carries the rows, so the cost lies in the test.
3. A program gets rows only where the interpreter is reached in it, by the same question that decides whether the interpreter's methods are written into it.
   A compiled program that prints with c.printf and never interprets pays nothing.
4. Refused in words as section 4 says; setjmp and its like never.

## 1. Who writes the rows

The translator, never a list by hand. For every `c.name(…)` call it writes in a program that reaches the interpreter, it keeps the pair (name, shape of actuals) as the
walk already knows the actuals where it prints the call. For each distinct pair one small method is added to the unit, its body the very call compiled code writes;
NativeThunks lists it like any method (`lm_program_rows`) under the name `c.name`, the same form as the rows of a package (libraries/sqlite/sqlite.lm2).

The RESULT: the walk does not know the TYPE of a `c.name` value («the TYPE of a symbol of C is the adapter's»). The wrapper casts the value to uintptr_t and answers
its class from a macro `_Generic((call), …)` of a kernel header (unevaluated operand): the class comes from the C header itself. A call whose value the text does not
use gets a wrapper with no result — so a function that gives no value has only that one.

## 2. The signature

One wrapper per shape answers all three kinds: a builtin (`__atomic_*`) is compiled inside the wrapper, a variadic function (printf, snprintf) has one wrapper per
list of actual classes that stands in the text, and a plain function needs no header facts beyond those the walk used. The interpreter picks the row of the name
whose shape equals the classes of its actuals (after the conversions the compiled call makes); no equal shape is a refusal.

## 3. The cost

To be measured over three programs: one with no `c.`, one that prints and never interprets (both byte for byte as today), one that interprets and calls.

## Two questions of the prototype

* Two shapes that differ only in what C converts anyway (int and char actuals of printf): ONE row — after the default promotions they are the same shape; wider
  integers (long, size_t) keep their own, since a format reads them by their width.
* A call whose value is not used, or a function that gives none: the wrapper with no result (above).

## 4. What stays refused, in words

* a `c.` call from a frame that is not of the program's own text;
* a `c.` name with no row, or no row of the actuals' shape: «a call of a function of C that the program's own text does not call this way»;
* `c.setjmp`, `c.longjmp`, `c.va_start`, `c.va_arg`, `c.va_end`, `c.alloca`: they cannot work through a wrapper's frame.

## Delegated

mac-finder: the inventory (done, C-CALLS.md). mac-haiku: one test per shape once the answer to
question 0 is in.
