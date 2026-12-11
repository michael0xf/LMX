# 06. Decorator: LMX и семь других языков

Декоратор оборачивает операцию и добавляет к ней одно действие.

## Как получается результат

Вызов `with_three(10)` передаёт 10 методу `with_one`, тот вызывает `base`. На обратном пути `base` удваивает 10, `with_one` прибавляет 1 к 20, а `with_three` умножает 21 на 3.

Вызов `transform\demo()` возвращает **63**.

## 1. LMX

```lmx
transform:
    int: value
    return: int
    base:
        return: value * 2
    with_one:
        return: base(value) + 1
    with_three:
        return: with_one(value) * 3
    demo:
        return: with_three(10)
```

## 2. Python

Вызов `demo()`.

```python
def base(value):
    return value * 2


def with_one(value):
    return base(value) + 1


def with_three(value):
    return with_one(value) * 3


def demo():
    return with_three(10)
```

## 3. Java

Вызов `Example.demo()`.

```java
class Example {
    static int base(int value) {
        return value * 2;
    }

    static int withOne(int value) {
        return base(value) + 1;
    }

    static int withThree(int value) {
        return withOne(value) * 3;
    }

    public static int demo() {
        return withThree(10);
    }
}
```

## 4. C++

Вызов `demo()`.

```cpp
int base(int value) {
    return value * 2;
}

int withOne(int value) {
    return base(value) + 1;
}

int withThree(int value) {
    return withOne(value) * 3;
}

int demo() {
    return withThree(10);
}
```

## 5. C#

Вызов `Example.Demo()`.

```csharp
static class Example
{
    static int Base(int value)
    {
        return value * 2;
    }

    static int WithOne(int value)
    {
        return Base(value) + 1;
    }

    static int WithThree(int value)
    {
        return WithOne(value) * 3;
    }

    public static int Demo()
    {
        return WithThree(10);
    }
}
```

## 6. TypeScript

Вызов `demo()`.

```typescript
function base(value: number): number {
    return value * 2;
}

function withOne(value: number): number {
    return base(value) + 1;
}

function withThree(value: number): number {
    return withOne(value) * 3;
}

function demo(): number {
    return withThree(10);
}
```

## 7. Go

Вызов `demo()`.

```go
package main

func base(value int) int {
    return value * 2
}

func withOne(value int) int {
    return base(value) + 1
}

func withThree(value int) int {
    return withOne(value) * 3
}

func demo() int {
    return withThree(10)
}
```

## 8. Rust

Вызов `demo()`.

```rust
fn base(value: i32) -> i32 {
    value * 2
}

fn with_one(value: i32) -> i32 {
    base(value) + 1
}

fn with_three(value: i32) -> i32 {
    with_one(value) * 3
}

pub fn demo() -> i32 {
    with_three(10)
}
```

## Что показывает пример

Каждое звено принимает и возвращает одно число. Поэтому можно использовать и исходную операцию, и любой промежуточный вариант.

## Подсчёт исходников

Сравним восемь решений одной задачи. В последнем столбце число непробельных символов поделено на длину примера LMX без пробелов и переносов строк. Значение 2 означает, что исходник вдвое длиннее. [Методика подсчёта](COMPARISON_METHODOLOGY.ru.md).

| Язык | Непробельных символов | Всего символов | Строк | К размеру LMX |
|---|---:|---:|---:|---:|
| LMX | 138 | 217 | 11 | 1.00× |
| Python | 140 | 184 | 14 | 1.01× |
| Java | 197 | 306 | 17 | 1.43× |
| C++ | 153 | 205 | 15 | 1.11× |
| C# | 203 | 329 | 22 | 1.47× |
| TypeScript | 213 | 269 | 15 | 1.54× |
| Go | 176 | 235 | 17 | 1.28× |
| Rust | 151 | 208 | 15 | 1.09× |

## Источники

[Вызовы методов](../LMX_semantics.ru.md#structural-call) · [Связывание и ссылки](../LMX_semantics.ru.md#binding-places) · [Границы блоков](../LMX_grammar.ru.md#levels)

- [Refactoring.Guru — Decorator in Python, original conceptual example](https://refactoring.guru/design-patterns/decorator/python/example)
