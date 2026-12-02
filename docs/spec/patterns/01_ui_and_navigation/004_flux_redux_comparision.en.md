# 004. Flux / Redux

Actions pass through a single store and a pure reducer.

## Shared scenario

Starting from state 0, process actions +2 and +3; retain the old value after the first step.

**Expected observation:** Saved value 2, current value 5, demo = 25.

**Comparison scope:** The scenario's core. Integers do not demonstrate the cost of immutable trees. Middleware, subscribers, persistence, and time-travel UI are outside the comparison.

## LMX

```lmx
Reducer:
    int: state
    int: delta
    return: int
    reduce:
        return: state + delta

Store:
    int: state 0
    int: delta
    dispatch:
        node\state := Reducer\reduce(node\state; delta)

Demo:
    return: int
    run:
        Store\state := 0
        Store\dispatch(delta := 2)
        int: previous Store\state
        Store\dispatch(delta := 3)
        return: previous * 10 + Store\state
```

Call Demo\run(). The reducer is pure in this example; only the store's reference/value changes. The state is a scalar, so ordinary copying retains the old value.

[Separate listing](examples/lmx/004_flux_redux.lm3)

## TypeScript

```typescript
type Action = {type: "add"; delta: number};
function reduce(state: number, action: Action) { return state + action.delta; }
class Store {
    private state = 0;
    dispatch(action: Action) { this.state = reduce(this.state, action); }
    getState() { return this.state; }
}
function demo() {
    const store = new Store();
    store.dispatch({type: "add", delta: 2});
    const previous = store.getState();
    store.dispatch({type: "add", delta: 3});
    return previous * 10 + store.getState();
}
```

External call demo(); DOM and an HTTP server are outside the core.

[Separate listing](examples/typescript/004_flux_redux.ts)

## C#

```csharp
static class Example {
    readonly record struct Add(int Delta);
    static int Reduce(int state, Add action) => state + action.Delta;
    sealed class Store {
        public int State { get; private set; }
        public void Dispatch(Add action) { State = Reduce(State, action); }
    }
    public static int Demo() {
        var store = new Store();
        store.Dispatch(new Add(2)); int previous = store.State;
        store.Dispatch(new Add(3));
        return previous * 10 + store.State;
    }
}
```

External call Example.Demo(); a graphical toolkit and web host are outside the core.

[Separate listing](examples/csharp/004_flux_redux.cs)

## LMX walkthrough

Call Demo\run(). The reducer is pure in this example; only the store's reference/value changes. The state is a scalar, so ordinary copying retains the old value.

## Comparison

TypeScript uses an action object, C# a value record, and LMX a structural call with named delta. This is a unidirectional flow without a mandatory Redux library.

### Small notation variants

Positional arguments can be written as named arguments, and a Boolean return can use if/return. Such local changes to notation and calls to already displayed leaf methods are not repeated as full listings.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 273 | 19 |
| TypeScript | 402 | 14 |
| C# | 366 | 14 |

The measurement includes all displayed code and comments; only whitespace is excluded. This is the listing size, rather than speed or full system size. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an LMX advantage: each method's possible outcomes are visible. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Actions pass through one store and a pure reducer.

**Scenario.** From state 0 dispatch +2 and +3, retaining the old value after the first step.

**Expected observation.** Retained value 2, current state 5, demo = 25.

**LMX.** Call Demo\run(). The reducer is pure in this example; only the store changes. Scalar state retains its previous value by ordinary value copying.

**Comparison.** TypeScript uses an action object, C# a value record, and LMX a structural call with named delta. This is unidirectional flow without a mandatory Redux dependency.

**Scope and limitations.** Integers do not demonstrate immutable-tree costs. Middleware, subscriptions, persistence, and time-travel UI are outside the comparison.

### Dependencies and execution boundaries

- **LMX:** Call Demo\run(). The reducer is pure in this example; only the store changes. Scalar state retains its previous value by ordinary value copying.
- **TypeScript:** Call demo(); the DOM and HTTP server are outside the core.
- **C#:** Call Example.Demo(); a GUI toolkit and web host are outside the core.

## Sources

- [Redux — Three Principles](https://redux.js.org/understanding/thinking-in-redux/three-principles) — Store, actions, and pure state transformations.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Verification

The documentation archive contains no LMX runtime; execution is not claimed. Applicable separate checks of comparison-language implementations and sources are recorded in the [general report](../VALIDATION.md).
