# Kernel integration requirements

**Typed context.** `context: int: x` and `context: T: x` (given `lmx: T`) permit caller lookup. An explicit type is required. Preserve the declared type and position of each input. A plain caller field may supply a value. Direct writes into a selected caller place also require `context` there and the ordinary write permissions. See [binding](../../LMX_semantics.en.md#context-binding).

An adapter keeps the resolved requirement and the actual value for ordinary admission. A known failure can be rejected at translation. The interpreter and native L3 check the operands of the operation they reach, within the [limit of automatic checks](../../LMX_semantics.en.md#automatic-check-limit). Native L2 performs only explicit admission checks.

**Integration source, not a completed runtime.** The archive contains LMX algorithms and internal bridge contracts. It contains no implementation repository for the LMX kernel. The real kernel must supply or expose the ordinary mechanisms below and execute the acceptance matrix. An interface declaration is not an implementation of that interface.

The normative adapter requirements are [the current semantics](../../LMX_semantics.en.md#adapter-behavior). The concrete LMX implementation, binding points and outstanding checks are explained in [ADAPTER_IMPLEMENTATION.md](ADAPTER_IMPLEMENTATION.md).

## 1. Common architecture

Use one common parser that reads `[]` as an ordinary structure, one Expression grouping
implementation, one complete source graph, ordinary owner/DATA/CODE and existing
Message arenas. All source entries call that parser; all graph consumers use the
same grouping code and its prepared plan. Remove the replaced parser/grouping
algorithms and duplicate priority tables. Separate priority-scale adapters or
compatibility fallbacks that retain those algorithms do not meet this requirement.
A generated callable is an ordinary callable with genuine parent links. No
second expanded executable graph, permanent namespace copy, hidden global
closure environment, new lazy-array VM or alternative bytecode engine is permitted.

The `[]` form follows the [full bracket contract](../../BRACKET_SUBPARSER.ru.md):
adjacent `[op` and Python-style index/slice syntax enter the helper; every
expression start and `{...}` region goes back to the same main parser, which
returns the graph and continuation position. The helper never searches ahead
for the delegated expression's end, `]` or `}`, nor scans its contents itself.
It consumes its own square grammar at the returned boundaries. This is one
parser with an internal helper, not two expression parsers.

Signature inspection and `satisfies` execute no candidate, default, test or converter. Source expressions and declaration actuals keep their normal effect timing. Compilation remains explicit; a new ABI never borrows an incompatible native entry. Plain graph mutation and subsequent interpretation require neither compilation nor `endturn`. Installing a newly compiled machine implementation follows the existing explicit compilation and `endturn` rules; graph editing alone does not patch an old native caller.

P0 retains graph structure and diagnostic provenance. The common Expression grouper selects occurrences and priorities without executing arguments. It produces a structured plan rather than rewritten source text. Interpreter and native lowering use the same grouping contract.

Each operator receives only the sides in its selected form. In `(a b c) := (a c b)`, left and right are each one group; the assignment consumer reads right members before writing the selected places. Three nested right groups require one explicit enclosing group. `FxTwo\make` collects a pair of records once. Only a receiver whose own contract accepts a group traverses that group's members. There is no universal right vector or sole-group opening pass.

An array, including a computed result, retains its group boundary inside an expression. `1 + 2 + S + 4` groups as `1 + 2 + (contents of S) + 4`; adjacent expressions produce separate elements of their containing LMX group. Every group is itself a structure and an array. When evaluating an Expression, the runtime removes single-element wrappers: `(((1)))` → `1`, `(((1 2 3)))` → `(1 2 3)`. The graph retains all Structures as written; nothing is unwrapped in it. This does not replay effects or force an undemanded producer. Explicit `@Struct` supplies the address of a structure or method. Value, TYPE, DATA, PLACE and RAW consumption retain their own contracts and original contexts.

Ordinary actual binding fills already established DATA places. Neither alternative actual readings nor a trial execution select another target. These are required production integration behaviours; the documentation host model is not a production runtime.

The type descriptor and explicit named `depth` follow ordinary call rules. User operator notation requires registration of a unary or binary form in `sys.operators` and has the highest expression priority. Unary notation is adjacent; binary notation is space-separated. `required` checks mandatory inputs. Grouping selects occurrences without execution. Consumer roles determine whether to obtain a value, a place or an unevaluated source. [Grouping](../../EXPRESSION_GROUPING.md).

All public receivers are part of the one current kernel namespace. `fun\const` is a physical source export group, not an optional package version or second registry. Service inputs are ordinary lexical declarations and are passed explicitly; source user inputs retain their receiving `context` policy.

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
unaccepted or ambiguous form.

### Call frames and lexical ancestors

The graph identifies a DATA declaration. Each entry creates its own frame places for those formals, even for recursive calls or siblings using the same header. An explicit actual populates the callee's place. An omitted input can obtain a visible previous value under the ordinary autofill rules. Either way, assigning the callee's own input changes its local place. A free lexical name resolves to the live place of the declaring outer frame.

A caller with `x = 5` keeps that value after a sibling assigns `x := 10` to its own formal, with or without an explicit actual. A nested method without an `x` declaration writes the enclosing `x` and the caller observes 10. An explicit pointer can still designate a shared target. The initializer in the graph remains unchanged unless code writes to a graph place.

`required` checks explicit supply to this invocation during DATA admission or when the statement is reached in CODE. Autofill cannot satisfy that check. A declared but omitted operator side receives fresh `nil`.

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

Exercise omitted and explicit actuals, free lexical writes, sibling calls and recursion. Check both caller values and the original graph after each return.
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

The prepared [AR01 acceptance matrix](tests/regex/ADMISSION_PROBE_ACCEPTANCE.json) covers positive/negative/unknown observations, compatible nonidentical requirements, copied configuration, zero user effects, preserved numeric `|` fallback and interpreter and native code paths.

### signature(subject)

Read the selected ordinary callable or signature description using the real analyzer. Return references/metadata in an ordinary structure:

| Field | Contract |
| --- | --- |
| `inputTypes` | Ordered full normalized requirements of the actual input declarations, including automatically supplied and service slots; the sequence stores TypeRef references |
| `explicitArity` | Number of ordinary explicit input roles, excluding automatic type and service depth; computed from call roles, never from the names `T` or `depth` |
| `resultType` | Full result requirement, including explicit void |
| `hasResult` | Result presence; never inferred from a zero pointer |
| `names` | Public labels of the inspected signature/candidate in semantic position order |
| `throws` | Declared named outcomes as canonical LMX strings |
| `declarations` | References to actual selected source declarations, preserving modifiers, initializer origin and own names |

Methods, const properties, free names and `return` are not promoted to formal inputs merely because they occur physically in DATA. Names/defaults/required/context/throws are not added to signature identity. Actual candidate policy remains distinct from a matching named template's policy. Existing call/type tables can serve this metadata without repeated full walks.

`explicitArity` is an ordinary scalar in this query result. It does not remove
entries from `inputTypes` or `declarations`, renumber `frameSlot`, or introduce
a separate role/index table. The existing analyzer must supply the field from
its ordinary call-role analysis; the published source and host checks do not
claim that runtime integration has executed. `asOperand` uses this public
arity. Its created DATA has only the registered operand sides and a final
optional depth input. It has no unused `T :lmx`: neither registration nor a
field named T turns an ordinary lmx input into an automatic type argument.
A generic target still receives its own type argument through the ordinary
call. Removing the old synthetic T changes only this wrapper's own slots;
it does not renumber another method's `inputTypes` or `frameSlot` positions.

### normalizeType(token)

Accept existing TYPE descriptions and return their TypeRef. Resolved primitive,
pointer and array types use the process tables prepared by translation or
interpretation. A user structure is its own type: its reference points to that
structure, not to an additional shared structure-type descriptor. An initialized
integer is a value, never a descriptor code to reinterpret as an address.

A computed type keeps its original structural expression and lexical references.
It is evaluated afresh in the current frame and uses a local ordinary descriptor;
it is not interned into the process table by substituting synthetic names or
folding distinct lexical bindings together. These ordinary descriptors also
participate in `satisfies`. Modifiers use the arena's address sets of true marks,
not a combinatorial family of type descriptors. Native L2 does not inspect their
names or recheck the marks for each operation.

An uninitialized declaration contributes its type requirement without reading an
absent payload. Explicit void keeps the absence of a result. A pointer-only TYPE
occurrence creates no target Array instance. Stable complete array descriptions
retain their exact axes; initializer rows, actual length and reserve do not add
new fields to that type.


An Array declaration, including `[]: value` and `[]@: value`, immediately has an
instance descriptor in `value`; there is no `uninit:Array`. All written axis
lengths make storage fixed and allocate it immediately, with no capacity. Any
unspecified axis makes the instance dynamic, with reserve proportional to the
specified axes. An omitted element requirement remains omitted; it does not
turn AnyArray into `[]@`. A declaration of `@[]T` is a pointer declaration and
may be absent independently of its already interned target TYPE.

The old int-code source prototypes are pending ABI migration. Invalid TYPE
inputs retain the ordinary `FxTypeToken` boundary; they do not enable a second
numeric-code compatibility path.

### signatureData(inputs; result; labels)

Build ordinary DATA declarations from normalized requirements. Labels match the input count; R=void means no return declaration. Type-only inputs use the ordinary declaration state of their type, with no invented default or automatic required/context modifier. Scalar and pointer places may be uninitialized; an Array place already has its instance descriptor and follows fixed/dynamic allocation. Filling or refilling an existing Array place copies admitted elements into its existing storage after complete shape/length checks; it does not replace descriptor, parent, TypeRef, length or storage pointer. A changing array reference is represented by a pointer place. Generated pN labels select public positions; candidate autofill keeps the candidate's own names.

### callable(contract; labels; bodyGraph; state; failures; policy)

Build real owner → DATA → CODE. `\state` is the passed explicit state by reference. Generated CODE's actual parent is its own DATA. The policy is retained by reference in an ordinary `\inputPolicy` graph field; it is not a hidden native field or a factory-local address. State is not implicitly copied per invocation. Failure names are validated, interned and deduplicated before publication.

`contract` supplies exact public inputs and R/void. `policy` supplies actual input behavior:

- **Source policy:** `source` identifies the real callable; `positions` maps public inputs to its source formals; `boundPositions/boundValues` retain ready captured values; `pendingPositions` identifies future curry inputs.
- **Own policy:** the explicitly chosen new contract's DATA supplies its ordinary declarations. A type-only constructor does not inherit defaults from unrelated source functions.
- The disjoint position sets cover source positions. The LMX `FxSourcePolicy` validates the map; ordinary admission validates actual values.
- Public maps, required applicability, duplicates, excess actuals and named selection are checked at the ordinary pre-effect stage. Explicit expressions are prepared once in written order. Omission is never encoded by a fake value.
- Keep full source DATA places, initializer provenance and source lexical node. A declaration actual remains its complete DATA Structure at the selected positional or explicitly outer-named destination; preserve its receiving-execution relationship if later executed. Do not select an input by its internal declared name. Removing a captured input from the public list does not remove its target place.
- Preserve permission from `context` and ordinary place ownership. No source-side modifier is required for reading/autofill. A dynamic write to a selected caller place also retains that source field's `context` permission and the ordinary lexical write constraints; no wrapper may grant it or turn an own place into an alias. Native bridge locals do not introduce a language call frame; real LMX intermediary calls keep their ordinary namespaces. Do not collect descendant requirements or bypass ordinary calls.
- For a non-final curry stage, only its current projected input is selected as a public input. Future inputs are not missing mandatory inputs of a full call which has not been attempted. A demanded current default can still read source declarations under their ordinary uninit/default rules.

The builder associates this explicit policy with the existing preparation entry. It must not copy default text into a different lexical environment. The source call can be prepared without entering its body, exposed to the engine, then entered exactly once. Pending frame state is ordinary execution service state, not a second program graph. A fix self-edge is wired before publication; construction does not execute or read an interim uninitialized self placeholder.

No target/default runs at construction. No generated text is reparsed per call. No automatic native compilation or foreign-ABI reuse is added.

### attempt(operation; args; failures)

Perform an ordinary call from a **ready finite sequence of actual values**. The sequence may be graph view / []@ or a dense Array; typed access uses the actual element type/stride. []@ is read directly; a dense native argument can use its normal ABI without a mandatory record allocation. The bridge does not reinterpret dense backing as pointers or create an extra items container.

The number of actuals may be smaller than the full formal count. The actual candidate's defaults, required/context and ordinary binding rules govern remaining positions. A ready Structure element is exactly one actual; expression grouping and source evaluation are not repeated by this internal transport.

Return `FxOutcome {ok,value,failure,payload}`. Success contains a stable record of the true R. A procedure produces explicit void with no payload. A Structure/Array/callable result is referenced directly as its real typed value, without an obligatory extra @ wrapper.

Catch only admitted declared names in `failures`. Preserve the original name and typed payload. Implicit/system failures, stop/abort and invariant violations are not transformed into user Result values. Never return an expired native-local address or derive a type from bytes preceding a C local.

### raise(name; payload)

Resolve the canonical name in the generated CODE's declared outcome set, then use ordinary named throw delivery. No unchecked root context, wildcard `throws:*`, binding-permission bypass or general catch-all is introduced. A provider may generate finite ordinary catch/throw branches if no dynamic-name primitive exists.

This interface is used by generated CODE: `FxWrap\make` in
[generic_runtime.lmx](src/generic_runtime.lmx) emits the catch/rethrow boundary,
and `FxAsOperand\asOperand` in [coreStandardLisp.lmx](src/coreStandardLisp.lmx)
emits the failure branch for the prepared operand. Both emit
`FxKernel\raise(name := outcome\failure, payload := outcome\payload)`.
Construction only builds that ordinary CODE; the rethrow occurs when the
generated callable actually reaches the branch. Searching only for a direct
call outside source strings therefore misses the provider's consumers.
This remains a required provider contract, not evidence of runtime execution.

### fieldNames(source)

Read the existing owning-field association in physical order, including repeated names. A named field yields a ready `@[]char` pointing to its LMX string; an anonymous field yields `uninit:@[]char`, distinct from a pointer to an empty string or a ready null pointer. The string Array itself always has an instance descriptor. `sys.name(identifier)` is a different source-identifier operation. No second name table is stored in graph fields.

### renameFields(target; indices; labels)

Validate the complete index/name update before writing. Labels use the same `@[]char`/`uninit:@[]char` protocol as `fieldNames`. Preserve ordinary repeated-name semantics. The caller performs shallow `copy(source)` before renaming selected owning fields: destination slots are distinct, while their stored target addresses and the targets' parents remain shared. This operation is not whole-program text refactoring and does not rewrite every external path.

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

Return a prepared view of the new invocation and its active lexical ancestors. Preparation executes no target body. Eager explicit values preserve their written order and deferred descriptions stay deferred.

**Pending integration gate PA01:** support and validate the distinct `place` path without implementing it as a user declaration actual. The gate must demonstrate selective demand of primitive source inputs and ordinary admission of actual declaration Structures, including an internal name that coincides with another input. The records and LMX algorithms in this archive do not implement or prove that provider. See [the required distinction and evidence](tests/ADAPTER_ACCEPTANCE.md#place-actual-integration).

### enter(frame; failures)

Enter the previously selected source CODE exactly once using its actual DATA/node and the existing call dispatch of its Thread. Do not rerun selection, recompute actual mapping, reopen groups or bind in helper locals. Return the same true-R/void/named-failure outcome format as `attempt`.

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
| `arrayInfo(source)` | Require an Array/Structure instance; return `arrayType` (the unconstrained linear result requirement with the source's full element requirement) and `elementType` as canonical TypeRef references, and `elementBits`, `dense`, `maxLength` as ordinary int metadata. `arrayType` is not the exact fixed source TypeRef; result allocation uses a dynamic linear type. maxLength accounts for index and actual byte-size overflow. |
| `arrayRead(source,index)` | Return one direct stored value reference for []@ or an ordinary stable dense-T record using actual stride. Preserve full type/reference/uninit state where representable. Do not execute saved graph forms, require a value box, or pre-materialize the entire input. |
| `arrayAdmit(target,value)` | Before commit, prepare the value against the actual target's complete element requirement. []@ takes the direct reference independently of the former slot. Dense T uses permitted ordinary representation preparation; no hidden user converter/initializer is added. |
| `arrayWrite(target,index,value)` | Write an already prepared same-profile/admitted value with ordinary bounds/lifetime checks and no repeated full admission, converter or callback. Keep descriptor identity and parent links. |

`arrayRead` uses `ReceiverIndex`, `FxKernelFailure`, `FxTypeToken`; incompatible insertion uses `SequenceElement` from `arrayAdmit`. System/implicit failures retain their ordinary channels. A prepared native path may use direct typed loads/stores without observable boxing. These hooks contain no map/filter/range-replacement/matcher algorithm and add no Sequence value kind.

## Actor publication and Expression lowering

The same existing dispatcher serves both forms of every operation. P0 already preserves receiver forms in Expression; integration belongs in translator role routing, not a replacement lexer. The exact implementation contract for semantic family selection, whole-value capture before default admission, exact-R builders and source profiles is [PUBLICATION_CONTRACT.md](PUBLICATION_CONTRACT.md). These hooks reuse the interfaces above. Ordinary and backtick names share one decoded identity; symbolic callable spelling does not select a different role. Attached `++var`, `var++`, `--var`, `var--` remain unary PLACE operations with their specified before/after results.

<a id="pd01"></a>
## PD01 — operandDepthContext(frame; arguments)

An operator accepting depth receives its ordinary inputs and an explicit named
`depth` if present. Only an actual generic contract receives an automatic type
argument; operator registration adds none. The required provider is
`FxKernel\operandDepthContext`; its declaration is
`FxKernelOperandDepthContextAPI :: (@: frame arguments; return: @)`.
The kernel supplies this interface when a calculation needs to know its traversal depth.

`policy\operandDepthSource` points to the ordinary callable. The standard
`asOperand` wrapper is not generic: a unary adapter uses slot 0 for its side and
slot 1 for depth; a binary adapter uses slots 0, 1 and 2 for left, right and depth.
Thus its depth slot equals its number of sides. The earlier unused `T :lmx`
declaration and the corresponding extra offset were a leftover of the retired
mandatory operator signature, not a recognized automatic-type role.
Inspect the depth slot without demand so an absent modifier neither reads
storage nor triggers autofill.
Absence preserves the original method contract. Explicit depth, including zero,
enters this provider. An ordinary source input also called depth remains a
separate logical argument owned by that callable.

These Array traversal rules belong to the selected common Map profile, not to
generic operand transport. The final named formal remains int; transport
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
| `frame(context depth inputs)` | Return checked `singleResult,count,inputs,read,layout,write,allocate` with the complete result requirement |
| `inputs` | Iterated Arrays and original scalar/held values; preserve actual types and source occurrence identity |
| `read(map index)` | Obtain one scalar/cell through its true storage or parent context; no invented row hierarchy |
| `layout`, `allocate(context layout)` | Construct valid backing directly under the full canonical TypeRef; do not resize an invalid empty shaped Array or retag a generic one |
| `write(output index value)` | Admit/store one result cell according to the declared dense or structural assembly |

The common fill loop counts applications, not necessarily physical scalar cells.
Frame () executes once; a zero frame axis executes no source callback. Dense
result shape is frame + resultCellShape. Structural assembly can retain differing
cell shapes and actual types. Source R can itself be Array/Structure; void never
allocates Array<void>. The full dependent result and native ABI must be selected
before execution without hidden compilation on demand or mutation of source DATA.

graph view / []@ and text remain admitted Array values. Slots referring to typed
records are read by that layout; actual reference values remain references.
Index access such as `struct[i]\[j]` does not create extra outer axes or another
arrays-of-arrays kind. For rank-2 Arrays ordinary `*` is elementwise by default. Explicit depths 0
and 2 select scalar products; depth 1 selects rows and requires a base method
that admits rows. No second automatic Map is inserted. `[*]` without a modifier
is matmul, and `.(1)[*]` computes corresponding row dots.

TypeRef directly references the complete description: shared for a constant type,
or created in the evaluating frame's local type descriptor for a computed type.
Shape constraints belong to
the complete type; only dynamic Arrays have capacity, describing reserve rather than shape. Parent can
lead to an ordinary access context with source/lifetime/offset/strides/maps and
permissions. The primary header remains parent/length/storage. No second reserve
descriptor is needed for a dynamic Array when capacity=length. A fixed Array
has no capacity. Array instances are materialized under ordinary place filling,
after the type and value sources are obtained. A supplied actual suppresses its
own default; a missing required source is an error, not an empty Array value.
A pointer TYPE describes its Array target without constructing that target.
The TYPE branch of `sys.descriptor`
returns the existing type-description Structure rather than interpreting an integer code.

RAW/DATA/TYPE/NAME/PLACE/callable roles are not blindly routed through this VALUE
provider. Their selected contract admits a compatible explicit depth profile or
diagnoses the unsupported application. No []@ exception or synthetic throws is
introduced. Numerical/callback errors retain the reached methods' ordinary errors.
General indexed, reduction, assignment and fuse contexts are detailed in
[TENSOR_OPERATIONS_IMPLEMENTATION.md](TENSOR_OPERATIONS_IMPLEMENTATION.md).
