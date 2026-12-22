# An input filled from the context of the call: the slice after the graph pointer (fable_pc, 21 December 2026)

Ordered by Opus. Paper only: I ran nothing and edited no code. **D** marks a derivation of mine, **for the lead** a
point to decide. `S` is `docs/spec/LMX_semantics.en.md`, `H` is `html/LMX_semantics.en.md`; line numbers of the
kernel are those of f882f9750. It stands on [GRAPH-POINTER](GRAPH-POINTER-20261221.md).

Read: `S:2122-2262` (context binding, whole), `H:3511-3530` (17.3.2), `S:1604-1608`; `tests/places_context.lm2`
whole; `kernel/walk.lm2:5416-5450` (the fill of an input the call leaves out), `kernel/modifiers.lm2:1-30`;
[EXPECTED-E4-E6](EXPECTED-E4-E6-20261218.md), row 2 of part 2.

## 0. The case

`tests/places_context.lm2`: the caller has `x :int 5` and calls `context_callee\work()` with no actual; the callee
declares `context: x :int`, reads `x` and writes `x := 9`. Expected 55 (the callee saw 5, the caller keeps 5); with
`context: x :int 7` expected 75. Today the program translates and its native ends with 134: the walk fills `x` as
a plain left-out input and reads the callee's graph place, and a place declared without a value has none
(«`uninit:T` remains», `S:2169`).

## 1. The sentences

- The order (`H:3514-3520`): «An own place uses the following sources in order of precedence. 1. An explicit
  admitted actual. 2. A value from an active frame for the same lexical declaration. 3. A ready initial value or
  retained computation description. 4. A matching caller value if contextual lookup is permitted. 5. The ordinary
  unresolved or uninitialized state.»
- Who permits: «The `context` modifier on a receiving declaration permits lookup of a same-named source in
  accessible caller frames. An unmarked declaration follows ordinary lexical binding. Reading or filling an own place
  requires permission only at the receiving end.» (`S:2132`)
- What it is not: «Searching another caller namespace by name requires receiving `context`. Without a source
  `uninit:T` remains.» (`S:2169`); «With plain `x :int` there is no autofill … With `context: x :int 7`, the own
  default remains 7; an explicit actual can replace it.» (`S:2183`)
- The filled place is the callee's own: «`work` gets 5 in its own `x`, then changes only its own cell to 9; the
  caller keeps 5» (`S:2183`).
- Which caller: «The contextual source priority is the nearest available current caller place, then available
  inherited caller context, then the callee's lexical source.» (`S:2218`); «An intermediate method which does not
  consume the name creates no dummy local and needs neither a `context` declaration nor a transitive list of
  descendants' requirements.» (the same paragraph)
- The TYPE: «`context` applies to a typed declaration. … A name alone after `context` is insufficient.» (`S:2134`);
  «A value obtained by lookup must meet the declaration's requirement with the permitted conversions. A matching
  name alone does not establish this.» (`S:2237`); «Translation checks known requirements.» (`S:2239`)
- Native code: «Known native calls preserve the same source and place contracts through their ordinary hidden
  transport.» (`S:2220`); «The translator may collect those requirements in advance solely to optimize a particular
  region if it proves that no other calls are possible there.» (`S:2222`)

## 2. Where the walk is today

`kernel/walk.lm2:5425-5450` fills an input that no actual took and already names the five sources in its comment:
source 2 is `named()` (the active place of the declaration's group), source 3 is `graph_input()` and then
`initial()`, and after them the code writes source 5. **Source 4 is not written;** the comment says «a caller's
value needs `context:`». The walk sees a modifier already: it climbs over a Structure whose name is a modifier
(`Modifiers\arena_name_to_int\modifier`, the same lines), so the declaration under `context:` is found as the
input it is.

## 3. The change, in three steps, each refusing aloud what it does not write

**Step 1, the documented example: the immediate caller, an own place.** In the fill, after sources 2 and 3 gave
nothing and before source 5:

1. the input counts as contextual when the chain from its declaration to the group passes a Structure named
   `context` (the climb the walk already makes);
2. source 3 is not a graph read for a place declared with no value: there is nothing to read; that is today's 134;
3. the name is looked up at the call, in the caller's own method, by the walk's ordinary search back and up (its
   formals, its locals reached before the call, the places of its owners), and what is found is written as the
   actual, exactly as the written actual `x := x` would be: a value, admitted and converted to the declared TYPE by
   the ordinary rules;
4. where the caller has no such name, step 1 refuses with a note of its own, `context_chain`, unless the caller is
   R0 or an entry by address, which have no caller: there source 5 is exact.

**D, why the refusal in 4.** The sentence says «then available inherited caller context»: a caller further up may
hold the name. Writing source 5 there would be a silent wrong answer.

**Step 2, the chain and a declaration in CODE.** The transport is a hidden formal, by the same computation as
B2's `needed`: a method takes `the context of x` when it consumes it where its caller cannot be seen from the fill
(a `context:` declaration reached in CODE, as `fromCaller` of `S:2250-2252`), or calls a method that takes it and
has no name `x` of its own to give. It carries the address of a source place, or 0. Each call passes the caller's
own `x` where it has one, else the caller's hidden one, else 0; R0 and an entry by address pass 0. The closure is
allowed here because the unit of the first build is the whole program and its calls are known direct calls
(`S:2222`); it lifts the refusal of step 1.
**For the lead:** the hidden formal is keyed by the name and the declared TYPE of the receiving declaration, and a
supplier whose place has another admitted TYPE passes the address of a converted temporary; that is right for
filling an own place, which copies.

**Step 3, the caller's place itself.** Where the `context:` declaration stands in a lexical ancestor above
`parent(C)` and the method has no declaration of the name, «lookup can select the caller's place directly»
(`S:2188`): the name IS the caller's cell, a write goes through, and «a direct contextual write to it is refused»
where the source is not itself `context` (`S:2203`). It needs the address of the real place, with no conversion,
and the check of the write at every call that supplies it. Until it is written, such a declaration is refused with
a note of its own.

## 4. The general entry

A context is the chain of the LMX calls that led to the consumer.

| Entry | Context |
| --- | --- |
| The kernel's general entries, `Calls\Body` and `Calls\Host` (a Thread body, a host) | The body begins a chain: no LMX frame called it («R0 has no DATA and no user actuals», and a Thread is «not a common frame», `S:1712`). Its contextual inputs take source 3 or source 5; the entry passes 0. Allowed. |
| An address at another TYPE, called by the program | By the semantics the caller's frames are in the chain; the public signature has no place for them. The address of a method that consumes or forwards a context name is refused, as the address that needs the graph is. |
| A callback of C | «Native bridge temporaries do not become an extra language caller; actual intermediate LMX calls keep their ordinary place in the chain.» (`S:2147`): the chain goes on across the bridge, and no transport does. Refused. |

So a context does not pass through the general entry: it ends there or the address is refused.

## 5. What is refused at translation

| Note | When | The sentence |
| --- | --- | --- |
| `context_untyped` | `context: x` with no TYPE | «A name alone after `context` is insufficient» (`S:2134`) |
| the ordinary refusal of an actual | the caller's `x` is found and its TYPE is not admitted by the declaration | «A value obtained by lookup must meet the declaration's requirement … A matching name alone does not establish this.» (`S:2237`). Not passed over in search of a farther source: «it cannot rescue a rejected candidate» (`S:2151`) |
| the ordinary ambiguity | two declarations of the name at one level of the caller | «a bare-name use is ambiguous when its considered set contains more than one» (`S:2143`) |
| `context_chain` (step 1 only) | the caller has no such name and is not the start of a chain | section 3 |
| `context_outer_place` (until step 3) | the declaration stands above `parent(C)` | section 3 |
| the address, section 4 | a method that needs a context is taken by address at a TYPE that is no general entry of the kernel, or is a callback's target | section 4 |

Nothing is checked when the program runs: native L2 checks nothing.

## 6. The cases, each result from a rule

| # | Program | Result | Rule |
| --- | --- | --- | --- |
| 1 | `places_context` as it stands | 55 and 75 | sources 4 and 3; the own place (`S:2183`) |
| 2 | the same callee, `work(x := 3)` | 35 | source 1: «An explicit actual takes priority» |
| 3 | caller `x :long 5`, callee `context: x :int` | 55 | the built-in conversion at reception |
| 4 | caller `x :@char`, callee `context: x :int` | refused at translation | `S:2237` |
| 5 | `context: x` with no TYPE | refused at translation | `S:2134` |
| 6 | caller with no `x`, callee `context: x :int 7`, `return: x` | 7 | source 3 |
| 7 | step 2: A has `x :int 5`, calls B, which has no `x` and calls C with `context: x :int` | C sees 5; A keeps 5 after C wrote 9 | `S:2226-2230` |
| 8 | step 2: the example of the semantics, `Run\run()` | 31 | `S:2243-2261`: 10 from the lexical source and 21 from the caller |
| 9 | step 3: the example `Context\Worker\work()` with `context: x :int 5` in the caller | the caller's `x` is 9; with plain `x :int 5` the write is refused | `S:2188-2203` |
| 10 | `@(context_callee\work)` at a user signature | refused | section 4 |

**One control that is not a native result.** «With plain `x :int` there is no autofill»: the input is then in
source 5, and a read of an unresolved place has no value a rule gives («the runtime does not invent a type or an
initial zero», `H:3522`). So it is shown in the C of the call, where the argument is not the caller's `x`, and not
by an exit code.

## 7. For the lead, in one list

1. Step 1 alone makes `places_context` pass and refuses the rest aloud; steps 2 and 3 are slices of their own.
2. The hidden formal of step 2 is keyed by name and declared TYPE (section 3).
3. The kernel's own sources use no `context:` (a search: only `tests/places.lm2` and `tests/places_context.lm2`),
   so no step changes the C of the kernel; the proof of each is the natives and equal generations.
