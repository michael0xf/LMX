# 004. Flux / Redux

Все изменения проходят через одно хранилище. Функция перехода получает прежнее состояние и действие пользователя и вычисляет новое состояние.

## Пример

Из состояния 0 обработать действия +2 и +3; сохранить старое значение после первого шага.

**Результат** — сохранённое значение 2, текущее 5, demo = 25.

Целые числа не демонстрируют стоимость immutable-деревьев. Middleware, подписчики, persistence и time-travel UI не входят в сравнение.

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

Вызов `Demo\run()`. Редуктор чист в данном примере; изменяется только ссылка/значение store. Состояние — скаляр, поэтому старое значение сохраняется обычным копированием.

[Отдельный листинг](examples/lmx/004_flux_redux.lm3)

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

Вызов `demo()`.

[Отдельный листинг](examples/typescript/004_flux_redux.ts)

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

Вызов `Example.Demo()`.

[Отдельный листинг](examples/csharp/004_flux_redux.cs)

## Сопоставление

TypeScript использует объект action, C# — value record, LMX — структурный вызов с именованным delta. Это однонаправленный поток без обязательной библиотеки Redux.

## Размер исходного кода

| Язык | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX | 272 | 19 |
| TypeScript | 402 | 14 |
| C# | 366 | 14 |

В таблице указано число непробельных символов, включая комментарии. [Методика подсчёта](../COMPARISON_METHODOLOGY.ru.md).

## Источники

- [Redux — Three Principles](https://redux.js.org/understanding/thinking-in-redux/three-principles) — Store, actions и чистые преобразования состояния.

[Вызовы и связывание](../../LMX_semantics.ru.md#binding-places) · [Семантика на примерах](../../LMX_semantics_guide.ru.md)
