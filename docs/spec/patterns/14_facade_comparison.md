# 14. Facade: LMX и семь других языков

Фасад объединяет несколько связанных операций за одним вызовом.

## Как получается результат

Метод `quote` считает стоимость заказа. Три товара по 10 дают 30. Доставка зависит от веса и зоны и стоит 2 × 2 + 1 × 5 = 9. Именованные аргументы `weight` и `zone` передают эти данные методу `fee`.

Вызов `checkout\demo()` возвращает **39**.

## 1. LMX

```lmx
checkout:
    int: quantity
    int: price
    int: weight
    int: zone
    return: int
    subtotal:
        return: quantity * price
    fee:
        return: weight * 2 + zone * 5
    quote:
        return: subtotal(quantity price) + fee(weight := weight, zone := zone)
    demo:
        return: quote(3 10 2 1)
```

## 2. Python

Вызов `demo()`.

```python
def subtotal(quantity, price):
    return quantity * price

def fee(weight, zone):
    return weight * 2 + zone * 5

def quote(quantity, price, weight, zone):
    return subtotal(quantity, price) + fee(weight, zone)

def demo():
    return quote(3, 10, 2, 1)
```

## 3. Java

Вызов `Example.demo()`.

```java
class Example {
    static int subtotal(int quantity, int price) {
        return quantity * price;
    }

    static int fee(int weight, int zone) {
        return weight * 2 + zone * 5;
    }

    static int quote(int quantity, int price, int weight, int zone) {
        return subtotal(quantity, price) + fee(weight, zone);
    }

    static int demo() {
        return quote(3, 10, 2, 1);
    }
}
```

## 4. C++

Вызов `demo()`.

```cpp
int subtotal(int quantity, int price) {
    return quantity * price;
}

int fee(int weight, int zone) {
    return weight * 2 + zone * 5;
}

int quote(int quantity, int price, int weight, int zone) {
    return subtotal(quantity, price) + fee(weight, zone);
}

int demo() {
    return quote(3, 10, 2, 1);
}
```

## 5. C#

Вызов `Example.Demo()`.

```csharp
static class Example {
    static int Subtotal(int quantity, int price) {
        return quantity * price;
    }

    static int Fee(int weight, int zone) {
        return weight * 2 + zone * 5;
    }

    static int Quote(int quantity, int price, int weight, int zone) {
        return Subtotal(quantity, price) + Fee(weight, zone);
    }

    public static int Demo() {
        return Quote(3, 10, 2, 1);
    }
}
```

## 6. TypeScript

Вызов `demo()`.

```typescript
function subtotal(quantity: number, price: number): number {
    return quantity * price;
}

function fee(weight: number, zone: number): number {
    return weight * 2 + zone * 5;
}

function quote(quantity: number, price: number, weight: number, zone: number): number {
    return subtotal(quantity, price) + fee(weight, zone);
}

function demo(): number {
    return quote(3, 10, 2, 1);
}
```

## 7. Go

Вызов `demo()`.

```go
package main

func subtotal(quantity, price int) int {
    return quantity * price
}

func fee(weight, zone int) int {
    return weight * 2 + zone * 5
}

func quote(quantity, price, weight, zone int) int {
    return subtotal(quantity, price) + fee(weight, zone)
}

func demo() int {
    return quote(3, 10, 2, 1)
}
```

## 8. Rust

Вызов `demo()`.

```rust
fn subtotal(quantity: i32, price: i32) -> i32 {
    quantity * price
}

fn fee(weight: i32, zone: i32) -> i32 {
    weight * 2 + zone * 5
}

fn quote(quantity: i32, price: i32, weight: i32, zone: i32) -> i32 {
    subtotal(quantity, price) + fee(weight, zone)
}

pub fn demo() -> i32 {
    quote(3, 10, 2, 1)
}
```

## Что показывает пример

Покупателю нужна полная сумма. Когда нужна только одна часть расчёта, `subtotal` и `fee` остаются доступны отдельно.

## Подсчёт исходников

Сравним восемь решений одной задачи. В последнем столбце число непробельных символов поделено на длину примера LMX без пробелов и переносов строк. Значение 2 означает, что исходник вдвое длиннее. [Методика подсчёта](COMPARISON_METHODOLOGY.ru.md).

| Язык | Непробельных символов | Всего символов | Строк | К размеру LMX |
|---|---:|---:|---:|---:|
| LMX | 205 | 315 | 14 | 1.00× |
| Python | 204 | 259 | 11 | 1.00× |
| Java | 274 | 401 | 17 | 1.34× |
| C++ | 236 | 307 | 15 | 1.15× |
| C# | 286 | 415 | 17 | 1.40× |
| TypeScript | 316 | 391 | 15 | 1.54× |
| Go | 244 | 317 | 17 | 1.19× |
| Rust | 235 | 311 | 15 | 1.15× |

Общая таблица серии доступна в [Excel](LMX_Comparison_10-18.xlsx) и [PDF](LMX_Comparison_10-18.pdf).

## Источники

[Вызовы методов](../LMX_semantics.ru.md#structural-call) · [Связывание и ссылки](../LMX_semantics.ru.md#binding-places) · [Границы блоков](../LMX_grammar.ru.md#levels)

- [Refactoring.Guru — Facade in Python, conceptual example](https://refactoring.guru/design-patterns/facade/python/example)
