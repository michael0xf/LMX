# 19. Singleton: LMX and seven other languages

November 20, 2026. Updated November 21, 2026. Series continuation: patterns 19–23.

## Task

Within one sequential context, obtain Settings twice, write value = 7 through the first reference, and read 7 through the second. Repeated access does not copy the state.

**External LMX invocation:** `Demo\run()`. **Expected result: 7.**

The uniqueness scope is one provider in one sequential context; in LMX this is one Message. This is an example of a single provided object, rather than a prohibition on deliberately creating or copying another object. Cross-process uniqueness and concurrent initialization are outside the scenario. In Rust, the context is represented by thread_local; the Rc reference is cloned, rather than Settings, and Cell provides a mutable scalar field without locks. The other programs are also considered only within one sequential context.

## LMX architecture

The named Structure Settings is already a single object in the LMX graph. get returns that exact Structure; neither `copy` nor `merge` is called. As in the Python provider with a single settings, first and second denote the same object. A separate instance-container class is unnecessary.

The consistent rules are applied: a method's DATA is its actual parent; ordinary references retain the selected Structures; unmarked declarations use their own or lexical context; only a receiving `dynamic` permits a same-named caller source. Ordinary dependencies are passed as explicit arguments. `node\` selects a lexical relationship. A blank line closes a root block. [Binding](../LMX_semantics.en.md#binding-places) · [Import](../LMX_semantics.en.md#import-receiver) · [Block boundaries](../LMX_grammar.en.md#levels)

## Source measurements

The main metric is **non-whitespace characters**: `sum(not ch.isspace() for ch in code)`. The total size and number of physical lines are also shown. Normalization: LF, no leading or trailing blank lines, and one LF at the end.

The measurement includes the entire displayed source, imports, required language wrappers, and `demo`. External invocation, `main`, printing the result, the test harness, and standard-library/runtime implementation are excluded. Names are not normalized. Python is written without optional type annotations. The comparison covers specific implementations of one task; it does not assess performance or equivalent static guarantees.

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 141 | 226 | 13 | 1.00× |
| Python | 127 | 179 | 13 | 0.90× |
| Java | 213 | 335 | 18 | 1.51× |
| C++ | 155 | 215 | 16 | 1.10× |
| C# | 224 | 349 | 18 | 1.59× |
| TypeScript | 181 | 245 | 16 | 1.28× |
| Go | 164 | 227 | 18 | 1.16× |
| Rust | 274 | 351 | 20 | 1.94× |

The combined table for these five patterns is available in [Excel](LMX_Comparison_19-23.xlsx) and [PDF](LMX_Comparison_19-23.pdf).

## 1. LMX

```lmx
Settings:
    int: value 0
    return: @
    get:
        return: Settings

Demo:
    return: int
    run:
        @: first Settings\get()
        @: second Settings\get()
        first\value := 7
        return: second\value
```
External invocation: `Demo\run()`. It is excluded from the measurement.

Both get calls return the same Settings. A direct write to first\value changes its field, so second\value reads 7. Each demo explicitly writes 7, so a repeated run produces the same result. The check additionally changes the field through the second reference and reads it through the first.

## 2. Python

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
External invocation: `demo()`. It is excluded from the measurement.

## 3. Java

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
External invocation: `Example.demo()`. It is excluded from the measurement.

## 4. C++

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
External invocation: `demo()`. It is excluded from the measurement.

## 5. C#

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
External invocation: `Example.Demo()`. It is excluded from the measurement.

## 6. TypeScript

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
External invocation: `demo()`. It is excluded from the measurement.

## 7. Go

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
External invocation: `demo()`. It is excluded from the measurement.

## 8. Rust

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
External invocation: `demo()`. It is excluded from the measurement.

## Verification

This revision checks the LMX listing's consistency with the documents in `docs`, explicit grouping of copy/composition results wherever a single object is required, and links to the language rules. The expected LMX result follows from the scenario shown; the core was not run.

The Python, Java, C++, C#, TypeScript, Go, and Rust listings are retained from the original comparison. The original revision's execution reports refer to that verification; this documentation update does not present them as new runs. Sizes are recalculated from the listings in the current file.

## Sources

Online examples were used to check the pattern's roles. The programs shown are independent adaptations of a shared scenario, rather than measurements of the source length on those pages.

- [Refactoring.Guru — Singleton](https://refactoring.guru/design-patterns/singleton)
- [Refactoring.Guru — Singleton in Python](https://refactoring.guru/design-patterns/singleton/python/example)
