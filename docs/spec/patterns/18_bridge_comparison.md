# 18. Bridge: LMX и семь других языков

Мост позволяет независимо выбирать способ управления и устройство, которое выполняет команду.

## Как получается результат

`basic` передаёт уровень 4 без изменений, `boost` увеличивает его до 5. Радио удваивает уровень, динамик утраивает. Четыре сочетания дают 8, 12, 15 и 10.

Вызов `bridge\demo()` возвращает **45**.

## 1. LMX

```lmx
bridge:
    int: level
    @: output
    return: int
    radio:
        return: level * 2
    speaker:
        return: level * 3
    basic:
        return: output(level)
    boost:
        level += 1
        return: output(level)
    demo:
        @: control := @basic
        @: output := @radio
        int: total := control(4 output)
        output := @speaker
        total += control(4 output)
        control := @boost
        total += control(4 output)
        output := @radio
        return: total + control(4 output)
```

## 2. Python

Вызов `demo()`.

```python
def radio(level):
    return level * 2

def speaker(level):
    return level * 3

def basic(level, output):
    return output(level)

def boost(level, output):
    return output(level + 1)

def demo():
    control = basic
    output = radio
    total = control(4, output)
    output = speaker
    total += control(4, output)
    control = boost
    total += control(4, output)
    output = radio
    return total + control(4, output)
```

## 3. Java

Вызов `Example.demo()`.

```java
import java.util.function.IntUnaryOperator;

class Example {
    interface Control {
        int apply(int level, IntUnaryOperator output);
    }

    static int radio(int level) {
        return level * 2;
    }

    static int speaker(int level) {
        return level * 3;
    }

    static int basic(int level, IntUnaryOperator output) {
        return output.applyAsInt(level);
    }

    static int boost(int level, IntUnaryOperator output) {
        return output.applyAsInt(level + 1);
    }

    static int demo() {
        Control control = Example::basic;
        IntUnaryOperator output = Example::radio;
        int total = control.apply(4, output);
        output = Example::speaker;
        total += control.apply(4, output);
        control = Example::boost;
        total += control.apply(4, output);
        output = Example::radio;
        return total + control.apply(4, output);
    }
}
```

## 4. C++

Вызов `demo()`.

```cpp
using Output = int (*)(int);

int radio(int level) {
    return level * 2;
}

int speaker(int level) {
    return level * 3;
}

int basic(int level, Output output) {
    return output(level);
}

int boost(int level, Output output) {
    return output(level + 1);
}

int demo() {
    auto control = basic;
    Output output = radio;
    int total = control(4, output);
    output = speaker;
    total += control(4, output);
    control = boost;
    total += control(4, output);
    output = radio;
    return total + control(4, output);
}
```

## 5. C#

Вызов `Example.Demo()`.

```csharp
using System;

static class Example {
    static int Radio(int level) {
        return level * 2;
    }

    static int Speaker(int level) {
        return level * 3;
    }

    static int Basic(int level, Func<int, int> output) {
        return output(level);
    }

    static int Boost(int level, Func<int, int> output) {
        return output(level + 1);
    }

    public static int Demo() {
        Func<int, Func<int, int>, int> control = Basic;
        Func<int, int> output = Radio;
        int total = control(4, output);
        output = Speaker;
        total += control(4, output);
        control = Boost;
        total += control(4, output);
        output = Radio;
        return total + control(4, output);
    }
}
```

## 6. TypeScript

Вызов `demo()`.

```typescript
type Output = (level: number) => number;

function radio(level: number): number {
    return level * 2;
}

function speaker(level: number): number {
    return level * 3;
}

function basic(level: number, output: Output): number {
    return output(level);
}

function boost(level: number, output: Output): number {
    return output(level + 1);
}

function demo(): number {
    let control = basic;
    let output: Output = radio;
    let total = control(4, output);
    output = speaker;
    total += control(4, output);
    control = boost;
    total += control(4, output);
    output = radio;
    return total + control(4, output);
}
```

## 7. Go

Вызов `demo()`.

```go
package main

type Output func(int) int

func radio(level int) int {
    return level * 2
}

func speaker(level int) int {
    return level * 3
}

func basic(level int, output Output) int {
    return output(level)
}

func boost(level int, output Output) int {
    return output(level + 1)
}

func demo() int {
    control := basic
    output := Output(radio)
    total := control(4, output)
    output = speaker
    total += control(4, output)
    control = boost
    total += control(4, output)
    output = radio
    return total + control(4, output)
}
```

## 8. Rust

Вызов `demo()`.

```rust
type Output = fn(i32) -> i32;

fn radio(level: i32) -> i32 {
    level * 2
}

fn speaker(level: i32) -> i32 {
    level * 3
}

fn basic(level: i32, output: Output) -> i32 {
    output(level)
}

fn boost(level: i32, output: Output) -> i32 {
    output(level + 1)
}

pub fn demo() -> i32 {
    let mut control: fn(i32, Output) -> i32 = basic;
    let mut output: Output = radio;
    let mut total = control(4, output);
    output = speaker;
    total += control(4, output);
    control = boost;
    total += control(4, output);
    output = radio;
    total + control(4, output)
}
```

## Что показывает пример

Все четыре результата получены из двух способов управления и двух устройств. Каждую сторону можно расширять независимо.

## Подсчёт исходников

Сравним восемь решений одной задачи. В последнем столбце число непробельных символов поделено на длину примера LMX без пробелов и переносов строк. Значение 2 означает, что исходник вдвое длиннее. [Методика подсчёта](COMPARISON_METHODOLOGY.ru.md).

| Язык | Непробельных символов | Всего символов | Строк | К размеру LMX |
|---|---:|---:|---:|---:|
| LMX | 315 | 518 | 23 | 1.00× |
| Python | 320 | 434 | 22 | 1.02× |
| Java | 645 | 908 | 35 | 2.05× |
| C++ | 399 | 538 | 29 | 1.27× |
| C# | 487 | 732 | 31 | 1.55× |
| TypeScript | 490 | 637 | 29 | 1.56× |
| Go | 413 | 556 | 31 | 1.31× |
| Rust | 425 | 579 | 29 | 1.35× |

Общая таблица серии доступна в [Excel](LMX_Comparison_10-18.xlsx) и [PDF](LMX_Comparison_10-18.pdf).

## Источники

[Вызовы методов](../LMX_semantics.ru.md#structural-call) · [Связывание и ссылки](../LMX_semantics.ru.md#binding-places) · [Границы блоков](../LMX_grammar.ru.md#levels)

- [Refactoring.Guru — Bridge in Python, conceptual example](https://refactoring.guru/design-patterns/bridge/python/example)
