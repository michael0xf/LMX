# 08. Template Method: LMX и семь других языков

Шаблонный метод задаёт порядок шагов и позволяет выбрать действие на каждом шаге.

## Как получается результат

`execute` передаёт результат `prepare` в `finish`. В обоих вызовах `increment` превращает 4 в 5. В первом `twice` удваивает пятёрку, во втором `square` возводит её в квадрат. Складываем 10 и 25.

Вызов `pipeline\demo()` возвращает **35**.

## 1. LMX

```lmx
pipeline:
    int: value
    @: prepare
    @: finish
    return: int
    increment:
        return: value + 1
    twice:
        return: value * 2
    square:
        return: value * value
    execute:
        value := prepare(value)
        return: finish(value)
    demo:
        int: first := execute(4, @increment, @twice)
        return: first + execute(4, @increment, @square)
```

## 2. Python

Вызов `demo()`.

```python
def increment(value):
    return value + 1

def twice(value):
    return value * 2

def square(value):
    return value * value

def pipeline(input, prepare, finish):
    intermediate = prepare(input)
    return finish(intermediate)

def demo():
    prepare = increment
    finish = twice
    first = pipeline(4, prepare, finish)
    finish = square
    return first + pipeline(4, prepare, finish)
```

## 3. Java

Вызов `Example.demo()`.

```java
import java.util.function.IntUnaryOperator;

class Example {
    static int increment(int value) {
        return value + 1;
    }

    static int twice(int value) {
        return value * 2;
    }

    static int square(int value) {
        return value * value;
    }

    static int pipeline(int input, IntUnaryOperator prepare,
                        IntUnaryOperator finish) {
        int intermediate = prepare.applyAsInt(input);
        return finish.applyAsInt(intermediate);
    }

    public static int demo() {
        IntUnaryOperator prepare = Example::increment;
        IntUnaryOperator finish = Example::twice;
        int first = pipeline(4, prepare, finish);
        finish = Example::square;
        return first + pipeline(4, prepare, finish);
    }
}
```

## 4. C++

Вызов `demo()`.

```cpp
int increment(int value) {
    return value + 1;
}

int twice(int value) {
    return value * 2;
}

int square(int value) {
    return value * value;
}

using Step = int (*)(int);

int pipeline(int input, Step prepare, Step finish) {
    int intermediate = prepare(input);
    return finish(intermediate);
}

int demo() {
    Step prepare = increment;
    Step finish = twice;
    int first = pipeline(4, prepare, finish);
    finish = square;
    return first + pipeline(4, prepare, finish);
}
```

## 5. C#

Вызов `Example.Demo()`.

```csharp
using System;

static class Example {
    static int Increment(int value) {
        return value + 1;
    }

    static int Twice(int value) {
        return value * 2;
    }

    static int Square(int value) {
        return value * value;
    }

    static int Pipeline(int input, Func<int, int> prepare,
                        Func<int, int> finish) {
        int intermediate = prepare(input);
        return finish(intermediate);
    }

    public static int Demo() {
        Func<int, int> prepare = Increment;
        Func<int, int> finish = Twice;
        int first = Pipeline(4, prepare, finish);
        finish = Square;
        return first + Pipeline(4, prepare, finish);
    }
}
```

## 6. TypeScript

Вызов `demo()`.

```typescript
function increment(value: number): number {
    return value + 1;
}

function twice(value: number): number {
    return value * 2;
}

function square(value: number): number {
    return value * value;
}

type Step = (value: number) => number;

function pipeline(input: number, prepare: Step, finish: Step): number {
    const intermediate = prepare(input);
    return finish(intermediate);
}

function demo(): number {
    const prepare: Step = increment;
    let finish: Step = twice;
    const first = pipeline(4, prepare, finish);
    finish = square;
    return first + pipeline(4, prepare, finish);
}
```

## 7. Go

Вызов `demo()`.

```go
package main

func increment(value int) int {
    return value + 1
}

func twice(value int) int {
    return value * 2
}

func square(value int) int {
    return value * value
}

type Step func(int) int

func pipeline(input int, prepare Step, finish Step) int {
    intermediate := prepare(input)
    return finish(intermediate)
}

func demo() int {
    prepare := Step(increment)
    finish := Step(twice)
    first := pipeline(4, prepare, finish)
    finish = square
    return first + pipeline(4, prepare, finish)
}
```

## 8. Rust

Вызов `demo()`.

```rust
fn increment(value: i32) -> i32 {
    value + 1
}

fn twice(value: i32) -> i32 {
    value * 2
}

fn square(value: i32) -> i32 {
    value * value
}

type Step = fn(i32) -> i32;

fn pipeline(input: i32, prepare: Step, finish: Step) -> i32 {
    let intermediate = prepare(input);
    finish(intermediate)
}

pub fn demo() -> i32 {
    let prepare: Step = increment;
    let mut finish: Step = twice;
    let first = pipeline(4, prepare, finish);
    finish = square;
    first + pipeline(4, prepare, finish)
}
```

## Что показывает пример

Замена последнего шага даёт новый расчёт. Последовательность подготовки и завершения остаётся общей.

## Подсчёт исходников

Сравним восемь решений одной задачи. В последнем столбце число непробельных символов поделено на длину примера LMX без пробелов и переносов строк. Значение 2 означает, что исходник вдвое длиннее. [Методика подсчёта](COMPARISON_METHODOLOGY.ru.md).

| Язык | Непробельных символов | Всего символов | Строк | К размеру LMX |
|---|---:|---:|---:|---:|
| LMX | 247 | 381 | 17 | 1.00× |
| Python | 305 | 398 | 19 | 1.23× |
| Java | 543 | 773 | 29 | 2.20× |
| C++ | 376 | 495 | 26 | 1.52× |
| C# | 458 | 693 | 29 | 1.85× |
| TypeScript | 478 | 606 | 26 | 1.94× |
| Go | 397 | 519 | 28 | 1.61× |
| Rust | 381 | 510 | 26 | 1.54× |

## Источники

[Вызовы методов](../LMX_semantics.ru.md#structural-call) · [Связывание и ссылки](../LMX_semantics.ru.md#binding-places) · [Границы блоков](../LMX_grammar.ru.md#levels)

- [Refactoring.Guru — Template Method](https://refactoring.guru/design-patterns/template-method)
- [Refactoring.Guru — Template Method in Rust, conceptual example](https://refactoring.guru/design-patterns/template-method/rust/example)
