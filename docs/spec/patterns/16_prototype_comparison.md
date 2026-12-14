# 16. Prototype: LMX и семь других языков

Прототип служит образцом для создания другого объекта с похожими значениями.

## Как получается результат

Метод `score` вычисляет `10 * x + y`. Через `bindFields` связываем его сначала с точкой (7, 4), затем берём эту точку за образец и меняем только `y` на 9. Получаем 74 и 79.

Вызов `Point\demo()` возвращает **153**.

## 1. LMX

<!-- counted-lmx: primary -->
```lmx
Point:
    int:
        x := 3
        y := 4
    return: int
    score:
        return: x * 10 + y
    demo:
        throws: ReceiverParent
        @:
            original := bindFields(@Point\score, (int: x := 7))
            replica := bindFields(original, (int: y := 9))
        return: original() + replica()
```

### Вариант с явным копированием

<!-- uncounted-lmx: procedural -->
```lmx
Point:
    int:
        x := 3
        y := 4
    return: int
    score:
        return: x * 10 + y
    demo:
        @: original := (merge(@Point, ()))
        original := parent(original\score)
        original\int\x := 7
        @: replica := (merge(original, ()))
        replica := parent(replica\score)
        replica\int\y := 9
        return: original\score() + replica\score()
```

### Как устроен `bindFields`

Ниже приведён фрагмент [библиотеки](LMX_Fn_Receivers/src/structures.lmx). В таблице учитывается только вызов из основного примера.

<!-- uncounted-lmx: library-implementation -->
```lmx
RxComposeData:
    @: code overlay
    return: @
    composeData:
        throws: ReceiverParent
        @: data := parent(code)
        if: data = 0
            throw: ReceiverParent()
        int: bodyIndex := sys.indexof(code data)
        @: composed := (merge(data overlay))
        return: composed[bodyIndex]

RxBindFields:
    @: operation bindings
    return: @
    bindFields:
        throws: ReceiverParent
        return: RxComposeData\composeData(operation bindings)
```

## 2. Python

Вызов `demo()`.

```python
from copy import copy

class Point:
    def __init__(self):
        self.x = 3
        self.y = 4

    def score(self):
        return self.x * 10 + self.y

def demo():
    original = Point()
    original.x = 7
    replica = copy(original)
    replica.y = 9
    return original.score() + replica.score()
```

## 3. Java

Вызов `Example.demo()`.

```java
class Example {
    static class Point {
        int x = 3, y = 4;

        int score() {
            return x * 10 + y;
        }

        Point copy() {
            Point result = new Point();
            result.x = x;
            result.y = y;
            return result;
        }
    }

    public static int demo() {
        Point original = new Point();
        original.x = 7;
        Point replica = original.copy();
        replica.y = 9;
        return original.score() + replica.score();
    }
}
```

## 4. C++

Вызов `demo()`.

```cpp
struct Point {
    int x = 3, y = 4;

    int score() const {
        return x * 10 + y;
    }
};

int demo() {
    Point original;
    original.x = 7;
    auto replica = original;
    replica.y = 9;
    return original.score() + replica.score();
}
```

## 5. C#

Вызов `Example.Demo()`.

```csharp
static class Example {
    sealed class Point {
        public int X = 3, Y = 4;

        public int Score() {
            return X * 10 + Y;
        }

        public Point Copy() {
            return (Point)MemberwiseClone();
        }
    }

    public static int Demo() {
        var original = new Point();
        original.X = 7;
        var replica = original.Copy();
        replica.Y = 9;
        return original.Score() + replica.Score();
    }
}
```

## 6. TypeScript

Вызов `demo()`.

```typescript
class Point {
    x = 3;
    y = 4;

    score(): number {
        return this.x * 10 + this.y;
    }
}

function demo(): number {
    const original = new Point();
    original.x = 7;
    const replica = Object.assign(new Point(), original);
    replica.y = 9;
    return original.score() + replica.score();
}
```

## 7. Go

Вызов `demo()`.

```go
package main

type Point struct {
    x, y int
}

func (point Point) score() int {
    return point.x * 10 + point.y
}

func demo() int {
    original := Point{3, 4}
    original.x = 7
    replica := original
    replica.y = 9
    return original.score() + replica.score()
}
```

## 8. Rust

Вызов `demo()`.

```rust
#[derive(Clone)]
struct Point {
    x: i32,
    y: i32,
}

impl Point {
    fn score(&self) -> i32 {
        self.x * 10 + self.y
    }
}

pub fn demo() -> i32 {
    let mut original = Point { x: 3, y: 4 };
    original.x = 7;
    let mut replica = original.clone();
    replica.y = 9;
    original.score() + replica.score()
}
```

## Что показывает пример

Вторая точка унаследовала уже изменённый `x` первой. При этом новое значение `y` осталось только у копии. Сумма двух результатов показывает оба свойства копирования.

## Подсчёт исходников

Сравним восемь решений одной задачи. В последнем столбце число непробельных символов поделено на длину примера LMX без пробелов и переносов строк. Значение 2 означает, что исходник вдвое длиннее. [Методика подсчёта](COMPARISON_METHODOLOGY.ru.md).

| Язык | Непробельных символов | Всего символов | Строк | К размеру LMX |
|---|---:|---:|---:|---:|
| LMX | 187 | 314 | 13 | 1.00× |
| Python | 209 | 304 | 16 | 1.12× |
| Java | 280 | 507 | 24 | 1.50× |
| C++ | 165 | 249 | 15 | 0.88× |
| C# | 273 | 457 | 21 | 1.46× |
| TypeScript | 219 | 311 | 16 | 1.17× |
| Go | 199 | 275 | 17 | 1.06× |
| Rust | 225 | 327 | 19 | 1.20× |

Общая таблица серии доступна в [Excel](LMX_Comparison_10-18.xlsx) и [PDF](LMX_Comparison_10-18.pdf).

## Источники

[Вызовы методов](../LMX_semantics.ru.md#structural-call) · [Связывание и ссылки](../LMX_semantics.ru.md#binding-places) · [Границы блоков](../LMX_grammar.ru.md#levels)

- [Refactoring.Guru — Prototype](https://refactoring.guru/design-patterns/prototype)
- [Refactoring.Guru — Prototype in Python](https://refactoring.guru/design-patterns/prototype/python/example)
