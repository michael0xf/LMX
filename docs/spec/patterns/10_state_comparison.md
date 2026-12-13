# 10. State: LMX и семь других языков

В шаблоне «Состояние» текущее состояние определяет следующее действие объекта.

## Как получается результат

Переменная `state` самой `machine` по умолчанию указывает на `closed`. В каждом `demo` создаётся свой автомат `m`. Метод `closed` выбирает `opened` и возвращает 0. Метод `opened` выбирает `closed` и возвращает 1. Три вызова дают 0, 1 и 0.

Вызов `machine\demo()` возвращает **1**.

## 1. LMX

```lmx
machine:
    return: int
    closed:
        node\lmx\state := @opened
        return: 0
    opened:
        node\lmx\state := @closed
        return: 1
    lmx: state := @closed
    demo:
        @: m := (merge(@machine, ()))
        int: result := m\lmx\state()
        result += m\lmx\state()
        result += m\lmx\state()
        return: result
```

## 2. Python

Вызов `demo()`.

```python
class Machine:
    def __init__(self):
        self.state = self.closed

    def closed(self):
        self.state = self.opened
        return 0

    def opened(self):
        self.state = self.closed
        return 1

def demo():
    machine = Machine()
    result = machine.state()
    result += machine.state()
    result += machine.state()
    return result
```

## 3. Java

Вызов `Example.demo()`.

```java
import java.util.function.IntSupplier;

class Example {
    IntSupplier state = this::closed;

    int closed() {
        state = this::opened;
        return 0;
    }

    int opened() {
        state = this::closed;
        return 1;
    }

    public static int demo() {
        Example machine = new Example();
        int result = machine.state.getAsInt();
        result += machine.state.getAsInt();
        result += machine.state.getAsInt();
        return result;
    }
}
```

## 4. C++

Вызов `demo()`.

```cpp
struct Machine {
    using State = int (Machine::*)();
    State state = &Machine::closed;

    int closed() {
        state = &Machine::opened;
        return 0;
    }

    int opened() {
        state = &Machine::closed;
        return 1;
    }
};

int demo() {
    Machine machine;
    int result = (machine.*machine.state)();
    result += (machine.*machine.state)();
    result += (machine.*machine.state)();
    return result;
}
```

## 5. C#

Вызов `Example.Demo()`.

```csharp
using System;

class Example {
    Func<int> state;

    Example() {
        state = Closed;
    }

    int Closed() {
        state = Opened;
        return 0;
    }

    int Opened() {
        state = Closed;
        return 1;
    }

    public static int Demo() {
        var machine = new Example();
        int result = machine.state();
        result += machine.state();
        result += machine.state();
        return result;
    }
}
```

## 6. TypeScript

Вызов `demo()`.

```typescript
class Machine {
    closed = (): number => {
        this.state = this.opened;
        return 0;
    };

    opened = (): number => {
        this.state = this.closed;
        return 1;
    };

    state: () => number = this.closed;
}

function demo(): number {
    const machine = new Machine();
    let result = machine.state();
    result += machine.state();
    result += machine.state();
    return result;
}
```

## 7. Go

Вызов `demo()`.

```go
package main

type Machine struct {
    state func() int
}

func (machine *Machine) closed() int {
    machine.state = machine.opened
    return 0
}

func (machine *Machine) opened() int {
    machine.state = machine.closed
    return 1
}

func demo() int {
    machine := &Machine{}
    machine.state = machine.closed
    result := machine.state()
    result += machine.state()
    result += machine.state()
    return result
}
```

## 8. Rust

Вызов `demo()`.

```rust
struct Machine {
    state: fn(&mut Machine) -> i32,
}

impl Machine {
    fn closed(&mut self) -> i32 {
        self.state = Self::opened;
        0
    }

    fn opened(&mut self) -> i32 {
        self.state = Self::closed;
        1
    }
}

pub fn demo() -> i32 {
    let mut machine = Machine { state: Machine::closed };
    let mut result = (machine.state)(&mut machine);
    result += (machine.state)(&mut machine);
    result += (machine.state)(&mut machine);
    result
}
```

## Что показывает пример

`merge` копирует граф автомата вместе со связями `parent`. Поэтому запись `node\lmx\state` меняет поле того же экземпляра, из которого следующий вызов `m\lmx\state()` снова читает ссылку. Пустые скобки вызывают выбранный метод без аргументов. После третьего вызова у `m` выбран `opened`, а у образца `machine` по-прежнему `closed`.

`import` сохраняет исходные объявления. `copy` переносит адреса из слотов источника. Оба сохраняют исходный `parent` метода. Здесь каждому запуску нужен независимый экземпляр.

## Подсчёт исходников

Сравним восемь решений одной задачи. В последнем столбце число непробельных символов поделено на длину примера LMX без пробелов и переносов строк. Значение 2 означает, что исходник вдвое длиннее. [Методика подсчёта](COMPARISON_METHODOLOGY.ru.md).

| Язык | Непробельных символов | Всего символов | Строк | К размеру LMX |
|---|---:|---:|---:|---:|
| LMX | 222 | 351 | 15 | 1.00× |
| Python | 250 | 362 | 18 | 1.13× |
| Java | 326 | 481 | 23 | 1.47× |
| C++ | 307 | 435 | 22 | 1.38× |
| C# | 267 | 443 | 27 | 1.20× |
| TypeScript | 283 | 414 | 21 | 1.27× |
| Go | 325 | 429 | 24 | 1.46× |
| Rust | 340 | 481 | 23 | 1.53× |

Общая таблица серии доступна в [Excel](LMX_Comparison_10-18.xlsx) и [PDF](LMX_Comparison_10-18.pdf).

## Источники

[Вызовы методов](../LMX_semantics.ru.md#structural-call) · [Связывание и ссылки](../LMX_semantics.ru.md#binding-places) · [Границы блоков](../LMX_grammar.ru.md#levels)

- [Refactoring.Guru — State in Python, conceptual example](https://refactoring.guru/design-patterns/state/python/example)
