# Calls and method composition

[All operator groups](../operators.en.md)

Group: `call`.

## Standard methods

### Values and continuations

| Method | Form | Action |
| --- | --- | --- |
| [`call\done`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L118) | `done(value)` | Create a terminal Bounce result. |
| [`call\more`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L127) | `more(thunk)` | Retain the next deferred Bounce call. |
| [`call\trampoline`](../../docs/spec/patterns/LMX_Fn_Receivers/src/containers.lmx#L139) | `trampoline(current)` | Run Bounce continuations until a terminal result is reached. |

### Bounds and iteration control

| Method | Form | Action |
| --- | --- | --- |
| [`call\between`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx#L10) | `between(left, right)` | Check inclusive lower and upper bounds for a value. |
| [`call\iterateUntilStop`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonExamples.lmx#L26) | `iterateUntilStop(iteration, body)` | Execute iteration-declaration DATA and its associated body until the source signals Stop. |

### Search, comparison and retry

| Method | Form | Action |
| --- | --- | --- |
| [`call\allOf`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx#L85) | `allOf(predicates, contract)` | Combine predicates sharing a signature and test until the first false result. Defaults: `contract` — `0`. |

### Comparison, pipelines and retries

| Method | Form | Action |
| --- | --- | --- |
| [`call\equals`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx#L23) | `equals(first, second, projection, same)` | Project each value once and compare the results through shared equality. Defaults: `projection` — `0`, `same` — `0`. |
| [`call\pipe`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx#L38) | `pipe(value, stages)` | Pass a value through stages in order, preserving the final result's exact type. |
| [`call\retry`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreGenericOperations.lmx#L101) | `retry(operation, retryOn, limit, delay, arguments)` | Retry a call under a result predicate, attempt limit and specified delay. Defaults: `delay` — `0`, `arguments` — `()`. |

### Value and field processing

| Method | Form | Action |
| --- | --- | --- |
| [`call\tap`](../../docs/spec/patterns/LMX_Fn_Receivers/src/coreStandardObjects.lmx#L176) | `tap(value, action)` | Perform an action on a value and return its original value record. |

### Signature descriptions

| Method | Form | Action |
| --- | --- | --- |
| [`call\->`](../../docs/spec/patterns/LMX_Fn_Receivers/src/fn_operand.lmx#L33) | `T0 -> (T1 R)` | Build a signature from input types followed by the result type. This example describes inputs of types `T0` and `T1` and a result of type `R`. |

### Call composition and contracts

| Method | Form | Action |
| --- | --- | --- |
| [`call\adapter`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx#L199) | `adapter(operation, before, after, contract)` | Build an adapter with an explicit external contract and input/result processing. |
| [`call\compose`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx#L24) | `compose(outer, inner)` | Build a method that passes the inner method's result to the outer method. |
| [`call\contract`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx#L276) | `contract(operation, pre, post)` | Add a precondition and postcondition to an existing signature. |
| [`call\fix`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx#L152) | `fix(operation)` | Bind self to the resulting method for recursive calls. |
| [`call\guard`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx#L297) | `guard(operation, accepts)` | Check a precondition over arguments before invoking the method. |
| [`call\identity`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx#L40) | `identity(typeToken)` | Build a T → T method that returns its supplied value. |
| [`call\memoize`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx#L120) | `memoize(operation, sameKey)` | Cache successful results by argument snapshots and the selected equality. Defaults: `sameKey` — `0`. |
| [`call\overload`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx#L335) | `overload(candidates, accepts, contract)` | Select exactly one variant using explicit predicates and a shared external contract. |
| [`call\permute`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx#L64) | `permute(operation, permutation)` | Reorder method inputs together with their types and actual values. |
| [`call\predicate`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_combinators.lmx#L230) | `predicate(operation)` | Normalize a method's Boolean result to int 0 or 1. |

### Argument preparation

| Method | Form | Action |
| --- | --- | --- |
| [`call\curry`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx#L346) | `curry(operation)` | Split a call into successive single-argument stages with exact types. |
| [`call\flip`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx#L355) | `flip(operation)` | Swap a method's first two inputs while retaining other positions and types. |
| [`call\partial`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx#L269) | `partial(operation, prefix)` | Bind leading arguments and obtain a method with the remaining inputs. |
| [`call\record`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx#L52) | `record(left)` | Obtain a pointer to the selected value's complete typed record. |
| [`call\uncurry`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_functions.lmx#L423) | `uncurry(operation, contract, failures)` | Combine call stages under an explicit complete contract and failure list. |

### Calling with an argument vector

| Method | Form | Action |
| --- | --- | --- |
| [`call\apply`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_runtime.lmx#L66) | `apply(operation, args)` | Call a method with the supplied vector of actual arguments. |

### Deferred calls and resources

| Method | Form | Action |
| --- | --- | --- |
| [`call\bracket`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx#L152) | `bracket(acquire, release, action, arguments)` | Acquire a resource, perform an action and release it through finally. Defaults: `arguments` — `()`. |
| [`call\force`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx#L64) | `force(thunk)` | Invoke a deferred computation and obtain its typed result. |
| [`call\lazy`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx#L54) | `lazy(operation)` | Build a nullary method that caches its first successful result. |
| [`call\once`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx#L41) | `once(operation)` | Reuse the method's first successful result. |
| [`call\recover`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx#L194) | `recover(operation, handler)` | Pass a named failure to a handler and obtain the original result type. |
| [`call\repeat`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx#L73) | `repeat(operation, count, args)` | Perform the specified number of calls with supplied arguments and collect results. Defaults: `args` — `()`. |
| [`call\retryCall`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx#L113) | `retryCall(operation, attempts, args)` | Retry a call on declared failure within the specified attempt limit. Defaults: `args` — `()`. |
| [`call\runUntil`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx#L93) | `runUntil(step, finished, initial)` | Transform state repeatedly until the completion condition holds. |
| [`call\trace`](../../docs/spec/patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx#L256) | `trace(operation, sink)` | Send call events to an observer while retaining argument and result types. |

[Complete method contracts](../../docs/core_catalog/core/inventory.lmx)

<a id="base-call-forms"></a>
## Signatures and calls

| Form | Action |
| --- | --- |
| `Name :: description` | Create a named positional signature from one description of inputs and result. |
| `A -> (... R)` | Construct a signature description from input types followed by the result type. |
| `method(args)`, `method: args` | Call a method with the supplied arguments when consumed as CODE. |
| `call(@Code)` | Call the specified body without explicit arguments. |
| `call(@Arguments @Code)` | Call the specified body with arguments from the supplied container. |
| `return: T` in DATA | Describe the result type of a child method. |
| `return: value` in CODE | Finish the current call with a result; bare `return` finishes without a value. |

A method's DATA is its actual parent.

```lmx
SumData:
    int: a
    int: b
    return: int

SumSignature :: @SumData
```

`SumSignature` describes two `int` inputs and an `int` result. The structural description `SumData` is supplied whole through `@SumData`.

[Signatures](../LMX_semantics.en.md#fn-signature) · [Calls](../LMX_semantics.en.md#structural-call)

[All operator groups](../operators.en.md)
