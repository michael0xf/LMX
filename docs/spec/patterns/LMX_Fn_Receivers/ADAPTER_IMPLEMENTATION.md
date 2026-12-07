# Callable adapters: implementation proposal against the current specification

**Receiver-side dynamic declarations (2026-11-29).** An unmarked receiving field/name is lexical by default. Only its `dynamic` declaration permits lookup in the caller namespace. Reading/autofill from a caller field needs no caller modifier. Direct dynamic writing to that selected caller place requires `dynamic` on the caller field and the ordinary write, admission, const/immutable and lifetime rules for that selected place. Own arguments and locals remain own places; there is no copy-back on return. This preserves the existing call/namespace/place mechanism and inverts only the modifier policy. `dynamic: x` is a full declaration with a computed type: in parent/DATA it contributes an ordinary formal argument, while in CODE it is an ordinary local declaration. LMX has no separate declaration with a computed type that is ineligible for dynamic binding: these properties belong to the same `dynamic` declaration. This concerns type computation, not computing the value of an explicitly typed variable. Preserve its position and real type computation; never discard that argument or substitute `@` for its type. `dynamic: int: x` retains the ordinary declared `int` place. Existing actual/default, source-owner, admission and place-ownership rules still apply. See [the normative declaration contract](../../LMX_semantics.en.md#dynamic-binding).


**Status, 2026-11-22:** concrete LMX algorithms are supplied; the five call-phase hooks must be connected to the real kernel. No LMX kernel was included or executed. This is an implementation attempt, not a claim that the runtime acceptance matrix passes.

The authoritative contract is the integrated [semantics, adapter behavior](../../LMX_semantics.en.md#adapter-behavior), [wrapper behavior](../../LMX_semantics.en.md#adapter-wrappers), [uncurry](../../LMX_semantics.en.md#uncurry-contract), and the current [type](../../CORE_SEQUENCES_REGEX.en.md#types) and [sequence](../../CORE_SEQUENCES_REGEX.en.md#sequences) chapters. The implementation uses the current sources in this package. No removed archive attachment or historical implementation directory is needed to build or read it.

## What changed

| Earlier mechanism | Current source mechanism |
| --- | --- |
| Rebuild all inputs from their types and mark every input required/dynamic | Keep a type shape and a separate source policy referencing actual declarations, position maps and captured values |
| Generate an explicit `pN := pN` actual for every target position | Select the source namespace through the mapping; an omitted actual stays absent |
| Read every public input before entering an engine | Pass a borrowed ordinary call frame; read only the position demanded by an algorithm |
| Copy a residual initializer without its removed dependencies | Keep the complete source DATA namespace, including captured prefix places and initializer provenance |
| Force all trace arguments | Observe supplied/ready/declaration/state flags without reading a default |
| Compare memo keys made only from explicit input presence | Explicitly snapshot all accepted input values before key comparison and body execution |
| Build every intermediate uncurry stage as `Ti → @` | Inspect and invoke the actual reached callable, retaining its full requirement; stop after the contract's N calls |

The adapters use the current canonical public names in [the migration inventory](CANONICAL_MIGRATION.json); retired spellings are not callable aliases. No new parser, public function kind, user-facing frame API or optional library version is introduced. `record` and `->` keep their existing `OPERANDS_TEMPLATE` contracts. Ordinary `map`, `apply`, `compose` and the adapters remain ordinary callable operations.

## Source layout

| File | Implemented work |
| --- | --- |
| [adapter_frames.lmx](src/adapter_frames.lmx) | Source/own policy construction, position coverage checks, ready/deferred actual entries, selected-place reads, observation, explicit memo snapshots and forwarding |
| [generic_functions.lmx](src/generic_functions.lmx) | Prefix admission, general partial/curry/flip, N-stage uncurry and ordinary callable building |
| [generic_runtime.lmx](src/generic_runtime.lmx) | Ready-actual apply, common wrapper without eager capture, declared-failure transport |
| [generic_combinators.lmx](src/generic_combinators.lmx) | Composition, permutation, memoization, fix, before/after adaptation, predicates, contracts and overload |
| [generic_wrappers.lmx](src/generic_wrappers.lmx) | Once/lazy cache branches, retries, recovery and non-forcing trace |
| [kernel_contracts.lmx](src/kernel_contracts.lmx) | Existing kernel bridge declarations plus five ordinary call-phase hooks |

The high-level algorithms are present in LMX. The hook provider does not implement partial, curry, uncurry, cache lookup, key construction, trace event assembly, permutation, overload selection or callback loops.

## 1. Type identity and source policy are separate

`FxSignatures\make` creates the usual ordered type description. The normalizer returns a direct **TypeRef to the canonical immutable system Structure describing the complete type**. It does not allocate an int-code record or reinterpret an integer payload as a pointer. `inputTypes` stores these references, preserving complete Structure, callable and Array requirements. Ordinary admission of an already constructed value does not retag it. The source interfaces now use @ TypeRef throughout. Their actual provider, type interning and native ABI still require runtime integration; no executed native implementation is claimed.

The ordinary `FxInputPolicy` structure contains:

| Field | Meaning |
| --- | --- |
| `source` | The actual source callable, or the expressly chosen DATA contract of a genuinely new function |
| `positions` | Public input index → source formal index |
| `boundPositions`, `boundValues` | Already captured ready values at source positions; primitives by value, reference targets retained |
| `pendingPositions` | Future curry positions, not inputs of the current stage |
| `sourcePolicy` | Select source declaration policies, or use the explicitly given own declarations |

`FxSourcePolicy\make` checks ranges, duplicates and total coverage in LMX. Public labels remain `p0…` for generated type shapes; explicit names map to positions before source selection. Autofill is permitted only by the real receiving candidate's dynamic declaration and uses its own names. An unmarked caller can supply the source. No policy is inferred from a signature merely because its type shape matches.

Service dependencies are passed explicitly. Source inputs retain their actual receiving dynamic and required declarations. A new types-only interface uses the ordinary lexical declaration state of each type; it receives no invented defaults or automatic dynamic/required marks. Scalar and pointer places may be uninitialized. Array declarations already contain their instance descriptor and apply the declared fixed/dynamic storage contract. Later Array actuals copy elements into the existing selected storage after complete shape/length admission; pointer inputs carry an alias or a changing reference. Caller fields need no modifier for reading/autofill; dynamic writes into a caller place require that field's `dynamic` declaration under the ordinary lexical write rules.

## 2. The binding point and the real source namespace

A source-preserving adapter has one explicit binding point: preparation of its generated ordinary callable from the current caller. The builder's source map selects the corresponding real source declarations and ordinary places at that point. The chosen target call is prepared there and entered later by the engine; engine temporaries are not a new source for its autofill.

This is a split of the **same selected call**, not a new search that jumps over arbitrary callers. Calls which an engine subsequently makes to a predicate, sink, handler, outer function or reached uncurry stage are additional ordinary calls. They use their actual reached call chain, with service inputs passed explicitly and receiving dynamic declarations preserved. A pre-existing A → B → C forwarding chain remains a chain; the adapter does not collect all descendants' free names, turn fallback copies into aliases or recover an outer place by ignoring an unmarked receiving declaration.

The full target namespace retains captured inputs even when they disappear from the public residual signature. For `F(x, y := expression depending on x)` and a captured `x = 5`, a demanded `y` is evaluated in that target activation with that `x`. Its lexical `node`, physical source links and declaration-form provenance remain original. A new inactive DATA owner receives a new frame; a call whose exact DATA owner is already active reuses that owner's places. Explicit actuals update those shared places and omission preserves ready retained values. The source graph default remains unchanged; CODE locals, control and result are specific to each call.

The builder must reuse ordinary call preparation, not create a second expanded executable graph. The generated owner/DATA/CODE is real graph data for the new callable. Policy contains graph references and explicit captured values and is retained in the generated owner's ordinary `inputPolicy` field. It is not hidden in a native field. The pending activation contains ordinary places, bindings and call transport, not a copied program graph or global closure environment.

### DATA activation identity and lexical ancestors

`D = parent(C)` is the actual DATA of the entered CODE, including `D = 0`.
Graph identity and activation identity are separate. A call reuses an already
active frame of its exact DATA owner; otherwise it creates a DATA frame. Methods
with that same DATA and recursive calls share its places. Each CODE entry has
separate locals, control, cleanup and result.

Every entry performs full actual evaluation, expression grouping, binding, admission
and required checks. Explicit actuals update shared DATA places in the
namespace/frame, not fields of the raw source graph; an omitted
actual keeps a ready retained value without replaying its source default.
Uninitialized or still-unreceived positions follow the ordinary default and
dynamic rules on demand. Writes remain visible to the suspended caller directly;
there is no restore/copy-back phase. An old value needed after a nested call must
be saved explicitly in a CODE local before that call.

When a call enters CODE in deeper DATA, it retains the active frames of the
callee's strict lexical DATA ancestors at any depth. An external lexical field
uses its owner's live place, not a new copy of its initializer. Traversing an
inactive intermediate DATA neither activates it nor runs its initializers.
The selected graph occurrence and activation identify the owner; the name or
native entry address alone cannot identify a retained frame. Receiver-side
dynamic overlay remains a separate ordinary binding rule.

There are no lexical function declarations inside executing CODE, so ordinary
non-dynamic CODE locals cannot become a callee's hidden environment. A returned
CODE reference does not retain an exited activation. `partial` stores explicitly
captured values; the generated owner stores `state` and `inputPolicy` explicitly
in the graph. The call hooks preserve the ordinary retained ancestor relation
for the live call; they do not publish it as a persistent closure or an arbitrary
frame capability. [Normative DATA-frame rule](../../LMX_semantics.en.md#retained-data-frame).

### Callback reentry and explicit CODE locals

The common nesting rule reuses the active frame through the current CODE level
and deeper calls, except the part local to each CODE entry. DATA retention is a
case of that rule. A callback may enter the same helper with another `state`,
`frame`, input Array or operation. Those explicit actuals update its shared
DATA places in the namespace/frame. The suspended helper must therefore keep
the references and scalar loop controls it needs after that callback in its
own CODE locals. It must not expect old formals to be restored on return.

The algorithms now make these reads explicit. For example, `FxLazyEngine`
retains `activeState` and `activeFrame`, so a nested invocation of another
`once` wrapper cannot redirect the outer cache write. Collection loops retain
their source and callback references; prepared Array and Regex algorithms
retain their current context or cursor. These are ordinary local declarations,
not a hidden snapshot performed by every call. A retained reference keeps the
same target: the source graph is not copied, frozen or protected by implicit
copy-on-write. Existing constraints on mutation of traversed Arrays and matcher
contexts continue to apply.

Each local initializer is a real demand point. Ready internal service/context
references need no traversal of their contents. Public computed controls are
read where the LMX body says: controls needed across a callback are retained
before entering it. This can demand a later control earlier than the former
body did; it is an explicit library contract, not a change to ordinary language
argument processing or a claim of identical effect order for deferred controls.
Empty collection paths, zero collection limits and invalid count guards still
avoid reading callback fields that their branch never uses. When an algorithm
can make a comparison or another attempt, its equality/retry controls are kept
before the first callback that could reenter that algorithm.

`FxAround\around` has an explicit four-read boundary: `acquire`, `release`,
`action`, then `arguments` are retained in CODE locals before acquisition.
Reading `arguments` retains that reference; it does not traverse the elements.
A failure while demanding any of these controls occurs before `acquire`, so
neither acquisition nor cleanup runs. A failed acquisition installs no cleanup.
After successful acquisition the local `resourceArgs` belongs to this CODE
entry and `finally` calls the retained release operation exactly once on the
success and action-failure paths. Nested brackets keep their own resource and
cleanup references. A release failure follows the existing language cleanup
rule, including its effect on an already pending failure. The earlier body
read release/action/arguments after acquisition; that deferred-control order
has deliberately changed and must be tested as such.

The provider also keeps one incoming-actual/transport/result view per CODE
invocation. Shared DATA does not merge two live `currentCall` views or turn the
outer received-actual record into the inner record. Library locals keep the
correct borrowed view until its ordinary release; they do not prolong it beyond
the owning invocation. Reentry fixtures are specification observations until
the real provider and all four interpreter/native routes execute them.

## 3. Five narrow phase hooks

The original signature, graph-building, ready-call and named-failure bridges remain. The added hooks expose phases already needed by ordinary calls:

| Hook | Responsibility | Explicitly does not do |
| --- | --- | --- |
| `currentCall(owner)` | Obtain the current generated invocation's already selected frame view | Read an input, search a factory environment or enter target CODE |
| `frameSlot(frame,index,demand)` | Observe one selected place, or perform its ordinary demanded read | Read the other inputs or invent values for omissions |
| `prepare(operation,entries)` | Perform the reached ordinary call's shape checks, admission and namespace preparation | Execute target CODE, repeat expression grouping, evaluate declaration initializers eagerly |
| `enter(frame,failures)` | Resume the selected call once through the ordinary native/interpreted dispatcher | Re-select actuals, rebind in engine locals, interpret a separate instruction language |
| `releaseCall(frame)` | End a frame owned by `prepare` on every path | Extend a local's lifetime or destroy returned live arena values |

The builder receives the policy and connects it to its ordinary preparation entry. This is the material integration work still required in the kernel. Merely installing empty methods with these names does not implement the package. The smallest useful implementation can retain the existing preparation result and selected namespace, expose their input-place access, and invoke the existing body-entry continuation. The same entry serves known native call sites directly; it need not allocate generic entry structures when ordinary lowering already has registers/slots.

`currentCall` is only valid for the owner of the active generated invocation. A caller cannot submit an arbitrary context. Frames are borrowed Message-local service records. They cannot be copied, serialized, transferred to another Message, used after release or entered twice. The ordinary wrapper exit releases its own frame even on a cache hit; `FxInvokeEntries` uses `finally` to release frames it prepares. Releasing a child invocation does not release an active outer DATA owner; its places remain live until that owner exits.

## 4. Actual forms, demand and predicates

The source-preserving wrapper never turns omission into an actual. Explicit values remain explicit, including 0, nil, null references, empty structures and admissible uninitialized records. A declaration actual remains a complete DATA Structure at its selected positional or explicitly outer-named destination. Its internal name does not select another input; the transport neither executes its initializer nor replaces the form by that result.

A predicate needs to be able to read one accepted target input without forcing its neighbor. `FxFrameEntries` constructs **internal `kind=place` entries** referencing those already selected places by destination position and `(frame, sourcePosition)`. These are distinct from `kind=actual`, which retains an explicit source occurrence and its selected mapping. A place entry is not a source declaration actual and is not implemented by matching a declaration's internal name or substituting that form for a primitive formal's description.

The kernel provider must support the place entry through its existing preparation mechanism, preserving demanded reads, ordinary receiving admission, selected place ownership, omission and lifetime. This remains [pending integration gate PA01](tests/ADAPTER_ACCEPTANCE.md#place-actual-integration), not a behavior established by these LMX records. No new public operation or lazy Array type is introduced. A source or actual containing a declaration Structure keeps that structural value and the accepted-form/body execution contract; it does not bypass admission to a primitive input by executing its initializer.

Place ownership follows the ordinary exact-DATA-owner rule and admission. Under the required provider contract, a demanded place read may compute the target default once, while an ignored place entry does not compute it. Passing a value to a different DATA owner does not by itself alias the source input. If predicate and source use the same already active DATA owner, they use those same frame places directly; shared reference targets and explicitly chosen transparent bindings likewise retain their ordinary write rules.

`guard` and `contract` therefore share one prepared source call with pre/body/post observation. A rejected precondition never enters the source body. A successful precondition can demand an input; the body later sees that same selected input state. Postconditions run after the body and receive its real result as one additional ready actual, if the source has a result. Previously ready primitive actuals retain their received values for pre/post observation, as in the earlier vector implementation; an assignment to F's own formal does not rewrite that input record. Reference targets remain shared. For a newly supported omitted/deferred input, ordinary demand occurs through its selected source declaration; the wrapper does not compute a hypothetical initial value before a body assignment merely to manufacture an old snapshot.

## 5. Partial, permutation, curry and fix

`partial` first admits each written ready prefix element under its real Ti. It accepts dense Arrays and graph view / []@ input through normal typed element access; a dense backing is never cast to pointer storage. The residual policy maps the remaining positions, and the engine enters the selected full source call. Empty partial preserves the ordinary mapped call; a full prefix still returns a delayed nullary callable. Neither invokes F during construction.

`flip` constructs the complete permutation and uses `permute`. `permute` moves requirements and source declaration policy together. It does not materialize all actuals simply to reorder them.

`curry` retains its own stagewise meaning. Only the current stage's declaration is selected as a public input. Bound earlier positions remain available to its default; future positions retain source descriptions but are not required inputs of this current unary stage. A non-final stage **does demand and capture its current accepted value** to return a persistent next stage; that demand is part of currying, not a side effect of common transport. It does not capture a live frame. If that current initializer itself demands an as-yet-unbound future place, the usual source declaration/default/uninit behavior applies; it does not silently synthesize a future argument. The final stage enters the full source call. Independent stage branches have independent prefix containers with retained value references.

`fix` reserves the bound self position, builds the ordinary result callable, then fills that explicit graph edge before publishing it. The placeholder is never passed in a call. Builder validation must permit this ordinary two-step graph wiring, while entry validates the completed bound record. No factory stack address is retained.

## 6. Uncurry uses reached contracts

`FxUncurryEngine` is an ordinary LMX loop. It starts at the supplied operation, reads that reached callable's existing signature metadata, checks the unary/nullary shape, supplies the corresponding already selected explicit outer actual/form if one was supplied, and invokes the ordinary call. If that outer position was omitted, the reached unary stage receives no explicit actual: its own required/default/binding rules apply. A fake explicit uninit or deferred place must not suppress its default. The returned typed record is retained in full as the next callable. A record reference `@` is transport, not a declaration that the stage returns `@`.

The explicit outer contract determines N and final R, not defaults for arbitrary actual stages. A fresh type-only flat shape keeps the established generated public pN labels; a named template's initializers are not imported. Explicit outer values are admitted normally and preserved declaration forms are forwarded without re-evaluation. N = 0 performs one nullary call; N > 0 performs exactly N unary calls. The final callable or Structure R is returned without being invoked. An unusable intermediate value fails at the reached next call. A stage's named failure preserves its name/payload; implicit failures are not converted into a Result. Final reception is the wrapper's exact R/void, including the ordinary result-presence check.

There is no factory probe, table of coerced Ti → @ requirements or "while callable" stopping rule. The outer explicit argument expressions have the ordinary flat-call effect order. This does not promise the effect order of a separately written nested expression.

Signature access may reuse the existing prepared call/type metadata. It does not mandate a fresh full signature walk on every known native step. Generated wrapper text is parsed once at construction, not on each invocation.

## 7. Once, trace, recover and memoize

`once` branches on its cache before any input read. Explicit actual expressions were already prepared by the ordinary incoming call. A hit enters no F and reads no unused omitted default. A failed miss clears the in-progress marker; only a successful result is retained. This remains first-success caching, not an external exactly-once protocol.

`trace` events retain `phase`, `args`, `value`, `hasValue`. Each `args[i]` is now an ordinary observation structure with `position`, `supplied`, `ready`, `declaration`, `state`, `requirement`, `ownPlace`, `transparentPlace`, and `value` only when ready. For fully prepared values the same real value is available through `args[i]\value`. States distinguish supplied value, preserved declaration, default, autofill, uninit and future pending place. The enter/return/failure snapshots can differ as deferred values become available. Ready received primitive actual records remain stable; shared reference targets follow their ordinary identity and mutation rules.

Events expose no live frame/cell capability, so retaining a passive event cannot trigger an initializer or read an expired frame later. Primitive ready observations use an ordinary stable value record; reference targets keep their existing lifetime, without a deep copy. Deliberately calling a stored user callable remains the sink's own action. A throwing sink still can replace an earlier failure under the documented normal cleanup rules.

`recover` passes its handler `(name; payload; originalArgs)` with `originalArgs` in the same observation format. A failure does not force untouched inputs merely to construct the handler's metadata. This is a documented shape change from the earlier always-ready-vector assumption.

`memoize` uses an explicit **value key policy**: before comparison or F's body, read every exposed accepted input in position order and capture a primitive-by-value/reference-by-target snapshot. Defaults and autofill are therefore resolved for the key; this is the operation's own observation. Omission with a default of 0 can compare equal to explicit 0 if the shared ordinary/deep Array equality or optional `sameKey` says their accepted values are equal, but omission alone never gives a hit. Different autofill values produce different key values. A required failure occurs at selection; an uninitialized value demanded by key construction has its ordinary failure. Keys are fixed before body writes. A failed body is not inserted. Equality and reachable reference data must remain stable for the chosen key contract; hidden mutable dependencies of F are not automatically memoized.

## 8. Shared algorithms and other clients

The former independent `FxConcat`, `FxAppend` and `FxSlice` loops now delegate to the common sequence algorithms. `FxConcat` retains two []char inputs and a []char result; `FxAppend` retains a fresh reference-array result by supplying an explicit empty []@ part to generic concat; `FxSlice` retains its reference-vector start/count contract and checked conversion to public slice's begin/end. This unifies implementation without mechanically renaming the internal helpers or changing public slice. Their old bodies remain in the historical snapshot.

### Other clients and bounds

`compose` preserves the inner function's input policy and then calls the outer function normally. Value `pipe` prepares an exact T→R callable through `FxPipeBuild`, applies its stages using one record engine, and returns the actual final R; it is not another composition-building alias. `predicate` preserves source inputs and only changes the result to boolean. `adapter` takes its external input policy from its actual `before` callable; the explicit contract supplies the intended outer type shape and result. Its mapped ready actuals and `after` call remain ordinary calls. `overload` has its expressly supplied own outer DATA policy; it does not steal defaults from its first candidate. Its tests and chosen branch consume selected outer places through the internal `place` transport, subject to the same pending PA01 provider requirement.

`apply` accepts a ready finite Array of actual values, including a dense Array. A callback may have additional optional formals; its own rules govern missing positions. `repeat` and `retryCall` snapshot only the supplied ready actuals. Omitted tail inputs remain omitted on every attempt and follow ordinary DATA-owner reuse/default rules: an already ready retained place is not reset to its source default. The snapshot does not become an eager execution of every possible target default.

Compilation remains explicit. Newly built owner/DATA/CODE does not borrow an old incompatible native entry. Permitted graph edits and the existing `endturn`/native validity rules remain the authority. The proposal neither adds dirty-bit recompilation nor claims old call metadata stays valid across an inadmissible edit.

## 9. Verification and remaining integration

[ADAPTER_ACCEPTANCE.md](tests/ADAPTER_ACCEPTANCE.md) links the current specification's A01–A20/B01–B11 observations to the supplied fixture source and future kernel runs. [adapter_acceptance.json](tests/adapter_acceptance.json) records every case as **not run** in I→I, I→N, N→I and N→N. [adapter_semantics.lmx](tests/adapter_semantics.lmx) supplies concrete probes for defaults, demand, dependent prefix, receiving-dynamic/autofill, once/trace/guard, exact stage models, final callable and effect order.

The remaining work is to connect and test the five phase hooks, generated input-policy preparation, the PA01 distinction between internal places and actual declaration Structures, result lifetime and native lowering against the real kernel. Text checks and finite effect bookkeeping do not establish those properties. The current sources remove the earlier eager vector and coerced-stage algorithms; only real execution can establish that their integration satisfies all required observations.

## Canonical form publication

[PUBLICATION_CONTRACT.md](PUBLICATION_CONTRACT.md) specifies the existing actor/translator hook for adaptive whole-value constructors, semantic overload families, TYPE roles and exact pipeline/retry results. It runs before default admission where capture is required. Ordinary and operand forms preserve the same owner, dynamic binding, finite effects and true result, including void; generic VALUE adapters cannot replace RAW/FORM/PLACE routes.
