# A declaration and a body handed to a method and called there: `iterate` (fable_pc, 24 December 2026; for examples and Opus)

Sources: finder, `dev/k3-work/finder/ITERATE-GROUND.md` (e6ee93a95), read by me; the book's 7.7, 7.7.1, 8.1, 10.2,
15.7.1, 17.2, 17.3, read by me. **Nothing run.** D marks what is mine.
Book programs: e089 (the headed form) and e090 (the named form); both refused today, 15, «declaration iterate in
numbers\demo» (`walk.lm2:8308`).
**What the author did not name:** the record «entry and context» that stands for a supplied piece at run time, and
the answer a piece gives to its caller (how it ended). No word of the author on `cycles` or `iterate` was found
outside his own example of 23 November (the removed journal).

## What the book fixes

- 7.7: «A declaration Structure supplied as an actual is a DATA Structure … Passing it does not execute the
  initializer.» «The method can later execute the retained declaration explicitly. Each reached execution repeats
  the initializer and establishes or updates the corresponding place.»
- «When the receiving method executes the supplied declaration, the declared place joins its root CODE namespace
  … The associated body uses that same place and the live source places of the supplied context; entering the
  body neither repeats the initializer nor copies the place … its physical parent remains the original argument
  Structure. Retaining the form does not extend a finished activation's lifetime.»
- 7.7.1: «`iteration()` explicitly calls next once and establishes or updates item. `body()` doubles that same item
  and directly changes the original live total from demo.» «independent receiving executions do not share an item
  stored in the source graph».
- 17.3 (:3482): «associated declaration/body arguments keep the live source context required by their contracts.
  This is a specific way of passing a region for later consumption, not implicit lookup into unrelated CODE
  activations. It cannot revive an ended activation … keeping a CODE reference alone neither captures nor prolongs
  the old frame.»
- 15.7.1 (:2934): «A method implementation has no lexical parent; each actual callable occurrence supplies its own
  Structure and context.»
- :3761: «A lexically bound free name accesses the outer owner's actual place directly, without a temporary copy
  or write-back.»
- 10.2 (:1634): «Without a label, `break`, `continue` and `redo` select the nearest active loop».

## Which of the two ways: the pieces become functions (D)

**The declaration and the body are Structures of the graph, each gets its own C function, and the receiving method
is compiled once.** Not the method written out at the place of each call.
- *Projection.* Compiled methods are the projection of the executable parts of the graph. The two pieces ARE such
  parts; the graph has one `iterate`. Writing `iterate` out at every call would project one method many times and
  the pieces never. The author, 20 December: «Я не вводил ограничение на число генерируемых Си функций из метода
  LMX», so two more functions from `demo` are his own allowance.
- *Generality.* A method reached through a pointer, or compiled in another unit, cannot be written out at the
  call; the pieces as functions serve every case, and one rule is enough.
- *The interpreter.* It executes the same graph: `iteration()` and `body()` are calls of two Structures. With the
  other way the interpreter would do something the compiled program does not.
- Writing a known method out at its call stays possible later as an optimization that changes no answer.

## What a supplied piece is at run time (D)

**An entry and the live context of the activation it was written in**, the book's «its own Structure and context».
- The context is the caller's activation, alive for the whole call (17.3: «live source context»; «cannot revive an
  ended activation»). So nothing is copied and nothing is allocated: the record {entry, context} and the places
  stand in the caller's own frame, and the receiver's inputs `@: iteration body` hold the addresses of two such
  records.
- **Every piece has one signature,** the context in and «how it ended» out, so that a receiver compiled once calls
  whatever it is given. The kernel has such a signature for a body already (`Calls\Body`: the arena, the lexical
  owner, the result); whether that one is taken is examples' and Opus's to say.
- A piece names the caller's places as an inner method names its owner's: by their addresses, the hidden formals
  the walk already makes (`walk.lm2:7079-7082`). The difference from a method reached by address is the one the
  book states: that entry «makes each hidden place itself» from the graph (`walk.lm2:7591-7593`); a supplied piece
  must get the LIVE places, so it cannot be a bare address of an entry.
- **The place `item`** belongs to the receiving execution («joins its root CODE namespace»; «creates a local
  place»). Its bytes are provided by the caller's activation, which alone knows its TYPE; one for each execution
  of the call. The declaration's function writes it, the body's reads it. The receiver itself does not name it in
  native L2 (a name not known when the receiver is translated).

## How a piece ends

| In the piece | What happens | The sentence |
| --- | --- | --- |
| it comes to its end | the call `body()` is over; the receiver goes on | 8.1 «ordinary completion of the body likewise leaves the call» |
| `throw` | the failure goes to the receiver as from any call; e089's `catch: Stop:` takes it | 10.3 |
| `break`, `continue` with no loop of the piece's own around them | they take the nearest ACTIVE loop, which is the receiver's `while` | :1634 |
| bare `return` | ends the call of the piece, as its end does | 8 «ends the call» |
| `return: value` | **no sentence**: the piece has no DATA that describes a result, and nothing says that it leaves the method it is written in | — |

So a piece answers its caller with how it ended (came to its end, broke, continued, threw), and the receiver's
call of it acts on that where it stands. The interpreter has those answers already (`Interpreter\flows`).

## The slices

1. **e089 and e090 as written:** the two pieces as functions with the one signature; the record {entry, context}
   in the caller's frame; a call through an input that holds a piece; the place of the declaration; a `throw`
   inside a piece reaching the receiver's `catch`. Both forms of the call are one graph (7.7.1: «The named
   equivalent supplies the same two arguments»), so both programs pass or neither.
   Cases: the book's table (four calls of next, three bodies, 12, position 3); the same with the receiver called
   twice from one activation; the same from a method that calls itself.
2. `break` and `continue` in a supplied body.
3. The interpreter: the same two programs, the same answers.
**Refused until its slice, by its name:** `break`/`continue` in a supplied body (until 2); `return: value` in a
supplied body (until the author or the book says what receives it); the receiver naming the declared place; a
piece kept and called after its activation has ended (native L2 cannot see it; checked L3 must).

**Simple parts (haiku, mac-haiku):** the cases of slice 1 as programs with their expected values; the list of the
book's other programs that hand a declaration or a body to a method (finder found none beside e089, e090).
Not simple: everything else.

## Two facts from a run (examples, over 8355c3dd6; not mine)

1. `@: iteration body` in a group's DATA is **not taken as inputs at all**: `Work\take(@Done\go)` answers 11, «the
   call gives more actuals than the method has inputs». With `iteration :@` the call passes. So the group form of
   bare pointers, which the book's `cycles` writes, is a gap of its own, before anything of `iterate`.
2. `iteration()` on such an input answers 15, «an operation whose operands only a conversion joins»: it is not read
   as a call through the pointer. So no typing or printing of a call through a bare `@` exists today, and the one
   signature of a piece is a new thing in the walk; `Calls\Body` is the kernel's own and is not reached from here.
`iterate` is sonnet's now (examples). Slice 1 therefore begins with two smaller ones: the `@:` group as inputs; a
call through a bare `@` input.

## sonnet's choice, checked (24 Dec), and one turn of mine

1. The piece in the caller's frame is a record {entry, context}; the receiver's `@:` input holds its address. Right.
2. A signature of its own, not `Calls\Body` (there `lexical` is a Structure of the graph, and a piece's context is
   the caller's C places): the context and the place of a failure in, «how it ended» out; a failure goes the way a
   method with `throws` gives it, so the receiver's `catch` takes it as from any call. Right.
3. A call through an `@:` input is a call of the piece's record; the address of a METHOD handed to an input that
   the receiver calls is refused by its name in slice 1 (later a record that wraps it). Right, with one more
   refusal of the same kind: an input that the receiver calls holds a piece's record and not the address that the
   book's `@S` is, so the receiver comparing it, storing it, or handing it on to an input not known to be called
   is refused by its name too.
**The turn: `return` in a supplied piece is refused in BOTH forms until the author says.** I had written that a
bare `return` ends the call of the piece. The book has no sentence either way, and a reader who writes a body
under `cycles\iterate:` may well mean to leave the method he writes in, as inside a `while`. A meaning given now
would change under his word later; a refusal does not. So «how it ended» has three answers in slice 1 and 2: to
its end, `break`, `continue`. The question, once, when slice 2 is at hand: «what does `return` inside a body
handed to a method do: end that body, or leave the method it is written in?»
The gap (a), exactly (sonnet): `@: a b` is read; a lone `@: x` takes the name for the pointer's level.

## A Structure written in a method's body (24 Dec; on sonnet's question; D where marked; nothing run)

sonnet, before Opus's step «a Structure of a body is a function»: is `bump: total += 1` in a running body a call,
and by what form is a Structure declared there so as to be called later?
**1. It is a call.** 3.2 (:246-248) «The record is not marked as a call or declaration: its use depends on its
semantic role. When that form is reached as executable code (CODE), its head selects a method and its body fields
supply the arguments»; 5.5.2 (:493) «In CODE, `x: j` requires a callable target x. A later `return: x` or a
same-named variable in the caller does not turn it into a declaration or assignment»; :1618 «The same headed form
in CODE calls its head and supplies actual arguments under the common call rules».
**2. The book has no form of its own that declares a Structure in CODE.** CODE declares places (:381 «Declaration
operators are valid in DATA and CODE; in CODE they create local places of the current call»); a Structure is
declared in DATA (:408, :452). None is to be made.
**3. Yet the book counts on Structures that stand inside a running body.** DATA and CODE «are roles that Structures
play in a call» (5.2): the lines of `compute` are its CODE when it is called and the DATA of a Structure nested in
it when that one is called. 5.3: «A path or index can read a retained form without executing it». 17.2 (:3475):
«Free names follow lexical links at any depth, including already reached CODE locals in the active owner. This
access needs no `context` and does not activate skipped intermediate branches». And the root: 17.1 «runs from its
beginning as CODE … still has CODE locals, normal declarations, calls, control bodies», while every program
declares its Structures there. **So a method's body is to the Structures written in it what the root is to those
written in it (D): the same form, `Name:` with its body, and the same thing tells it from a call.**
**4. What such a Structure reads and writes (D, from the two fragments of 17.2).** Called with the body's own
record as its parent (`compute\bump`), the body's declarations are ITS inputs: filled from the active frame, and a
write stays in its own place (the first fragment: `change` writes 10, `outer` returns 5). One group lower
(`Bump\bump()`, DATA = `Bump`, which declares none of them) the names are free, the active owner's place itself
is taken and «A write updates it immediately» (the second fragment: 10). haiku's sixteen cases
(dev/k3-work/haiku/body_structure/) are written the second way and agree with the book: 15, 22, 42, 32 in the four
I read. So «called as `bump()` and writing the body's locals» as a direct child is not the book's: it reads, and
its write is its own.
**5. Open: what tells a declaration from a call in a body that runs,** the root's included. No sentence found by
me. Asked: sonnet, what the walk does at the root today; finder, the author's own sentences. If there are none, it
is one question to the author, put on the root.

## Declaration or call in a body that runs: the root's rule, made one (24 Dec; D; nothing run)

sonnet's fact: at the root the walk takes a frame `name: …` for a declaration when it is the only member of the
root with that name (walk.lm2 ~5900-5928; not a path, not a dotted string), otherwise for a call. In a method's
body there is no such rule: every frame that is not a control word is a call (the analysis at ~2979 adds one
guess by content). The kernel's «inner methods» (~7080) are nested groups of a module, not bodies.
**D, mine, by the pattern and by «all rules are general»:** the root is an ordinary Structure (17.1 «A parent equal
to 0 is an ordinary Structure state») that runs as CODE and holds Structures; a rule that held for it alone would
be a rule for one kind of place. So one question serves the root and every body: **what does the head name from
this place, by the ordinary visibility, the record itself left out?**
- a callable target (a Structure, a receiver of the language, a path): a call of it, the record's fields its
  actuals (3.2, :1618);
- a place that is not callable: refused, the case :493 names («does not turn it into a declaration or
  assignment»);
- nothing: the record is the Structure of that name, as written; the run passes it, and the name is bound from
  that level down.
The root's count «the only member with this name» is this question where nothing stands above: there it must give
today's answers, byte for byte. In a body the look goes up the lexical chain of the PROGRAM (the body's other
members, its group, the owners, the root); the kernel's names are not in it (KERNEL-NAMES, slice 1).
**What this costs, said plainly:** a mistyped head of a call in a body (`lnie: "x"`) becomes a Structure in silence,
as it does at the root today, where it was refused before. The author did not name this; it is the consequence of
the root's own way, and is reported to him as such, not asked.
**The direct child, bare `bump()`:** lawful by the same rule, DATA = the body; but then the body's own lines are
read as its DATA (the body's `return: value` as a result description), which no fragment of the book shows. Not in
this slice: sonnet's refusal by name stays until a program needs it. The form of the slice is haiku's: a group in
the body, its method called by path.
finder's search of the author's sentences goes on as the check; a sentence of his against this withdraws it.
