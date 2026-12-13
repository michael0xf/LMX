# 11. Chain of Responsibility: LMX и семь других языков

Цепочка обязанностей передаёт запрос от одного обработчика к следующему, пока кто-нибудь его не примет.

## Как получается результат

`negative` возвращает 1 для отрицательного числа, `even` возвращает 2 для чётного. Ноль передаёт очередь следующему обработчику. Для −2, 4 и 3 получаем 1, 2 и 0. Если первым поставить `even`, то −2 даёт 2.

Вызов `chain\demo()` возвращает **5**.

## 1. LMX

```lmx
chain:
    int: value
    @: first := @negative
    @: second := @even
    return: int
    negative:
        if: value < 0
            return: 1
        return: 0
    even:
        if: value % 2 = 0
            return: 2
        return: 0
    dispatch:
        int: result := first(value)
        if: result
            return: result
        return: second(value)
    demo:
        int: result := dispatch(-2)
        result += dispatch(4)
        result += dispatch(3)
        result += dispatch(-2, @even, @negative)
        return: result
```

## 2. Python

Вызов `demo()`.

```python
def negative(value):
    return 1 if value < 0 else 0

def even(value):
    return 2 if value % 2 == 0 else 0

def dispatch(value, first=negative, second=even):
    result = first(value)
    if result:
        return result
    return second(value)

def demo():
    result = dispatch(-2)
    result += dispatch(4)
    result += dispatch(3)
    result += dispatch(-2, even, negative)
    return result
```

## 3. Java

Вызов `Example.demo()`.

```java
import java.util.function.IntUnaryOperator;

class Example {
    static int negative(int value) {
        return value < 0 ? 1 : 0;
    }

    static int even(int value) {
        return value % 2 == 0 ? 2 : 0;
    }

    static int dispatch(int value, IntUnaryOperator first, IntUnaryOperator second) {
        int result = first.applyAsInt(value);
        if (result != 0) return result;
        return second.applyAsInt(value);
    }

    static int dispatch(int value) {
        return dispatch(value, Example::negative, Example::even);
    }

    public static int demo() {
        int result = dispatch(-2);
        result += dispatch(4);
        result += dispatch(3);
        result += dispatch(-2, Example::even, Example::negative);
        return result;
    }
}
```

## 4. C++

Вызов `demo()`.

```cpp
using Handler = int (*)(int);

int negative(int value) {
    return value < 0 ? 1 : 0;
}

int even(int value) {
    return value % 2 == 0 ? 2 : 0;
}

int dispatch(int value, Handler first = negative, Handler second = even) {
    int result = first(value);
    if (result != 0) return result;
    return second(value);
}

int demo() {
    int result = dispatch(-2);
    result += dispatch(4);
    result += dispatch(3);
    result += dispatch(-2, even, negative);
    return result;
}
```

## 5. C#

Вызов `Example.Demo()`.

```csharp
using System;

static class Example {
    static int Negative(int value) {
        return value < 0 ? 1 : 0;
    }

    static int Even(int value) {
        return value % 2 == 0 ? 2 : 0;
    }

    static int Dispatch(int value, Func<int, int> first, Func<int, int> second) {
        int result = first(value);
        if (result != 0) return result;
        return second(value);
    }

    static int Dispatch(int value) {
        return Dispatch(value, Negative, Even);
    }

    public static int Demo() {
        int result = Dispatch(-2);
        result += Dispatch(4);
        result += Dispatch(3);
        result += Dispatch(-2, Even, Negative);
        return result;
    }
}
```

## 6. TypeScript

Вызов `demo()`.

```typescript
type Handler = (value: number) => number;

function negative(value: number): number {
    return value < 0 ? 1 : 0;
}

function even(value: number): number {
    return value % 2 === 0 ? 2 : 0;
}

function dispatch(value: number, first: Handler = negative, second: Handler = even): number {
    const result = first(value);
    if (result !== 0) return result;
    return second(value);
}

function demo(): number {
    let result = dispatch(-2);
    result += dispatch(4);
    result += dispatch(3);
    result += dispatch(-2, even, negative);
    return result;
}
```

## 7. Go

Вызов `demo()`.

```go
package main

type Handler func(int) int

func negative(value int) int {
    if value < 0 {
        return 1
    }
    return 0
}

func even(value int) int {
    if value % 2 == 0 {
        return 2
    }
    return 0
}

func dispatchWith(value int, first, second Handler) int {
    result := first(value)
    if result != 0 {
        return result
    }
    return second(value)
}

func dispatch(value int) int {
    return dispatchWith(value, negative, even)
}

func demo() int {
    result := dispatch(-2)
    result += dispatch(4)
    result += dispatch(3)
    result += dispatchWith(-2, even, negative)
    return result
}
```

## 8. Rust

Вызов `demo()`.

```rust
type Handler = fn(i32) -> i32;

fn negative(value: i32) -> i32 {
    if value < 0 { 1 } else { 0 }
}

fn even(value: i32) -> i32 {
    if value % 2 == 0 { 2 } else { 0 }
}

fn dispatch_with(value: i32, first: Handler, second: Handler) -> i32 {
    let result = first(value);
    if result != 0 {
        return result;
    }
    second(value)
}

fn dispatch(value: i32) -> i32 {
    dispatch_with(value, negative, even)
}

pub fn demo() -> i32 {
    let mut result = dispatch(-2);
    result += dispatch(4);
    result += dispatch(3);
    result += dispatch_with(-2, even, negative);
    result
}
```

## Что показывает пример

Сумма ответов равна 5. Число −2 подходит обоим обработчикам, и именно порядок в цепочке определяет ответ.

## Подсчёт исходников

Сравним восемь решений одной задачи. В последнем столбце число непробельных символов поделено на длину примера LMX без пробелов и переносов строк. Значение 2 означает, что исходник вдвое длиннее. [Методика подсчёта](COMPARISON_METHODOLOGY.ru.md).

| Язык | Непробельных символов | Всего символов | Строк | К размеру LMX |
|---|---:|---:|---:|---:|
| LMX | 309 | 531 | 24 | 1.00× |
| Python | 297 | 401 | 18 | 0.96× |
| Java | 549 | 773 | 29 | 1.78× |
| C++ | 361 | 484 | 23 | 1.17× |
| C# | 461 | 688 | 29 | 1.49× |
| TypeScript | 437 | 566 | 23 | 1.41× |
| Go | 441 | 628 | 37 | 1.43× |
| Rust | 434 | 597 | 29 | 1.40× |

Общая таблица серии доступна в [Excel](LMX_Comparison_10-18.xlsx) и [PDF](LMX_Comparison_10-18.pdf).

## Источники

[Вызовы методов](../LMX_semantics.ru.md#structural-call) · [Связывание и ссылки](../LMX_semantics.ru.md#binding-places) · [Границы блоков](../LMX_grammar.ru.md#levels)

- [Refactoring.Guru — Chain of Responsibility in Python, conceptual example](https://refactoring.guru/design-patterns/chain-of-responsibility/python/example)
