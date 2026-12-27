# A function of C with `...` called from interpreted text (27 December 2026)

D, mine, for 228; asked by Opus. On the tree of 226 a script in the Commander may write `c.printf("%s\n" name)` and
may not write `c.printf("%s %d\n" "x" 42)`: «a call of a function of C that the program's own text does not call
this way: c.printf: void @ @ int». No code.

Read: the book, semantics 16, 16.1, 16.1.1, 16.3; `docs/spec/L2_spec_en.md` :942 and 20.1 (:969-971);
`kernel/native_rows.lm2:690-716`; `tools/lm3/README.md:63-68`. I ran nothing. What I say of C's `printf` and
`scanf` and of the calling conventions is what I know of C99, not something read here.

## The rule is in the documents already; it is the adapter's

- L2 specification :942: «`c.name` selects a foreign C symbol; its adapter defines arguments, result, and
  ownership».
- 20.1 (:971): «For C `...`, the adapter receives one ordinary Array argument, `varargs :[]lmx`: an Array of
  pointers to typed Structures. Its native specialization reads the elements in order and forms the finite C
  argument list with C default argument promotions. The Array remains one LMX actual».
- Semantics 16.3: «Native entry addresses and generated C function signatures are determined by actual calls … A
  known call invokes its C function directly; a dynamic call selects a suitable existing variant».
So today's refusal is the last sentence at work: a script's call is a dynamic call, and no variant of that shape
exists. Nothing is wrong in it; it is only narrow.

**Opus's thought is taken, as the adapter of one family, not as a rule about `...`.** A variadic function is served
on a dynamic call when its ADAPTER can form the C calls itself out of the typed Array. The adapter of the `printf`
family can, because C defines that family by its format: one conversion, one argument. So the general sentence is
«a dynamic call of a variadic function goes to its adapter», and «served by its format» is what the printf
family's adapter does.

## The adapter of the printf family

- **One method of a fixed shape:** the function, the format, `varargs :[]lmx`; it gives the function's result.
  Inside, the format is walked, and each conversion goes with its one argument to the function itself, in one of a
  few written calls (an `int`, a `long`, a `long long`, a `size_t`, a `double`, a `long double`, an address). The
  same C text on every platform; no libffi, nothing of a third party.
- **Each conversion is a receiving place of its C TYPE.** The argument is admitted into it by the conversion table
  of the actor that runs the code, after C's default promotions; where there is no route (`%s` given an `int`)
  the call is refused by words that name the conversion and the TYPE. This is the check the book asks of the
  interpreter at the C boundary (16.1), and it is more than C gives.
- `*` for a width or a precision: the number is written into the conversion. `%n` and a numbered `%1$` are refused
  by words. The result is the sum of the pieces; for `snprintf` the count that would have been written.
- An argument that is an Array of `char` is never read beyond its length.

## Who has such an adapter: the binding says, not the door

The door must not know a name. The row of a function in its binding says that its `...` is a printf format and
where the format stands (20.1: «Library annotations … are resolved from that declaration»). By that row come
`printf`, `fprintf`, `sprintf`, `snprintf`, and a library's own (`gzprintf` of zlib) with no line of the kernel
for it.

## scanf, and a variadic function of a user's library

- **The scanf family** is defined by its format too, and is simpler in shapes: every argument is an address, so
  one written call serves every conversion. The place behind the address must be exactly of the conversion's TYPE,
  since the function stores through it; the input position is the stream's, and for `sscanf` is kept inside the
  adapter. Not in the first slice: the scripts of `tools/lm3` read their words by `c.scanf` with one conversion,
  which one shape serves today, and they stop when plan item 42 gives them parameters.
- **Any other variadic function** has no adapter that could form its calls, and is refused by words as today. The
  words name the two ways: a call of that shape in the program's own text, or an adapter in the library's binding.

## Where it stands, and `sys.translate`

- In the C door, once: asked before the refusal «does not call this way». The compiled road is not touched: the
  translator writes the direct call with the finite list, as 20.1 says.
- **The same method serves machine code made at run.** It has a fixed shape, so code that `sys.translate` makes
  calls IT. A direct variadic call from such code would follow each platform's own convention for `...`, which is
  exactly what the adapter spares us.

## Judge

Rows on the interpreter's road and by `sys.translate`: `c.printf("%s %d\n" "x" 42)` prints `x 42` and gives 5;
each of the written calls once (`%ld`, `%lld`, `%zu`, `%f`, `%Lf`, `%p`); `%*d`; `%s` given an `int` — words;
`%n` — words; `c.snprintf` into three bytes gives the full count; a variadic function with no adapter — today's
words. The compiled road: the C of every program byte for byte as before.

## Not asked of the author

No rule changes: the adapter of a C symbol «defines arguments, result, and ownership», and `...` already comes to
it as one Array. He is told that `printf` of any shape will work in a script.

## Two choices of the writing, and one caution for each (27 December, later; Opus; sonnet writes it; D, mine)

Accepted by Opus. sonnet writes the adapter with two choices of its own:
1. **The declaration is a written call.** LMX has no declaration of a C function, so the line of the doors' list,
   `c.printf(fmt va)` with `va` of the TYPE `[]lmx` last, is the binding: it says that the argument before `va` is
   a printf format. No table of names.
2. **The finished text goes to the function once.** Each conversion is formatted into a buffer by `snprintf`, and
   the function itself gets the whole text by `"%s"`; its count and its bounds stay its own.
Nothing in the book speaks against either. Each has one case that must not pass in silence:
- **To 2: a zero byte.** `c.printf("%s%c" name 0)` writes the name and one zero byte and counts it; sent as `"%s"`
  of the whole, the function stops at the zero. So where a piece gives a zero byte the text goes in parts, each
  part by `"%s"` and each zero by `"%c"`, and the count is the sum; for the functions that write into a buffer the
  same with the place advanced, or words. Never an output that is shorter without a word.
- **To 1: `varargs :[]lmx` is the form of EVERY C `...` (20.1), not of this family.** So the promise is a meaning
  of that list, made by whoever writes the line, and the list's own description says so. A line written so by
  mistake (`c.execl(path arg0 va)`) is not walked in silence: a count that does not fit is refused by words both
  ways — fewer arguments than conversions, which C leaves undefined, and more, which C ignores and we do not.
Rows: `%c` given 0 in the middle, on a stream and in `snprintf`; too few arguments; too many.

**Settled with sonnet the same hour.** A zero byte that a `%c` gives is refused by words on every function of the
family: the line of the door does not say whether the function writes to a stream or into a buffer, and a mark
for that is not worth a form. The condition was «never shorter without a word», and a refusal keeps it; the words
name the way out (`c.putchar(0)`, `c.fwrite`). Parts on a stream are not built; a script that needs them reopens
it by a count. A count of arguments that does not fit is refused both ways, and the promise of a line with
`varargs :[]lmx` goes into the description of the doors' list.
