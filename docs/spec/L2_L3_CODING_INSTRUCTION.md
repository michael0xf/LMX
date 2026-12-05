# L2/L3 developer instruction

<a id="required-explicit-actual"></a>
### Explicit supply for a required input

The author's clarification of 2026-12-05 makes `required` demand the corresponding input's explicit actual **on every call**. A default or other declaration data, an initialized retained DATA place, lexical or dynamic sourcing, and assignment do not replace supply in the current call. DATA checks this before CODE; reached CODE `required: x` checks the same current call's input-supply fact. An own CODE local receives no input actual: its initializer cannot satisfy `required`. This is not a value-readiness check. Ordinary unmarked inputs keep their optional/default/binding contract; ordinary type admission detects invalid consumption of `uninit:T`. An uninitialized source-graph field and an initialized lexical place in an active frame are distinct. [Full rule and observations](LMX_semantics.en.md#required-receiver).


**Array assignment and declaration, 2 December 2026.** An Array declaration creates its own instance descriptor in `value`; there is no `uninit:Array`. `A := B` copies admitted elements into A's existing `storage`. It preserves A's descriptor, `parent`, TypeRef, `length`, storage address and reserve; it neither aliases B nor silently resizes A. Shape/admission checks and the required RHS snapshot precede stores. An explicit allowed resize of a dynamic Array is a separate operation. References are passed as pointers.

If every axis length is specified at creation, storage for the complete fixed extent is allocated immediately; the Array has no capacity and never changes size. A zero extent is still specified. Any unspecified axis makes the Array dynamic; its reserve is proportional to the explicitly specified axes under the allocation policy. Initializer length and `capacity == length` do not turn a dynamic Array into a fixed one. Creating an Array does not promise zero values for unspecified primitive elements.

Every Array TYPE occurrence, including the target type in `@[]T`, obtains the shared canonical type descriptor. Constructing a typed pointer TYPE also obtains its canonical descriptor and retains the target TypeRef. The `type` field has an actual target; this is not deferred until an Array instance exists. A pointer declaration alone does not create that target instance. The shared TYPE descriptor and the instance descriptor in `value` are distinct. [Declaration](ARRAY_STORAGE.en.md#array-declaration) · [Fixed and dynamic](ARRAY_STORAGE.en.md#fixed-and-dynamic) · [TYPE materialization](ARRAY_STORAGE.en.md#type-materialization).

`lmx` is the distinct **lmx-link** type: a reference to the existing Array that represents an LMX Structure, not that Array value or an ordinary pointer type. A bare Structure mention is such a link. `@link` yields an ordinary pointer directly to the target Structure, not the address of the link record and not a double pointer. The link and that pointer have the same `value` — the target Structure address — but different types and translation rules. A data lmx link, including a computed link, is grouped within its own region under [the common Expression rules](EXPRESSION_ALGORITHM.md#expression-data-group). Every group is an LMX Structure and Array; the storage distinction between a link and its target does not create another container kind. `@link` passes the whole Structure address. [lmx-link](LMX_semantics.en.md#lmx-link).

Ordinary pointers transparently support target field access, indexing, calls and the applicable target-assignment operations. Assigning an address to a pointer uses the existing conversion table and `satisfies` on that address. A numeric RHS is an address candidate: zero passes the same check, bare `@` admits every numeric address, and `@int: p; p := 16384` checks address 16384 for `@int` rather than rejecting its numeric spelling or writing 16384 into the target int. Addresses are stable and the TypeRef before `value` supplies the addressed value’s type. A pointer-valued RHS retains its TYPE. Failed address admission does not trigger a second interpretation as target assignment. When the target-assignment contract consumes an Array value through a pointer to Array, it copies elements into the existing target storage without replacing the descriptor. Bare lmx-link follows its distinct Expression grouping rule; `@link` supplies the target pointer. [Pointer assignment](LMX_semantics.en.md#pointer-assignment).

**DATA-frame contract, 2026-11-30.** The selected CODE still takes DATA and expected arguments from its actual `parent(C)`, including `0`. At any depth a call reuses the applicable active DATA frame while retaining separate CODE locals/control/result. The existing argument mechanism runs again over these places; explicit actuals update them, omitted actuals preserve established values/descriptions, and no old DATA values are restored on return. Signatures, arity and optional inputs are unchanged; there is no requirement to supply every DATA field. Recursion uses the same rule. CODE contains no nested function declarations and does not implicitly expose non-dynamic CODE locals. [Normative contract](LMX_semantics.en.md#retained-data-frame) · [Raw graph and primitive arena records](LMX_semantics.en.md#pure-graph-and-execution).

**Current extension:** [types, universal sequences, generic patterns, and callable adapters](CORE_SEQUENCES_REGEX.en.md). The root specifications of this uploaded archive govern this edition; old contradictory spellings are superseded.

> **Repository note.** This file is the edition of 2026-11-21, transferred verbatim from the author's
> documentation packet (it lay in `docs/new_parts/newdocs/` and was removed there as a duplicate on the author's
> order of 2026-11-21); only link targets were adapted to repository paths.
> The mandatory build order of this repository is to_fable2_fast_build.md (historical repository reference `../../to_fable2_fast_build.md`); the
> implementation state is recorded in READ.ME (historical repository reference `../../READ.ME`), the [current implementation contract](kernel-implementation.en.md) and the
> current pipeline (historical repository reference `../../steps/current.md`).

This instruction accompanies the standalone English documentation packet. It
applies the [semantics](LMX_semantics.en.md), [grammar](LMX_grammar.en.md),
[L2 contract](L2_spec_en.md), and [kernel implementation contract](kernel-implementation.en.md).
The author's requirements and accepted supplements are part of that model: the
[index](README.md#subjects) names the place of each subject in the documents.

The files in this archive are the review surface. Their relative links and
examples can be checked without running a repository documentation generator,
rebuilding a Russian counterpart, or performing a bootstrap. Runtime acceptance
requires its own measured evidence; this document does not report such a run.

## 1. Work from the accepted contract

Integrate both source forms through existing consumers, not another parser.
All receivers already reach Expression structurally. Preserve canonical names,
complete actual roles, source activation and full throws. The permanent
[generic-operation](GENERIC_OPERATIONS.md),
[equality](GENERIC_EQUALITY.md),
[monadic](MONADIC_OPERATIONS.md) and
[form-lowering](OPERATION_FORMS.md) chapters supply the complete code designs
and acceptance matrices. Validate reached execution separately from source
parsing, reference-model checks and documentation consistency.

Before an implementation change, identify the exact affected source, the current
contract, the existing shared worker, and the observable result to establish.
Determine which requirements the current implementation already satisfies.
An old checkpoint or a statement about a former implementation is not evidence
about today's working tree.

Use one writer for overlapping runtime paths and coordinate ownership of builds.
Independent document work and read-only reviews can proceed separately. Keep
unrelated work outside the change.

When two applicable requirements genuinely conflict, record the smallest example,
the two rules, and the differing outcomes. Continue independent work while that
specific decision is resolved. Do not hide a new language rule in an implementation
exception or make a test pass by silently changing its intended observation.

The two inherited review cases are derived from the common rules in
[REVIEW_NOTES.md](REVIEW_NOTES.md#open-questions). Implement those consequences;
do not turn a resolved example or an unspecified host fixture profile into another
language-approval gate. Ask the author only when applicable current requirements
actually contradict one another, with both clauses and the distinguishing case.

## 2. One source graph, one parser, and one grouper

**Shared implementation requirement, 2026-11-27.** The target has one main LMX parser containing the square subparser, which calls that same main parser for every expression and `{...}` region and resumes at its returned position. After parsing, every Expression consumer calls one shared implementation of semantic grouping. Duplicate parsers, independent binding algorithms and their tables are removed; independent scale adapters do not satisfy this requirement. Backend emission and actual preparation consume the common grouping result. [Architecture contract](EXPRESSION_ALGORITHM.md#single-parser-and-grouper).

**All receiver records remain in the source graph as written. Computations and
semantic transformations take place exclusively in namespace. Terminal primitive
declarations remain in the graph as direct `{type value}` records.**

The graph is the complete literal source, including those primitive leaves at
the addresses held by Structure cells. All receiver structures—including `for`,
`if`, `merge`, `copy`, and `import`—remain available as written and can be replaced
by ordinary explicit graph assignment. Do not introduce an uneditable executable
representation or a special mutation protocol. Apply the existing explicit
compile/endturn restart mechanism when an executable change needs recompilation.

The whole program is that complete graph plus a binary containing compiled
native methods. `parent` and `length` are logically determined from source
structure; the other contents lie in the Lmx pointer array and its referenced
records. Keep the ordinary stored-header contracts: this does not require
reconstructing them from text on every access.

R0 lowers to an ordinary C method with a local pointer to the R0 graph. The
interpreter also uses a binary R0. Do not replace that local pointer by a hidden
global program instance, or add a static DATA replica, materialized namespace
graph, copied executable body, or expanded program for the walker. Frame values,
source references, selected binding maps, and temporary compiler analysis serve
their specific operations; they do not form a second runtime program graph.

P0 builds the written receiver–arguments model, retaining every Frame, boundary,
and explicit group. It does not execute defaults, import names, expand composition
results, or delete a sole anonymous group. Semantic role, resolution, precedence,
and admission are applied after that structural parse.

Use the same expression mechanism in an actual, initializer, return, field, and
nested receiver. A consumer's contract determines what it requires; it does not
supply a second parser for a familiar receiver spelling.

The existing canonical-name/address information identifies a written receiver.
Prepared native calls use the admitted addresses and machine contracts. Do not
replace these with an independent opcode graph, a second source AST, or a
persistent global variable-binding registry.

Allocating a computed value or a copied graph result does not authorize rewriting
the source receiver that produced it. Explicit program writes keep their own
graph-memory contract. Namespace values and source records must remain
distinguishable in diagnostics and serialization.

### 2.1 Block boundaries

A one-level dedent closes the ordinary open level. An explicit permitted marker
can close the larger boundary described by the grammar.

A physical blank line outside protected literal/comment content completes the
whole current syntactic block through the root boundary. This is the common
level-completion mechanism, corresponding to the conceptual `-1` boundary
where a source `---` cannot itself be written. Several consecutive blank lines
are harmless.

Apply the exact rule and the [observations of blank-line closure](LMX_grammar.en.md#levels)
of the [grammar](LMX_grammar.en.md), including paired delimiters, Mix documents,
EOF, and protected text. A blank line does not invent a matching closing bracket
or silently repair malformed bounded syntax.

Verify an existing implementation before changing it. The requirement is not
grounds for a separate blank-line parser or a mandatory rewrite of an already
conforming common scanner.

In LMX examples, do not insert decorative blank lines inside a vertical block
that is meant to remain open. A blank line between completed top-level Structures
is an intentional boundary. Avoid redundant `end:` or `---` markers when a
normal single-level dedent or a permitted terminal return already expresses the
intended close.

`end: head` closes an open Structure by its head: `dataset: harvest` closes
with `end: dataset`, and `[]: matrix` with `end: []`. A name supplied in its
body is not a closing target. The closing line's level selects the open
occurrence of that head.

An explicit `end:` has its own purpose (the author's clarification of 2026-11-23,
journal (historical repository reference `../../LMX_blog/2026-11-23.md#end-purpose`)): it closes a long function that
does not end with `return` and, where it helps the reader, a long nested
function even when its last statement is `return`. After a short function, or
after a top-level function that ends with `return`, it is redundant.

## 3. Declarations, calls, and writable places

A bare atom reads a value/reference and does not invoke it. A method pointer or
ordinary Structure is invoked by an explicit CODE Frame. Dereferencing a reference
does not itself execute the referent.

The same structural form is interpreted by role:

| Form | DATA reading | CODE reading |
| --- | --- | --- |
| `A()` | Empty Structure declaration | Invoke A with an empty actual tail |
| `A: ()` | A with one empty anonymous Structure | Invoke A with the written structural actual |
| `A: B` | A containing a reference to an already visible B | Invoke A with actual B |
| `int: i 5` | A primitive declaration | Declare the corresponding execution place; repeated execution is distinct from a duplicate source declaration |
| `i := value` | A retained written form unless consumed by its declared contract | Write an already known writable place |

A receiver declares a place, as in `int: i 5` or `@: ptr`. The first argument names the place.
In `@: ptr @myModel`, `ptr` is a void pointer to the named Structure `myModel`.
In `@Model: ptr @myModel`, the head requires the target to satisfy `Model`.
Both forms explicitly pass the whole named Structure. An existing pointer variable is passed by its value; prefixing that variable with `@` would take the address of its cell. Nested `Model: Other` remains a
Frame; it is not an alternative spelling of the typed declaration's candidate.

`i: int: 5` does not declare the primitive i. A structural declaration's name
does not become assignable merely because an expression appears after its colon.
The name of a declared Structure is bound permanently with or without `const:`. Use a declared reference variable to rebind a reference in the frame. To write into the clean graph, select the field by an explicit path and assign the value: `S\x := v` gives the field the value and keeps its declared type. A bare `x := v` is a write of a frame variable and is not published to the graph. `slots[n] := p`, with `slots` explicitly viewed as `[]@`, stores the raw address held in a storage slot under the array rules of the execution mode. Use as an lmx element requires an address of a valid arena value record; writing an arbitrary or null address into a raw view does not establish that validity. The assignment stores a value and does not change the type of the place; the translator, the interpreter and native L3 track it by `satisfies`, native L2 does not do this automatically, and such a store checks no modifiers. A store by index is the physical write by the array rules: the value is assigned into the cell as is. `S\x := (k)` is a write into the clean graph, not into an array cell, so its right side is an expression and the value of `k` is stored. [Graph assignment](LMX_semantics.en.md#graph-fragment-assignment).

Compiling or executing a call checks declarations in its DATA and CODE. Two distinct declarations of the same variable name at one level are an error. The pure graph retains both occurrences. Reaching the same source declaration again in a loop or a later call is not a second declaration; its ordinary initialization and place rules still apply. Same-named ordinary Structures remain separate occurrences and require explicit indexed selection.

`S\[N]field` selects a same-name DATA occurrence. `a[i][j]` and `a[i]\[j]`
have their distinct rectangular-index and reference-following meanings. Do not
repair one operation by changing the syntax or storage meaning of another.

## 4. Structural call, DATA, and return

Each call form executes the selected target `C` with `parent(C)` as its only DATA. A pointer call uses the dereferenced target. `call(@A @C)` fills the target’s inputs from `A`. A modifier in DATA preserves the root declaration role of the record it modifies. Keep all receiver edges when following an explicit path. [DATA traversal and namespace](LMX_semantics.en.md#data-root-declaration-execution).

| Form | Actuals |
| --- | --- |
| `call(@C)` | None |
| `call(@A @C)` | A |
| `C()` | Empty written tail |
| `C(args)` | Written actuals admitted by the common algorithm |

`call` has parameters `args` and `code`. The one-argument form requires code;
the two-argument form requires both. `call(code := C)` fixes its single actual
without an E reading. `call` executes C itself and does not search for a child
named code.

The separate DATA argument, the builtin `data` name, `fncall`, and executable
`fn`/`sub` definitions are removed. Ordinary user names follow their current
resolution contract. `node` remains the explicit lexical operation, fixed for
the current method activation; it is not a synonym for every nested Structure's
immediate parent.

To combine different data and code, establish the structural relationship before
calling. Merely placing a reference under a new container does not reparent it.
The call site, native implementation address, or service dispatcher does not
replace the selected occurrence's lexical context.

Startup always starts R0 as an ordinary L3 Thread beneath the stub parent and
executes its CODE from the beginning. R0 has no DATA and no user actual arguments.
Do not synthesize self-DATA, an empty DATA Structure, or an artificial data field.
Internal Thread/runtime launch parameters are not user signature arguments. Its
native C method holds the R0 graph pointer locally, including when the invoked
program operations use the interpreter. The stub Thread parent is not a source
DATA parent.

Use the same activation preparation as for other CODE, with an optional real
DATA parent. If DATA is absent, skip only input reception; preserve ordinary
CODE-local namespace preparation, reached declarations, arbitrary calls,
dispatch, cleanup, and exits. A named case or handler is called through those
ordinary mechanisms after root startup, never selected in place of R0. Arguments
owned by the stub parent can be sent to the running root by an ordinary message;
they do not become `call(R0, args)` or hidden formals. See the
[common activation sketch](kernel-implementation.en.md#root-activation).

`return` in DATA describes a result and assigns nothing. In CODE it is the return
receiver. Ordinary Structure calls and explicit `call` may return that described
value. End of code does not synthesize a return.

### 4.1 One invocation mechanism

Ordinary calls, reference calls, handlers, and structural execution use shared
selection, binding, admission, namespace, and result workers. Known native calls
remain direct C calls when the prepared contract permits them.

The dispatcher must retain the language caller's context. Its own service locals
must not become the source of autofill or transparent binding.

`catch` retains its handler rules: matching by failure name/scope, no execution
during the initial direct pass, normal payload actuals, cleanup and continuation,
and the established distinctions between nested and neighboring handlers.
Moving it to the common call model does not turn it into an ordinary function.

## 5. Named signatures and implements

Write a named signature with the ordinary `::` operand, a declaration name on the left and one whole DATA description on the right:

~~~lmx
SumSignature :: (int: left; int: right; return: int)
~~~

The name is a constant signature declaration. The template uses the ordinary
DATA notation. A result field makes a value signature; its absence makes a
procedural signature. It creates no executable method.

An ordinary structural template checks every part of its explicitly required
tree. If the template contains a method subtree, that subtree is part of the
requirement. Use a minimal template when only a minimal structural interface
is intended.

The signature branch of the same `satisfies` compares the count and ordered types
of explicit parameters and the presence/type of result. Parameter names,
initializer values, and implementation trees are not signature identity keys.
No separate signature-validator subsystem is introduced.

A call through a signature-constrained reference uses the public signature names to
select argument positions. Those positions map to the candidate's corresponding
parameters even if its names differ. Evaluation order remains the written order;
matching does not rename the candidate or reorder effects.

Defaults, requiredness, throws, and hidden binding use the actual candidate's
contracts and names. A default in a requirement is not copied into the candidate
merely by checking it. `return` is not an input.

## 6. Resolve a target and fill known DATA places

The target is resolved explicitly by name/reference, including an occurrence index for same-named Structures. Do not select a declaration by arity or alternate readings of supplied material. Its DATA variables define the places and their order; computed declarations still contribute their declared type, while ordinary Structure definitions do not.

Process no actuals or one ordered actual sequence. The common grouper first identifies Expression boundaries and then processes each group within its own region. A data lmx link and a computed result retain their occurrence. During runtime Expression evaluation, remove single-element wrappers until an atom or the empty or multi-field group itself is reached. The source graph stores everything as written. Every group is an LMX Structure and Array. Map the resulting actuals to the known DATA places without turning inner fields into extra actuals. A whole structural pointer is `@Struct`. Obtain demanded values once under their consuming roles and retain completed effects.

Fill positions in order. A named actual at its current position advances the positional cursor; naming another position disables it. Unknown names, duplicate supply and excess actuals are errors. Apply the selected target's admission, default, required and dynamic policies. Reuse active DATA as before, with separate CODE-local state. An error never retries another target or argument interpretation.

## 7. Passed declaration receivers

A declaration receiver passed as an actual in CODE is read as DATA. Retain the
form as an ordinary Structure; do not execute it as a call or run its initializer
just to pass a value.

| Situation | Required handling |
| --- | --- |
| No outer named assignment | Pass the declaration Structure to the current positional input under ordinary admission |
| An outer `name := ...` names the actual | Use that outer destination and its ordinary admission; retain the form's own inner name |

Never look up the inner name in the receiving DATA/interface, even when it
coincides with an input name. There is no matched-name/absent-name branch in
either interpreter reception or native lowering. Only an explicit outer label
selects a named formal and affects the named/positional cursor. The ordinary
actual-sequence mechanism preserves groups and processes lmx; parser and typed-leaf representation are unchanged.

When the accepted declaration is executed, its root declaration logically
supplements the executing code's root namespace. Physical source parents are not
rewritten; no fields are inserted into source code. Each reached invocation of the retained declaration executes
it again. The first creates the receiving local, and later executions update
the same place under repeated execution of that one source form. A call rejects two distinct variable declarations of the same name at one level in its DATA or CODE.

The associated body uses that receiving place. Entering the body must not
construct another independent item or evaluate the iterator initializer again.
Real nested scopes inside the supplied form retain their normal shadowing.
The associated body's source-context places remain live: `total += item` in
an accumulating demo writes that demo's `total`, while `item` belongs to the
receiving iteration execution. Use the existing associated-body context;
do not replace total with a generic fallback copy or introduce a new closure.

Do not extend this rule to every ordinary call-shaped Frame or every Structure
reference. `Producer()` in CODE remains a call of Producer. Resolution of the
head's declaration contract supplies the distinction; no hardcoded list of
`iterate`, `iteration`, `item`, or primitive receiver names is needed.

The complete examples and named-order cases are in the
[declaration arguments](LMX_semantics.en.md#declaration-arguments) and the
[required observations](LMX_semantics.en.md#declaration-observations).

## 8. Binding places and receiving dynamic

The receiving declaration opts into dynamic lookup. An ordinary caller field needs no modifier for reading or own-place filling. A direct dynamic write to a selected caller place requires `dynamic` on that source field and the same conditions that permit the corresponding lexical write. Without a visible receiving `dynamic`, name resolution remains lexical and an ordinary empty input is not filled by a same-named caller field. The caller namespace overlays lexical sources only for admitted dynamic receiving names; the common resolver and ordinary place ownership remain unchanged.

`dynamic: int: x` is an ordinary typed declaration permitting contextual binding. `dynamic: x` simultaneously declares a place with a computed type and permits dynamic binding; **there is no separate non-dynamic form of that computed-type declaration**. In the actual DATA/parent it contributes a formal argument position; in CODE it declares an own local place. Reflection, signature matching and partial retain that position, its source declaration and ordinary type computation from the admitted actual/selected source. They neither omit it nor silently substitute `@`. This is distinct from computing the value of an explicitly typed variable and from ordinary generic/type expressions.

For `dynamic: x`, `type` in the received `{type value}` gives the actual type. Translation rejects a use if its required `satisfies` is known to return `0`. The interpreter checks the reached operation against the actual type. Native L3 checks any outstanding type requirement before that operation. Native L2 uses the type information it needs without a mandatory check at every use. [Computed type and admission](LMX_semantics.en.md#dynamic-binding).

An applicable active lexical DATA place is retained even when its source record has no initializer. For a new own place without that source, filling uses explicit actual, then its own data/default, then permitted dynamic filling, then ordinary uninitialized-state checks if every admitted source is absent. Filling an own typed or computed-type place does not make it an alias. A visible dynamic declaration in a more distant lexical ancestor can describe an external name, outside the current DATA/CODE: there the immediate caller place may be selected transparently, or retained fallback supplies its own working value. Moving that declaration into current DATA or CODE gives an own formal/local under the same rules. Dynamic lookup never extends a place's lifetime.

Explicit arguments, lexical access, node and graph paths retain their contracts. The original `dynamic` receiver stays in the clean graph; a physical path through its record is `S\dynamic\x`. There is no separate source export flag or second graph of permission flags. Source `dynamic` permits direct dynamic writes only; it does not filter ordinary dynamic reads or own-place filling. New inner declarations determine their own receiving policy; permission does not spread by spelling or by copying a value. Native and interpreted execution must preserve these same choices.


A transparent place uses the caller's actual cell; admitted writes and initialization changes are immediate. Direct dynamic writing requires source dynamic and ordinary lexical write conditions. Retained fallback remains an own working value. A hidden native transport pointer does not change the LMX type or add a visible reference level. Reachability through A → B → C needs no forwarding-only declarations and no static transitive requirement union. Each receiving declaration independently permits contextual lookup. A suspended producer does not rebind dependencies to a later next-caller.

**Modifier change; ordinary calls and places.** Receiving dynamic permits lookup. Source dynamic permits a direct dynamic write to the selected caller place only where the corresponding lexical write would be allowed; a plain source still supplies reads and own-place filling. The usual admission, `const`/`immutable`, initialization, and lifetime conditions apply to that execution place. Missing write permission refuses that write without selecting another place, creating a copy or adding copy-back. Own formal/local writes remain own. Explicit paths and explicitly passed references retain their ordinary write rules without requiring source dynamic. A write into the clean graph `S\x := v` assigns a value to the field, and the field keeps its declared type; it differs from a write of a frame variable in that the latter is not published to the graph. `slots[n] := p`, with `slots` explicitly viewed as `[]@`, stores the raw address held in a storage slot under the array rules of the execution mode. Use as an lmx element requires an address of a valid arena value record; writing an arbitrary or null address into a raw view does not establish that validity. An assignment does not change the type of the place; the translator, the interpreter and native L3 track it by `satisfies`. This inverts the old modifier policy without changing call selection, namespace/frame construction, place ownership or the common resolver.

## 9. Visibility and evaluation timing

DATA declarations — variables, const, named Structures and callables — are visible from their declaration onward in their DATA scope and below. CODE locals remain within their activation and its nested control blocks; the namespace walker never looks forward, and bare names do not resolve to a later
declaration. Namespace preparation does not expose future CODE locals or walk unentered branches.

A name is visible at a use when the walker has passed its declaration by the time that use is reached.
The walker passes the whole DATA of an owner before it calls its CODE, and the translator builds the code
accordingly. So a method may call by its short name a sibling method described later in that DATA.
A reference atom inside DATA, such as `A: B` before the declaration of B, does not get the later B.
R0 has no DATA: its declarations are CODE and appear as execution reaches them.

A nested declaration shadows the outer same-name declaration and may have a
different type. A call rejects two distinct variable declarations of the same name at one level in its DATA or CODE. Repeated execution of one source declaration follows its existing place rules. Leaving the nested
scope restores the earlier visible binding and its write and receiving-binding properties.

Before an own declaration begins, a use can resolve by the ordinary outer path.
Do not pre-scan the entire body and suppress that use because a later declaration
shares its name.

Own frame values/descriptions are independent of their source under the accepted
activation contract. References retain their referenced targets. Unused computed
inputs do not run. Once an own input is demanded and initialized, later reads of
that activation place reuse its current value; removing dirty publication does
not mean reevaluating its initializer on every read. Reaching a repeated CODE
declaration still runs its RHS and updates the same place. Separate calls and
separate dynamic expression evaluations retain their own ordinary state.

For the [no-RHS inline case](LMX_semantics.en.md#inline-declaration-control), the new inner place is `uninit:int`:
the inline scope is not a new caller, and the stated actual caller has no x.
The existing outer x = 5 remains unchanged. A reached required reception refuses
the absent value. This is a consequence of ordinary caller autofill and distinct
inner declaration identity, not an outer-local copying rule. Retain that explicit
oracle in the [derived review case](REVIEW_NOTES.md#open-questions).

## 10. Operator shapes, links and effects

An operator is discovered by structural `satisfies`: first the bilateral shape, then unilateral shapes. Infix inputs are left/depth/right, prefix inputs depth/right, suffix inputs left/depth. `PRIORITY` remains explicit. The former passing-mode field is removed. Right is one argument, including a group or Array, and no tail-array is synthesized.

The grouper selects occurrences without executing them. The operation consumes a value, PLACE, DATA or retained expression by its contract. After single-element wrappers are simplified, an empty or multi-field group is passed as one argument. `sys\eval` executes a retained occurrence only when explicitly required; pointer dereference does not run it. No speculative producer/default execution is used to settle a future lmx role.

A data link S is grouped within its own Expression region: with `S: 2 + 3`, `10 * S` means `10 * (2 + 3)` and yields 50. In `1 + 2 + S1 S2 + 4`, the space between data S1 and S2 separates two Expressions. With `S1: 3` and `S2: 5`, the results form the LMX group `(6 9)`; every result occupies one position, including an Array result. Any group is an LMX Structure and Array. During runtime Expression evaluation, the grouper removes single-element wrappers: `(((1)))` → `1`, while `(((1 2 3)))` → `(1 2 3)`. An empty or multi-field group remains one occurrence. The source graph stores every Structure as written. Computed results retain their occurrence; completed calls are not repeated. Known material is analyzed statically and unknown material continues after acquisition. Typed pointers support their target operations; assignment follows its separate RHS contract. None of this overrides TYPE, DATA, WHOLE or explicit source contracts.

LMX precedence is a superset of C precedence: corresponding C operations have identical relative precedence and associativity. LMX `:=` corresponds to C assignment `=`, and LMX `=` to C equality `==`. Additional operations extend the scale; power retains its declared right associativity. The receiver `linear` processes left to right without priority comparison at that level. It processes each group within its own region under the common wrapper rule; side counts, argument roles and short-circuiting remain unchanged. Sequence effects explicitly in generated C; do not rely on C's unspecified operand order to reproduce LMX order.

Depth retains its existing input contract and zero-as-maximum standard Array policy. Names and ready priorities use the existing sys queries. [Full grouping implementation contract](EXPRESSION_ALGORITHM.md).

## 11. Import, copy, merge and slots

Copy takes one source, merge at least two, import at least one. Their ordinary source/role contracts are the same in DATA and CODE. Pass whole named sources explicitly, such as `copy(@A)` and `merge(@A @B)`. A computed lmx source/result continues through the common processor; do not restore alternate whole/expanded readings.

Copy creates receiving slots containing the addresses held in source slots. It does not copy the slot addresses, clone `{type value}` records, traverse/clone target graphs, or change parent. A destination-slot replacement leaves the source slot unchanged; a write to the shared record remains shared. Names stay associated with receiving-slot addresses.

Merge's model overlay occurs within that one operation; the destination is not an implicit model. The pure graph retains all repeated Structures and literals. For same-named fields, `struct\[index]field` accepts any expression returning `size_t`. A call rejects two distinct variable declarations of the same name at one level in its DATA or CODE. Same-named ordinary Structures remain explicitly indexed. Import retains its root-constant filter and original identities/parents.

Merge deeply copies the complete used graph, including required referenced values and lexical chains to a zero parent, with one common source-to-copy map across all its admitted sources. Shared targets remain shared within the result, cycles remain cycles, and ordinary references and parent links are redirected through that map. Mutable copied material has distinct storage. Required ancestors do not become extra visible fields. A collector has its own slots and does not become a copied method's DATA merely by receiving its reference. Qualified `independent: immutable` branches retain their original physical references under the existing preflight and lifetime rules; reusable native implementation references retain their terminal implementation role. This graph-copying contract belongs to merge, not copy.

A copied method pointer uses its original parent/DATA. Independent mutable records require explicit construction. Changing a shared target's parent with sys is explicit and affects all aliases. The independent/ownership arena-relocation operation retains its separate copying contract. Written receiver records and anonymous-group boundaries remain in the source graph. [Composition](LMX_semantics.en.md#composition).

## 12. Memory, explicit editing, and native code

Read every graph record's type through its direct TypeRef: a reference to the
canonical immutable system Structure of the complete normalized LEFT. It is not
an int counter/index or a packed tag. The pointer prefix is immediately before
initialized payload: byteAddress(p)-LMX_POINTER_SIZE, loaded once to obtain the
metadata address. LMX_POINTER_SIZE is the platform-dependent pointer width
in bytes, defined as sizeof(TypeRef) in the C projection. It has no required
equality with sizeof(size_t); size_t is used for sizes/lengths. The one prefix
slot stores the direct pointer, without a second field. Align both pointer and payload, padding before the prefix;
uninit contains only TypeRef. Dense elements and arbitrary native locals have
no individual record prefix. Ownership intervals never determine type.
[L2 physical ABI](L2_spec_en.md#value-record). A complete type description adds
no separate C layout per user model and creates no second executable graph.

Structures and reference Arrays share the descriptor and variable-size storage
contract. Use descriptor/index element references where required for movable
backing. A numeric Array is not an Array of pointers to tagged values.

Own local assignments do not publish to the source graph. A transparent caller
place changes the selected caller execution place, and an explicit graph
assignment replaces the fragment at its selected structural place. These are separate admitted destinations, not stages of a
load-dirty publication protocol.

Do not restore load-dirty, work-flush tables, copy-back, automatic executable-graph copies,
edit watchers, automatic native invalidation, or hidden compilation. Keep the
physical storage and ordinary copy/collection machinery that the current
contracts still require.

Implement the [zero-payload `uninit` rule](LMX_semantics.en.md#uninit-zero-payload):
`uninit:T` for a scalar or pointer type that admits absence is its TypeRef only, with zero payload. No T cell or complete inner T record is preallocated in that case. An Array declaration instead creates its instance descriptor in value immediately; it is never uninit:Array, and a fully sized Array also allocates its fixed element storage. `struct\novalue := 5` is impossible: the translator and the
interpreter reject a write into the clean graph into a record without a value place.
With `int: i -1` the write `struct\i := 0` stores the value. Assignment in the execution
frame remains independent of the clean source graph. P01 is closed; stable
Structure descriptors and descriptor/index Array-element references keep their
separate contracts.

Known native→native calls remain direct C calls. Hidden autofill values can be
ordinary parameters; transparent places carry the required cell address; the
retained fallback gives an own place. Native locals do not require artificial
arena record headers.

`sys\check` and `sys\checkL3` return diagnostics. `sys\translate` returns L1 and
errors. These operations do not run the application or `test`. `sys\compile`
performs clean-graph preparation, translation to L1/C, the required build/test phase, and then, only if the tests pass, machine
compilation and registration. Build tests run in interpretation mode on the graph being accepted through the ordinary
receiving contracts, after the clean graph and L1/C generation and before machine compilation; they may call
checkers/candidates but do not launch the graph's application entry or recursively
discover all nested DATA tests.

Keep admission stages distinct. Construction establishes known interface facts
without speculative user/default/test execution. Reached interpreter calls use
standard `satisfies`, with admission facts scoped to their operation or reception. Reuse an established match within that scope. For `dynamic: x`, emit the outstanding type check before the native L3 operation. For both transfers and operations on `dynamic: x`, the interpreter at both levels and native L3 use the same checked `sys` method wrapper with `satisfies` and `throws`. Native L2 calls the method core without that wrapper and uses the value's actual tag. Explicit `satisfies` is executed in either
path. Required checks at an actual reception and actual-value conversion checks
remain in force, without a blanket rerun after every write.

`sys\endturn` reaches the normal turn boundary through finally blocks, without
ordinary catch interception or returning to the call site; it does not compile,
check, or publish an edit itself.

Keep explicit helper operations in `sys`. `parent` and `length` retain their
ordinary public contracts. `sys\indexof` uses the common immediate-element
access for Structure/Array<@>; do not add a permanent reverse-index table just
to answer it.

## 13. Integration and focused acceptance

Use dependency-closed changes. Establish the physical/address contract needed
by the semantic change, implement the shared worker, and align interpretation
and translation before treating individual examples as proof of the whole
feature. Avoid a temporary compatibility behavior becoming an undocumented norm.

Migration of legacy source forms is semantic:

- An old separate DATA argument is not mechanically renamed to args.
- An executable fn/sub definition becomes an ordinary Structure arrangement;
  a signature requirement becomes `Name :: DATA`.
- Use `copy` for one source and `merge` for two or more. A data link occupies one argument position.
- A whole named Structure actual is explicitly `@Struct`; an anonymous group retains its own boundary.
- Multiple DATA merges remain separate operations.
- Declaration actuals remain executable descriptions, not eager initializer values.
- Import retains its root-const filter and uses CODE arguments in every placement.
- Operator implementations adopt left/right and explicit properties.

A minimal acceptance set covers:

| Area | Observations |
| --- | --- |
| Parser | Written groups, blank-line/root closure, paired delimiters, preserved source forms |
| Selection | Explicit target/index, ordered DATA filling, named cursor, no speculative effects |
| Binding | Own values, transparent cells, fallback copies, receiving dynamic opt-in and unmarked lexical controls, lifetimes |
| Declaration actuals | Retained DATA form without eager execution; positional supply even when the inner name matches an input; explicit outer named supply; ordinary admission; repeated step; body sees the receiving item and live source-context total |
| Signatures | Positional types, public signature names, candidate names/defaults, Used fields at every nesting level explicitly accessed by Consumer |
| Streams | Input count versus output count, grouping, empty output, no destination model |
| Graph copying | Copied stored addresses, shared targets, stable slot names and unchanged parents |
| Expressions | Three shapes, one right, consumer-directed evaluation, computed lmx continuation, short-circuiting |
| Native/walker | Value, type, selected address and write destination across the applicable four combinations |
| Thread/mail | One transport, ownership attachment, publication boundary, supervision distinct from lexical parent |

Reuse the detailed acceptance tables of the primary documents: the observations of
[binding](LMX_semantics.en.md#binding-observations), [callables](LMX_semantics.en.md#callable-observations), [operands](LMX_semantics.en.md#operand-observations),
[declaration arguments](LMX_semantics.en.md#declaration-observations), [field streams](LMX_semantics.en.md#field-stream-observations),
[Thread/Message](LMX_semantics.en.md#thread-message-observations) and [blank-line closure](LMX_grammar.en.md#levels). Record expected refusal, actual source inputs, reached values,
effect counts, diagnostics, and relevant addresses; a zero process exit is not
a substitute for those observations.

Use focused component checks for an isolated change. A full self-build or a full
suite has its own stage-boundary, ABI, format, or dependency justification; it is
not automatically required for every documentation edit or commit.

The maintained self-hosting kernel and its tests/build helpers are L2/L3 sources;
generated L1/C and the external C compiler/linker remain implementation artifacts
and host tools. Migration preserves assertions and actual native/walker
observations rather than wrapping an old helper in a new launcher.

For a genuine self-build acceptance, record two actual replacements G0→G1→G2,
the exact sources, toolchain and resulting artifacts. Do not infer it from one
successful translation or a binary comparison.

For this documentation packet, acceptance consists of integrated normative text,
consistent examples, current accepted supplements, and working archive-relative
links. It neither requires a repository render pipeline nor reports a runtime
gate as passed.

## 14. Handoff

Describe the concrete changes, their governing requirements, and the evidence
actually obtained. Keep implementation observations separate from intended
semantics. Do not alter an expected result solely to make a changed implementation
green.

The English and Russian normative chapters are synchronized for this revision.
The author's requirements and supplements are carried into both editions;
the documentation states the contract independently of historical runtime receipts.

<a id="unified-20261122"></a>
## Current type and sequence rules

Use []T, [extentExpression]T and @T prefix forms. In TYPE, each [] or [size]
contributes one axis; VALUE/PLACE brackets remain indexing. Keep a declaration
colon distinct from atomic := and preserve indexed callable receiver heads.
Common P0 parses full size expressions; TYPE obtains each occurrence once in
lexical order and checks a nonnegative integer. `[](R)T` counts unspecified axes;
[R]T constrains one axis. An Array declaration without an initializer still
allocates its own instance descriptor in value; it is never uninit:Array.
Fully specified extents also allocate the complete fixed storage immediately.

The normalized complete LEFT alone determines TypeRef. Equal requirements reuse
one immutable descriptor: [][]int equals `[](2)int`, []int lengths 2/3 share TYPE,
and [2][3]int differs from [3][2]int. Runtime [N]int reuses the canonical address
when its evaluated requirement matches. Names, initializer rows, actual length
and reserve never specialize type. Type producers, typeof and signature producers
return references; types returns references to descriptions, not int codes.

[][3]int and six flat elements determine [2,3]. [][]int with six elements is also
valid but retains two unknown extents, even when explicit rows validated [2,3]
during construction. A single missing size can be derived from length divided
by a positive known product when exact; several unknown sizes stay unknown.
[0][]int: [] and [][0]int: [] are valid incomplete zero shapes; [2][0]int: []
is fully specified. Reject proven contradictions, irregular explicit rows,
negative/noninteger sizes and impossible products. Lack of dimension information
fails only when a reached operation needs it. Never retain hidden per-value shape
or reconstruct runtime dimensions from discarded initializer rows.

The primary Lmx is always parent/length/storage. Fully specified extents mean fixed storage allocated at creation, no capacity, and no resizing. Otherwise the Array is dynamic and its reserve is proportional to the specified axes. For dynamic Arrays only, capacity=length needs no additional reserve entry; a larger reserve uses the existing compact association. sys\capacity reads the dynamic reserve or its length fallback. Explicit dynamic reserve/resize preserves TypeRef, element stride and written constraints; lifetime/access proofs require valid guards after mutation. Array assignment itself preserves the descriptor, length, backing address and reserve and copies elements only after preparation/admission.
No capacity-specific TYPE, extra Lmx field or hidden shape storage is allowed.

Compatibility is directed admission between complete descriptions, not pointer
equality. Testing an existing ready object against another type does not retag or copy that object. Actual Array assignment is a separate storage-copy operation that preserves the destination TypeRef; pointer assignment retains the source pointer type for admission and does not retag its target. Generic consumers admit compatible types; they cannot demand equality
with bare []T when a fixed-size [5]T also satisfies the intended contract.
Copy preserves normalized TYPE; restore interns the full description in the
destination and relocates TypeRefs. A dynamic reserve may become length without changing type; a fixed Array has no capacity. Same-context attach preserves addresses and keeps metadata alive for every
live record, saved TYPE or native binding after donor release. Type descriptions
have finite bootstrapped meta-descriptions with ordinary graph cycles if needed.

sys\typeof(obj) already yields the canonical system Structure reference.
sys\descriptor(TypeRef) returns that SAME immutable Structure. This more specific
canonical TYPE contract takes precedence; user field layouts/names do not choose
it. Ordinary Structure/Array arguments retain the three primary-field addresses;
the no-argument current-DATA contract is unchanged. There is no integer lookup or
arbitrary-int pointer cast. Expose only facts of the complete LEFT and common
storage/compatibility rules; dynamic instance capacity remains sys\capacity(obj).
Fixed Arrays have no capacity.
[TYPE descriptor](ARRAY_STORAGE.en.md#type-descriptor),
[complete representation](ARRAY_STORAGE.en.md#array-profiles),
[sized forms and derivation](ARRAY_STORAGE.en.md#sized-postfix).

**Migration gate:** [TypeRef migration checklist](../../projects/kernel-runtime.md#type-layout)
identifies unchanged prior-ABI LMX reflection/type-return sources, int-record
normalizer bridges and the teaching C runtime. Their []int type sequences,
return:int type queries, p-4 reads and four-byte tag assertions require source
migration and regeneration before runtime acceptance. No old native binary or
fixture receipt validates this ABI. Native entries/loaders must use matching
TypeRef width/alignment and relocate type addresses rather than serialize them.
This documentation-only addition is **DOC_SPEC_ADDITION_ONLY**, production
parser/translator/runtime acceptance **NOT_RUN**.

Use an explicit square initializer for an anonymous typed array, preserve arbitrary
pointer depth and distinguish []: pending from []@: pending. Universal sequences
inspect actual dense/reference storage; they do not cast dense T to void**.
Keep callback defaults and omitted actuals intact. Only the documented one-level
right-container opening is permitted; no P0 unwrap or private array/regex parser.
Use Message for concurrency. Runtime graph editing remains independent of optional
native compilation. [Normative details](CORE_SEQUENCES_REGEX.en.md).
