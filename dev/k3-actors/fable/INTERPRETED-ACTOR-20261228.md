# An actor run by the interpreter on purpose: `sys.interpret(@S)` (fable_pc, 28 December 2026; plan item 51; a design, no code yet)

D, mine. The name is mine and is the one new thing here. **Read:** the contract `docs/spec/CORE.md` :339-351
(`interpreter-thread`, the author's words of 18 December); `docs/DECISIONS.md` «native-code-does-not-call-the-interpreter»
(:1134-1139), «every-actor-can-be-cloned»; my DEBUG-STAND-AND-STEP-20261227.md :346-380 and the memory of his words of
28 December; `tests/debug_slice.lm2` :66-94 (how the debugger writes to a Thread's interpreter); fifth's answers of
28 December (WALK-NOTES section 94) and his page dev/k3-work/fifth/debug/RUNTIME-SERVER-20261228.md; the draft
`docs/runtime_server/src/core.lmx` (prepare and execute ports; step on a supplied execution); finder's
dev/k3-work/finder/INTERPRETER-ON-PURPOSE-20261228.md (he says himself it is incomplete: lmx-dev/redesign/astra and
KERNEL_REQUIREMENTS.md were not searched for «interpreter» beside «actor»). **Not read:** interpreter.lm2, exchange.lm2.
**Nothing run.**

## The author's words

18 December (CORE.md :340-351): «The choice to interpret or to run native code is made at `endturn`. The interpreter is itself a
separate L3 Thread, even when it starts many independent copies of itself, one for each interpreted actor … The native part
stays clean: it carries no API and no provision for the interpreter … An earlier rule that chose the interpreter or native code
at every method … broke the actor architecture and is withdrawn.»
DECISIONS: «Интерпретатор вызывает нативные методы, а нативный код интерпретатор не вызывает … нативный вызов метода без
машинного кода отвергается словами: нужны `sys.compile` и `endturn`, или Thread исполняется интерпретатором.»
28 December: «а что тут неясного? У интерпретатора могут же быть свои клоны?»; «То есть у нас не должно быть каких-то
неклонируемых акторов».

## What the kernel does today (fifth, 28 December; released 230)

A letter runs machine code where its method has a native row, and a method has a row only where compiled code reaches it;
otherwise the letter goes to the interpreter. Nothing explicit chooses. The acceptance's interpreter road is this fallback:
3166 rows, 409 whose source has `post` and `ask`, 73 named `_letter`. The debugger writes control letters to a Thread:
`other\sys.interpreter(mode := "debug", action := "next")`.

**Two things follow.** The fallback is the withdrawn rule in a surviving form — interpreter or native chosen at every letter,
not for an actor. And every green of the interpreter's road depends on nobody compiling the method asked.

## The operation

`sys.interpret(@S)` — the twin of `sys.thread(@S)`, in every point but one.
- **Input:** the address of a Structure. **Result:** a reference to the made actor, as `sys.thread` gives.
- **What is made:** a clone of the interpreter that holds its own copy of S — the same copy as `sys.thread` makes (merge's
  deep copy of the used graph, by one map; nothing shared after; the made Thread a child of its maker, with the same poll
  and limit). Semantics 15.5, 15.8.1 and 17.1 apply as written; no sentence of the book changes.
- **The one difference:** every letter to that actor is run by interpretation. The methods of the Structure handed to it are
  interpreted; what lies outside it and has machine code — the kernel's methods, a library's, an adapter of C — the
  interpreter calls as machine code, as the decision says.
- **No switch:** a made actor never changes its road. `sys.thread` gives a native one, `sys.interpret` an interpreted one.
- **Where it exists:** in a program that holds the interpreter (the two published builds). In a product with no interpreter
  the call is refused by words at translation, not at run.
- **The debugger** is unchanged: its letters `t\sys.interpreter(mode := "debug", …)` go to a Thread that the interpreter runs.

Why a call in `sys` and not a letter to «the interpreter»: a program has no reference to the interpreter's own Thread and
should not need one — the native part «knows nothing of it»; and making an actor is already a call of `sys` (`sys.thread`).

## The order (plan item 51)

1. `sys.interpret(@S)` on both sides: the translator knows the call; the kernel makes the clone.
2. The rows of the interpreter's road move onto it: the row's driver makes its actor by `sys.interpret` and writes to it. Until
   then the guard: the acceptance prints how many letters went to the interpreter and how many to machine code, and a row
   named `_letter` with none in the interpreter is red (fifth: about 20 lines of the kernel under an acceptance-only variable).
3. Then, together: **D** — a method that the program's text asks by a letter is compiled like a called one, with its C rows;
   and **the fallback goes** — a letter to a native actor's method that has no machine code is refused by the words of the
   decision («needs `sys.compile` and `endturn`, or run the Thread by the interpreter»).

## To be told by those who know the code, before step 1 is written

- fifth: does the copy made for a Thread keep the native rows of the methods it copied (rows by node, or by path)? The
  design needs «the methods of the handed Structure are interpreted» to be TRUE for the clone, also when the original has
  rows. If the copy's methods find their rows, say how the clone tells «mine, interpret» from «outside, call».
- fifth: how the debugger marks a Thread today — is the marked Thread already such a clone, or a native Thread with a mark?
- the draft docs/runtime_server (`prepareText`, `prepareGraph`, `execute`): its `execute(prepared)` is an execution by the
  interpreter of a prepared graph; when the port is connected its provider calls `sys.interpret`. Nothing to build now.

## Told to the author, not asked

The name `sys.interpret` (his to change); that the fallback of today is his withdrawn rule of 18 December still alive in the
Exchange and goes at step 3; that no rule of the book changes.

## fifth's facts (28 December; read in the code, not probed) and what they settle

1. **A copy keeps the rows.** Every method copied by GraphTransfer takes the original's row number (graph_transfer.lm2
   ~:517/560 → `NativeRows…\carried`, except `takes & 1`), so an actor of `sys.thread(@S)` runs machine code. **For the twin
   the copy does not carry rows:** its methods are rowless, the Exchange's `by_row` gives −1, the interpreter runs them; what
   is not copied — the sealed kernel — keeps its rows and runs native. So «the methods of the handed Structure are
   interpreted, what lies outside is called as machine code» needs no test at each method: it is the one flag of the maker.
2. **The hole:** a field that holds `@(Owner\method)` holds the machine address put there at start, the copy keeps the value,
   and a call through it would run native. **Ruled (D):** in the copy made for `sys.interpret`, a field whose machine address
   belongs to a method INSIDE the copied graph is set to the copy's node of that method (the copy's map already redirects
   references to copied targets; a machine address is the one kind it passes as a number). A method outside the copied graph
   keeps its address. In the first slice if it is small; otherwise a row of its own that names it, never silent.
3. **The debugger of 230:** its mark is a mark, not a road — the Thread is native, the control calls are served at
   interpreted points, `by_row` reads no mark. So today a stand is possible only where the turn is interpreted; with
   `sys.interpret` a program that is to be stepped everywhere makes its actors by it. Nothing of the debugger changes.
4. **The place:** beside the maker in thread.lm2 (:42, the `copy_free` call) — one maker with a flag; the interpreter needs no
   copy machinery of its own.
Rows for step 1: an actor made by `sys.interpret(@S)` answers a letter with the same value as one made by `sys.thread(@S)`;
the guard's count shows its letters in the interpreter and the twin's in machine code; a method of the kernel called from it
runs native; the field of point 2.
