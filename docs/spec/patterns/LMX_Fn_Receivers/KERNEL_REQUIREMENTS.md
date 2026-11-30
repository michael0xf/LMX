# Kernel integration requirements

**Receiver-side dynamic declarations (2026-11-29).** An unmarked receiving field/name is lexical by default. Only its `dynamic` declaration permits lookup in the caller namespace. Reading/autofill from a caller field needs no caller modifier. Direct dynamic writing to that selected caller place requires `dynamic` on the caller field and the ordinary write, admission, const/immutable and lifetime rules for that selected place. Own arguments and locals remain own places; there is no copy-back on return. This preserves the existing call/namespace/place mechanism and inverts only the modifier policy. `dynamic: x` is a full declaration with a computed type: in parent/DATA it contributes an ordinary formal argument, while in CODE it is an ordinary local declaration. LMX has no separate declaration with a computed type that is ineligible for dynamic binding: these properties belong to the same `dynamic` declaration. This concerns type computation, not computing the value of an explicitly typed variable. Preserve its position and real type computation; never discard that argument or substitute `@` for its type. `dynamic: int: x` retains the ordinary declared `int` place. Existing actual/default, source-owner, admission and place-ownership rules still apply. See [the normative declaration contract](../../LMX_semantics.en.md#dynamic-binding).

An adapter preserves the information needed to use the received `{type value}` for a `dynamic: x` position. Translation rejects a known `satisfies = 0` for a required use. Native L3 checks an outstanding type requirement on the actual value before that use. For both transfers and operations on `dynamic: x`, the interpreter at both levels and native L3 use the same checked `sys` method wrapper with `satisfies` and `throws`. Native L2 calls the method core without that wrapper and uses the value's actual tag. [Computed type and execution modes](../../LMX_semantics.en.md#dynamic-binding).


**Integration source, not a completed runtime.** The archive contains LMX algorithms and internal bridge contracts. It contains no implementation repository for the LMX kernel. The real kernel must supply or expose the ordinary mechanisms below and execute the acceptance matrix. An interface declaration is not an implementation of that interface.

The normative adapter requirements are [the current semantics](../../LMX_semantics.en.md#adapter-behavior). The concrete LMX implementation, binding points and outstanding checks are explained in [ADAPTER_IMPLEMENTATION.md](ADAPTER_IMPLEMENTATION.md).

## 1. Common architecture

Use one common parser with its `[]` subparser, one Expression grouping
implementation, one complete source graph, ordinary owner/DATA/CODE and existing
Message arenas. All source entries call that parser; all graph consumers use the
same grouping code and its prepared plan. Remove the replaced parser/grouping
algorithms and duplicate priority tables. Separate priority-scale adapters or
compatibility fallbacks that retain those algorithms do not meet this requirement.
A generated callable is an ordinary callable with genuine parent links. No
second expanded executable graph, permanent namespace copy, hidden global
closure environment, new lazy-array VM or alternative bytecode engine is permitted.

The `[]` component follows the [full delegation contract](../../BRACKET_SUBPARSER.ru.md):
adjacent `[op` and Python-style index/slice syntax enter the helper; every
expression start and `{...}` region goes back to the same main parser, which
returns the graph and continuation position. The helper never searches ahead
for the delegated expression's end, `]` or `}`, nor scans its contents itself.
It consumes its own square grammar at the returned boundaries. This is one
parser with an internal helper, not two expression parsers.

Signature inspection and `satisfies` execute no candidate, default, test or converter. Source expressions and declaration actuals keep their normal effect timing. Compilation remains explicit; a new ABI never borrows an incompatible native entry. Plain graph mutation and subsequent interpretation require neither compilation nor `endturn`. Installing a newly compiled machine implementation follows the existing explicit compilation and `endturn` rules; graph editing alone does not patch an old native caller.

P0 retains the graph and diagnostic provenance. The single Expression **grouper** handles priorities,
groups and field streams in the supplied pure graph, regardless of notation or origin; its result is
a structured operation/stream plan, not rewritten text to parse again. The
source builder, interpreter and native emitter use that same implementation;
none keeps a separate precedence table or regrouping algorithm.
For a left-hand group of places, the grouper collects references to its places
in one unnamed Structure. The **application adapter** passes a single `left`
actual and the operand's current-level right arguments as an Array of references.
The familiar argument vectors follow from this plan and ABI; there is no
conditional container-opening pass after grouping. `RxLogicalArguments` and
library `asOperand` forward the prepared vector without traversing its elements.
Logical argument collection is explicitly requested inside the operand method
body. The two common forms retain an absent left or one left atom at method
entry; neither parser nor transport moves the first right item into left.
Equivalent assignment forms are handled by the assignment method itself,
without an assignment-specific parser branch or a universal pre-call binder.
See [grouping and application](../../LMX_semantics.en.md#expression-structural-grouping)
and the [accepted vector outcomes](../../LMX_semantics.en.md#operand-right-only-opening).

For `(a b c) := (a c b)`, the plan contains the two ordered streams and the
adapter supplies one whole left argument with three right values. For
`(a b c) := (f g h) (f g h) (f g h)`, the current right level has three whole
Structures, never their nine fields. An explicit field stream may be written
directly: `(a b c) := copy(d)` and the grouped RHS spelling have the same
group-assignment effect. A scalar whole-Structure receiver still retains its
`(copy(d))` container.

Recursive scalar Expression grouping gives `1 + ((2)) = 3` on either side.
In a graph consumed as CODE/Expression, an ordinary named Structure with the
current lexical parent follows the ordinary call path. A named Structure with
a different parent, and every anonymous Structure, is traversed as a group.
The actual parent is retained; the decision uses the graph name and parent
relative to the traversal owner, not reference provenance.
VALUE/TYPE/DATA boundaries do not become CODE merely because their
objects are Structures. No source-origin or parenthesis flag decides grouping.
With `S: a b c d` owned by a different parent, `1 + S + 2` therefore sees the
same group as its direct graph equivalent. With the current parent, named S
follows ordinary call admission instead. Neither case asserts numeric admission
of four neighboring atoms by `+`.
Planning does not spread whole-value inputs, run DATA initializers or force RAW input.
RAW retains a complete inner Expression as one original occurrence with its
context, not a list of that Expression's physical source tokens.
Ordinary callable W/E remains separate. These are required integration
behaviors; the package contains no executable common grouper or application adapter.

`Name :: DATA` uses the general Expression mechanism and one
whole right description. It does not open a Frame or invent an `end:` target.
Its [description-consumption contract](../../LMX_semantics.en.md#signature-description-consumption)
consumes **all arguments exclusively as DATA**: the left datum is the NAME to
declare, and the right is one description. A single Structure remains one whole
external operand actual. When the receiving contract requires a declaration or
field list, the [common namespace/field-consumption mechanism](../../LMX_semantics.en.md#receiver-structure-sequences)
reads the ordered immediate fields of that Structure or of the target DATA
selected by a reference. `::` uses this common mechanism for signature declarations;
modifiers use it under their own DATA contracts. DATA or CODE governs the handling
of the elements, while the receiver contract chooses a list or a whole value.
This is not a special `::` helper and does not change the outer argument vector,
extend CODE W/E to DATA, call that Structure or recursively flatten nested models
and `return` descriptions. Whole TYPE/model/value contracts preserve the object.
A ready positional profile is also DATA and is not reopened by reflecting its
service fields. If the common Expression mechanism has prepared a
constructor result, `::` consumes that ready result. Reading a DATA template does not
execute its formal initializers or an associated executable body. Ready signatures are consumed
by their positional profile, not by reinterpreting service fields as inputs.
The [resolved receiver keeps its own contract](../../LMX_semantics.en.md#receiver-context-invariance):
a system operation is not reclassified as an ordinary user Structure by an
outer DATA context. `::` still declares a signature in CODE. Modifiers such as
`const` and `dynamic` retain their own contracts and always consume DATA
arguments. Expression is CODE; an ordinary
explicit callable form inside it remains a call. RAW delays execution without
changing that meaning. Grouping, priorities and expression preparation belong
to the common Expression mechanism; `::` has no CODE-argument branch, DATA/value
selector or `sys\eval` of its RHS. Thus the two spellings
`f :: int -> int int` and `f :: (int -> int int)` are normative equivalents;
any needed constructor preparation belongs to that common mechanism, while `::`
receives the resulting profile as DATA. An anonymous Structure is not called;
it may execute in place in CODE/Expression under the ordinary rules. No selector
by operator spelling, declaration contents or field streams is introduced.
An ordinary value declaration followed by
`f :: description` remains an explicit equivalent path.
The builtin consumer's executable implementation and mode metadata are absent
here; no `PASS_ARGS_AS_IS` value is inferred for it. Runtime verification is
**NOT_RUN**. This adds no
bridge or parser profile. `->` retains its existing
operand and explicit named-call forms. Both create the same positional
signature kind, with the existing named-signature/`call` relationship unchanged.

All public receivers are part of the one current kernel namespace. `fun\const` is a physical source export group, not an optional package version or second registry. Service inputs are ordinary lexical declarations and are passed explicitly; source user inputs retain their receiving dynamic policy.

The current package has **20 integration bridges**: the eight original interfaces in §2 plus the read-only compatibility observation AR01, five ordinary call-phase hooks in §3, four common Array boundaries in §6, the accepted-form gate AE01, and the dependent operand-context gate PD01 below. These are internal boundaries, separate from the public callable/operand names and other exported symbols listed in the [catalog](CATALOG.md) and [value-symbol inventory](value_symbols.json). A declaration of a required provider does not claim its production implementation exists in this documentation archive.

The bridge profile uses empty payload `()` for service exits `FxKernelFailure`
and `FxTypeToken`. This defines the adapter service outcomes only. User-declared
failures keep their original canonical name and arbitrary typed payload in
`FxOutcome`/`FxCallFailure`. Implicit diagnostics and system exits are not converted
into these service failures. Message reply handlers must cover the worker's
declared exits instead of silently treating a failure as a missing reply.

### Added gate AE01: accepted declaration/body execution

`FxKernel\attemptAccepted(form)` executes an already accepted declaration or its
associated body in the immediate receiving activation and returns the existing
`FxOutcome`. Its exact source-occurrence, live-place and finite-failure contract
is [specified here](CORE_EXAMPLE_HELPERS.md#required-integration-gate-ae01-fxkernelattemptacceptedform).
The declaration is in [coreComparisonExamples.lmx](src/coreComparisonExamples.lmx).
This is an explicit integration requirement, **not an implemented kernel body**.
The LMX `iterateUntilStop` loop itself is complete and uses this one boundary.

Reuse the kernel's existing accepted-form consumption and finite effect model.
Do not infer the receiving context from pointer equality, the declaration's
internal name or a saved factory scope. The same graph can be accepted at two
different actual positions; the selected occurrence must remain distinguishable.
The provider accepts no arbitrary frame handle and introduces no closure object,
second executor, graph copy or caller-local publication. It runs neither form
during inspection or transmission. A normal callable `attempt` cannot substitute
for this gate unless it proves the same receiving-place behavior.

AE01 must demonstrate the complete numbers/cycles observation, empty iteration,
heterogeneous payloads, live `item`/`total`, step failure and body `Stop`, all four
interpreter/native combinations, and failure before an initializer is run for an
unaccepted or ambiguous form. Prepared observations remain **NOT_RUN**.

### Ordinary DATA-frame retention

Use the [common DATA-frame contract](../../LMX_semantics.en.md#retained-data-frame)
for direct calls, generated adapters and both executors. `D = parent(C)` is the
actual DATA, possibly zero. Reuse the exact DATA owner's active frame when
one exists; otherwise create a DATA frame. Sibling methods with the same DATA
and recursive calls share its formal places. CODE locals, control, cleanup and
result remain separate for every entry.

Every entry performs the full actual-evaluation/W/E/binding/admission/required
mechanism. Explicit actuals update shared DATA places in the namespace/frame,
not the raw source graph; omissions preserve ready
retained values without replaying defaults. Uninitialized or not-yet-received
positions follow ordinary demand/default/dynamic rules. There is no restoration
or copy-back on return. A caller needing an earlier formal value after a nested
call must save it in a CODE local before the call.

A call into deeper DATA retains the active frames of its strict lexical DATA
ancestors through any number of nested DATA levels. An external lexical read or
permitted write selects the same live owner place. Preserve graph-occurrence and
activation identity separately. Do not restart an outer initializer, activate
an inactive intermediate DATA, resolve an owner by name/native address alone,
or truncate the relation to one level. Ordinary dynamic overlay still uses its
declared receiving/source permissions.

Executing CODE contains no lexical function declarations. Its non-dynamic
locals do not become another method's lexical environment. A returned CODE
reference alone retains no completed frame. Persistent adapter state and
captured values must remain explicit graph fields or `partial` values.
Borrowed call-phase views cannot be used to extend those lifetimes. Releasing a
child service frame releases its own resources, not a still-active ancestor's
DATA places; return and declared-failure paths obey the same ownership rule.

Acceptance must distinguish a changed live outer value from its graph default,
read and write it through several deeper DATA levels, observe shared DATA in
same-parent siblings and recursion, apply explicit actuals on every entry while
preserving omitted ready places, keep CODE-local snapshots independent, leave an inactive
intermediate initializer unexecuted, and reject hidden capture of a non-dynamic
CODE local. A separate raw-graph path must still observe/edit the source graph.
Run these observations through the same I→I, I→N, N→I and N→N call paths as the
adapter matrix. This is a provider requirement, not a runtime execution receipt.

## 2. Existing narrow bridges

Declarations are in [kernel_contracts.lmx](src/kernel_contracts.lmx). `FxKernel` is an internal integration name, not a new family of user pseudopackages.

<a id="interface-probe-ar01"></a>
### acceptsRequirement(candidate; requirement; consumer=0) — gate AR01

**Required provider work; no native implementation or execution is supplied by
this archive.** Expose a read-only observation of the existing directed
`satisfies` interface check. This is an internal bridge, not a new public
receiver, a Boolean return added to `satisfies`, or a second validator.

`candidate` is an already available ordinary value/description. `requirement`
is an existing primitive/Array type description, structural requirement or
resolved positional signature, interpreted by that same checking mechanism.
An explicitly supplied `consumer` selects its established used-interface rule;
the default `0` means no explicit Consumer and therefore the full stated
requirement. Transport and lifetime follow the ordinary current-Message rules.

| Outcome | Required behavior |
| --- | --- |
| Compatibility is established by the common checker | Return `int` 1. |
| Incompatibility is established by the common checker | Return `int` 0. |
| The requirement is malformed or its type token is invalid | Raise service `FxTypeToken()`. |
| The checker cannot complete the observation, including an unresolved required path | Raise service `FxKernelFailure()`; never substitute 0 or choose an alternate branch as if incompatibility were proved. |

Unknown is not evidence of incompatibility. The last row reports an unavailable
observation; it is not a type-refusal judgment. The provider must preserve any
additional ordinary implicit/system diagnostic instead of catching it and
returning 0. Service payloads use this document's empty `()` profile.

Reuse the actual current type/conversion context, directional structural
correspondence and positional-signature comparison. Different physical field
positions, compatible full requirements, admitted type relations and extra
candidate fields retain their normal meaning. Comparing raw physical tags or
requiring exact type-code equality is not an implementation of this bridge.
Signature parameter names do not become compatibility keys. An ordinary copy
of an admissible configuration remains admissible according to its requirement;
object identity is not an invented substitute for role checking.

The observation executes **no candidate body, computed initializer, default,
analytical test or converter**. It does not prepare or enter a trial call, copy
a graph, manufacture a public object, publish a frame or create another
persistent cache. Existing common TYPE-pair cache rules may be reused. A 1
describes interface compatibility only: real reception still performs its
ordinary value-dependent checks/conversion and can fail. It does not authorize
unchecked calls or replace subsequent admission by a Boolean token.

The first users are Pattern dispatch/normalization, the repetition
configuration requirement and replacement text/callable discrimination. These
algorithms remain LMX code. The provider contains no regex matching, alternative
selection, callback execution or special Pattern type tags.

The prepared [AR01 acceptance matrix](tests/regex/ADMISSION_PROBE_ACCEPTANCE.json)
covers positive/negative/unknown observations, compatible nonidentical
requirements, copied configuration, zero user effects, preserved numeric `|`
fallback and interpreter/native paths. Every execution case is **NOT_RUN**.

### signature(subject)

Read the selected ordinary callable or signature description using the real analyzer. Return references/metadata in an ordinary structure:

| Field | Contract |
| --- | --- |
| `inputTypes` | Ordered full normalized requirements; the sequence stores canonical TypeRef references, not arbitrary physical DATA fields |
| `resultType` | Full result requirement, including explicit void |
| `hasResult` | Result presence; never inferred from a zero pointer |
| `names` | Public labels of the inspected signature/candidate in semantic position order |
| `throws` | Declared named outcomes as canonical LMX strings |
| `declarations` | References to actual selected source declarations, preserving modifiers, initializer origin and own names |

Methods, const properties, free names and `return` are not promoted to formal inputs merely because they occur physically in DATA. Names/defaults/required/dynamic/throws are not added to signature identity. Actual candidate policy remains distinct from a matching named template's policy. Existing call/type tables can serve this metadata without repeated full walks.

### normalizeType(token)

Accept the existing TYPE forms and return a direct canonical TypeRef to the
immutable system Structure describing the complete normalized requirement.
A ready canonical type description is already that result. An uninitialized
`T` declaration contributes its requirement without reading absent payload;
explicit void retains the absence of a result. Full Structure, callable, Array,
pointer and qualifier requirements remain intact. A plain initialized int is
not a TYPE code and must not be reinterpreted as a descriptor address.

Prefix `[]T`, `[N]T`, `@T` and dynamic rank/pointer forms produce TypeRef through
the common canonicalizer. The complete normalized constructing description alone
determines type identity: `[][]int` and `[](2)int` share a descriptor;
initializer rows, actual length and reserve do not refine it. `[]: value` retains
uninitialized AnyArray, and `[]@: value` the ordinary Structure/reference-array
requirement. Neither form allocates a typed backing merely by naming a type.

The old int-code source prototypes are pending ABI migration. Invalid TYPE
inputs retain the ordinary `FxTypeToken` boundary; they do not enable a second
numeric-code compatibility path.

### signatureData(inputs; result; labels)

Build ordinary DATA declarations from normalized requirements. Labels match the input count; R=void means no return declaration. Type-only inputs are ordinary uninitialized declarations with no invented default or automatic required/dynamic modifier. Generated pN labels select public positions; candidate autofill keeps the candidate's own names.

### callable(contract; labels; bodyGraph; state; failures; policy)

Build real owner → DATA → CODE. `node\state` is the passed explicit state by reference. Generated CODE's actual parent is its own DATA. The policy is retained by reference in an ordinary `node\inputPolicy` graph field; it is not a hidden native field or a factory-local address. State is not implicitly copied per invocation. Failure names are validated, interned and deduplicated before publication.

`contract` supplies exact public inputs and R/void. `policy` supplies actual input behavior:

- **Source policy:** `source` identifies the real callable; `positions` maps public inputs to its source formals; `boundPositions/boundValues` retain ready captured values; `pendingPositions` identifies future curry inputs.
- **Own policy:** the explicitly chosen new contract's DATA supplies its ordinary declarations. A type-only constructor does not inherit defaults from unrelated source functions.
- The disjoint position sets cover source positions. The LMX `FxSourcePolicy` validates the map; ordinary admission validates actual values.
- Public maps, required applicability, duplicates, excess actuals and named selection are checked at the ordinary pre-effect stage. Explicit expressions are prepared once in written order. Omission is never encoded by a fake value.
- Keep full source DATA places, initializer provenance and source lexical node. A declaration actual remains its complete DATA Structure at the selected positional or explicitly outer-named destination; preserve its receiving-execution relationship if later executed. Do not select an input by its internal declared name. Removing a captured input from the public list does not remove its target place.
- Preserve receiving dynamic permission and ordinary place ownership. No source-side modifier is required for reading/autofill. A dynamic write to a selected caller place also retains that source field's `dynamic` permission and the ordinary lexical write constraints; no wrapper may grant it or turn an own place into an alias. Native bridge locals do not introduce a language call frame; real LMX intermediary calls keep their ordinary namespaces. Do not collect descendant requirements or bypass ordinary calls.
- For a non-final curry stage, only its current projected input is selected as a public input. Future inputs are not missing mandatory inputs of a full call which has not been attempted. A demanded current default can still read source declarations under their ordinary uninit/default rules.

The builder associates this explicit policy with the existing preparation entry. It must not copy default text into a different lexical environment. The source call can be prepared without entering its body, exposed to the engine, then entered exactly once. Pending frame state is ordinary execution service state, not a second program graph. A fix self-edge is wired before publication; construction does not execute or read an interim uninitialized self placeholder.

No target/default runs at construction. No generated text is reparsed per call. No automatic native compilation or foreign-ABI reuse is added.

### attempt(operation; args; failures)

Perform an ordinary call from a **ready finite sequence of actual values**. The sequence may be Structure/[]@ or a dense Array; typed access uses the actual element type/stride. []@ is read directly; a dense native argument can use its normal ABI without a mandatory record allocation. The bridge does not reinterpret dense backing as pointers or create an extra items container.

The number of actuals may be smaller than the full formal count. The actual candidate's defaults, required/dynamic and ordinary binding rules govern remaining positions. A ready Structure element is exactly one actual; W/E and source expression evaluation are not repeated by this internal transport.

Return `FxOutcome {ok,value,failure,payload}`. Success contains a stable record of the true R. A procedure produces explicit void with no payload. A Structure/Array/callable result is referenced directly as its real typed value, without an obligatory extra @ wrapper.

Catch only admitted declared names in `failures`. Preserve the original name and typed payload. Implicit/system failures, stop/abort and invariant violations are not transformed into user Result values. Never return an expired native-local address or derive a type from bytes preceding a C local.

### raise(name; payload)

Resolve the canonical name in the generated CODE's declared outcome set, then use ordinary named throw delivery. No unchecked root context, wildcard `throws:*`, binding-permission bypass or general catch-all is introduced. A provider may generate finite ordinary catch/throw branches if no dynamic-name primitive exists.

This interface is used by generated CODE: `FxWrap\make` in
[generic_runtime.lmx](src/generic_runtime.lmx) emits the catch/rethrow boundary,
and `FxAsOperand\asOperand` in [coreStandardLisp.lmx](src/coreStandardLisp.lmx)
emits the failure branch for the prepared operand. Both emit
`FxKernel\raise(name := outcome\failure; payload := outcome\payload)`.
Construction only builds that ordinary CODE; the rethrow occurs when the
generated callable actually reaches the branch. Searching only for a direct
call outside source strings therefore misses the provider's consumers.
This remains a required provider contract, not evidence of runtime execution.

### fieldNames(source)

Read the existing owning-field association in physical order, including repeated names. A named field yields a ready LMX string; an anonymous field yields `uninit:[]char`, not an empty string or @0. `sys\name(identifier)` is a different source-identifier operation. No second name table is stored in graph fields.

### renameFields(target; indices; labels)

Validate the complete index/name update before writing. Preserve ordinary repeated-name semantics. The caller performs one shared-map `copy(source)` before renaming selected owning fields, preserving aliases, cycles and parent relationships. This operation is not whole-program text refactoring and does not rewrite every external path.

## 3. Five ordinary call-phase hooks

These hooks expose a pending ordinary invocation. Their provider is the remaining concrete kernel integration work. They are not five high-level implementations hidden behind opaque names.

### currentCall(owner)

Called directly from generated CODE, obtain the frame selected for that invocation. Validate that `owner` identifies the active generated call. Return a borrowed view with public `inputTypes`, source `operation`, source `failures`, and access to its existing selected places. The source namespace also contains bound/pending positions; public indices map through `policy.positions`.

Obtaining the view has no default/read/body effect. It exposes neither a factory environment nor arbitrary caller-frame selection. The generated call owns its lifetime and releases it on every exit, including once cache hits.

Two nested entries may reuse one DATA owner while retaining distinct incoming
actuals, transport, control, cleanup and result. `currentCall` selects this
CODE invocation's view, not a global view indexed only by the DATA pointer.
The engine explicitly saves that borrowed reference in its CODE locals before
callbacks; an inner call must not overwrite the outer view. Neither that local
reference nor a retained DATA frame permits use after the view's owner exits.

### frameSlot(frame; index; demand)

Validate lifetime and public index. With `demand=0`, report an ordinary observation:

| Field | Meaning |
| --- | --- |
| `supplied` | An explicit actual was supplied; independent of its value |
| `ready` | A ready value record is available without computation |
| `declaration` | A preserved supplied declaration form is present |
| `state` | value, declaration, default, autofill, uninit or future pending |
| `requirement` | The full selected input requirement |
| `ownPlace`, `transparentPlace` | The actual selected place relation |
| `value` | Present only when ready; a stable value record, not an address of a temporary local |

For ready actuals the view retains the accepted primitive value separately from later assignments to the target's own working formal, preserving the earlier pre/post/vector behavior. It does not freeze shared reference targets or replace actual transparent bindings. Deferred positions are read only when consumed; no hypothetical initializer snapshot is forced before a body assignment. Observation may materialize a stable record for an already ready native primitive; it invokes no initializer/converter and deep-copies no referent. Absence is represented by the flags and state, never by an invented explicit null actual.

With `demand=1`, perform one ordinary read of this selected place. Reuse its declaration form, source DATA/node, dependency places and current initialization state. Do not re-select binding or re-run an actual. Named failures during this demanded read propagate as `FxCallFailure(originalOutcome)` to the generic engine; implicit failures retain their normal path. A reached uninitialized payload read has its ordinary behavior.

### prepare(operation; entries)

Expose ordinary call preparation at the reached call site. Each finite entry contains a destination position and one of the existing transport kinds. Validate the maps before effects; do not derive the destination from a declaration's internal name.

| Kind | Required interpretation |
| --- | --- |
| `ready` | An already prepared typed value record received under the destination's ordinary contract. |
| `place` | Internal transport of an already selected source place, addressed by destination position and `(frame, sourcePosition)`. This is not a source declaration actual and does not use declaration substitution. |
| `actual` | The already selected explicit occurrence, retaining its presence, original ready value or complete declaration Structure, and selected positional/outer-label map. Omission or an autofilled proxy does not become an explicit actual. |

The `place` provider must preserve demanded source reads, ordinary receiving admission, own-versus-transparent place semantics, omission and frame lifetime through the existing preparation mechanism. A source place containing a declaration Structure still supplies that Structure under ordinary admission; it is not automatically reduced to an initializer's primitive result. An `actual` containing a declaration remains ordinary DATA material: transfer executes no initializer, its internal name selects no input, and its subsequent execution follows the accepted-form/body contract.

No public new lazy collection is involved. The entry is temporary call transport; ordinary receiving places, admission and initializer machinery do the work. No second execution pass or repeated Structure expansion occurs. Additional omitted formals of the called function retain its own policy. Dynamic lookup uses the reached ordinary call chain, never a caller context supplied by the factory.

Return one owned prepared call view selecting the reused active DATA owner, or a new DATA frame when that owner is inactive, plus its retained active lexical DATA ancestors. Preparation executes no target body. Eagerly prepared explicit values keep their written order; preserved declaration descriptions remain deferred.

**Pending integration gate PA01:** support and validate the distinct `place` path without implementing it as a user declaration actual. The gate must demonstrate selective demand of primitive source inputs and ordinary admission of actual declaration Structures, including an internal name that coincides with another input. The records and LMX algorithms in this archive do not implement or prove that provider. See [the required distinction and evidence](tests/ADAPTER_ACCEPTANCE.md#place-actual-integration); all four execution directions remain `NOT_RUN`.

### enter(frame; failures)

Enter the previously selected source CODE exactly once using its actual DATA/node and the existing native/interpreter dispatch. Do not rerun selection, recompute actual mapping, reopen groups or bind in helper locals. Return the same true-R/void/named-failure outcome format as `attempt`.

The prepared input/transport view remains accessible to the wrapper through postconditions and trace until its owner releases it; this does not keep CODE locals or their addresses alive after the target exits. Ordinary finally/cleanup executes on the correct target exit; the service frame's lifetime does not delay language cleanup or keep invalid local references alive.

### releaseCall(frame)

Finish the ordinary call service state owned by `prepare`, including exceptional paths. Releasing this call does not end a reused DATA frame still owned by a live outer invocation. `FxInvokeEntries` calls it in finally. Do not use it to release a wrapper-owned currentCall frame. Returned arena values remain valid under normal ownership; borrowed slots and deferred-frame references become invalid. A frame cannot be transferred across Message/Thread or retained by curry/once/memoize. Releasing this child does not end an active outer DATA frame; the outer owner performs its own ordinary cleanup on exit.

## 4. Why the bridge is narrow

The provider exposes existing signature, graph builder, namespace/call preparation, one-place access, body entry and named delivery. Algorithms in the LMX sources construct and check maps; choose stages; retain prefix values; create predicates' actual entries; build trace observations; build and compare memo keys; dispatch overload branches; manage cache/retry state; and loop through N actual uncurry stages.

Do not implement these algorithms again inside `FxKernel`. Equally, do not claim the provider is already present merely because similar internal functions probably exist. Bind the hooks to the actual kernel, with exact ownership and native dispatch evidence.

## 5. Acceptance and optimization

Run the current specification's [A01–A20](../../LMX_semantics.en.md#adapter-observations) and [B01–B11](../../LMX_semantics.en.md#uncurry-observations), the separate [PA01 integration gate](tests/ADAPTER_ACCEPTANCE.md#place-actual-integration), the prepared [adapter fixtures](tests/adapter_semantics.lmx), and [the package acceptance](tests/ACCEPTANCE.md) in I→I, I→N, N→I and N→N. Native tests must actually execute compiled methods. Compare journals, place identities, lifetime and partial failure order, not just final return values.

Optimize after correctness: use existing cached type relationships, prepared contracts, direct native ABI and real Array access; avoid copies of already-ready []@ vectors, whole-frame snapshots and repeated parsing. Measure direct/partial/once hit/miss/uncurry at equal work, including reads, calls and allocations. No measured speed claim is made in this archive.

The historical eight-hook source is retained under reference solely for provenance. The current callable contract includes policy and five phase hooks. A test of text, assembled file or declared effects is never recorded as runtime PASS.

## 6. Four common Array boundaries

The sequence and Regex implementations share the existing canonical type descriptions, descriptor, storage, admission and allocation services through four additional narrow operations. [SEQUENCES_IMPLEMENTATION.md §4](SEQUENCES_IMPLEMENTATION.md#4-four-precise-kernel-boundaries) defines them in full; declarations are included in `kernel_contracts.lmx`.

| Operation | Contract |
| --- | --- |
| `arrayInfo(source)` | Require an initialized Array/Structure; return `arrayType` and `elementType` as canonical TypeRef references, and `elementBits`, `dense`, `maxLength` as ordinary int metadata. Complete normalized descriptions preserve full nested requirements; the array profile is linear, and maxLength accounts for index and actual byte-size overflow. |
| `arrayRead(source,index)` | Return one direct stored value reference for []@ or an ordinary stable dense-T record using actual stride. Preserve full type/reference/uninit state where representable. Do not execute saved graph forms, require a value box, or pre-materialize the entire input. |
| `arrayAdmit(target,value)` | Before commit, prepare the value against the actual target's complete element requirement. []@ takes the direct reference independently of the former slot. Dense T uses permitted ordinary representation preparation; no hidden user converter/initializer is added. |
| `arrayWrite(target,index,value)` | Write an already prepared same-profile/admitted value with ordinary bounds/lifetime checks and no repeated full admission, converter or callback. Keep descriptor identity and parent links. |

`arrayRead` uses `ReceiverIndex`, `FxKernelFailure`, `FxTypeToken`; incompatible insertion uses `SequenceElement` from `arrayAdmit`. System/implicit failures retain their ordinary channels. A prepared native path may use direct typed loads/stores without observable boxing. These hooks contain no map/filter/range-replacement/matcher algorithm and add no Sequence value kind.

## Actor publication and Expression lowering

The same existing dispatcher serves both forms of every operation. P0 already preserves receiver forms in Expression; integration belongs in translator role routing, not a replacement lexer. The exact implementation contract for semantic family selection, whole-value capture before default admission, exact-R builders and source profiles is [PUBLICATION_CONTRACT.md](PUBLICATION_CONTRACT.md). These hooks reuse the interfaces above. Ordinary and backtick names share one decoded identity; symbolic callable spelling does not select a different role. Attached `++var`, `var++`, `--var`, `var--` remain unary PLACE operations with their specified before/after results.

<a id="pd01"></a>
## PD01 — operandDepthContext(frame; arguments)

The common ABI is **left / optional depth / right**. The required provider is
`FxKernel\operandDepthContext`; its declaration is
`FxKernelOperandDepthContextAPI :: (@: frame; @: arguments; return: @)`.
This is an integration requirement, not an implemented stub. Production provider:
**NOT_IMPLEMENTED_IN_THIS_DOCS_ARCHIVE**; production execution: **NOT_RUN**.

`policy\operandDepthSource` points to the real ordinary callable. Slots 0/1/2
hold left/depth/right. The engine first tests slot 1 with demand disabled; absent
depth does not read uninitialized storage or search a distant dynamic depth field.
Absence preserves the original method contract. Explicit depth, including zero,
enters this provider. An ordinary source input also called depth remains a
separate logical argument owned by that callable.

These Array traversal rules belong to the selected common Map profile, not to
generic operand transport. The common middle formal remains int; transport
admits that type and passes the optional named depth actual. A custom method
may interpret it according to its own contract, including a negative integer.
Unless it selects common Map, transport imposes no Array traversal, maximum
meaning for zero, nonnegative-depth limit or depth-versus-rank admission.

The standard VALUE adapter `asOperand` explicitly selects this Map profile.
The provider prepares one ordinary context consumed by `FxArrayDepth`; it never
executes source callbacks to guess a type or implements another mapping loop.
Explicit positive depth d selects d leading logical axes as the outer frame;
the rest form the passed cell. Positive d above an Array rank is diagnosed.
Explicit depth zero means maximum traversal of every iterated Array's logical
axes, not a whole-array bypass. Frames match exactly. Original scalars and held
actuals add no frame axes; an Array of length one stays an Array.

The context selects the actual base entry, without the automatic Array wrapper
for this invocation. After selecting a cell, no implicit continuation of Map is
allowed; the base must admit that cell or the application is diagnosed. Explicit
nested operations in the source body keep their own ordinary contracts.

| Context component | Obligation |
| --- | --- |
| `base`, `hasResult` | Selected direct base entry, real owner/roles and value/void contract; no repeated implicit Array Map |
| `frame(context; depth; inputs)` | Return checked `singleResult,count,inputs,read,layout,write,allocate` with the complete result requirement |
| `inputs` | Iterated Arrays and original scalar/held values; preserve actual types and source occurrence identity |
| `read(map; index)` | Obtain one scalar/cell through its true storage or parent context; no invented row hierarchy |
| `layout`, `allocate(context; layout)` | Construct valid backing directly under the full canonical TypeRef; do not resize an invalid empty shaped Array or retag a generic one |
| `write(output; index; value)` | Admit/store one result cell according to the declared dense or structural assembly |

The common fill loop counts applications, not necessarily physical scalar cells.
Frame () executes once; a zero frame axis executes no source callback. Dense
result shape is frame + resultCellShape. Structural assembly can retain differing
cell shapes and actual types. Source R can itself be Array/Structure; void never
allocates Array<void>. The full dependent result and native ABI must be selected
before execution without hidden compilation on demand or mutation of source DATA.

Structure/[]@ and text remain admitted Array values. Slots referring to typed
records are read by that layout; actual reference values remain references.
Index access such as `struct[i]\[j]` does not create extra outer axes or another
arrays-of-arrays kind. For rank-2 Arrays ordinary `*` is elementwise by default. Explicit depths 0
and 2 select scalar products; depth 1 selects rows and requires a base method
that admits rows. No second automatic Map is inserted. `[*]` without a modifier
is matmul, and `.(1)[*]` computes corresponding row dots.

TypeRef is a direct canonical descriptor reference. Shape constraints belong to
the complete type; optional capacity describes reserve, not shape. Parent can
lead to an ordinary access context with source/lifetime/offset/strides/maps and
permissions. The primary header remains parent/length/storage. No second reserve
descriptor is needed when capacity=length. The TYPE branch of sys\descriptor
returns the canonical type description rather than interpreting an integer code.

RAW/DATA/TYPE/NAME/PLACE/callable roles are not blindly routed through this VALUE
provider. Their selected contract admits a compatible explicit depth profile or
diagnoses the unsupported application. No []@ exception or synthetic throws is
introduced. Numerical/callback errors retain the reached methods' ordinary errors.
General indexed, reduction, assignment and fuse contexts are detailed in
[TENSOR_OPERATIONS_IMPLEMENTATION.md](TENSOR_OPERATIONS_IMPLEMENTATION.md).
