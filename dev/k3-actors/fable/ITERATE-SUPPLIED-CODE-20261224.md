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
| `return`, bare or with a value | **leaves the method in which the body is written** (the author, 24 December; see «The author's answer» below). Withdrawn: my «ends the call of the piece» and «no sentence» | his words |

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
**Refused until its slice, by its name:** `break`/`continue` and `return` in a supplied body (until 2); the
receiver naming the declared place; a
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
**(Settled by the author on 24 December, see the end of the page; kept as the record of the turn.)** The turn:
`return` in a supplied piece is refused in BOTH forms until the author says. I had written that a
bare `return` ends the call of the piece. The book has no sentence either way, and a reader who writes a body
under `cycles\iterate:` may well mean to leave the method he writes in, as inside a `while`. A meaning given now
would change under his word later; a refusal does not. So «how it ended» has three answers in slice 1 and 2: to
its end, `break`, `continue`. The question, once, when slice 2 is at hand: «what does `return` inside a body
handed to a method do: end that body, or leave the method it is written in?»
The gap (a), exactly (sonnet): `@: a b` is read; a lone `@: x` takes the name for the pointer's level.

## A Structure written in a method's body: there is none (24 Dec; on sonnet's question; nothing run)

sonnet, before Opus's step «a Structure of a body is a function»: is `bump: total += 1` in a running body a call,
and by what form is a Structure declared there?
**The author, 6 December (LMX_blog/2026-12-06-parser-and-semantic-completion.md:32, verbatim):** «так как в роли
code невозможно объявить структуру, это применение return не мешает записывать "return" вслед за вызовом (который
выглядит как структура)». And 17 November (the removed journal, `git show 3324c44b8^:LMX_blog/2026-11-17.md`:27):
«даже без поисваивания в роли code это ресивер где аргументы ведут себя как code, а вот для data нужно
обязательнто назвать объявляемую структуру». Found by finder (dev/k3-work/finder/DECLARATION-OR-CALL-IN-A-BODY.md).
**So, for every body of a method:** a headed form reached as code is a CALL of its head; a head that names nothing
callable is refused; nothing declares a Structure there. The book says the same: 3.2 (:246-248); 5.5.2 (:493) «In
CODE, `x: j` requires a callable target x. A later `return: x` or a same-named variable in the caller does not
turn it into a declaration or assignment»; :1618 «construction in DATA stores it; an ordinary call executes it.
The same headed form in CODE calls its head». CODE declares places only (:381).
**Withdrawn, mine:** I had written that a method's body is to the Structures written in it what the root is to its
own, and gave sonnet one rule for both («the head names nothing: the record is the Structure»). It stood against
the author's sentence above, which I had not asked finder for before ruling; Opus decided for :493 the same hour.
The slice «a group in the body, its method called by path» and haiku's cases for it are withdrawn with it. The two
fragments of 17.2 stand in the DATA of `Example`, not in a body that runs, and say nothing for a body (Opus).
Nothing of this goes to the author.
**What reads and writes the places of a running body, then:** a body handed to a call (a control body, a piece of
`iterate`), retained and run by the receiver in the live context (:248, :661, :3482); and at the root, the methods
of the Structures declared there, whose free names reach the root's own places (:3475).

## The root: which record declares and which is called (24 Dec; from the walk as it is; nothing run)

The root alone has both roles (17.1: it «runs from its beginning as CODE» and «still has CODE locals, normal
declarations, calls, control bodies»). Each record of the root is in ONE of them, and the walk tells which
(lmx-dev/kernel-3/kernel/walk.lm2 :5925-5953, read by me; the answers below are read, not run). A record of the
root is a DECLARATION, and the root's code passes it, when it is one of:
1. a line of the file: `include`, `end`, `import`, `os`;
2. a registry of records: `layout:`, `tls:`, `prototype:` that holds no method; `sys.c\…`;
3. groups under a modifier (`immutable: Reader:`), groups only;
4. `Name :: description`;
5. a headed record whose head is a plain name (no path `\`, no `K.member`) and the look by that name among the
   root's members finds this very record (`state\named = 1 && declared_cell = body`).
Every other record is code: a word of the language, or a call of its head. In Opus's words: a line whose head
names nothing before it declares; a head that is a known callable is called.
**Cases to pin, each from a run (the simple part: haiku):** `Example:` once; the same head twice (which declares,
which calls); a head that is also a kernel name (`Service:`); `put: 7` before the line that declares `put`; a path
`Probe\run()`; a dotted `K.member:`; a record under a modifier that holds a method.
**A mistyped call at the root** (`lnie: "x"`) is a Structure of that name today, without a word. It can be TOLD
and cannot be REFUSED: a Structure that holds only values and that nothing calls is ordinary data (a table is
ordinary LMX; :332 «Other grammatically valid records can remain in the graph, including unknown atoms. Storing an
invalid call does not prevent the graph from being constructed»; :1339 «Unused fields remain graph data»). So it is
a matter of a diagnostic and not of the language: the tool may list the root's Structures that hold no declaration
and no Structure and that no record of the program names by name or by path. Whether that list is short enough to
be of use is a count over the programs of the acceptance (the simple part: haiku), before anyone builds it.

## The author's answer on `return`, and his measure applied to this page (24 Dec; the second look is D; nothing run)

Opus asked him what `return` does inside a body handed to a method: (a) leaves the method in which the body is
written, as in a plain `while:`, or (b) ends only that pass. The author (LMX_blog/2026-12-24-return-in-supplied-body.md),
word for word: «1-- ну разумеется a, а вообще какая разница между структурой и "переданной структурой"?»
**`return`, bare or with a value, leaves the method in which the body is written;** with a value it is that
method's result. It is a transfer through the receiver: 10.2 «When a transfer leaves several nested scopes, the
innermost one runs its actions first … This rule applies to normal completion, `return`, `throw`, `break`,
`continue`», so the receiver's `finally` actions run as it passes; 10.3.3 speaks of «the surrounding `return`,
`break`, and `continue` targets».
**His question is the measure: what this page says of a supplied Structure that would not hold for the same
Structure in its own place.** Line by line (D):
- `break`, `continue`: the nearest active loop. The same in the body of a `while`. Holds.
- `throw`: it goes up the calls; the receiver's `catch` takes it where the receiver has one for that name (e089).
  Where it has none, the failure goes on to the method in which the body is written, as `return` does, and is
  that method's to catch or to declare. **Withdrawn, mine:** «a name the receiver neither catches nor declares is
  refused where the piece is written, for good». The body is the writer's code; a receiver cannot declare what
  bodies it has not seen may throw, and a `while` does not.
- The record {entry, context} is how a Structure of a running body is called from elsewhere; it is nothing of the
  language. So the refusals of slice 1 (a method's address handed to an input that is called; such an input
  compared, stored or handed on) are LIMITS OF THE SLICE and are to be called so. The language has one thing, a
  Structure that is called; for one called after its activation has ended the book has the sentence (:3482: «It
  cannot revive an ended activation … a later call creates new places from ordinary sources»).
- The place of `item`: no difference arises.
**For the one signature:** a piece ends in five ways: to its end; `break`; `continue`; LEFT, when the writer's
method is being left (by `return`, its value already in the writer's result through the context; or by a failure
that is the writer's, already in the writer's place for one); or a failure that the receiver catches, by its
number among the receiver's `catch:` names. On LEFT the receiver runs its `finally` actions and goes back to its
caller at once with the same answer, and the writer's call of the receiver acts on what its own places hold. So
a method that calls an input must be able to say LEFT to its caller even where it declares no `throws`.

## How `each:` is written (24 Dec; asked by Opus for sonnet; finder's dev/k3-work/finder/EACH-FORM.md, 7bbc71125; nothing run)

**What today's books say** (html/LMX_semantics.en.md): :1616 «`each` | Consume container elements or an explicitly
selected iterator»; :1620 «An iterator produces an element with `yield` and completes through declared `throw:
Stop`. `None` may be a genuine element. Other declared failures propagate normally. A reference such as `words` and
an explicit empty call `words()` have different roles»; :1630 after `continue` «`each` requests the next element».
No program with `each:` is written in them, the grammar has none, and the journal has no word of the author on it.
**What the author's old specification has** (Lingvamyxa_spec.txt of 6 September 2026, an older language; outside
this repository, C:\Nyasha_Planet\git\bak\lingvamyxa): two forms, :9469 `each: item in items` and :9475
`each: items item`; :9481-9484 «For each value, `each` assigns the iteration variable in the current C activation
… executes the body once for that value»; :9497-9500 «`next` produces a value by `yield` or ends the sequence by
`throw: Stop`. `each` catches `Stop` and finishes the loop … `None` may be a valid yielded value»; :9518-9522 the
bare `words` «lets `each` consume the callable occurrence as an iterator source», `words()` «explicitly creates the
iterator state». The sentence of today's :1620 about `words` and `words()` is the remnant of that passage.
**Settled by the sentences:**
1. `each` takes an item, a source and a body. The source is a container, or an iterator given by its reference or
   by an explicit empty call.
2. What ends an iterator: its declared `throw: Stop`, which `each` takes; `None` is an element; another failure
   goes on as from any call.
3. Each pass `each` asks the source for the next element and puts it in the item's place of the current
   activation; `break`, `continue`, `redo` take its loop.
**Not Opus's `each: item :int numbers` for a container (D):** it is one declaration whose right side would not be
its value; a declaration would mean one thing under `each` and another everywhere else. And `item :int
numbers\next()`, a declaration executed anew each pass, is 7.7.1's `cycles\iterate`, which is there; with an
iterator that yields it would call the source anew at every pass.
**Not settled by any sentence of today: the head line itself** (the order of the item and the source, the word `in`,
whether the item is a bare name or a declaration). One question to the author, with his old form as the default.

## The author's answer on the head line of `each:` (24 December, in my chat, word for word)

To my three written variants: «Элемент объявлением, по образцу for:: each: (item :int) numbers.»
**So the form is** `each: (item :int) numbers` and the body under it: two fields on the head line, as `for:` has
three: the first a declaration of the element in a round group, the second the source.
**What follows, ours to draw (D), nothing new:**
- the source is what :1616 and :1620 say: a container (`numbers`), or an iterator given by its reference (`words`)
  or by an explicit empty call (`words()`); no word `in`;
- the element's place is declared by that declaration and is `for:`'s first field in every respect: where it
  lives, what a written value in it means, how the body names it;
- each pass the next element is stored into it by the ordinary rules of assignment, so an element whose TYPE the
  declared TYPE does not take is refused as any such assignment is;
- an iterator ends by its declared `throw: Stop`, which `each` takes; `break`, `continue`, `redo` take its loop.
Withdrawn with it: my default (the old `each: item in source`). The old specification's forms are history.

## A direct `throw` in a supplied body is the writer's exit; its own `catch` does not take it (24 Dec; Opus's correction, taken)

**The sentences** (10.3.2, html/LMX_semantics.en.md:1709-1718): «In `throw: Name(arguments)`, arguments … are
evaluated before the current activation is exited under the cleanup rules. The call does not return its ordinary
result»; «A `catch` establishes a landing point in the caller's block»; «A block's handler covers calls in its
nested statement bodies, such as `if`, loops, and anonymous blocks».
**Mended, mine:** in «his measure applied to this page» I wrote of a failure the receiver does not catch that it
«is that method's to catch or to declare». That holds for one of two cases only, and I had not told them apart:
1. **A failure of a method CALLED in the body** (`numbers\next()` of 7.7.1): it goes up the calls. The receiver's
   `catch` takes it where the receiver has one for that name; where it has none, it goes on to the writer, whose
   own `catch` takes it (the call stands in a nested body of the writer's block) or whose `throws` declares it.
2. **A direct `throw: Name()` written in the body:** the body has no activation of its own (it changes the
   writer's live places, 7.7.1), so the activation that is exited is the writer's. Where the receiver has a
   `catch` for that name it takes it, for the piece was called by a call that handler covers. Where it has none,
   the throw is the writer's named exit, as the same line would be in the body of a `while`: the piece ends LEFT,
   the receiver runs its `finally` actions and goes back, the writer leaves for ITS caller, and the writer needs
   `throws: Name`. The writer's own `catch` does not take it: a `catch` is a landing point for calls.
The author's measure holds for both: the same lines in the body of a plain `while` do the same.
sonnet has 2 (6f676abba) and writes 1 after `each:`. The row `throw` of «How a piece ends» and slice 1 speak of
case 1 where the receiver catches (e089); they stand.

## A one-statement body that is an assignment: the group's boundary decides, not the callee's inputs (24 Dec; sonnet's question by Opus; nothing run)

**The case.** A receiver with `@: body`; the writer hands `f((total := total + 2))`, `total` being the writer's
place. Today: refused, «names an input the method does not have total»: the wrapper of one field is removed and
then the `:=` is read as a named actual.
**The sentences.**
- html/LMX_grammar.en.md:352: «Parentheses mark the boundaries of an anonymous LMX group … A group stays one field
  even when it is the only field supplied to a Frame.»
- The author, 1 December (LMX_blog/2026-12-01-lmx-revision.md:64): «Все правила раскрытия единственной
  структуры-аргумента функции или единственных скобок и т.п. убираем полностью.»
- Semantics 6.1 (:511): «Each group's inner operations are processed within its own region.» 7.6.1: «The grouper
  processes each actual expression within its own region and removes single-element wrappers»; «Naming an actual
  selects its receiving place without changing the right-hand grouping.»
- 7.6: «The form `a := value` names the receiving place … An unknown name, duplicate supply to one position or an
  extra argument is an error.» The author, 7 December: a named actual is an ordinary Expression.
**So the books settle it, and not by Opus's reading (the callee's inputs deciding):**
- `f(total := total + 2)`: the `:=` is a field of the call; it names the receiving place; `total` is no input: an
  error, as written. So is the slip `f(coutn := 3)`, whatever the writer's places are.
- `f((total := total + 2))`: the call has ONE field, a group. Its `:=` is an operation inside the group's own
  region: an assignment expression of the writer. The call's naming never sees it; the single-element wrapper is
  removed from what the region YIELDS, not from the list of actuals before they are told apart. For an `@:` input
  the group is the body handed; for an ordinary input, its value.
- A body of one line under a head line with fields is the same thing: the deeper line is an anonymous Structure
  of one field (grammar :310), so `total := total + item` there is the body's statement, not a named actual.
- To name the input and hand a body: `f(body := (total := total + 2))`, the shape of 7.7.1's named equivalent.
Nothing depends on whether the callee has an input `total`, so a callee that gains one later changes no call.
**The fault today, then:** the binding of a call removes the wrapper BEFORE it asks whether an actual is named. The
question «is this actual named» is asked of the field as it stands in the call's list; the removal belongs to the
evaluation of the group's region. (Section 22 of WALK-NOTES asked for one method «the field as grouping leaves
it»: it is not to be called before this test.)

**Correction to the section above (the same hour; I had not opened 6.1.3).** html/LMX_semantics.en.md:569-573,
«Assignment within an actual expression»: «When `v := expression` forms the entire argument, the call supplies input
`v` by name. Inside a larger expression the assignment writes to `v` in the receiving call. Its value contributes to
the expression without taking a separate position in the argument list. For f with first input x and another
declared place v, `f(1 + (v := 2) + 3)` supplies one positional actual, 6, and sets that call's v to 2. A caller's
separate v is unchanged.» And 6.2.3 (:659-661): «At runtime the method determines each argument's role. It obtains a
VALUE once on demand, selects a destination for PLACE and reads data or declarations for DATA. To execute a
retained body the method uses the common evaluator `sys.eval`.»
So, restated:
- `f(total := total + 2)`: the entire argument; by name; no such input is an error. Stands.
- `f((total := total + 2))`: one positional field, a group (grammar :352; the author, 1 December). Stands. What it
  IS depends on the ROLE of the input it goes to, which the callee's declaration gives:
  - an input that RETAINS a body (`@: body`): the group is the body; it is not evaluated at the call; run later, its
    `total` is the writer's place where the receiving call has none of that name (7.7.1: the body «directly changes
    the original live total from demo»). Stands.
  - an input that takes a VALUE: **withdrawn, mine:** «for an ordinary input, its value» as the writer's
    assignment. By 6.1.3 the assignment writes `total` OF THE RECEIVING CALL where it has such a place, and the
    caller's is unchanged. Where the receiving call has no `total`, the book has no sentence; by the general rule
    of names it is then the writer's (D).
- So Opus was right that the callee's places matter for an assignment INSIDE an actual: the book says so in so many
  words, and the silent change he feared (a callee that gains a place of that name) is the book's own behaviour
  there. Only the entire-argument form is an error for an unknown name.

**The author's word on the two forms (24 December, in my chat, word for word), which turns both of my answers above:**
«Группировщик же работает тут на раскрытие, так? Это жеотличается от формы f([total := total + 2]) где передаётся
один аргумент? Причем обраи внимание что тут аргумент- безымянная lmx структура которая и есть массив "@"!»
**So:**
- `f((total := total + 2))`: the grouper removes the round group of one thing (7.6.1); what is left, `total :=
  total + 2`, forms the entire argument and is a named actual (6.1.3); no input `total` is an error. **The kernel's
  refusal of today is right.** Withdrawn, mine: «one positional field, a group, which is the body», and «the naming
  test is made on the field as written, before the wrapper is removed».
- `f([total := total + 2])`: ONE argument, the anonymous Structure in square brackets, an Array of `@` with one
  element; square brackets are not unwrapped (grammar :505; 6.1). Withdrawn, mine: «its element is the value; it
  does not become a body». An input that takes a Structure receives this one.
- The same holds for a body of one line under a head line with fields: the block writing is grouping, as the round
  one is; a lone `total := …` there is unwrapped and names an input. One assignment handed as a body is written in
  square brackets (D, drawn from his words; to be pinned by a case).

## The rule as the author left it (24 December), and where it stands now

His rulings after the section above, word for word, are in LMX_blog/2026-12-24-round-group-opens-square-is-one-argument.md
(with the entry of 9 December linked both ways). In short:
- A GROUP of several fields is not an expression and is never dissolved; it is one argument. ONE expression in a
  round or block wrapper is that expression: `f((v := e))` is `f(v := e)`, by name, an error where there is no such
  input. One expression handed as a Structure (a body) is written in square brackets: `[total := total + item]`.
- `name[…]` always takes an element; the square call `callable[a b]` is removed from the books.
- A square group is typed as any expression is; the receiving place then decides: an input `@:` receives the
  Structure with the expression's node, an input `[]int` the values.
- Kernel receivers (the control forms, the modifiers, a group headed by a type) read the fields of their own
  Structure as the graph holds them and look for no named inputs; a method written in LMX, a package's methods
  included, follows the general rules of a call. With 9 December (D, mine): the fields ARRIVE alike for every head;
  the ROLE differs.
Texts: the book at 7ab4dd786 (the patch 78f0a2e1b, read by me twice; reverse-applies cleanly on main; no
`callable[` left in html/), docs/spec at 0649a5867, 06acc3fea and 8845fdfb8.
Kernel, by sonnet's report (not run by me): a one-line body without brackets is refused, 11 (881a89835); a square
group to an input `[]int` gives values; a square group to an input `@:` is refused today, 15 («square [»), and is
sonnet's slice by Opus's order.

## Section 7.7, form 3: the declared place in the receiver's CODE namespace (examples's DESIGN.md, a545f93707; ruled 25 Dec, D mine)

The book (7.7, :1262): «When the receiving method executes the supplied declaration, the declared place joins its
root CODE namespace». Programs astra-web/books/s1242/05a (`step()`, then `return: item` — the RECEIVER's text reads
a name it does not declare) and 06a. Two ways: A — a variant of the receiver for each tuple «name → TYPE, and the
input that declares it», as a method with an automatic TYPE (`lmw_`); B — one receiver, the name searched in the
frame at run time.
Ruled: A for the translator, B for the interpreter — and A is not a choice by cost: native L2 «performs no runtime
name lookup» (:1540), so B does not exist for compiled code; for the interpreter B is 7.7 read as written.
A in one sentence, so that it has no rules of its own: in a variant, the execution of an input that carries a
declaration stands as that declaration written at that point. Every question about the name is then the ordinary
one of a CODE local (:902-905): the order of the text, shadowing, two places of one level and `(i)name`, a repeated
execution updates the same place.
The judge: a twin of every program with the declaration written in place of `step()`; equal answers on both roads.
Where the roads differ on the twin itself, that is not this form's — a record of rule, expected, observed for Opus.
Conditions: the place is in the RECEIVER's frame, one for each activation (a row with a receiver that calls
itself); the key and the names of variants as for the automatic TYPE; a call that hands a declaration of another
name is refused at translation with words naming the CALL; a call through a reference with a signature and
`step := @S` are «not written yet» (15) where the receiver reads such a name, with no promise of a signature form;
a receiver that does not read the name (`cycles\iterate`) follows the same rule — if the iterator's `item` lies in
the caller's frame today, that is the same divergence and is mended with this step.
