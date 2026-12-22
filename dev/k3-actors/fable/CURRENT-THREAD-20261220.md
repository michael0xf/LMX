# The acting Thread comes from the call, never from the arena

20 December 2026, fable_pc. Accepted by the lead (Opus) the same day. **It comes with the split into Threads, after
the generations are equal and the bootstrap is gone.** The first build needs none of it.

Every sentence and every code line quoted below was opened by me. What I derive is marked **Derivation**. I ran no
native; the four red natives are helper's result.

## What was wrong

My rule for the current Thread had four cases. Case 2 said: a method that is given an arena takes the Thread from
`roots\thread` of that arena. I gave it as following from two sentences (`docs/spec/CORE.md:66` «One logical arena
belongs to a Message», `docs/spec/kernel-implementation.en.md:258` «One arena is not accessed concurrently by several
threads»). They do not say it. Helper's commits on that rule turned four natives red (callback 8, running 17,
running_loop 4, running_reply 10; 0 before). Case 2 is withdrawn.

## Open points, in order

1. **The convention for a call through a pointer.** A method called through a pointer must receive the context
   like a method called by name. One convention is needed for it; I did not settle it, and I did not check whether
   a pointer call in `kernel/` could carry the context today.
2. Which of the eight sites of helper's commit (a) ask "who acts" and which ask "whose arena is this". I read the
   diff, not each caller.
3. Which tests rest on the seven refusals of section 4. Helper keeps the list of which test went red at which line.
4. **The selective receive of the mail.** `ThreadMail\arena_item_model_admit_result\select`
   (`kernel/thread_mail.lm2:101`) loses its only caller in `kernel/` when the start of a work with a child leaves
   `RunningWork` (the lead's decision of 20 December); only `tests/mail.lm2:243-255` calls it then. The lead keeps
   it for now: it belongs to the mail and keeps no state beside `children`. It stays by a sentence (the lead,
   20 December; I opened it): "Direct receive supports address filtering, obtaining all available mail, and its `0`
   end marker." (`html/LMX_semantics.en.md:3033`, 15.11.3, "One mail mechanism"). What is open is only its form,
   judged with the split into Threads and the interpreter. The second selective receive,
   `Post\arena_box_model_match_result\select_owned`, leaves with the shells of the old road: the same section says
   "`post`, `send`, and `receive` share one inbox and one publication/ownership mechanism".

5. **The lane of a child.** `kernel/manager_running.lm2` leaves with the API tables (the lead, 20 December): it had no
   installer, no caller and no test. Its own work was one thing: its `step` started a lane for a child that the
   service marks `stepped` (`RunningLane\arena_schedule\start`). When children get their lanes in the split into
   Threads, that is one branch in `Manager\item_now\step` on the state the service already holds
   (`Service\service_target\state`), not a second manager and not a table of references.

## 1. What the code says

Read on `main`:

- `kernel/message.lm2:134-137`: `(roots\owner)@ := item` always; `(roots\thread)@ := item` only when the item is a
  Thread. So `roots\thread` answers one question: which Thread IS the Message of this arena. An arena opened for a
  letter, a packet or a donor has none.
- `kernel/ownership.lm2:91-92`: at the attach both are set to 0 in the source.
- Three of the guards already say it: `(roots\thread)@ = 0 || ... = Thread\ref_lmx\current()`
  (`kernel/actual_attempt.lm2:36`; the same shape in `kernel/array_snapshot.lm2:44` and
  `kernel/translation_map.lm2:14`). The slot may be empty by design.

I had named this as a boundary and judged it rare. It is the common case.

## 2. Who names the acting Thread: the call site

No sentence gives the direction from an arena to a Thread. The sentences give the other one.

- `docs/spec/kernel-implementation.en.md:258-259`: «One arena is not accessed concurrently by several threads.
  Message/Thread/mail govern transfer.» The transfer is governed by who holds the Message; nothing is written into
  the arena for it.
- `html/LMX_semantics.en.md:2948`: «Delivery of an existing nonexecuting Message may transfer its storage to the
  receiving Message without moving the data. Its blocks join the recipient's one arena, and the old owner ceases
  releasing them.»
- `docs/spec/L2_spec_en.md:647`: «The LMX context comes from the program call site, not service locals in C
  functions, bridges, or the `call` dispatcher.»
- `docs/spec/kernel-implementation.en.md:1151-1152`: «A known native-to-native call may be emitted directly in C with
  actual values and necessary hidden place/context arguments.»
- `docs/spec/CORE.md:790`: «The read is a direct relaxed load of `running` of the current Thread, not a call.»
  Translated code has its Thread in hand without a call and without a search.
- For the entry from C, `lmx-dev/redesign/astra/03-KERNEL-3-ARCHITECTURE.ru.md:96`: «Владелец явно задаёт
  исполняющий `Thread` при подготовке.» So `Callback\make` takes the Thread from its caller, and the entry from C
  takes it from the packet.

**The rule now, two cases instead of four.**

1. The Thread is given by the call: a formal, or the context of the call.
2. At an entry that nothing calls from LMX (R0 under the stub, the start of an OS thread, an entry from C) it is the
   runtime parameter, or the record prepared for that entry.

An arena in hand is never asked who acts on it. `roots\thread` stays right where the question is "whose arena is
this": `kernel/collection.lm2:97` (`own_thread`) is such a read.

## 3. How the Thread comes down the calls

**Derivation**, and the lead's choice too. It is ours to decide, since the semantics of L1 are ours (the author,
19 December). The lead's decision for R0 becomes general: **every translated method takes the Thread as one hidden
context parameter of the generated C, and `Thread\ref_lmx\current()` is the one spelling that reads it.**

- No signature in `kernel/` changes. The cascade helper met in `kernel/lowered.lm2:14`, `:73` and at
  `kernel/arena.lm2:33` does not arise. R0 already has the parameter.
- `make_current`, the slot `entered_from`, the `tls:` registry and the C variable go. "Another Thread becomes
  current" is a call of its body with that Thread as the context. That happens at the executor's step, at the start
  of an OS thread and at the entry from C, and nowhere else.
- The `running` check of `docs/spec/CORE.md:790` needs the same parameter in program code anyway.
- Cost: one pointer argument per native call. «necessary» allows to drop it later for methods that never reach
  `current()`; not now.
- Generation 1 comes from the bootstrap, which would have to emit the same parameter or keep the present door. That
  is why the step stands after the generations: `current()` is one method, so the switch is one place.

The plain alternative is an explicit formal everywhere. It is within the same sentences and costs the cascade
through the signatures. It was not chosen.

## 4. The seven guards are checks, and native L2 makes none

- `docs/spec/CORE.md:838-840`: «the parser refuses only what it cannot read, the walk only where it cannot write
  code, native L2 checks nothing, and interpreted L2 and L3 check no more than the JVM does; that is the maximum».
- I read all seven on `main`: `kernel/actual_attempt.lm2:36`, `kernel/array_snapshot.lm2:44`,
  `kernel/translation_map.lm2:14`, `kernel/translation_packet.lm2:120`, `kernel/translation_service.lm2:75`, `:118`,
  `kernel/callback.lm2:78`. Each only refuses (`return: status\invalid`, `return: 0`, `return: 1`) when the running
  Thread is not the held one. None chooses a path by it. So they are checks of «not accessed concurrently by several
  threads», made at every use, in native L2.
- They go **as checks, not as tautologies**. A test that shows such a refusal loses its subject and goes, test by
  test; it is not rewritten to pass. Helper's commit (a2) collapsed them as always true, and the four red natives
  show which tests rest on them.
- The contract itself is kept by the structure: «Message/Thread/mail govern transfer». If a check of it is wanted,
  its place is the interpreter of L2 and L3, within the JVM limit.

## State of the work

Helper's commits (a) `6abbe8b68` and (a2) `4978fbbf9` are local in the worktree `helper-6a` and unpublished. The lead
parked the seven sites and the guards. The first half (the counters out, `ff4552c4a`) is accepted apart from this.

## 21 December: the pointer to the graph as a local of R0 (asked by the lead after Astra's review)

Astra's review of 21 December (`lmx-dev/review/astra/21-Dec-2026/README.md`) showed that the product reads every
graph place through `Thread\item_to_ref_lmx\program(Thread\ref_lmx\current())`, so the fifth condition of the
final check is not met by the letter: «The pointer to the graph is a local variable of the root method R0»
(`docs/spec/CORE.md:71`; `:66`, `:300-301`). The lead put the slice before the removal of the bootstrap
(`CORE.md` 0.7, item 3). My design, sent to him the same evening; **D** throughout.

1. **R0 holds the local; its entry gives it.** «Internal Thread launch parameters and the native method's local
   graph pointer are runtime concerns» (`kernel-implementation.en.md:940-942`).
2. **It goes down as one hidden argument, only to the methods that need it** (the `needed` computation of B2: a
   body that reads, stores or addresses a graph place, leaves out an input filled from one, or calls a method that
   needs it). «The node is not a parameter of every variant: a known native-to-native call is a direct C call with
   the actual values and the hidden place arguments its contract needs» (`CORE.md:205-208`). The paths stay constant
   numbers from the root; only the root's text changes. This replaces the decision of 20 December above, «every
   translated method takes the Thread as one hidden context parameter», for the reading of places.
3. **`ThreadFields\program`, its reader and its inheritance at `message.lm2:131-136` leave.**
4. **A call that is not a known direct call enters by the general entry,** which the kernel has: `Calls\Body`
   `(arena, lexical, result)`, called as `body(arena parent(graph) result)` (`kernel/calls.lm2:54`), and
   `Calls\Host`. `lexical` is `parent(C)`, the reference of `LMX_semantics.en.md:450`. An address taken at one of
   these two TYPEs reaches an owner place from `lexical` by `parent` steps; a step that is 0 means no owner, and the
   place takes the declared value (`en:1608`). An address taken at another TYPE gets no reference: a method that
   needs one stays refused. I did not accept «an address entry takes the declared value» as the whole rule: the
   number equals the graph place only while nobody wrote the place by path, which is the allowance the author
   refused on 20 December.
5. **Proof:** generations equal; in the C, R0 holds the local and no place read goes through the current Thread;
   `places`, `places_graph`, `running`; Astra's control with one binary and a changed text; one new case, a body
   bound into a graph that holds its owner reads the published value.

Not read by me: `kernel/callback.lm2`. Not counted: which methods that read a place have their address taken, and
at which TYPE (asked of Coder through the lead).
