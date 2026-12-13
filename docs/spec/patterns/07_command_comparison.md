# 07. Command: LMX и семь других языков

Команда представляет действие как значение, которое можно сохранить и передать исполнителю.

## Как получается результат

В `CommandState` хранится число, вначале равное нулю. Первый вызов `invoke` по умолчанию выбирает `add_two` и получает 2. Во втором вызове явно передаём `@twice`. Команда удваивает уже изменённое число.

Вызов `commands\demo()` возвращает **4**.

## 1. LMX

```lmx
CommandState:
    int: value := 0

commands:
    @: state
    @: command := @add_two
    return: int
    add_two:
        state\int\value += 2
    twice:
        state\int\value *= 2
    invoke:
        command(state)
    demo:
        @: state := (int: value := 0)
        invoke(state)
        invoke(state, @twice)
        return: state\int\value
```

## 2. Python

Вызов `demo()`.

```python
def demo():
    value = 0

    def add_two_command():
        nonlocal value
        value += 2

    def double_command():
        nonlocal value
        value *= 2

    def invoke(command=add_two_command):
        command()

    invoke()
    invoke(double_command)
    return value
```

## 3. Java

Вызов `Example.demo()`.

```java
class Example {
    static class Counter {
        int value = 0;

        void addTwoCommand() {
            value += 2;
        }

        void doubleCommand() {
            value *= 2;
        }

        void invoke(Runnable command) {
            command.run();
        }

        void invoke() {
            invoke(this::addTwoCommand);
        }
    }

    public static int demo() {
        Counter counter = new Counter();
        counter.invoke();
        counter.invoke(counter::doubleCommand);
        return counter.value;
    }
}
```

## 4. C++

Вызов `demo()`.

```cpp
#include <functional>

int demo() {
    int value = 0;
    auto addTwoCommand = [&value] {
        value += 2;
    };
    auto doubleCommand = [&value] {
        value *= 2;
    };
    auto invoke = [&](std::function<void()> command = {}) {
        if (command) command();
        else addTwoCommand();
    };
    invoke();
    invoke(doubleCommand);
    return value;
}
```

## 5. C#

Вызов `Example.Demo()`.

```csharp
using System;

static class Example {
    public static int Demo() {
        int value = 0;
        void AddTwoCommand() {
            value += 2;
        }
        void DoubleCommand() {
            value *= 2;
        }
        void Invoke(Action command = null) {
            if (command == null) command = AddTwoCommand;
            command();
        }
        Invoke();
        Invoke(DoubleCommand);
        return value;
    }
}
```

## 6. TypeScript

Вызов `demo()`.

```typescript
function demo(): number {
    let value = 0;
    const addTwoCommand = () => {
        value += 2;
    };
    const doubleCommand = () => {
        value *= 2;
    };
    function invoke(command: () => void = addTwoCommand): void {
        command();
    }
    invoke();
    invoke(doubleCommand);
    return value;
}
```

## 7. Go

Вызов `demo()`.

```go
package main

func demo() int {
    value := 0
    addTwoCommand := func() {
        value += 2
    }
    doubleCommand := func() {
        value *= 2
    }
    invoke := func(command func()) {
        if command == nil {
            command = addTwoCommand
        }
        command()
    }
    invoke(nil)
    invoke(doubleCommand)
    return value
}
```

## 8. Rust

Вызов `demo()`.

```rust
use std::cell::Cell;

pub fn demo() -> i32 {
    let value = Cell::new(0);
    let add_two_command = || value.set(value.get() + 2);
    let double_command = || value.set(value.get() * 2);
    let invoke = |command: Option<&dyn Fn()>| {
        command.unwrap_or(&add_two_command)();
    };
    invoke(None);
    invoke(Some(&double_command));
    value.get()
}
```

## Что показывает пример

Обе команды меняют одно и то же поле. Исполнитель отвечает за вызов, а правило изменения числа задаёт выбранная команда.

## Подсчёт исходников

Сравним восемь решений одной задачи. В последнем столбце число непробельных символов поделено на длину примера LMX без пробелов и переносов строк. Значение 2 означает, что исходник вдвое длиннее. [Методика подсчёта](COMPARISON_METHODOLOGY.ru.md).

| Язык | Непробельных символов | Всего символов | Строк | К размеру LMX |
|---|---:|---:|---:|---:|
| LMX | 204 | 326 | 18 | 1.00× |
| Python | 185 | 283 | 17 | 0.91× |
| Java | 317 | 543 | 28 | 1.55× |
| C++ | 252 | 371 | 18 | 1.24× |
| C# | 250 | 437 | 20 | 1.23× |
| TypeScript | 210 | 318 | 15 | 1.03× |
| Go | 214 | 353 | 20 | 1.05× |
| Rust | 281 | 361 | 13 | 1.38× |

## Источники

[Вызовы методов](../LMX_semantics.ru.md#structural-call) · [Связывание и ссылки](../LMX_semantics.ru.md#binding-places) · [Границы блоков](../LMX_grammar.ru.md#levels)

- [Refactoring.Guru — Command](https://refactoring.guru/design-patterns/command)
- [Refactoring.Guru — Command in Python, conceptual example](https://refactoring.guru/design-patterns/command/python/example)
