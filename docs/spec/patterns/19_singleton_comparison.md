# 19. Singleton: LMX и семь других языков

Одиночка даёт разным частям программы доступ к одному экземпляру.

## Как получается результат

Дважды запрашиваем настройки. Через первую ссылку записываем 7 в поле `value`, затем читаем его через вторую.

Вызов `Demo\run()` возвращает **7**.

## 1. LMX

```lmx
Settings:
    int: value := 0
    return: @
    get:
        return: @Settings

Demo:
    return: int
    run:
        @:
            first := Settings\get()
            second := Settings\get()
        first\int\value := 7
        return: second\int\value
```

## 2. Python

Вызов `demo()`.

```python
class Settings:
    value = 0

settings = Settings()

def get():
    return settings

def demo():
    first = get()
    second = get()
    first.value = 7
    return second.value
```

## 3. Java

Вызов `Example.demo()`.

```java
class Example {
    static class Settings {
        int value;
    }

    static final Settings settings = new Settings();

    static Settings get() {
        return settings;
    }

    static int demo() {
        Settings first = get();
        Settings second = get();
        first.value = 7;
        return second.value;
    }
}
```

## 4. C++

Вызов `demo()`.

```cpp
struct Settings {
    int value = 0;
};

Settings settings;

Settings& get() {
    return settings;
}

int demo() {
    auto& first = get();
    auto& second = get();
    first.value = 7;
    return second.value;
}
```

## 5. C#

Вызов `Example.Demo()`.

```csharp
static class Example {
    sealed class Settings {
        public int Value;
    }

    static readonly Settings settings = new Settings();

    static Settings Get() {
        return settings;
    }

    public static int Demo() {
        var first = Get();
        var second = Get();
        first.Value = 7;
        return second.Value;
    }
}
```

## 6. TypeScript

Вызов `demo()`.

```typescript
class Settings {
    value = 0;
}

const settings = new Settings();

function get(): Settings {
    return settings;
}

function demo(): number {
    const first = get();
    const second = get();
    first.value = 7;
    return second.value;
}
```

## 7. Go

Вызов `demo()`.

```go
package main

type Settings struct {
    value int
}

var settings Settings

func get() *Settings {
    return &settings
}

func demo() int {
    first := get()
    second := get()
    first.value = 7
    return second.value
}
```

## 8. Rust

Вызов `demo()`.

```rust
use std::{cell::Cell, rc::Rc};

struct Settings {
    value: Cell<i32>,
}

thread_local! {
    static SETTINGS: Rc<Settings> = Rc::new(Settings { value: Cell::new(0) });
}

fn get() -> Rc<Settings> {
    SETTINGS.with(Rc::clone)
}

pub fn demo() -> i32 {
    let first = get();
    let second = get();
    first.value.set(7);
    second.value.get()
}
```

## Что показывает пример

Вторая ссылка видит запись первой. Обе относятся к одним и тем же настройкам в пределах этого последовательного контекста.

## Подсчёт исходников

Сравним восемь решений одной задачи. В последнем столбце число непробельных символов поделено на длину примера LMX без пробелов и переносов строк. Значение 2 означает, что исходник вдвое длиннее. [Методика подсчёта](COMPARISON_METHODOLOGY.ru.md).

| Язык | Непробельных символов | Всего символов | Строк | К размеру LMX |
|---|---:|---:|---:|---:|
| LMX | 154 | 257 | 14 | 1.00× |
| Python | 127 | 179 | 13 | 0.82× |
| Java | 213 | 335 | 18 | 1.38× |
| C++ | 155 | 215 | 16 | 1.01× |
| C# | 224 | 349 | 18 | 1.45× |
| TypeScript | 181 | 245 | 16 | 1.18× |
| Go | 164 | 227 | 18 | 1.06× |
| Rust | 274 | 351 | 20 | 1.78× |

Общая таблица этой пятёрки доступна в [Excel](LMX_Comparison_19-23.xlsx) и [PDF](LMX_Comparison_19-23.pdf).

## Источники

[Вызовы методов](../LMX_semantics.ru.md#structural-call) · [Связывание и ссылки](../LMX_semantics.ru.md#binding-places) · [Границы блоков](../LMX_grammar.ru.md#levels)

- [Refactoring.Guru — Singleton](https://refactoring.guru/design-patterns/singleton)
- [Refactoring.Guru — Singleton in Python](https://refactoring.guru/design-patterns/singleton/python/example)
