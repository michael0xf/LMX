# The context chain in native code (fable_pc, 23 December 2026; for sonnet and Opus)

By the author's text alone: html/LMX_semantics.en.md 17.3.1-17.3.6 (:3490-3625). Three of his examples wait for it:
17.3.2 (:3527, wrong C today: the call passes `x`, the method is written `(void)`), 17.3.3 (:3550, the assignment
changes the caller's place to 9), 17.3.5 (:3593, «The sum is 31»). The kernel's own sources use `context:` 0 times.

## The sentences that decide

1. :3493 «A receiving declaration marked `context` additionally permits lookup in the caller's available namespace. A
   namespace is the set of places available to an execution; it is not a second copy of the source graph.»
2. :3502 «In DATA it occupies an argument position. In CODE it creates a local. A declaration in a lexical ancestor can
   supply an external place.»
3. :3513-3519, the sources of an own place in order: explicit actual; a value of an active frame of the same
   declaration; a ready initial value or retained computation; «A matching caller value if contextual lookup is
   permitted»; the unresolved state.
4. :3546 «If that declaration permits contextual lookup, it can select an available caller place directly.»
5. :3572 «the nearest available current caller place has priority, followed by available inherited caller context,
   then the lexical source.»
6. :3576 «In a chain `A → B → C`, B needs no forwarding declaration for a name it does not consume.»
7. :3578 «Ordinary binding works without a static transitive closure of free-name requirements. The translator may
   collect those requirements in advance solely to optimize a particular region if it proves that no other calls are
   possible there. … Without that proof, ordinary binding applies.»
8. :3580 «The selected binding remains stable within its scope.»
9. :3589 «Translation binds each name to a place or call input. Native L2 receives addresses.» and :1447, native L2
   «performs no runtime name lookup».
10. :3566 a write to a selected place whose source declaration is not `context` «is refused. The lookup keeps that
    nearest place: it does not search farther for a writable name».

## Two kinds of consumer (from 2)

- **Own place** (17.3.2): `context: x :T` in the DATA of the method's group (an input) or in its CODE (a local). It is
  filled by VALUE, a copy: «The caller's local remains 5».
- **External place** (17.3.3): `context: x :T` in a lexical ancestor above the body's DATA. The name binds to a PLACE:
  reads, writes and `@x` go to the selected place.

## What a method takes in C (D, mine)

Native code is the case of sentence 7 where the translator HAS the proof: in a unit every direct call is known. So the
closure is computed, and no name is looked up at run time (9).

A **need** is a triple: the name, the TYPE, and `value` or `place` (with `written` where the consumer assigns or
takes `@`). Each method has the set of needs it cannot answer from its own activation:
- its own consumers, and
- the needs of the methods it calls that it cannot supply (sentence 6: nothing is written in B's source; the
  translator adds the formal).

For each such need the method takes one hidden formal: for `value`, the value and a mark of presence; for `place`, an
address that may be 0. It is the machinery the unit already has for the one graph pointer (`reads_graph`: a need that
climbs the recorded call edges until someone holds the thing), made to carry a set in place of one bit.

**At a call**, for each need of the callee, in the order of sentence 5:
1. the caller's own activation has a place of that name whose TYPE is admitted as an explicit actual's would be: it
   hands the value, or the address of that place (if the caller's `x` is itself a binding to someone's place, the
   address it holds: «may already transparently refer to A's place», :3576);
2. else the caller has the hidden formal of the same need: it hands it on, unchanged, for as many levels as the calls
   go;
3. else it hands «absent».
A root (R0, a Thread's entry) holds nothing and hands «absent».

**In the consumer**, once, where its declaration is reached (8):
- external place: `place = handed ? handed : the lexical source`; every use goes through it. The lexical source is
  what the name is without `context` (the active owner's place, :3574).
- own place: the order of sentence 3. So an own `context` input that HAS a declared value never takes from the
  caller (the third source stands before the fourth: «With `context: x :int 7`, the own default takes priority»), and
  no need arises for it at all. Without one: the active frame's value, else the handed value, else the unresolved
  state.

**The write** (10): where a caller supplies a place of a declaration that is not `context` to a need marked
`written`, the translation refuses at that call, naming both declarations. Native L2 checks nothing at run time, and
the translator «checks known requirements before emitting» (:1447). It does not look farther up for a writable one.

## How it meets the mask of left-out inputs (sonnet, 2a9d16dc5)

The mask says which inputs the caller left out, and the callee computes its declared values in its own frame. A
`context` input with no declared value adds one state: left out, with a caller's value standing in the input's own
formal. So for such an input the mask tells three things apart: given; left out with a caller's value; left out with
nothing. How the bits lie is sonnet's. A `context` LOCAL of the CODE is the same need with a hidden formal, since it
has no argument position.

## What cannot be decided at translation

Sentence 7 says what holds then: ordinary binding. Three places lack the proof:
- a call through a reference: the caller does not know the callee, so it cannot hand its needs;
- an entry made for a method whose address is taken, and a Thread's entry;
- a native method called by the interpreter.
For the first two: **not written yet, refused at translation with true words** («the address of a method that takes
context from its caller is taken»), as the unit refuses today for the graph pointer (unit.lm2:849). Ordinary binding
in native code would need the caller's namespace at run time and a lookup by name, which :1447 says native L2 does not
do. That contradiction is the author's to resolve, and only when a program needs it; I do not ask him now.
For the third: the interpreter has the chain and does the lookup; it hands the native method its needs through the
thunk (slice 2), so the list of a method's needs must be readable there. Later.

## The interpreter

Ordinary binding as written: at the declaration, look for the name in the caller's activation, then up the chain of
callers, then the lexical source; keep the selected place in the frame (8); a missing source fails when its use is
reached (:3580). The frame's table already names its places.

## One point I mark as open (D, mine, the narrower reading taken)

«The caller's available namespace»: I take it as the places of the caller's ACTIVATION, its locals in scope, its
inputs and the bindings it holds. A graph field the caller could name only lexically (a place of an outer module) is
not handed as a caller place: it is somebody's lexical source. All three examples agree with both readings (:3530,
:3555, :3602 are locals). If an example of the author needs the wider one, the rule widens.

## Steps, each with one of his examples as its proof

1. The `context` declaration in DATA is an input (2): the callee's signature has it. Proof: 17.3.2 prints the C with
   `(int x)`, the caller's local stays 5.
2. Needs as a set on the unit's call edges; a `context` local; the mask's third state. Proof: 17.3.5, «The sum is 31».
3. External place and the write check. Proof: 17.3.3, the caller's place becomes 9; with a plain `x :int 5` in the
   caller the translation refuses.
4. A chain of three with a middle method that names nothing. Proof: a case of ours on :3576, both «B owns a copy» and
   «B refers to A's place».

## Checked against the author's own words (mac-sonnet, `dev/k3-work/mac-sonnet/CONTEXT-CHAIN-quotes-20261223.md`)

`html/` is not verbatim speech of his: «caller's available namespace» entered with commit dd9d407fa and the `context`
wording with 57d36ea7a; no quote of his has these words. His own:
- LMX_blog/2026-12-13-closed-calls.md:7 «если вы сможете доказать что других вызовов быть не может -- можно и собирать
  в целях оптимизации,  в других целях пока не надо закладывать потмоу что ихсодная моя идея -- все возможные не собрать».
  The closure of needs over known calls is therefore an optimisation he allowed, as the page takes it.
- From the journal removed on 2 December at his request as outdated (so no ground, only a direction): «мы их передаем
  скрытыми аргументами» (hidden arguments are his own mechanism); «динамическое связывание относится к той части
  скрытых аргументов которые подставляет вызывающий как свои поля которые ожидал вызываемый»; «вызываемый видит поля
  вызвающего вместо полей своего node». These speak of the CALLER'S OWN FIELDS, which is my narrower reading of the
  open point; it stays D, not answered in so many words.
- The same removed journal has «динамическое связывание тоже не даёт права менять источник», against html :3504,
  which allows the write where the source declaration is `context` too. No current quote of his gives that
  permission. Step 3 (the write) therefore waits for one line from him; steps 1 and 2 do not.
- «Refused» for a call through a reference would contradict html :3578 as a rule of the language; the page says «not
  written yet», which is what is meant.

## The author's answer on the write (23 Dec)

Verbatim: «да, запись разрешена если у обоих context, вы потеряли переход: отмена неявного динамического связывания +
private -> dynamic ->context ,  устаревшие записи в журнале убирайте и дополняйте доки».
So html :3504 stands: the write through a selected caller place is allowed where both declarations have `context`.
Step 3 is no longer on hold. The older sentences («динамическое связывание тоже не даёт права менять источник») belong
to the implicit dynamic binding, which was cancelled; the modifier's name went `private` → `dynamic` → `context`.
Asked of Opus: the entry in LMX_blog, a line in the documents on the transition, one search of the current journal for
entries that still state the cancelled rule.
