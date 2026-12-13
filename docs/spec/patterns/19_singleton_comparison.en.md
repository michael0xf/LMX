# 19. Singleton: LMX and seven other languages

Singleton gives different parts of a program access to one instance.

## How the example works

We request the settings twice, write 7 to `value` through the first reference, then read it through the second.

The call `Demo\run()` returns **7**.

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

Call `demo()`.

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

Call `Example.demo()`.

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

Call `demo()`.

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

Call `Example.Demo()`.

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

Call `demo()`.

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

Call `demo()`.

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

Call `demo()`.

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

## What the example shows

The second reference sees the update through the first. Both refer to the same settings within this sequential context.

## Source measurements

Compare the eight solutions to the same task. The last column divides each listing’s non-whitespace character count by the count for LMX. A ratio of 2 means the listing is twice as long. [Counting rules](COMPARISON_METHODOLOGY.en.md).

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 154 | 257 | 14 | 1.00× |
| Python | 127 | 179 | 13 | 0.82× |
| Java | 213 | 335 | 18 | 1.38× |
| C++ | 155 | 215 | 16 | 1.01× |
| C# | 224 | 349 | 18 | 1.45× |
| TypeScript | 181 | 245 | 16 | 1.18× |
| Go | 164 | 227 | 18 | 1.06× |
| Rust | 274 | 351 | 20 | 1.78× |

The combined table for these five patterns is available in [Excel](LMX_Comparison_19-23.xlsx) and [PDF](LMX_Comparison_19-23.pdf).

## Sources

[Method calls](../LMX_semantics.en.md#structural-call) · [Binding and references](../LMX_semantics.en.md#binding-places) · [Block boundaries](../LMX_grammar.en.md#levels)

- [Refactoring.Guru — Singleton](https://refactoring.guru/design-patterns/singleton)
- [Refactoring.Guru — Singleton in Python](https://refactoring.guru/design-patterns/singleton/python/example)
