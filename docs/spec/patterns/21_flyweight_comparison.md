# 21. Flyweight: LMX и семь других языков

Приспособленец позволяет многим объектам пользоваться общей неизменной частью данных.

## Как получается результат

Вид знака определяет ширину. По ключу 0 дважды получаем один тонкий знак шириной 2, по ключу 1 — широкий знак шириной 3. Место на строке передаём отдельно. Метод `render` вычисляет `10 * width + position`.

Вызов `glyphs\drawing\demo()` возвращает **81**.

## 1. LMX

<!-- counted-lmx: primary -->
```lmx
glyphs:
    int: kind
    return: @
    immutable: thin: int: width := 2
    immutable: thick: int: width := 3
    get:
        if: kind = 0
            return: @thin
        return: @thick
    drawing:
        @: glyph
        int: position
        return: int
        render:
            return: glyph\int\width * 10 + position
        demo:
            @:
                first := get(0)
                second := get(0)
                third := get(1)
            return: render(first 3) + render(second 7) + render(third 1)
```

## 2. Python

Вызов `demo()`.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Glyph:
    width: int

thin = Glyph(width=2)
thick = Glyph(width=3)

def get(kind):
    return thin if kind == 0 else thick

def render(glyph, position):
    return glyph.width * 10 + position

def demo():
    first = get(0)
    second = get(0)
    third = get(1)
    return render(first, 3) + render(second, 7) + render(third, 1)
```

## 3. Java

Вызов `Example.demo()`.

```java
class Example {
    record Glyph(int width) {}
    static final Glyph thin = new Glyph(2);
    static final Glyph thick = new Glyph(3);

    static Glyph get(int kind) {
        return kind == 0 ? thin : thick;
    }

    static int render(Glyph glyph, int position) {
        return glyph.width() * 10 + position;
    }

    static int demo() {
        Glyph first = get(0);
        Glyph second = get(0);
        Glyph third = get(1);
        return render(first, 3) + render(second, 7) + render(third, 1);
    }
}
```

## 4. C++

Вызов `demo()`.

```cpp
struct Glyph {
    const int width;
};

const Glyph thin{2}, thick{3};

const Glyph& get(int kind) {
    return kind == 0 ? thin : thick;
}

int render(const Glyph& glyph, int position) {
    return glyph.width * 10 + position;
}

int demo() {
    const auto& first = get(0);
    const auto& second = get(0);
    const auto& third = get(1);
    return render(first, 3) + render(second, 7) + render(third, 1);
}
```

## 5. C#

Вызов `Example.Demo()`.

```csharp
static class Example {
    sealed record Glyph(int Width);
    static readonly Glyph thin = new(2);
    static readonly Glyph thick = new(3);

    static Glyph Get(int kind) {
        return kind == 0 ? thin : thick;
    }

    static int Render(Glyph glyph, int position) {
        return glyph.Width * 10 + position;
    }

    public static int Demo() {
        var first = Get(0);
        var second = Get(0);
        var third = Get(1);
        return Render(first, 3) + Render(second, 7) + Render(third, 1);
    }
}
```

## 6. TypeScript

Вызов `demo()`.

```typescript
type Glyph = Readonly<{ width: number }>;
const thin: Glyph = Object.freeze({ width: 2 });
const thick: Glyph = Object.freeze({ width: 3 });

function get(kind: number): Glyph {
    return kind === 0 ? thin : thick;
}

function render(glyph: Glyph, position: number): number {
    return glyph.width * 10 + position;
}

function demo(): number {
    const first = get(0);
    const second = get(0);
    const third = get(1);
    return render(first, 3) + render(second, 7) + render(third, 1);
}
```

## 7. Go

Вызов `demo()`.

```go
package main

type Glyph struct {
    width int
}

var thin, thick = Glyph{2}, Glyph{3}

func get(kind int) *Glyph {
    if kind == 0 {
        return &thin
    }
    return &thick
}

func render(glyph *Glyph, position int) int {
    return glyph.width*10 + position
}

func demo() int {
    first := get(0)
    second := get(0)
    third := get(1)
    return render(first, 3) + render(second, 7) + render(third, 1)
}
```

## 8. Rust

Вызов `demo()`.

```rust
struct Glyph {
    width: i32,
}

static THIN: Glyph = Glyph { width: 2 };
static THICK: Glyph = Glyph { width: 3 };

fn get(kind: i32) -> &'static Glyph {
    if kind == 0 { &THIN } else { &THICK }
}

fn render(glyph: &Glyph, position: i32) -> i32 {
    glyph.width * 10 + position
}

pub fn demo() -> i32 {
    let first = get(0);
    let second = get(0);
    let third = get(1);
    render(first, 3) + render(second, 7) + render(third, 1)
}
```

## Что показывает пример

Для позиций 3, 7 и 1 получаются 23, 27 и 31. Два описания знаков позволили представить три разных положения на строке.

## Подсчёт исходников

Сравним восемь решений одной задачи. В последнем столбце число непробельных символов поделено на длину примера LMX без пробелов и переносов строк. Значение 2 означает, что исходник вдвое длиннее. [Методика подсчёта](COMPARISON_METHODOLOGY.ru.md).

| Язык | Непробельных символов | Всего символов | Строк | К размеру LMX |
|---|---:|---:|---:|---:|
| LMX | 293 | 529 | 21 | 1.00× |
| Python | 309 | 396 | 20 | 1.05× |
| Java | 354 | 517 | 20 | 1.21× |
| C++ | 312 | 411 | 20 | 1.06× |
| C# | 359 | 522 | 20 | 1.23× |
| TypeScript | 391 | 495 | 18 | 1.33× |
| Go | 303 | 418 | 25 | 1.03× |
| Rust | 328 | 444 | 21 | 1.12× |

Общая таблица этой пятёрки доступна в [Excel](LMX_Comparison_19-23.xlsx) и [PDF](LMX_Comparison_19-23.pdf).

## Источники

[Вызовы методов](../LMX_semantics.ru.md#structural-call) · [Связывание и ссылки](../LMX_semantics.ru.md#binding-places) · [Границы блоков](../LMX_grammar.ru.md#levels)

- [Refactoring.Guru — Flyweight in Python, conceptual example](https://refactoring.guru/design-patterns/flyweight/python/example)
