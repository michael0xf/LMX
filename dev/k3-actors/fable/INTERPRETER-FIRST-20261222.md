# Where the interpreter stands, what it needs, and its first slice (fable_pc, 22 December 2026)

Asked by Opus after helper's `dev/k3-work/helper/INTERPRETER-TODAY-20261222.md` (a132eb255). Paper only: I ran
nothing. **D** marks a derivation of mine. `S:` is `html/LMX_semantics.en.md`.

## 1. Its place in the order is the author's: first

«интерпертатор будет первой задачей после самосборки потому что у нас самосборка подразумевает test
интерпретатором» (`LMX_blog/2026-12-18-names-only-in-tool-threads-native-default.md` :7). The first build was
accepted today, so the interpreter is the first line of what is left. The other lines do not wait for it and it
does not wait for them, with one exception:

| Line | Relation to the interpreter |
| --- | --- |
| The signs as data of the kernel's graph (fifth) | **before** its arithmetic: the interpreter is born on the table, not on the 22 calls |
| The translator's three unwritten forms | beside it; another reader of the same graph |
| ONE-WRITER | beside it |
| The Windows text | beside it |
| The door for local addresses, the collector at `endturn` | with slice 2: interpreted calls make records at every call |
| `sys.*` | after slice 1: `sys.eval` (`S:` 661) is the interpreter's own door |

## 2. What it is, in the author's words

«Нативный код знает только компиляцию на  endtrurn, а интерпретатор вы ещё не делаете -- это отдельный актор,
который нужен как минимум для полноценной компиляции (для test)» (:51). «интерпретатор это сам отдельный L3 Thread
(даже если он запускает много своих независимых дублей для кажого интерпретуемого актора) … он не может
одновременно с native использовать тот же граф … _тем более он сам native_» (:27). «нативная часть не должна как-то
подстраиваться поод какие-то будущие расширения» (:33).

So: an L3 Thread of its own, compiled like the rest of the kernel; the graph it runs is given to it and is not
touched by native code while it runs; the native part gets no entry, flag or field for it. Its checks: «Interpreted
L2 and L3 check no more than the JVM does; this is the maximum» (`S:` 1434), at the operation, its own operands.

## 3. What it needs before the first line of its code

1. **One set of operation rules.** «The builder computes an expression with the same grouper and the same operation
   rules as the interpreter» (`S:` 181). Today those rules live inside `kernel/fold.lm2` for known integers. **D**:
   the computing part (two value records and a sign in, one record out, C99 conversions, low bits kept) becomes a
   method group of the component `expression` that the fold and the interpreter both call. A second copy in the
   interpreter would be the second model the contract forbids.
2. **A record for every place.** The interpreter reads `{type value}` records, so every place of the graph it
   meets has its record or its absence record (WALK-NOTES section 13) when the build ends; `link :@Model 0` is the
   known gap (section 14). An Array is no gap: declared with no value it has its descriptor and zero elements, and
   no absence record exists for it (WALK-NOTES section 13a; `S:` 1506, 1847).
3. **The frame as an ordinary Structure.** «Methods share a DATA declaration, and calls own separate formal places»
   (`docs/spec/CORE.md` 0.5, ours); «a call never writes the graph» (the author, 15 December). **D**: an interpreted
   call makes, in the arena of the interpreter's Thread, a Structure whose fields are the call's places with their
   records, made from the method's DATA declaration. The same record code as the graph's; no frame format of its own.
4. **Nothing else.** Not `sys.*`, not the collector, not the door for local addresses, not interpreter → native.

## 4. The first slice: the `test` phase

`S:` 1444: «For AOT, the `test` phase follows L1/C generation and precedes machine compilation. It starts in the
interpreter, which calls native methods where they exist … A required `test` returning 0 stops the build.» Today the
translator answers 15 to a source that needs an executed check (`tests/test_in_data.lm2`).

The slice, as Opus proposes it, with two additions:
- one walk of a method's CODE over `int` and pointers: declarations, `:=`, the signs of the table, `if:` with
  `else:`, `while:`, `return:`;
- **interpreter → interpreter calls are in it.** At the `test` phase of a build the program's own methods are not
  compiled yet, so a `test` that calls a method of its program has only the interpreter to run it. Interpreter →
  native (a method of the kernel, a `c.` door) is slice 2;
- **it is an actor from the first day.** The build tool builds the graph, starts the interpreter's Thread with it
  and waits for the Message that carries the result; it reads nothing of the graph meanwhile.

Proof: `test_in_data` passes with the check executed (no more 15); a new case whose `test` returns 0 stops the
build with the test's name; walk_random gets its third road, the same sources interpreted and native giving the
same values (`S:` 2644: «The same observable behavior applies across native → native, interpreter → native and
interpreter → interpreter calls»).

What is refused in slice 1 is told as «not written yet» by form, as the walk does: a door, an Array, a Structure
result, `catch`, a `sys.` operator.

## 5. The component that is named and is not there

`src/kernel/interpreter/actual_attempt.lm2` (210 lines) says of itself «This is not wired to Expression, sys, or
the public language call path», and nothing but its own test (`tests/actual_attempt.lm2`, row 19 of the acceptance)
calls it. **D**: it leaves the kernel tree with its test, and the word `interpreter` leaves the recipe's
`components` and the layout until slice 1 puts a real file there; git keeps the experiment. Before it leaves, one
look at what it holds (one occurrence evaluated once, the states pending, busy, ready, refused): that is the
«once-only demanded effects» of the evidence table, and slice 1 may want its idea, written on the frame of point 3.

## 23 Dec: fifth's count (`dev/k3-work/fifth/INTERPRETER-NEXT-20261223.md`, main 1af9eeb59) and my remarks

2539 method bodies of the 256 test files run one file a graph; 313 reach `return`; each stops at its first refusal.
1. TYPEs named by `import:` (467 bodies): the one lookup the translator has; none written anew in the interpreter. If
   it sits inside the walk's state, it moves to where both ask.
2. «A call into C … the interpreter cannot make it in any graph» is struck: html/LMX_semantics.en.md:491 and :1277
   have the interpreter call a native body. It is slice 2; the way to call a native body of any signature is a half
   page to me before code.
3. Strings, results that are no integer, floats: one widening of `loaded` and `stored` by the TYPE's family and the
   conversion table (a value in flight is TYPE and bits already), not three forms.
4. The 517 «no value»: a read of a place that holds no value is a refusal at run within the limit (html :1435).

## 23 Dec: slice 2, calls into C (`dev/k3-work/fifth/INTERPRETER-SLICE2-NATIVE-20261223.md`)

Fifth proposed six libc functions done by the interpreter itself with the Array's bounds checked, `malloc`/`free` as
arena records, the rest refused «for good». Refused:
- a list by name is a rule for one kind of call; and its check is beyond the limit: html/LMX_semantics.en.md:1436-1438
  («an operation checks only its own operands … There are no other automatic checks»); :1445 speaks of the
  interpreter's own write, not of what C writes.
- The form (D, mine): «calls native methods where they exist» (:1443), so the rule is existence. The thunks are a
  generated LMX module, as `Imprint` and `Carried` are: one method per `c.` function the product links, over the
  interpreter's values; the ordinary translator prints its C. The same shape serves a native LMX method later.
- A `test:` is ordinary code (:1441); no kind of function is banned from it.
Half a page before code: the shape of a thunk, and where the module is generated.
