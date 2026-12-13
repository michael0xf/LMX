# 004. Flux / Redux

Actions pass through a single store and a pure reducer.

## Example

Starting from state 0, process actions +2 and +3; retain the old value after the first step.

**Result** — Saved value 2, current value 5, demo = 25.

Integers do not demonstrate the cost of immutable trees. Middleware, subscribers, persistence, and time-travel UI are outside the comparison.

## LMX

```lmx
Reducer:
    int: state
    int: delta
    return: int
    reduce:
        return: state + delta

Store:
    int: state := 0
    int: delta
    dispatch:
        node\int\state := Reducer\reduce(node\int\state delta)

Demo:
    return: int
    run:
        Store\int\state := 0
        Store\dispatch(delta := 2)
        int: previous := Store\int\state
        Store\dispatch(delta := 3)
        return: previous * 10 + Store\int\state
```

Call `Demo\run()`. The reducer is pure in this example; only the store's reference/value changes. The state is a scalar, so ordinary copying retains the old value.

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

Call `demo()`; DOM and an HTTP server are outside the core.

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

Call `Example.Demo()`.

[Separate listing](examples/csharp/004_flux_redux.cs)

## Comparison

TypeScript uses an action object, C# a value record, and LMX a structural call with named delta. This is a unidirectional flow without a mandatory Redux library.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 272 | 19 |
| TypeScript | 402 | 14 |
| C# | 366 | 14 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Redux — Three Principles](https://redux.js.org/understanding/thinking-in-redux/three-principles) — Store, actions, and pure state transformations.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
