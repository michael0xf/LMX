# 13. Proxy: LMX и семь других языков

Заместитель принимает те же запросы, что и основная операция, и решает, какие из них передать дальше.

## Как получается результат

`proxy` отклоняет −3 и возвращает 0. Число 7 проходит к `real`, где удваивается до 14. Затем `request` указывает прямо на `real`, и при повторном вызове с −3 получаем −6.

Вызов `requests\demo()` возвращает **8**.

## 1. LMX

```lmx
requests:
    int: value
    return: int
    real:
        return: value * 2
    proxy:
        if: value < 0
            return: 0
        return: real(value)
    demo:
        @: request := @proxy
        int: denied := request(-3)
        int: allowed := request(7)
        request := @real
        return: denied + allowed + request(-3)
```

## 2. Python

Вызов `demo()`.

```python
def real(value):
    return value * 2

def proxy(value):
    if value < 0:
        return 0
    return real(value)

def demo():
    request = proxy
    denied = request(-3)
    allowed = request(7)
    request = real
    return denied + allowed + request(-3)
```

## 3. Java

Вызов `Example.demo()`.

```java
import java.util.function.IntUnaryOperator;

class Example {
    static int real(int value) {
        return value * 2;
    }

    static int proxy(int value) {
        if (value < 0) return 0;
        return real(value);
    }

    static int demo() {
        IntUnaryOperator request = Example::proxy;
        int denied = request.applyAsInt(-3);
        int allowed = request.applyAsInt(7);
        request = Example::real;
        return denied + allowed + request.applyAsInt(-3);
    }
}
```

## 4. C++

Вызов `demo()`.

```cpp
int real(int value) {
    return value * 2;
}

int proxy(int value) {
    if (value < 0) return 0;
    return real(value);
}

int demo() {
    auto request = proxy;
    int denied = request(-3);
    int allowed = request(7);
    request = real;
    return denied + allowed + request(-3);
}
```

## 5. C#

Вызов `Example.Demo()`.

```csharp
using System;

static class Example {
    static int Real(int value) {
        return value * 2;
    }

    static int Proxy(int value) {
        if (value < 0) return 0;
        return Real(value);
    }

    public static int Demo() {
        Func<int, int> request = Proxy;
        int denied = request(-3);
        int allowed = request(7);
        request = Real;
        return denied + allowed + request(-3);
    }
}
```

## 6. TypeScript

Вызов `demo()`.

```typescript
function real(value: number): number {
    return value * 2;
}

function proxy(value: number): number {
    if (value < 0) return 0;
    return real(value);
}

function demo(): number {
    let request = proxy;
    const denied = request(-3);
    const allowed = request(7);
    request = real;
    return denied + allowed + request(-3);
}
```

## 7. Go

Вызов `demo()`.

```go
package main

func real(value int) int {
    return value * 2
}

func proxy(value int) int {
    if value < 0 {
        return 0
    }
    return real(value)
}

func demo() int {
    request := proxy
    denied := request(-3)
    allowed := request(7)
    request = real
    return denied + allowed + request(-3)
}
```

## 8. Rust

Вызов `demo()`.

```rust
fn real(value: i32) -> i32 {
    value * 2
}

fn proxy(value: i32) -> i32 {
    if value < 0 {
        return 0;
    }
    real(value)
}

pub fn demo() -> i32 {
    let mut request: fn(i32) -> i32 = proxy;
    let denied = request(-3);
    let allowed = request(7);
    request = real;
    denied + allowed + request(-3)
}
```

## Что показывает пример

Сумма 0 + 14 − 6 показывает, где действует ограничение. Проверку выполняет только заместитель, поэтому прямой вызов обходит её.

## Подсчёт исходников

Сравним восемь решений одной задачи. В последнем столбце число непробельных символов поделено на длину примера LMX без пробелов и переносов строк. Значение 2 означает, что исходник вдвое длиннее. [Методика подсчёта](COMPARISON_METHODOLOGY.ru.md).

| Язык | Непробельных символов | Всего символов | Строк | К размеру LMX |
|---|---:|---:|---:|---:|
| LMX | 198 | 332 | 15 | 1.00× |
| Python | 181 | 259 | 14 | 0.91× |
| Java | 346 | 493 | 20 | 1.75× |
| C++ | 209 | 290 | 16 | 1.06× |
| C# | 274 | 424 | 20 | 1.38× |
| TypeScript | 256 | 340 | 16 | 1.29× |
| Go | 217 | 315 | 20 | 1.10× |
| Rust | 220 | 323 | 18 | 1.11× |

Общая таблица серии доступна в [Excel](LMX_Comparison_10-18.xlsx) и [PDF](LMX_Comparison_10-18.pdf).

## Источники

[Вызовы методов](../LMX_semantics.ru.md#structural-call) · [Связывание и ссылки](../LMX_semantics.ru.md#binding-places) · [Границы блоков](../LMX_grammar.ru.md#levels)

- [Refactoring.Guru — Proxy in Python, conceptual example](https://refactoring.guru/design-patterns/proxy/python/example)
