# 21. Flyweight: LMX and seven other languages

November 20, 2026. Updated November 22, 2026. Series continuation: patterns 19–23.

## Task

A prepared pool contains two glyph kinds: thin with width 2 and thick with width 3. The valid keys are 0 and 1. get returns the same reference again for the same key. render receives the position separately and computes width * 10 + position. Two uses of thin at positions 3 and 7 and one use of thick at position 1 produce 81.

**External LMX invocation:** `glyphs\drawing\demo()`. **Expected result: 81.**

In all eight versions, the pool is fixed and prepared with exactly two kinds; there is no dynamic cache, eviction, or parsing of new keys. Positions remain external values. width represents a potentially large set of shared glyph data: this small example demonstrates state separation and identity, rather than a measured memory saving. The shared data does not change after creation; in Go this is an API contract, because the field is technically writable within the package. The other versions use their corresponding immutability or read-only access facilities.

## LMX architecture

`glyphs` contains the shared `thin` and `thick` objects, the `get` method that selects them, and the nested `drawing` group. Calls to `get(0)` and `get(1)` inside `drawing` find the method through lexical visibility. `render` receives a glyph reference and an external position; the position is not written into the glyph itself. The DATA of `render` and `demo` is `drawing`, while the DATA of `get` is `glyphs`.

LMX and Python use a named `width` field: in LMX it belongs to an `immutable` structure, and in Python to a `@dataclass(frozen=True)`. The field can be part of a richer set of shared properties. `immutable` protects the glyph's contents; constancy of the name alone is insufficient for that promise. Returning and assigning a structural reference preserve identity; copying through `copy` is unnecessary here.

There are no blank lines inside `glyphs`: under the accepted rule, a blank line would close the entire root block. The final `return` is at the declaration level of `demo` and ends its body. Spaces in `render(first 3)` separate two positional arguments. [Binding](../LMX_semantics.en.md#binding-places) · [Import](../LMX_semantics.en.md#import-receiver) · [Block boundaries](../LMX_grammar.en.md#levels)

## Source measurements

The main metric is **non-whitespace characters**: `sum(not ch.isspace() for ch in code)`. The total size and number of physical lines are also shown. Normalization: LF, no leading or trailing blank lines, and one LF at the end.

The measurement includes the entire displayed source, imports, required language wrappers, and `demo`. External invocation, `main`, printing the result, the test harness, and standard-library/runtime implementation are excluded. Names are not normalized. Python is written without optional type annotations. The comparison covers specific implementations of one task; it does not assess performance or equivalent static guarantees.

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 281 | 490 | 20 | 1.00× |
| Python | 309 | 396 | 20 | 1.10× |
| Java | 354 | 517 | 20 | 1.26× |
| C++ | 312 | 411 | 20 | 1.11× |
| C# | 359 | 522 | 20 | 1.28× |
| TypeScript | 391 | 495 | 18 | 1.39× |
| Go | 303 | 418 | 25 | 1.08× |
| Rust | 328 | 444 | 21 | 1.17× |

The combined table for these five patterns is available in [Excel](LMX_Comparison_19-23.xlsx) and [PDF](LMX_Comparison_19-23.pdf).

## 1. LMX

<!-- counted-lmx: primary -->
```lmx
glyphs:
    int: kind
    return: @
    immutable: thin: int: width 2
    immutable: thick: int: width 3
    get:
        if: kind = 0
            return: thin
        return: thick
    drawing:
        @: glyph
        int: position
        return: int
        render:
            return: glyph\width * 10 + position
        demo:
            @: first get(0)
            @: second get(0)
            @: third get(1)
            return: render(first 3) + render(second 7) + render(third 1)
```
External invocation: `glyphs\drawing\demo()`. It is excluded from the measurement.

first and second refer to the same thin; third refers to the other object, thick. The calculations yield 2 * 10 + 3 = 23, 2 * 10 + 7 = 27, and 3 * 10 + 1 = 31. The shared width does not change; demo returns 81. Python additionally checks the identity of returned references, use of other positions, and rejection of ordinary assignment to `width`.

### CODE boundary correction

The indentation of the final `return` is corrected: it is inside `drawing\demo`, beside the three local references. The previous indentation placed it in the DATA of `drawing`, where those local places do not belong to the same activation. This is a scope correction; no reduction in non-whitespace characters is claimed. The expected result remains 81.

### A small variation without repeating the listing

The corrected indentation of the final return already appears in the main listing. The nonworking copy that differed by one indentation level has been removed; the explanation of the correction is retained above.


## 2. Python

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
External invocation: `demo()`. It is excluded from the measurement.

## 3. Java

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
External invocation: `Example.demo()`. It is excluded from the measurement.

## 4. C++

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
External invocation: `demo()`. It is excluded from the measurement.

## 5. C#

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
External invocation: `Example.Demo()`. It is excluded from the measurement.

## 6. TypeScript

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
External invocation: `demo()`. It is excluded from the measurement.

## 7. Go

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
External invocation: `demo()`. It is excluded from the measurement.

## 8. Rust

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
External invocation: `demo()`. It is excluded from the measurement.

## Verification

This revision checks the LMX listing's consistency with the documents in `docs`, explicit grouping of copy/composition results wherever a single object is required, and links to the language rules. The expected LMX result follows from the scenario shown; the core was not run.

The Python, Java, C++, C#, TypeScript, Go, and Rust listings are retained from the original comparison. The original revision's execution reports refer to that verification; this documentation update does not present them as new runs. Sizes are recalculated from the listings in the current file.

## Sources

Online examples were used to check the pattern's roles. The programs shown are independent adaptations of a shared scenario, rather than measurements of the source length on those pages.

- [Refactoring.Guru — Flyweight in Python, conceptual example](https://refactoring.guru/design-patterns/flyweight/python/example)
