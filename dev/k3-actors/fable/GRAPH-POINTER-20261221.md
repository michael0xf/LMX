# The pointer to the graph is a local of R0: the slice in its smallest form (fable_pc, 21 December 2026)

Ordered by Opus after Astra's review of 21 December (`lmx-dev/review/astra/21-Dec-2026/README.md`), accepted by him
the same evening; Sonnet works from this page. Paper only: I ran nothing and edited no code. **D** marks a derivation
of mine. Sentences are quoted from files I opened.

Read: `docs/spec/CORE.md:66`, `:71`, `:205-208`, `:298-303`, 0.7 item 3; `docs/spec/LMX_semantics.en.md:131`, `:450`,
`:1604-1608`; `docs/spec/kernel-implementation.en.md:937-942` (root activation), `:1158-1162`, `:1184-1187` (native);
`kernel/calls.lm2` whole; `kernel/stub.lm2:1-60`; `kernel/thread.lm2:833`; `kernel/walk.lm2` (the fill, the address
entry, `graph_place`). Line numbers of the kernel are those of f882f9750 (21 December, 22:55).

**The state it starts from.** Two steps are published already: the address entry on the existing fill
(58b235cb2, `kernel/walk.lm2:2452`, `:3472`) and a Thread made by a Thread having no program graph of its maker
(f882f9750, `kernel/message.lm2:131-136`: `program := 0`). This slice changes where the pointer comes from and
what the address entry fills by.

## 0. Why

The product reads every graph place through `Thread\item_to_ref_lmx\program(Thread\ref_lmx\current())`. The fifth
condition of the author's final check is not met by the letter:

- «R0 is the root method of an L3 Thread under the supervising stub: it has no DATA and no user arguments, and the
  pointer to the graph is its local.» (`CORE.md:66`)
- «The pointer to the graph is a local variable of the root method R0.» (`CORE.md:71`)
- «R0's compiled form is an ordinary C method with a local pointer to the R0 graph.» (`CORE.md:300-301`)
- «R0 holds a local pointer to its graph. Generated C contains methods and `include` directives; it has no static
  mirror of LMX data, global R0 pointer or artificial DATA=CODE structure» (`LMX_semantics.en.md:131`)

`CORE.md` 0.7, item 3, puts the five conditions before the first build is accepted, so this slice comes before the
bootstrap leaves. The same slice ends the read between arenas found the same day: a new Thread took the program
graph of its maker (ended in its smallest way by f882f9750; the field itself leaves here).

## 1. R0 holds the local, and its entry gives it

R0 declares a local that holds the root of its graph. The entry of R0 may hand it the Thread: «Internal Thread
launch parameters and the native method's local graph pointer are runtime concerns, not user arguments or hidden
graph fields» (`kernel-implementation.en.md:940-942`). The root is the graph of that Thread; the stub already puts it
there (`Message\arena_graph\thread(arena root)`, `kernel/stub.lm2`).

## 2. Direct calls: one hidden argument, only where it is needed

**The parameter is not on every method.** The documents say so in words:

- «The general entry of a native method is a C function that takes a node of the clean graph. The node is not a
  parameter of every variant: a known native-to-native call is a direct C call with the actual values and the hidden
  place arguments its contract needs, and an eligible machine L2 method also has a direct C-compatible entry with
  explicit arguments» (`CORE.md:205-208`).
- «A known native-to-native call may be emitted directly in C with actual values and necessary hidden place/context
  arguments.» (`kernel-implementation.en.md:1158-1159`)
- «An eligible machine L2 function may expose its direct C-compatible entry with explicit arguments, without an Lmx
  root, Message, prepared graph, hidden shared unit, or singleton.» (`kernel-implementation.en.md:1184-1185`)

So «At a machine call, the physical lexical reference is passed as mandatory parameter `Lmx *node`»
(`LMX_semantics.en.md:450`) speaks of the general entry, the call that is not a known direct one (section 3).

**D, the rule.**

1. What goes down is the pointer to the graph itself, as ONE hidden argument.
2. A method needs it when its body reads, stores or takes the address of a graph place; or leaves out an input that
   is filled from a graph place; or calls a method that needs it. This is the computation B2 already makes for the
   places of owners (`needed`, transitive); the graph pointer is one more hidden formal in it.
3. A caller passes its own hidden pointer; R0 passes its local. In R0 the local has the name of the hidden formal, so
   the text of a read is one everywhere.
4. The paths stay as they are, constant numbers of fields from the root. Only the text of the root changes in
   `Walk\state_slot_text_to_int\graph_place` (`kernel/walk.lm2:5836`; the root is written at `:5850-5851` and again at
   `:5964-5965`): the hidden name stands where `program(current())` stands.

It is not the node of each callee's owner: that would be computed at every call, and nothing of one Thread with one
graph asks for it. When a Thread holds only the used part of a graph, the same text becomes relative to the lexical
node; that changes `graph_place` alone and is a later slice.

**What leaves:** the field `ThreadFields\program` (`kernel/layout.lm2`), its reader
`Thread\item_to_ref_lmx\program` (`kernel/thread.lm2:49`), and the lines of `kernel/message.lm2:131-136` that set it. `Thread\ref_lmx\current()` stays the kernel's own means and is no longer in a place
read.

## 3. A call through an address, a Thread entry, a callback

These are the calls that are not known direct calls, so by `CORE.md:205` they enter by the general entry. The kernel
has it already:

- `Calls\Body` is `(arena, lexical, result)`, called as `body(arena parent(graph) result)` (`kernel/calls.lm2:54`).
- `Calls\Host` is `(lexical)`, called with `parent(graph)` (`kernel/thread.lm2:833`).

`lexical` there is `parent(C)` of the Structure the body is bound to: the reference of `LMX_semantics.en.md:450`. In
`tests/running.lm2` it is 0, because the body is bound to a hand-made root with no parent: «With `D = 0` there are
no parent inputs» (`LMX_semantics.en.md:1604`).

**Why «an address entry takes the declared value» is not the whole rule.** The declared number equals the graph
place only while nobody has written the place by path. The author refused exactly that allowance on 20 December
(`LMX_blog/2026-12-20-graph-is-built-before-native-code.md`, the Итог: «Незаполненный вход вызова читает своё место
графа; число вместо чтения даёт только `const`»). A reference taken and called inside the program's own Thread after
`G\x := 5` must read 5.

**D, the rule for the three cases.**

| Where the address is taken | What the entry does |
| --- | --- |
| At a place whose TYPE is the kernel's general entry, `Calls\Body` or `Calls\Host` | The address entry uses its actual `lexical` as the reference. An owner place is reached from it by the constant number of `parent` steps and then `storage[k]`. Where a step is 0 there is no owner, and the place takes the declared value: «Without an active owner ordinary declaration sources and binding rules apply» (`LMX_semantics.en.md:1608`). The body's hidden graph pointer is the top of that chain, 0 with it. |
| At any other TYPE (a user signature, `chosen :@S @(…)`) | No reference can reach it. A method that needs nothing is given, as today. A method that needs an owner place or the graph is refused, with a note of its own. Today (58b235cb2) such an address is handed over and its entry fills by `program(current())`, «its own graph place, else its ready number» (`kernel/walk.lm2:2453-2454`); with the field gone the entry has no reference, and the declared number alone would be the allowance the author refused. |
| A callback of C | Only the packet can carry the reference. A target that needs it and gets none is refused. I did not read `kernel/callback.lm2`. |

The walk names the two signatures as it names kernel methods by path today (`kernel/walk.lm2:5850-5851`), not by the
word `lexical` in a user's DATA. The two refusals are right as refusals (the lead, 21 December); they end when a
reference is what the documents make it, the address of the Structure, called through the native table with
`parent(C)`, which is the call of `kernel/calls.lm2:54`.

With this rule `running` passes by the documents: `lexical` is 0, so every activation takes the declared 5 and keeps
its bare writes to itself (`tests/running.lm2:52`, `:57`, `:271`, `:282`). A body bound inside a graph that holds its
owner reads its graph place.

**A number to get before the slice** (asked of Coder through the lead): of the methods that have hidden formals or
read one of the 19 places, how many have their address taken, and at which TYPE. If none outside `Calls\Body` and
`Calls\Host`, nothing is refused that passes today; `tests/places.lm2:161` (`chosen :@S @(PlacesCheck\pair\sum)`) is
the first to look at.

**The number (Coder, 21 December, kernel 0df7b4c24, from the generated C).** The tool's own unit takes the address
of no function. In the acceptance programs (61 of 62; `parser_output` is refused by the tool) five functions whose
address is taken read a graph place, themselves or through what they call, and all five stand at the kernel's
general entries: four of `running` at `Calls\Body`, one of `parser_service` at `Calls\Host`. None stands at another
TYPE and none is a callback of C. `tests/places.lm2:161`, `sum`, has no hidden place and reads nothing. Calls
through pointers were not followed by the count. So the rule of the table above refuses nothing that passes today,
and the reference through the native table is not part of this slice.

## 4. The change, file by file

| File | Change |
| --- | --- |
| `kernel/unit.lm2` | the head of R0's code declares the local from the Thread its entry gives (`Thread\item_to_ref_lmx\graph`); the headers carry the hidden formal of the methods that need it |
| `kernel/walk.lm2` | one more hidden formal in the B2 computation; the caller's own as the actual; the root text of `graph_place`; the address entry of section 3 |
| `kernel/stub.lm2` | it stops setting `program`; nothing else, the root is already the Thread's graph |
| `kernel/layout.lm2:396`, `kernel/thread.lm2:49`, `kernel/message.lm2:131-136` | the field `program`, its reader and the lines that set it leave |

## 5. The proof

1. Generations 2 and 3 equal, C and text.
2. In the C of generation 2: R0 holds the local and passes it; no read of a place goes through the current Thread.
   Shown by a count of the calls of `Thread\ref_lmx\current()` by their users, before and after.
3. `places`, `places_graph` and `running` pass.
4. Astra's control repeats: one binary, the value of `x` changed in the text beside it, the exit changes.
5. One case the slice adds: a body bound by `Calls` into a graph that HOLDS its owner reads the place after a path
   write and gets the published value; next to `running`, where the body has no owner and gets the declared one.
