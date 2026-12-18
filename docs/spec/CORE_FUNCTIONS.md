# Calling LMX core methods

A `TypeRef` points to the canonical description of a type. Use the [type layout](TYPE_REFERENCES.md#type-reference) when reading method parameters and results.

Edition: **26 November 2026**, canonical forms, generic operation contracts and Array/RAW/PLACE expression profiles.

This is the common integration inventory of the current public operations.
The [catalog](patterns/LMX_Fn_Receivers/catalog.json) and
[public exports](patterns/LMX_Fn_Receivers/src/public.lmx) retain their concrete
implementations and exact signatures. Each applicable name has receiver and
operand representations sharing one algorithm; multiple semantic families
retain explicit receiving contracts. All belong to the current kernel.

Public names use **lowerCamelCase**. Existing single-word identifiers remain lowercase. Implementation groups, types, named failures, ready Pattern values and symbolic language operators are separate categories; they are not extra functions in this count.

Each linked source contains the LMX algorithm. `BODY_WITH_BRIDGE` means that the algorithm uses the documented common kernel interfaces; it does not mean a native implementation has been supplied or executed. The archive contains no runnable LMX kernel. [Kernel requirements](patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md) identify the exact remaining integration boundaries.

## Use and implementation are separate comparisons

LMX examples use these core functions. Control-language usage examples use real language facilities or named established libraries. Our independently written foreign implementations are retained beside LMX implementations for comparison; they are not dependencies of those foreign clients. See the [comparison revision](patterns/CORE_COMPARISONS_2026-11-23.md) for client-to-implementation links, external packages and completeness boundaries.

A complete implementation here means the stated operation contract: arbitrary admitted payload types and finite sizes where applicable, empty inputs, failure propagation, ordering and lifecycle behavior. It does not claim to reproduce every unrelated API of a larger package such as `scala.util.Using` or a retry framework. Application fixtures (for example, integer halving or a Money record) do not specialize the core helper.

The [standard-library review](patterns/LMX_Fn_Receivers/CORE_STANDARD_REVIEW_20261123.md) links the implemented functional, object, Lisp, text and numeric families, their explicit profiles and acceptance cases.

## Message and asynchronous execution

A mutable asynchronous algorithm runs in its owning `Message` and uses the existing [post/reply transport](LMX_semantics.en.md#thread-message-api), including the HTTP profile. Callbacks, declaration places and mutable state do not become shared references across arenas. Posting the entire owning method is sufficient for synchronous combinators such as `trampoline` or `bracket`; a second scheduler inside them would duplicate transport. Their source comments state that boundary explicitly.

`bracket` protects acquisition/action/release in one owning activation. If its action posts unrelated work and returns immediately, that work does not extend the resource lifetime. A timeout is notification under the transport contract; it does not cancel an in-flight operation, discard its later reply or permit reclaiming a live Message arena. Stateful retry policy is specified separately from synchronous declared-failure `retryCall`.

## Function inventory

`name(args)` and the applicable operand spelling select the same operation
under the [common form contract](OPERATION_FORMS.md). The table shows ordinary
signatures; this does not exclude the operand representation. Whole-value,
TYPE, NAME, DATA, RAW/BODY and PLACE inputs keep their stated roles.

Canonical families and complete implementation designs are specified in
[generic operations](GENERIC_OPERATIONS.md),
[equality and uniqueness](GENERIC_EQUALITY.md), and
[monadic operations](MONADIC_OPERATIONS.md). Superseded names exist only in the
[migration history](NAMING_2026-11-22.md), never as exported aliases.

### Reflection and structure composition

`type(x)` returns the declared type from the record of `x` as a `lmx` value. Ordinary expansion and argument rules apply. Primitives, pointers and arrays use shared descriptions. A user structure is its own type. `type@(p)` follows the entire pointer chain to the final object and yields `nil` on any null link. `type(@double)` yields `@double` and `type@(@double)` yields `double`. The library suffix projection uses the operation type of its single operand.

| Function / operand | Contract | LMX source |
| --- | --- | --- |
| `type(value)` / `value type` | Declared type of the received record, as `lmx` | [operation_forms.lmx](patterns/LMX_Fn_Receivers/src/operation_forms.lmx) |
| `types(source)` | Field types in physical order as `[]lmx` | [reflection.lmx](patterns/LMX_Fn_Receivers/src/reflection.lmx) |
| `names(source)` | physical canonical-name pointers (@[]char); anonymous entries retain uninit:@[]char, not an absent Array | [reflection_bridges.lmx](patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx) |
| `signature(operation)` | ordinary positional signature description | [reflection_bridges.lmx](patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx) |
| `select(source indices)` | actual-type selection preserving dense/reference profile | [structures.lmx](patterns/LMX_Fn_Receivers/src/structures.lmx) |
| `omit(source indices)` | actual-type omissions preserving dense/reference profile | [structures.lmx](patterns/LMX_Fn_Receivers/src/structures.lmx) |
| `rename(source indices labels)` | one graph copy then canonical field names updated | [reflection_bridges.lmx](patterns/LMX_Fn_Receivers/src/reflection_bridges.lmx) |
| `reorder(source permutation)` | full checked permutation, any field value types | [structures.lmx](patterns/LMX_Fn_Receivers/src/structures.lmx) |
| `project(source indices)` | deep merge of selected fields under one shared graph map | [structures.lmx](patterns/LMX_Fn_Receivers/src/structures.lmx) |
| `defaults(source fallback)` | merge(fallback source), existing presence including uninit wins | [structures.lmx](patterns/LMX_Fn_Receivers/src/structures.lmx) |
| `diff(before after)` | identity-vector patch, not deep payload equality | [structures.lmx](patterns/LMX_Fn_Receivers/src/structures.lmx) |
| `patch(source change)` | prevalidated identity-vector patch in fresh container | [structures.lmx](patterns/LMX_Fn_Receivers/src/structures.lmx) |
| `bindFields(operation bindings)` | DATA defaults through merge; residual input positions not removed | [structures.lmx](patterns/LMX_Fn_Receivers/src/structures.lmx) |
| `derive(base extension)` | ordinary merge composition | [structures.lmx](patterns/LMX_Fn_Receivers/src/structures.lmx) |
| `composeData(code overlay)` | merge actual parent DATA with explicit data overlay | [structures.lmx](patterns/LMX_Fn_Receivers/src/structures.lmx) |

### Callable construction, composition and lifetime

`f :: (int -> (int int))` describes two int inputs and an int result. The infix arrow has one left TYPE and one right group consumed by its TYPE contract; the public order is inputs first, result last. `int -> (int -> int)` has one callable result, and `` `->`(tokens := (int)) `` is nullary. A present empty group is not an omitted result.

:: consumes DATA and extracts frame-variable requirements and the result. Variable names and initializers do not affect signature identity; an ordinary structure definition adds no input. `x :int f()` still contributes int without executing f. No method is selected by alternative readings of actuals; same-named structures require explicit indexed selection.

User operators are explicitly registered in `sys.operators`. Registration describes a prefix, suffix or two-sided form and, for a unary form, the attachment side. A unary operator adjoins its operand; a two-sided operator is separated by spaces. The translator reads these registered descriptions. User operators have the highest expression-precedence class. DATA field names do not determine registration, and an `operatorPriority` marker is not used. Each side consumes at most one occurrence; an Array or group may occupy that occurrence. The same ordinary method can be called directly.

A storage record in `sys.operators` contains `operation :@`, the ordinary method’s address, and `template :lmx`, a reference to its form Structure. Template fields `left :int` and `right :int` describe the sides: 0/1 is prefix, 1/0 suffix, and 1/1 two-sided; 0/0 is not an operator. One method may have several registrations. Automatic type and depth arguments are not operand sides. The translator obtains registration addresses before execution; native L2 does not look them up by string names.

Determine the common operation type by the ordinary rules, including contextual literal types, and supply its descriptor to the method’s type input. This automatic type argument also applies to an ordinary generic call. Supply each present operand in its own position; on every operator use reset a missing declared side to `nil` and mark it unsupplied. A written numeric zero is supplied. Pass `depth := val` last only when depth is explicit, evaluating it once in its source context. Conversion, admission and consumption follow ordinary calls. DATA `required` checks supply before entry; CODE `required` checks the current invocation when reached. There is no `isArgument` operation.



| Function / operand | Contract | LMX source |
| --- | --- | --- |
| `` `->`(tokens := (T0 ... TN R)) `` / `T0 -> (... TN R)` | Full input TYPE tokens followed by the result token; `` `->`(tokens := (R)) `` is nullary | [fn_operand.lmx](patterns/LMX_Fn_Receivers/src/fn_operand.lmx) |
| `curry(operation)` | arbitrary finite arity, exact stage input type and terminal result | [generic_functions.lmx](patterns/LMX_Fn_Receivers/src/generic_functions.lmx) |
| `apply(operation args)` | arbitrary actual record vector; result record including explicit void | [generic_runtime.lmx](patterns/LMX_Fn_Receivers/src/generic_runtime.lmx) |
| `partial(operation prefix)` | prefix 0..N; exact residual signature, complete prefix yields thunk | [generic_functions.lmx](patterns/LMX_Fn_Receivers/src/generic_functions.lmx) |
| `uncurry(operation contract failures)` | explicit full target contract and stage failures, callable result preserved | [generic_functions.lmx](patterns/LMX_Fn_Receivers/src/generic_functions.lmx) |
| `flip(operation)` | swap first two positions of N>=2 with full input types | [generic_functions.lmx](patterns/LMX_Fn_Receivers/src/generic_functions.lmx) |
| `compose(outer inner)` | inner arbitrary arity; outer consumes its one result; exact final R | [generic_combinators.lmx](patterns/LMX_Fn_Receivers/src/generic_combinators.lmx) |
| `pipe(value stages)` | Apply stages to a whole typed value; preserve the last stage's exact result. `FxPipeBuild\make(inputType stages)` publishes the prepared exact `T → R` signature. `compose` constructs a callable instead | [coreGenericOperations.lmx](patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx) |
| `identity(arg)` | Return arg with declared type T; ordinary call preparation automatically supplies the inferred descriptor to the first lmx input | [generic_combinators.lmx](patterns/LMX_Fn_Receivers/src/generic_combinators.lmx) |
| `memoize(operation sameKey)` | any arity/R; explicit key-vector equality, Message-local linear cache | [generic_combinators.lmx](patterns/LMX_Fn_Receivers/src/generic_combinators.lmx) |
| `fix(operation)` | F(self, T0..Tn)->R becomes T0..Tn->R | [generic_combinators.lmx](patterns/LMX_Fn_Receivers/src/generic_combinators.lmx) |
| `lazy(operation)` | typed nullary thunk, first successful result cached | [generic_wrappers.lmx](patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx) |
| `force(thunk)` | nullary call returning typed result record; direct thunk() keeps R | [generic_wrappers.lmx](patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx) |
| `once(operation)` | any arity/R; first success reused, failure permits retry | [generic_wrappers.lmx](patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx) |
| `repeat(operation, count, args=())` | count calls with arbitrary typed actual vector; result records | [generic_wrappers.lmx](patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx) |
| `runUntil(step finished initial)` | record state; step then predicate, no fixed payload type | [generic_wrappers.lmx](patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx) |
| `retry(operation, retryOn, limit, delay=0, arguments=())` | Return the operation's actual result; retryOn receives result and one-based attempt, optional delay receives attempt. Limit includes the initial call; exceptions propagate. Declared-exception retryCall and Message-owned retryPost keep their distinct effects | [coreGenericOperations.lmx](patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx) |
| `retryCall(operation, attempts, args=())` | finite attempts, declared failures retained in FxCallFailure envelope | [generic_wrappers.lmx](patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx) |
| `bracket(acquire, release, action, arguments=())` | any resource/result; finally release; arbitrary extra action inputs | [generic_wrappers.lmx](patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx) |
| `recover(operation handler)` | exact signature; handler(name,payload,actualVector) -> R | [generic_wrappers.lmx](patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx) |
| `adapter(operation before after contract)` | arbitrary external/internal arity, explicit new exact contract | [generic_combinators.lmx](patterns/LMX_Fn_Receivers/src/generic_combinators.lmx) |
| `permute(operation permutation)` | arbitrary N, reorder interface and actuals together | [generic_combinators.lmx](patterns/LMX_Fn_Receivers/src/generic_combinators.lmx) |
| `overload(candidates accepts contract)` | explicit pure predicates, exactly one branch, full external signature | [generic_combinators.lmx](patterns/LMX_Fn_Receivers/src/generic_combinators.lmx) |
| `predicate(operation)` | same arbitrary inputs; normalize ordinary int Boolean output | [generic_combinators.lmx](patterns/LMX_Fn_Receivers/src/generic_combinators.lmx) |
| `guard(operation accepts)` | same exact signature with precondition over all actuals | [generic_combinators.lmx](patterns/LMX_Fn_Receivers/src/generic_combinators.lmx) |
| `trace(operation sink)` | arbitrary signature, events retain typed args/result/void distinction | [generic_wrappers.lmx](patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx) |
| `contract(operation pre post)` | same signature, pre(args), post(args,result) or post(args) for void | [generic_combinators.lmx](patterns/LMX_Fn_Receivers/src/generic_combinators.lmx) |
| `record(value)` | Ordinary library call accepting one whole value and returning its typed record pointer; an operator form requires explicit registration | [generic_functions.lmx](patterns/LMX_Fn_Receivers/src/generic_functions.lmx) |

### Universal sequences

| Function / operand | Contract | LMX source |
| --- | --- | --- |
| `map(items transform)` | universal sequence, ordinary callback admission/defaults, result reference vector | [collections.lmx](patterns/LMX_Fn_Receivers/src/collections.lmx) |
| `mapMany(sources transform)` | One argument per source in group order, up to the shortest length. An empty group raises `FxArity`. An empty source yields an empty result. | [collections.lmx](patterns/LMX_Fn_Receivers/src/collections.lmx) |
| `filter(items accepts)` | universal sequence; stable storage-preserving selection and int predicate | [collections.lmx](patterns/LMX_Fn_Receivers/src/collections.lmx) |
| `foldl(items seed step)` | left fold over any accumulator/item/result records | [collections.lmx](patterns/LMX_Fn_Receivers/src/collections.lmx) |
| `zip(first second)` | pairs of typed records, min length | [collections.lmx](patterns/LMX_Fn_Receivers/src/collections.lmx) |
| `zipWith(first second combine)` | arbitrary binary callback types, result records | [collections.lmx](patterns/LMX_Fn_Receivers/src/collections.lmx) |
| `scanl(items seed step)` | seeded scan, n+1 records; accumulator type not hardwired | [collections.lmx](patterns/LMX_Fn_Receivers/src/collections.lmx) |
| `traverse(items next)` | Maybe of direct Structure record vector; stop at first absence | [collections.lmx](patterns/LMX_Fn_Receivers/src/collections.lmx) |
| `transpose(rows)` | rectangular Structure of row values; no fixed dimensions | [collections.lmx](patterns/LMX_Fn_Receivers/src/collections.lmx) |
| `groupBy(items, keyOf=0, sameKey=0)` | Whole current element is the default key; explicit projection runs once; shared equality and stable group/member order | [collections.lmx](patterns/LMX_Fn_Receivers/src/collections.lmx) |
| `range(start, stop, step=1)` / `range(start stop step profile)` | Half-open range; the exact integer default retains dense int output and checked extent. An explicit profile supplies output array type, direction, validation, stepping and order; every reached step must advance | [sequences.lmx](patterns/LMX_Fn_Receivers/src/sequences.lmx), [sequence_profiles.lmx](patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx) |
| `slice(source begin end)` | validated half-open selection preserving actual storage profile | [sequences.lmx](patterns/LMX_Fn_Receivers/src/sequences.lmx) |
| `reverse(source)` | new reverse container, reference targets retained | [sequences.lmx](patterns/LMX_Fn_Receivers/src/sequences.lmx) |
| `concat(parts)` | one-level concatenation; same dense T or ordinary reference array | [sequences.lmx](patterns/LMX_Fn_Receivers/src/sequences.lmx) |
| `compress(source mask)` | same-length int truth mask; stable profile-preserving selection | [sequences.lmx](patterns/LMX_Fn_Receivers/src/sequences.lmx) |
| `any(items accepts)` | ordered predicate calls, stop at first true | [sequences.lmx](patterns/LMX_Fn_Receivers/src/sequences.lmx) |
| `all(items accepts)` | ordered predicate calls, stop at first false | [sequences.lmx](patterns/LMX_Fn_Receivers/src/sequences.lmx) |
| `index(items accepts)` | Maybe of first int index, none when absent | [sequences.lmx](patterns/LMX_Fn_Receivers/src/sequences.lmx) |
| `count(items accepts)` | count accepted items in source order | [sequences.lmx](patterns/LMX_Fn_Receivers/src/sequences.lmx) |
| `replaceRange(target begin end values)` | preflight then overlap-safe replacement, same target descriptor | [sequences_mutation.lmx](patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx) |
| `splice(target begin end values)` | same replacement; return a fresh shallow snapshot of removed elements, preserving dense/reference profile | [sequences_mutation.lmx](patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx) |
| `append(target values)` | same target, source values fixed before writes | [sequences_mutation.lmx](patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx) |
| `insert(target position values)` | replaceRange at one position | [sequences_mutation.lmx](patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx) |
| `deleteAt(target begin end)` | replaceRange with no inserted values | [sequences_mutation.lmx](patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx) |

### Value containers and trampoline

| Function / operand | Contract | LMX source |
| --- | --- | --- |
| `bind(input next)` | Maybe of any typed record; next gets actual payload value | [containers.lmx](patterns/LMX_Fn_Receivers/src/containers.lmx) |
| `some(value)` | Maybe present with one whole value captured adaptively, including null; exact @FxMaybe result | [containers.lmx](patterns/LMX_Fn_Receivers/src/containers.lmx) |
| `none()` | Maybe absence, distinct from present empty/null value | [containers.lmx](patterns/LMX_Fn_Receivers/src/containers.lmx) |
| `ok(value)` | Result success capturing one whole typed value; exact @FxResult result | [containers.lmx](patterns/LMX_Fn_Receivers/src/containers.lmx) |
| `err(reason)` | Result failure capturing one whole typed reason; exact @FxResult result | [containers.lmx](patterns/LMX_Fn_Receivers/src/containers.lmx) |
| `bind(input next)` | typed Result success chain, failure kept | [containers.lmx](patterns/LMX_Fn_Receivers/src/containers.lmx) |
| `list(values)` | universal sequence input, shallow copied reference vector | [containers.lmx](patterns/LMX_Fn_Receivers/src/containers.lmx) |
| `bind(items next)` | universal sequence bind, no artificial list.items box | [containers.lmx](patterns/LMX_Fn_Receivers/src/containers.lmx) |
| `done(value)` | terminal Bounce with one adaptively captured whole result value | [containers.lmx](patterns/LMX_Fn_Receivers/src/containers.lmx) |
| `more(thunk)` | suspended nullary callable, arbitrary captures via partial | [containers.lmx](patterns/LMX_Fn_Receivers/src/containers.lmx) |
| `trampoline(current)` | iterate Bounce until done, never execute callable final result | [containers.lmx](patterns/LMX_Fn_Receivers/src/containers.lmx) |

### Patterns over typed sources

`arrayView(items)` selects finite typed Array units. `element(value)` matches
one whole value. `literal(value)` matches a block in the selected domain.
The existing text views remain explicit profiles over the same Pattern engine.
All comparisons reuse `FxValueSame` / `FxSequenceDifference`; fragments are
materialized as `matchedValue` / `captureValue` / `captureValues`.

| Function / operand | Contract | LMX source |
| --- | --- | --- |
| `literal(value)` | ordinary typed-source Pattern builder; shared profile/cursor contract | [primitives.lmx](patterns/LMX_Fn_Receivers/src/regex/primitives.lmx) |
| `oneOf(values)` | ordinary typed-source Pattern builder; shared profile/cursor contract | [primitives.lmx](patterns/LMX_Fn_Receivers/src/regex/primitives.lmx) |
| `noneOf(values)` | ordinary typed-source Pattern builder; shared profile/cursor contract | [primitives.lmx](patterns/LMX_Fn_Receivers/src/regex/primitives.lmx) |
| `within(first last)` | ordinary typed-source Pattern builder; shared profile/cursor contract | [primitives.lmx](patterns/LMX_Fn_Receivers/src/regex/primitives.lmx) |
| `satisfy(predicate)` | ordinary typed-source Pattern builder; shared profile/cursor contract | [primitives.lmx](patterns/LMX_Fn_Receivers/src/regex/primitives.lmx) |
| `boundaryOf(predicate)` | ordinary typed-source Pattern builder; shared profile/cursor contract | [primitives.lmx](patterns/LMX_Fn_Receivers/src/regex/primitives.lmx) |
| `sameAs(name)` | ordinary typed-source Pattern builder; shared profile/cursor contract | [primitives.lmx](patterns/LMX_Fn_Receivers/src/regex/primitives.lmx) |
| `then(patterns)` | ordinary typed-source Pattern builder; shared profile/cursor contract | [combinators.lmx](patterns/LMX_Fn_Receivers/src/regex/combinators.lmx) |
| `choice(patterns)` | ordinary typed-source Pattern builder; shared profile/cursor contract | [combinators.lmx](patterns/LMX_Fn_Receivers/src/regex/combinators.lmx) |
| `repeated(pattern, minimum=0, maximum=unbounded, order=extendFirst)` | ordinary typed-source Pattern builder; shared profile/cursor contract | [combinators.lmx](patterns/LMX_Fn_Receivers/src/regex/combinators.lmx) |
| `atomic(pattern)` | ordinary typed-source Pattern builder; shared profile/cursor contract | [combinators.lmx](patterns/LMX_Fn_Receivers/src/regex/combinators.lmx) |
| `capture(name pattern)` | ordinary typed-source Pattern builder; shared profile/cursor contract | [combinators.lmx](patterns/LMX_Fn_Receivers/src/regex/combinators.lmx) |
| `ahead(pattern)` | ordinary typed-source Pattern builder; shared profile/cursor contract | [combinators.lmx](patterns/LMX_Fn_Receivers/src/regex/combinators.lmx) |
| `notAhead(pattern)` | ordinary typed-source Pattern builder; shared profile/cursor contract | [combinators.lmx](patterns/LMX_Fn_Receivers/src/regex/combinators.lmx) |
| `behind(pattern)` | ordinary typed-source Pattern builder; shared profile/cursor contract | [combinators.lmx](patterns/LMX_Fn_Receivers/src/regex/combinators.lmx) |
| `notBehind(pattern)` | ordinary typed-source Pattern builder; shared profile/cursor contract | [combinators.lmx](patterns/LMX_Fn_Receivers/src/regex/combinators.lmx) |
| `utf8Text(source)` | ordinary text-pattern text_profile; see REGEX_IMPLEMENTATION.md | [text.lmx](patterns/LMX_Fn_Receivers/src/regex/text.lmx) |
| `byteText(source)` | ordinary text-pattern text_profile; see REGEX_IMPLEMENTATION.md | [text.lmx](patterns/LMX_Fn_Receivers/src/regex/text.lmx) |
| `matchAt(source pattern position)` | ordinary typed-source Pattern receiver; source-profile result | [operations.lmx](patterns/LMX_Fn_Receivers/src/regex/operations.lmx) |
| `wholeMatch(source pattern)` | ordinary typed-source Pattern receiver; source-profile result | [operations.lmx](patterns/LMX_Fn_Receivers/src/regex/operations.lmx) |
| `find(source pattern)` | ordinary typed-source Pattern receiver; source-profile result | [operations.lmx](patterns/LMX_Fn_Receivers/src/regex/operations.lmx) |
| `eachMatch(source pattern)` | ordinary typed-source Pattern receiver; source-profile result | [operations.lmx](patterns/LMX_Fn_Receivers/src/regex/operations.lmx) |
| `contains(source pattern)` | ordinary typed-source Pattern receiver; source-profile result | [operations.lmx](patterns/LMX_Fn_Receivers/src/regex/operations.lmx) |
| `hasPrefix(source pattern)` | ordinary typed-source Pattern receiver; source-profile result | [operations.lmx](patterns/LMX_Fn_Receivers/src/regex/operations.lmx) |
| `hasSuffix(source pattern)` | ordinary typed-source Pattern receiver; source-profile result | [operations.lmx](patterns/LMX_Fn_Receivers/src/regex/operations.lmx) |
| `matches(source pattern)` | ordinary typed-source Pattern receiver; source-profile result | [operations.lmx](patterns/LMX_Fn_Receivers/src/regex/operations.lmx) |
| `matchedSpan(result)` | ordinary typed-source Pattern receiver; source-profile result | [operations.lmx](patterns/LMX_Fn_Receivers/src/regex/operations.lmx) |
| `matchedValue(result)` | ordinary typed-source Pattern receiver; source-profile result | [operations.lmx](patterns/LMX_Fn_Receivers/src/regex/operations.lmx) |
| `captureSpans(result name)` | ordinary typed-source Pattern receiver; source-profile result | [operations.lmx](patterns/LMX_Fn_Receivers/src/regex/operations.lmx) |
| `lastCapture(result name)` | ordinary typed-source Pattern receiver; source-profile result | [operations.lmx](patterns/LMX_Fn_Receivers/src/regex/operations.lmx) |
| `captureValue(result name)` | ordinary typed-source Pattern receiver; source-profile result | [operations.lmx](patterns/LMX_Fn_Receivers/src/regex/operations.lmx) |
| `captureValues(result name)` | ordinary typed-source Pattern receiver; source-profile result | [operations.lmx](patterns/LMX_Fn_Receivers/src/regex/operations.lmx) |
| `replaceFirst(source pattern replacement)` | ordinary typed-source Pattern receiver; source-profile result | [operations.lmx](patterns/LMX_Fn_Receivers/src/regex/operations.lmx) |
| `replace(source pattern replacement)` | ordinary typed-source Pattern receiver; source-profile result | [operations.lmx](patterns/LMX_Fn_Receivers/src/regex/operations.lmx) |
| `split(source pattern)` | ordinary typed-source Pattern receiver; source-profile result | [operations.lmx](patterns/LMX_Fn_Receivers/src/regex/operations.lmx) |
| `then(left right)` | ordinary Pattern operand with common left/right ABI | [operands.lmx](patterns/LMX_Fn_Receivers/src/regex/operands.lmx) |
| `times(left right)` | ordinary Pattern operand with common left/right ABI | [operands.lmx](patterns/LMX_Fn_Receivers/src/regex/operands.lmx) |
| `atLeast(left right)` | ordinary Pattern operand with common left/right ABI | [operands.lmx](patterns/LMX_Fn_Receivers/src/regex/operands.lmx) |
| `atMost(left right)` | ordinary Pattern operand with common left/right ABI | [operands.lmx](patterns/LMX_Fn_Receivers/src/regex/operands.lmx) |
| `optional(left)` | Pattern operation requiring only a left operand | [operands.lmx](patterns/LMX_Fn_Receivers/src/regex/operands.lmx) |

### Selection, predicates, equality and Message retry

| Function / operand | Contract | LMX source |
| --- | --- | --- |
| `findFirst(items accepts)` | first accepted typed element as some(record), none for absence; ordered short-circuit over dense Arrays and Structures | [coreComparisonGroups.lmx](patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx) |
| `allOf(predicates, contract=0)` | arbitrary finite predicate composition with a shared ordered signature, preserved input places and short-circuit; empty set requires an explicit contract | [coreComparisonGroups.lmx](patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx) |
| `equalFields(first, second, same=0)` | Ordered length/element equality through one range comparator; default recursion covers finite acyclic sequences; explicit comparator receives whole elements | [coreComparisonGroups.lmx](patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx) |
| `retryPost(request retryOn attempts delay firstDelay maxDelay timeoutMs complete)` | Message-owned bounded retry with saturated backoff, transport timeout and policy cancellation; persistent terminal result and late-reply draining | [coreComparisonGroups.lmx](patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx) |

### Declared-form iteration and ordered ranges

| Function / operand | Contract | LMX source |
| --- | --- | --- |
| `between(left right)` | prepared operand for inclusive ordered bounds; one right group containing exactly two bound values, ordinary actual comparison types and an explicitly registered user-operator form | [coreComparisonExamples.lmx](patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx) |
| `iterateUntilStop(iteration body)` | execute accepted declaration DATA and associated body in their receiving activation; source Stop terminates, other declared exits retain name/payload in FxCallFailure; requires AE01 | [coreComparisonExamples.lmx](patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx) |

### Stable ordering and distinct values

| Function / operand | Contract | LMX source |
| --- | --- | --- |
| `sort(items compare)` | stable nonmutating generic merge sort; three-way int comparator; fresh outer array preserving source profile and element identity; empty/singleton supported; callback failure does not modify input | [corePerlExamples.lmx](patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx) |
| `equals(first, second, projection=0, same=0)` | Optional projection of both whole values followed by the shared default or explicit equality; no text conversion, case folding or hidden recursive object comparison | [coreGenericOperations.lmx](patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx) |
| `unique(items, same=0)` | Stable first representatives, optional shared equality, fresh source-profile outer array, exact element/reference identity; errors propagate | [corePerlExamples.lmx](patterns/LMX_Fn_Receivers/src/corePerlExamples.lmx) |

### Finite sequence and set conveniences

| Function / operand | Contract | LMX source |
| --- | --- | --- |
| `take(items count)` | Fresh prefix; count is clamped to 0..length. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `drop(items count)` | Fresh suffix after a clamped count. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `splitAt(items count)` | Both slices use one clamped cut; source remains unchanged. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `takeWhile(items accepts)` | Longest true prefix; predicate runs once per visited item, including first rejection. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `dropWhile(items accepts)` | Suffix begins with first rejected item; no later predicates are evaluated. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `span(items accepts)` | One prefix scan supplies both parts, without reevaluating an effectful predicate. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `partition(items accepts)` | Stable two-way partition with exactly one predicate call per item. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `enumerate(items, start=0)` | Indices are admitted to the current int type from exact arithmetic; no wrapping index is accepted. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `windows(items, width=2, step=1, partial=0)` | Positive width/step; full windows by default. partial permits one last nonempty short window. No suffix after a window reaches the end. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `chunks(items, size, strict=0)` | Nonoverlapping chunks, final short chunk permitted unless strict; invalid size fails before iteration. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `intersperse(items separatorRecord)` | Insert an admitted separator between items; empty and singleton inputs do not admit an unused separator. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `join(parts separator)`; text: `join(parts, separator="")` | Separate sequence parts and concatenate using one generic algorithm; empty parts returns a fresh empty sequence of separator profile. The text publication supplies only the empty-text default and exact `[]char` result | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), [sequence_profiles.lmx](patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx) |
| `unzip(pairs)` | Reverse the existing zip FxPair protocol; empty input returns two fresh empty record Arrays. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `foldr(items seedRecord step)` | Strict finite right fold; step(item,accumulator), right-to-left callback order. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `scanr(items seedRecord step)` | Right scan includes the seed at the final position; right-to-left callbacks. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `filterMap(items transform)` | Map to Maybe and keep present values, preserving zero/empty/reference values. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `mapWhile(items transform)` | Map to Maybe; stop at first none, without calling later items. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `findMap(items transform)` | Return the first present callback result; return none when all are absent. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `mapAccumL(items seedRecord step)` | step(state,item) returns FxPair(next state,output); callbacks left-to-right. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `mapAccumR(items seedRecord step)` | Same stateful transform, callbacks right-to-left, outputs at original positions. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `groupAdjacent(items keyOf sameKey)` | Consecutive equal-key runs; keyOf once per item and sameKey once per adjacent pair. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `replicate(valueRecord count)` | Finite copies of one ready value record; negative count gives empty; reference values retain one target. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `cycle(items, count, rejectNegative=0)` | One generic finite repetition algorithm; nonpositive count gives empty, or negative count raises SequenceSize when rejectNegative is selected. Preflight result size; text publication preserves the exact `[]char` result | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx), [sequence_profiles.lmx](patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx) |
| `starmap(rows operation)` | Each ready row becomes one actual vector; one typed callback result per row. No source graph field is executed while reading it. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `zipLongest(first second fillRecord)` | Two sequences padded to the longer length with the explicit complete fill value record. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `collect(next, limit=-1)` | Nullary producer through the existing call bridge until its Stop(), or finite limit; other declared failures retain their name and payload inside FxCallFailure. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `includes(items, valueRecord, same=0)` | Ordered short-circuit membership with shared default or explicit typed equality; no conflict with regex contains. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `adjoin(items, valueRecord, same=0)` | Return original source if already present; otherwise return a fresh same-profile Array with the new value prepended. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `union(first, second, same=0)` | Unique first occurrences from first then second; pure equivalence relation required. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `intersection(first, second, same=0)` | Unique first-source values present in second, preserving first-source order. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `difference(first, second, same=0)` | Unique first-source values absent from second; set difference, not Haskell list multiset subtraction. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `symmetricDifference(first, second, same=0)` | First-only values then second-only values, each once; use existing difference and concat. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |
| `isSubset(first, second, same=0)` | Every equivalence class from first appears in second; multiplicity is ignored. | [coreStandardFunctional.lmx](patterns/LMX_Fn_Receivers/src/coreStandardFunctional.lmx) |

### Optional values, results and physical field lookup

| Function / operand | Contract | LMX source |
| --- | --- | --- |
| `mapOption(input transform)` | Map one present payload to a new Maybe; absent input skips transform; Some(null) stays present. | [coreStandardObjects.lmx](patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx) |
| `filterOption(input accepts)` | Retain the same present container when an int predicate accepts its payload; absent or rejected input yields absence. | [coreStandardObjects.lmx](patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx) |
| `orElse(input fallback)` | Return the existing payload record or an already evaluated fallback record; result is not a Maybe. | [coreStandardObjects.lmx](patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx) |
| `orElseGet(input fallback)` | Return the payload record; invoke a nullary fallback only when absent. | [coreStandardObjects.lmx](patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx) |
| `orElseOption(input fallback)` | Return the original present Maybe, or call the nullary fallback once and return its Maybe unchanged. | [coreStandardObjects.lmx](patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx) |
| `foldOption(input whenEmpty whenPresent)` | Invoke exactly one branch, a nullary absent branch or unary payload branch; return its typed result record. | [coreStandardObjects.lmx](patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx) |
| `flattenOption(input)` | Flatten one Maybe-of-Maybe level, retaining the nested container identity; absent outer input skips payload access. | [coreStandardObjects.lmx](patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx) |
| `mapResult(input transform)` | Map only success payload into a fresh ok result; retain the existing error container without invoking transform. | [coreStandardObjects.lmx](patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx) |
| `mapErr(input transform)` | Map only error payload into a fresh err result; retain the existing success container without invoking transform. | [coreStandardObjects.lmx](patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx) |
| `orElseResult(input fallback)` | Invoke one error-to-Result continuation only on err; return its Result without nesting; success identity retained. | [coreStandardObjects.lmx](patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx) |
| `foldResult(input onError onSuccess)` | Invoke exactly one unary branch with the corresponding typed payload; return its result record. | [coreStandardObjects.lmx](patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx) |
| `attempt(operation, args=())` | Invoke through existing FxTry; return ok(result record) or err(typed reference record to full original FxOutcome); kernel/admission failures propagate. | [coreStandardObjects.lmx](patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx) |
| `tap(value action)` | Call one effect with the actual typed payload and return the exact original value record; no deep copying or swallowing failure. | [coreStandardObjects.lmx](patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx) |
| `findField(source label occurrence)` | Maybe of the selected physical field record; required zero-based occurrence counts equal ready names only; no payload evaluation. | [coreStandardObjects.lmx](patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx) |
| `hasField(source label occurrence)` | Whether that physical named occurrence exists; named uninitialized payloads count as present; no payload evaluation. | [coreStandardObjects.lmx](patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx) |
| `getField(source label occurrence)` | Return the existing selected field record; missing or negative occurrence raises FxIndex; no payload evaluation. | [coreStandardObjects.lmx](patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx) |

### Association lists, properties and operand adaptation

| Function / operand | Contract | LMX source |
| --- | --- | --- |
| `assoc(rows, key, same=0, keyIndex=0)` | First matching row as Maybe; keyIndex=1 covers reverse association with the same search; empty rows skipped. | [coreStandardLisp.lmx](patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx) |
| `pairlis(keys, values, tail=())` | Fresh forward-ordered key/value rows then shallow tail rows; equal lengths required. | [coreStandardLisp.lmx](patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx) |
| `getProperty(properties, key, same=0)` | Maybe of the first matching flat property value; present zero/null differs from absent. | [coreStandardLisp.lmx](patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx) |
| `setProperty(properties, key, value, same=0)` | Update first matching value, otherwise append a key/value pair; return same target Array. | [coreStandardLisp.lmx](patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx) |
| `removeProperty(properties, key, same=0)` | Remove first matching key/value pair; return int 1 if found, otherwise 0. | [coreStandardLisp.lmx](patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx) |
| `getProperties(properties, indicators, same=0)` | First property whose key matches any indicator; Maybe of key/value/index; Array index is explicit, not a Lisp cons tail. | [coreStandardLisp.lmx](patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx) |
| `asOperand(operation template)` | Register a suitable ordinary method directly, or use the shared adapter when side repacking or explicit depth transport is required; retain source result and failures. Template describes prefix/suffix/binary sides. | [coreStandardLisp.lmx](patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx) |
| `mismatch(first, second, same=0)` | Maybe of first differing index, or shared-prefix length when only lengths differ; no difference yields none. | [coreStandardLisp.lmx](patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx) |
| `searchSequence(items, pattern, same=0, start=0)` | Maybe of first full subsequence start at or after start; empty pattern matches start; shared default or explicit equality. | [coreStandardLisp.lmx](patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx) |
| `substitute(items, oldValue, newValue, same=0)` | Fresh same-profile Array, replacing every equivalent element; source unchanged and referenced targets shared. | [coreStandardLisp.lmx](patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx) |

### Sequence processing and explicit encoding profiles

| Function / operand | Contract | LMX source |
| --- | --- | --- |
| `indexOf(text, part, start=0, same=0)` | First subsequence index at or after clamped start under shared default or explicit equality; -1 absent. Empty part matches the chosen valid boundary. The parameter name text does not restrict the source sequence profile | [coreStandardText.lmx](patterns/LMX_Fn_Receivers/src/coreStandardText.lmx) |
| `lastIndexOf(text, part, start=length(text), same=0)` | Last subsequence index at or before clamped start under the same equality; overlapping candidates are tested, -1 absent | [coreStandardText.lmx](patterns/LMX_Fn_Receivers/src/coreStandardText.lmx) |
| `compare(first, second, order=0)` | Lexicographic sequence comparison under an explicit element-order profile; text retains unsigned-octet order -1/0/1 | [coreStandardText.lmx](patterns/LMX_Fn_Receivers/src/coreStandardText.lmx) |
| `trim(text, chars, predicate=0, same=0)` | Fresh source-profile slice after removing accepted boundary elements on both sides; an explicit predicate or membership equality supplies acceptance. Text publication defaults chars to the six ASCII whitespace characters `" \t\r\n\v\f"` | [coreStandardText.lmx](patterns/LMX_Fn_Receivers/src/coreStandardText.lmx), [sequence_profiles.lmx](patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx) |
| `trimStart(text, chars, predicate=0, same=0)` | The same shared trim algorithm at the start only; text publication supplies the same whitespace default | [coreStandardText.lmx](patterns/LMX_Fn_Receivers/src/coreStandardText.lmx), [sequence_profiles.lmx](patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx) |
| `trimEnd(text, chars, predicate=0, same=0)` | The same shared trim algorithm at the end only; text publication supplies the same whitespace default | [coreStandardText.lmx](patterns/LMX_Fn_Receivers/src/coreStandardText.lmx), [sequence_profiles.lmx](patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx) |
| `padLeft(text width fill)` | Fresh source-profile sequence of at least width units; repeat then truncate fill at the left, preserve original units when already long enough. Text publication defaults fill to `" "` | [coreStandardText.lmx](patterns/LMX_Fn_Receivers/src/coreStandardText.lmx), [sequence_profiles.lmx](patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx) |
| `padRight(text width fill)` | The same shared padding algorithm with padding on the right; text publication supplies the same fill default | [coreStandardText.lmx](patterns/LMX_Fn_Receivers/src/coreStandardText.lmx), [sequence_profiles.lmx](patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx) |
| `translate(text, from, to, same=0)` | Simultaneous element substitution under shared default or explicit equality; equal-size mappings, first duplicate source entry wins, unknown elements retained, fresh source-profile result | [coreStandardText.lmx](patterns/LMX_Fn_Receivers/src/coreStandardText.lmx) |
| `format(value, base=10)` / `format(value, profile, arguments=())` | Exact integer encoding keeps signed bigint, radix 2..36 and lowercase digits; an explicit generic callback profile consumes the actual value and additional arguments, preserving its selected result type | [coreStandardText.lmx](patterns/LMX_Fn_Receivers/src/coreStandardText.lmx), [sequence_profiles.lmx](patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx) |
| `parse(text, base=10)` / `parse(source, profile, arguments=())` | Exact integer parsing keeps strict whole-input signed bigint, radix 2..36, sign/digit and error rules; an explicit generic callback profile consumes the actual source and additional arguments, preserving its selected result type | [coreStandardText.lmx](patterns/LMX_Fn_Receivers/src/coreStandardText.lmx), [sequence_profiles.lmx](patterns/LMX_Fn_Receivers/src/sequence_profiles.lmx) |
| `removePrefix(text, affix, same=0)` | Remove one matching leading subsequence under shared default or explicit equality; fresh source-profile slice either way | [coreStandardText.lmx](patterns/LMX_Fn_Receivers/src/coreStandardText.lmx) |
| `removeSuffix(text, affix, same=0)` | The same affix-removal algorithm at the end | [coreStandardText.lmx](patterns/LMX_Fn_Receivers/src/coreStandardText.lmx) |

### Numeric reductions, selection and exact integers

| Function / operand | Contract | LMX source |
| --- | --- | --- |
| `sum(items, initial=record(0))` | Shared left-to-right numeric fold; each item is read once and combined with the accumulated value by ordinary binary +; empty input returns the initial record. | [coreStandardNumeric.lmx](patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx) |
| `product(items, initial=record(1))` | Shared left-to-right numeric fold; each item is read once and combined with the accumulated value by ordinary binary *; empty input returns the initial record. | [coreStandardNumeric.lmx](patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx) |
| `minimum(items)` | First least ordered numeric value as its original typed record; empty input raises SequenceSize. | [coreStandardNumeric.lmx](patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx) |
| `maximum(items)` | First greatest ordered numeric value as its original typed record; empty input raises SequenceSize. | [coreStandardNumeric.lmx](patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx) |
| `argMin(items)` | Zero-based first index of the least ordered numeric value, using the same extremum loop. | [coreStandardNumeric.lmx](patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx) |
| `argMax(items)` | Zero-based first index of the greatest ordered numeric value, using the same extremum loop. | [coreStandardNumeric.lmx](patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx) |
| `extrema(items)` | Pair of original minimum and maximum records; delegates to the two existing extremum directions. | [coreStandardNumeric.lmx](patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx) |
| `min(first second)` | Choose the lesser of two typed ordered numeric value records; first identity wins ties. | [coreStandardNumeric.lmx](patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx) |
| `max(first second)` | Choose the greater of two typed ordered numeric value records; first identity wins ties. | [coreStandardNumeric.lmx](patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx) |
| `minMax(first second)` | Both original records in nondecreasing order; ties preserve input order and both identities. | [coreStandardNumeric.lmx](patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx) |
| `clamp(value lower upper)` | Closed ordered interval through shared min/max; reversed bounds raise NumericDomain. | [coreStandardNumeric.lmx](patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx) |
| `sign(value)` | Int -1/0/1 for ordered numeric values; no IEEE NaN or complex sign contract is claimed. | [coreStandardNumeric.lmx](patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx) |
| `gcd(first second)` | Exact nonnegative bigint Euclidean GCD, including gcd(0 0)=0. | [coreStandardNumeric.lmx](patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx) |
| `lcm(first second)` | Exact nonnegative bigint LCM through gcd; any zero input yields zero. | [coreStandardNumeric.lmx](patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx) |
| `divMod(dividend divisor)` | Exact bigint floor quotient and remainder with divisor sign; zero divisor raises NumericDomain. | [coreStandardNumeric.lmx](patterns/LMX_Fn_Receivers/src/coreStandardNumeric.lmx) |

### Array fill and partition boundary search

| Function / operand | Contract | One implementation |
| --- | --- | --- |
| `fill(target valueRecord)` | Overwrite an existing Array, keeping its descriptor, length and element profile. Ordinary admission applies to every reached write; an empty Array performs none. Reference values retain their target. | [`FxArrayFill\fill`](patterns/LMX_Fn_Receivers/src/fill.lmx) |
| `lowerBound(items needleRecord less)` | First index where `less(element, needle)` is false, or the input length. The finite input must have a stable true prefix and false suffix. Generic elements and search values; no equality call, input mutation or callback on empty input. | [`FxLowerBound\lowerBound`](patterns/LMX_Fn_Receivers/src/lowerBound.lmx) |
| `last(items count)` | Last min(count, length) Array elements in original order, preserving profile and references; negative count raises SequenceSize. Whole Array semantics; no implicit Unicode decoding. | [`FxSeqLast\last`](patterns/LMX_Fn_Receivers/src/last.lmx) |

The operand forms `target fill valueRecord` and `items lowerBound (needleRecord less)` share those bodies. A directly suitable method needs only registration; repacking the two values of the right group uses the common adapter.
Their complete contracts, provenance and failure boundaries are recorded in
[the algorithm operations note](patterns/LMX_Fn_Receivers/ALGORITHM_OPERATIONS.md).
No new provider hook, type specialization or execution model is introduced.


### Array, indexed and whole-operation profiles

[The integrated tensor contract](TENSOR_EXPRESSIONS.md) defines one shared
implementation for each receiver/operand profile. The LMX bodies in
[array_expression_ops.lmx](patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx)
use common Map, indexed reduction and snapshot/write mechanisms.

| Form | Contract | Shared implementation |
| --- | --- | --- |
| `a * b + e` | Ordinary pointwise arithmetic at maximum depth | FxArrayElementwise / FxArrayDepth |
| `a [*] b` | Matrix/vector whole product | Auto-axis plan then FxArrayIndexed |
| `a [op rules] b` | Declared indexed kernel and independent reducer | FxArrayIndexed |
| `a .(N)op b` | N leading axes; 0 means maximum; no automatic second Map at the leaf | Common depth context and base handler |
| `target := values` | Ordinary pointwise assignment; snapshot RHS and admission before stores | FxArrayAssignPrepared |
| `target[:] .: values` | Slice broadcast assignment; right-aligned equal/1 RHS axes | Broadcast plan plus same snapshot/write body |
| `fuse(expression)` | RAW Scalar/Map with fresh result; unsupported plans diagnose | FxFusePrepared |
| `condition ? yes : no` | Selected RAW branch only | Existing conditional evaluator |
| `source[start:stop:step]` | Signed slice normalization and selected places/value result | Existing slice profile |

The common depth transport accepts a signed integer and preserves absence. A custom method may interpret it as another setting and need no Map. Zero-as-maximum, nonnegative depth and the d<=Array-rank check belong to the selected standard Array traversal profile; they are not universal syntax or transport restrictions.

User operators are explicitly registered in `sys.operators`. Registration describes a prefix, suffix or two-sided form and, for a unary form, the attachment side. A unary operator adjoins its operand; a two-sided operator is separated by spaces. The translator reads these registered descriptions. User operators have the highest expression-precedence class. DATA field names do not determine registration, and an `operatorPriority` marker is not used. Each side consumes at most one occurrence; an Array or group may occupy that occurrence. The same ordinary method can be called directly.

A storage record in `sys.operators` contains `operation :@`, the ordinary method’s address, and `template :lmx`, a reference to its form Structure. Template fields `left :int` and `right :int` describe the sides: 0/1 is prefix, 1/0 suffix, and 1/1 two-sided; 0/0 is not an operator. One method may have several registrations. Automatic type and depth arguments are not operand sides. The translator obtains registration addresses before execution; native L2 does not look them up by string names.

Determine the common operation type by the ordinary rules, including contextual literal types, and supply its descriptor to the method’s type input. This automatic type argument also applies to an ordinary generic call. Supply each present operand in its own position; on every operator use reset a missing declared side to `nil` and mark it unsupplied. A written numeric zero is supplied. Pass `depth := val` last only when depth is explicit, evaluating it once in its source context. Conversion, admission and consumption follow ordinary calls. DATA `required` checks supply before entry; CODE `required` checks the current invocation when reached. There is no `isArgument` operation.

The [bracket contract](BRACKET_SUBPARSER.en.md) describes how semantic analysis at compilation or interpretation resolves a square structure that the one main parser has read; TYPE prefixes are analysed by the builder pass `sys.fromLmx`.

## Publication and related implementations

Call and operand forms refer to the same explicitly selected method. Same-named structures are selected by index or qualification. Pattern adapters preserve whole source units and the encoding and coordinate rules of their profile. Numeric and range methods preserve their declared order, exact division, advancement, and overflow behavior.

The adapter implementations use the ordinary graph, DATA ownership, argument preparation, and ordinary call dispatch within each Thread. Their kernel interfaces are described in the [adapter requirements](patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md). The catalogue preserves public names, registered operand forms and declared failures; `replaceRange`, `splice`, and text `replace` have distinct contracts.

Package checks are described in the [acceptance cases](patterns/LMX_Fn_Receivers/tests/ACCEPTANCE.md). Catalogue maintenance uses `python3 patterns/LMX_Fn_Receivers/tools/rebuild_catalog.py`, followed by `python3 patterns/LMX_Fn_Receivers/tools/rebuild_core_inventory.py`, so exports, this inventory, and examples share the same names.

[Расширенная подборка: 28 коротких примеров с `->`](ARROW_EXAMPLES.md) показывает нульарные профили, массивы, ссылки, входные callable и callable-результаты, а также границы групп.


### Operator registration data

The ordinary library helper `FxRegisterOperator\register(operation template)` appends a record to `sys.operators` and returns the same method address. `FxOperatorRegistration` has fields `operation :@` and `template :lmx`; the form Structures `FxOperatorTemplates\prefix`, `FxOperatorTemplates\suffix` and `FxOperatorTemplates\binary` contain `left :int` / `right :int` values 0/1, 1/0 and 1/1. These library names are not reserved syntax. A zero/zero form is not an operator. A method may be registered in several forms, and automatic type/depth arguments do not count as sides. [Source](patterns/LMX_Fn_Receivers/src/operator_registration.lmx) · [Registration contract](patterns/LMX_Fn_Receivers/OPERATOR_REGISTRATION_MIGRATION.md).
