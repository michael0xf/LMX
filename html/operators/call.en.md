# Calls and method composition

[All operator groups](../operators.en.md)

Group: `call`.

Start with an [ordinary call](#base-call-forms). When one method prepares a call to another, choose an operation by what it does with the arguments. `partial` fixes some inputs in advance, `apply` passes a prepared set, and `compose` feeds the result of one method into the next.

## Standard methods

### Values and continuations

| Method | Form | Action |
| --- | --- | --- |
| `call.done` | `done(value)` | Create a terminal Bounce result. |
| `call.more` | `more(thunk)` | Retain the next deferred Bounce call. |
| `call.trampoline` | `trampoline(current)` | Run Bounce continuations until a terminal result is reached. |

### Bounds and iteration control

| Method | Form | Action |
| --- | --- | --- |
| `call.between` | `between(left, right)` | Check inclusive lower and upper bounds for a value. |
| `call.iterateUntilStop` | `iterateUntilStop(iteration, body)` | Execute iteration-declaration DATA and its associated body until the source signals Stop. |

### Search, comparison and retry

| Method | Form | Action |
| --- | --- | --- |
| `call.allOf` | `allOf(predicates, contract)` | Combine predicates sharing a signature and test until the first false result. Defaults: `contract` — `0`. |

### Comparison, pipelines and retries

| Method | Form | Action |
| --- | --- | --- |
| `call.equals` | `equals(first, second, projection, same)` | Project each value once and compare the results through shared equality. Defaults: `projection` — `0`, `same` — `0`. |
| `call.pipe` | `pipe(value, stages)` | Pass a value through stages in order, preserving the final result's exact type. |
| `call.retry` | `retry(operation, retryOn, limit, delay, arguments)` | Retry a call under a result predicate, attempt limit and specified delay. Defaults: `delay` — `0`, `arguments` — `()`. |

### Value and field processing

| Method | Form | Action |
| --- | --- | --- |
| `call.tap` | `tap(value, action)` | Perform an action on a value and return its original value record. |

### Signature descriptions

| Method | Form | Action |
| --- | --- | --- |
| `call.->` | `T0 -> (T1 R)` | Build a signature from input types followed by the result type. This example describes inputs of types `T0` and `T1` and a result of type `R`. |

### Call composition and contracts

| Method | Form | Action |
| --- | --- | --- |
| `call.adapter` | `adapter(operation, before, after, contract)` | Build an **adapter**, a callable that arranges a call to another target, with an explicit external contract and input/result processing. |
| `call.compose` | `compose(outer, inner)` | Build a method that passes the inner method's result to the outer method. |
| `call.contract` | `contract(operation, pre, post)` | Add a precondition and postcondition to an existing signature. |
| `call.fix` | `fix(operation)` | Bind self to the resulting method for recursive calls. |
| `call.guard` | `guard(operation, accepts)` | Check a precondition over arguments before invoking the method. |
| `call.identity` | `identity(arg)` | Return `arg` with its automatically supplied generic type `T`. For example, `identity(x)` returns `x`. |
| `call.memoize` | `memoize(operation, sameKey)` | Cache successful results by argument snapshots and the selected equality. Defaults: `sameKey` — `0`. |
| `call.overload` | `overload(candidates, accepts, contract)` | Select exactly one variant using explicit predicates and a shared external contract. |
| `call.permute` | `permute(operation, permutation)` | Reorder method inputs together with their types and actual values. |
| `call.predicate` | `predicate(operation)` | Normalize a method's Boolean result to int 0 or 1. |

### Argument preparation

| Method | Form | Action |
| --- | --- | --- |
| `call.curry` | `curry(operation)` | Split a call into successive single-argument stages with exact types. |
| `call.flip` | `flip(operation)` | Swap a method's first two inputs while retaining other positions and types. |
| `call.partial` | `partial(operation, prefix)` | Bind leading arguments and obtain a method with the remaining inputs. |
| `call.record` | `record(left)` | Obtain a pointer to the selected value's complete typed record. |
| `call.uncurry` | `uncurry(operation, contract, failures)` | Combine call stages under an explicit complete contract and failure list. |

### Calling with an argument vector

| Method | Form | Action |
| --- | --- | --- |
| `call.apply` | `apply(operation, args)` | Call a method with the supplied vector of actual arguments. |

### Deferred calls and resources

| Method | Form | Action |
| --- | --- | --- |
| `call.bracket` | `bracket(acquire, release, action, arguments)` | Acquire a resource, perform an action and release it through finally. Defaults: `arguments` — `()`. |
| `call.force` | `force(thunk)` | Invoke a deferred computation and obtain its typed result. |
| `call.lazy` | `lazy(operation)` | Build a nullary method that caches its first successful result. |
| `call.once` | `once(operation)` | Reuse the method's first successful result. |
| `call.recover` | `recover(operation, handler)` | Pass a named failure to a handler and obtain the original result type. |
| `call.repeat` | `repeat(operation, count, args)` | Perform the specified number of calls with supplied arguments and collect results. Defaults: `args` — `()`. |
| `call.retryCall` | `retryCall(operation, attempts, args)` | Retry a call on declared failure within the specified attempt limit. Defaults: `args` — `()`. |
| `call.runUntil` | `runUntil(step, finished, initial)` | Transform state repeatedly until the completion condition holds. |
| `call.trace` | `trace(operation, sink)` | Send call events to an observer while retaining argument and result types. |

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

The actual parent of a method supplies its DATA. Even with a common header each call gets its own input places. An omitted input can obtain a value from the active frame of the same lexical declaration. `required` checks explicit supply in this call.

```lmx
SumData:
    int: a b
    return: int

SumSignature :: @SumData
```

`SumSignature` describes two `int` inputs and an `int` result. The structural description `SumData` is supplied whole through `@SumData`.

[Signatures](../LMX_semantics.en.md#fn-signature) · [Calls](../LMX_semantics.en.md#structural-call)

<a id="operator-default"></a>
### Which multiplier does the method use?

`multiply` takes two inputs. The caller supplies `value`. The header of `Default` gives `factor` an initial value of 2. Compare the two calls.

```lmx
Default:
    value :int
    factor :int 2
    return: int
    multiply:
        return: value * factor

ScaleBy:
    return: int
    run:
        return: Default.multiply(7) + Default.multiply(factor := 0, value := 7)
```

- `Default.multiply(7)` omits the second argument. The result is 14.
- `Default.multiply(factor := 0, value := 7)` supplies an explicit zero. The result is 0. The inputs appear in reverse order, so [both have names](../LMX_semantics.en.md#named-actuals).

![The default factor doubles 7. An explicit factor of zero gives zero.](../figures/call-multiply.en.svg)

`ScaleBy.run()` returns 14. Python uses the form `kwarg=value` for [keyword arguments](https://docs.python.org/3/tutorial/controlflow.html#keyword-arguments). Here are the same two calculations.

```python
def multiply(value, factor=2):
    return value * factor

print(multiply(7) + multiply(factor=0, value=7))
```

What if we replace 2 with a function call? The [Python tutorial](https://docs.python.org/3/tutorial/controlflow.html#default-argument-values) says “The default value is evaluated only once.” That happens at function definition time. In LMX, a fresh local place runs a [stored initializer call](../LMX_semantics.en.md#selection-examples) when it needs the initial value. An explicit argument skips the computation.

A similar choice arises when reading [configuration](../reading/configuration.en.md#reading-content) with [a missing value or an explicit zero](maybe.en.md#operator-absence).

[All operator groups](../operators.en.md)
