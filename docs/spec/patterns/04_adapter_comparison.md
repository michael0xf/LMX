# 04. Adapter: LMX и семь других языков

Adapter — код, который приспосабливает интерфейс готовой операции к тому, как её вызывает программа. Здесь он меняет порядок двух аргументов.

## Как получается результат

В примере ниже уже есть функция `legacy\subtract`: она принимает сначала `right`, затем `left`, а вычисляет `left - right`. Имя `legacy` обозначает эту готовую реализацию; отдельной внешней библиотеки в примере нет.

Программе удобен порядок `subtract(left right)`. Поэтому adapter получает `8` и `3`, переставляет их и вызывает `legacy\subtract(3 8)`. Функция вычисляет `8 - 3` и возвращает `5`.

Вызов `adapter\demo()` возвращает **5**.

## 1. LMX

```lmx
legacy:
    int:
        right
        left
    return: int
    subtract:
        return: left - right

adapter:
    int:
        left
        right
    return: int
    subtract:
        return: legacy\subtract(right left)
    demo:
        return: subtract(8 3)
```

## 2. Python

Вызов `demo()`.

```python
def legacy_subtract(right, left):
    return left - right


def subtract(minuend, subtrahend):
    return legacy_subtract(right=subtrahend, left=minuend)


def demo():
    return subtract(8, 3)
```

## 3. Java

Вызов `Example.demo()`.

```java
class Example {
    static int legacySubtract(int right, int left) {
        return left - right;
    }

    static int subtract(int minuend, int subtrahend) {
        return legacySubtract(subtrahend, minuend);
    }

    public static int demo() {
        return subtract(8, 3);
    }
}
```

## 4. C++

Вызов `demo()`.

```cpp
int legacySubtract(int right, int left) {
    return left - right;
}

int subtract(int minuend, int subtrahend) {
    return legacySubtract(subtrahend, minuend);
}

int demo() {
    return subtract(8, 3);
}
```

## 5. C#

Вызов `Example.Demo()`.

```csharp
static class Example
{
    static int LegacySubtract(int right, int left)
    {
        return left - right;
    }

    static int Subtract(int minuend, int subtrahend)
    {
        return LegacySubtract(subtrahend, minuend);
    }

    public static int Demo()
    {
        return Subtract(8, 3);
    }
}
```

## 6. TypeScript

Вызов `demo()`.

```typescript
function legacySubtract(right: number, left: number): number {
    return left - right;
}

function subtract(minuend: number, subtrahend: number): number {
    return legacySubtract(subtrahend, minuend);
}

function demo(): number {
    return subtract(8, 3);
}
```

## 7. Go

Вызов `demo()`.

```go
package main

func legacySubtract(right, left int) int {
    return left - right
}

func subtract(minuend, subtrahend int) int {
    return legacySubtract(subtrahend, minuend)
}

func demo() int {
    return subtract(8, 3)
}
```

## 8. Rust

Вызов `demo()`.

```rust
fn legacy_subtract(right: i32, left: i32) -> i32 {
    left - right
}

fn subtract(minuend: i32, subtrahend: i32) -> i32 {
    legacy_subtract(subtrahend, minuend)
}

pub fn demo() -> i32 {
    subtract(8, 3)
}
```

## Что показывает пример

Библиотека вычисляет 8 − 3. Порядок аргументов меняется в одном месте, и все вызывающие программы используют привычную запись.

## Подсчёт исходников

Сравним восемь решений одной задачи. В последнем столбце число непробельных символов поделено на длину примера LMX без пробелов и переносов строк. Значение 2 означает, что исходник вдвое длиннее. [Методика подсчёта](COMPARISON_METHODOLOGY.ru.md).

| Язык | Непробельных символов | Всего символов | Строк | К размеру LMX |
|---|---:|---:|---:|---:|
| LMX | 153 | 263 | 17 | 1.00× |
| Python | 160 | 194 | 10 | 1.05× |
| Java | 203 | 289 | 13 | 1.33× |
| C++ | 165 | 207 | 11 | 1.08× |
| C# | 209 | 308 | 17 | 1.37× |
| TypeScript | 217 | 262 | 11 | 1.42× |
| Go | 179 | 225 | 13 | 1.17× |
| Rust | 165 | 211 | 11 | 1.08× |

## Источники

[Вызовы методов](../LMX_semantics.ru.md#structural-call) · [Связывание и ссылки](../LMX_semantics.ru.md#binding-places) · [Границы блоков](../LMX_grammar.ru.md#levels)

- [Refactoring.Guru — Adapter in Python, original conceptual examples](https://refactoring.guru/design-patterns/adapter/python/example)
