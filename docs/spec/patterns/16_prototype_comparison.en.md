# 16. Prototype: LMX and seven other languages

November 20, 2026. Updated November 22, 2026. Series continuation: patterns 10–18.

## Task

Create Point(3,4), change original.x to 7, then copy that exact live instance. Change only replica.y to 9 and add the results of score = 10×x + y: 74 + 79 = 153.

**External LMX invocation:** `Point\demo()`. **Expected result: 153.**

One concrete type with two scalar fields is cloned. The example does not compare deep copying of nested mutable objects, external resources, or arbitrary subtype hierarchies. `merge` has a more general graph contract; here only the scenario shared by all programs is checked.

## LMX architecture

The main version uses `bindFields`: the shared receiver copies the source method's actual DATA, overlays defaults, and returns the corresponding method of the new copy. `original` and `replica` now represent the two Point owners as callables; their DATA is `parent(original)` and `parent(replica)`. The second call copies the first callable's configured DATA, rather than the original Point. Existing fields and behavior are retained, and input positions are not removed. [Receiver source](LMX_Fn_Receivers/src/structures.lmx) · [Contract](LMX_Fn_Receivers/API.md).

All shared receivers already belong to the same current core; no import or alternative library loading is needed. The complete LMX body of the core mechanism relevant to the example and its separate size appear below. The previous direct merge → parent → write version is also retained. In both versions, the shared observable scenario remains 74 + 79 = 153.

The consistent rules are applied: a method's DATA is its actual parent; ordinary method references use existing callables; unmarked declarations use their own or lexical context; only a receiving `dynamic` permits a same-named caller source. Ordinary dependencies are passed as explicit arguments. `node\` selects a lexical relationship. A blank line closes a root block. [Binding](../LMX_semantics.en.md#binding-places) · [Import](../LMX_semantics.en.md#import-receiver) · [Block boundaries](../LMX_grammar.en.md#levels)

## Source measurements

The main metric is **non-whitespace characters**: `sum(not ch.isspace() for ch in code)`. The total size and number of physical lines are also shown. Normalization: LF, no leading or trailing blank lines, and one LF at the end.

The measurement includes the entire displayed source, imports, required language wrappers, and `demo`. External invocation, `main`, printing the result, the test harness, and standard-library/runtime implementation are excluded. Names are not normalized. Python is written without optional type annotations. The comparison covers specific implementations of one task; it does not assess performance or equivalent static guarantees.

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 180 | 275 | 11 | 1.00× |
| Python | 209 | 304 | 16 | 1.16× |
| Java | 280 | 507 | 24 | 1.56× |
| C++ | 165 | 249 | 15 | 0.92× |
| C# | 273 | 457 | 21 | 1.52× |
| TypeScript | 219 | 311 | 16 | 1.22× |
| Go | 199 | 275 | 17 | 1.11× |
| Rust | 225 | 327 | 19 | 1.25× |

The series-wide table is available in [Excel](LMX_Comparison_10-18.xlsx) and [PDF](LMX_Comparison_10-18.pdf).

## 1. LMX

<!-- counted-lmx: primary -->
```lmx
Point:
    int: x 3
    int: y 4
    return: int
    score:
        return: x * 10 + y
    demo:
        throws: ReceiverParent
        @: original bindFields(@Point\score; (int: x 7))
        @: replica bindFields(original; (int: y 9))
        return: original() + replica()
```
External invocation: `Point\demo()`. It is excluded from the measurement.

The DATA of `original` contains (7,4); the DATA of `replica` contains (7,9). `original()` and `replica()` execute the same score over their independent owners. An additional mutation check is expressed through `parent(original)`/`parent(replica)`; the references are no longer presented as direct references to Point fields.

The overlay is combined with creation of each copy: nobody observes the intermediate states before the x/y writes in the original scenario. The first configured DATA remains the source of the second copy. `bindFields` selects the actual parent itself, so the client need not normalize the reference separately after grouping. The returned references and their results are neither new object types nor implicit activation capture.

### Previous procedural LMX — excluded from the character count

The procedural version has been updated for deep merge and retained to compare the copying mechanism. It does not run together with the main version and is excluded from its size.

<!-- uncounted-lmx: procedural -->
```lmx
Point:
    int: x 3
    int: y 4
    return: int
    score:
        return: x * 10 + y
    demo:
        @: original (merge(@Point; ()))
        original := parent(original\score)
        original\x := 7
        @: replica (merge(original; ()))
        replica := parent(replica\score)
        replica\y := 9
        return: original\score() + replica\score()
```
### Scope of the comparison across languages

| Language | What its own mechanism does | What is preserved in LMX |
| --- | --- | --- |
| LMX | `bindFields` copies the method's actual DATA, overlays field values, and returns the method of the new owner; the shared mechanism's sources are shown separately. | `x`, `y`, `score`, two independent copies, and copying of the already configured first DATA. |
| Python | `copy(original)` uses standard shallow copying; the subsequent write changes only `replica.y`. | The same state independence is obtained for the two scalar fields; deep copying of nested objects is not compared here. |
| Java | The displayed `Point.copy()` explicitly creates an object and transfers both fields; all of this application source is included in Java's size. | Transfer of both fields and changing only `y` in the second copy; LMX's shared copying mechanism does not hide application logic. |
| C++ | `auto replica = original` uses ordinary value copying of `Point` without a manually written copy constructor. | The second copy receives the current `x = 7`, `y = 4` and then changes only its own `y`. |
| C# | `MemberwiseClone()` performs standard shallow copying; the displayed `Copy()` wrapper is included in the program size. | Copying of current scalar fields and independent owners of the `score` method. |
| TypeScript | `Object.assign(new Point(), original)` transfers own fields to a new `Point`, retaining access to the class method. | All original fields and behavior are available on the new owner; overlaying `y = 9` does not change the first object. |
| Go | `replica := original` copies the struct value; the method with a `Point` receiver operates on its fields. | Both fields are retained, and the subsequent write to the second copy does not change the first. |
| Rust | `#[derive(Clone)]` generates the `Clone` implementation, and `original.clone()` copies the current fields; the generated body is excluded from the client source. | The configured state is copied, retaining `score` and the independence of the subsequent change to `y`. |

The comparison concerns behavior and the measurement boundary, rather than any obligation for LMX to reproduce class or constructor design. The core's bindFields shortens LMX's own composition; it does not perform hidden application logic. Its full source appears below. Dynamic-language methods/fields are not declared static solely for this comparison.

### bindFields implementation in the unified core — a transparent measurement boundary

Both required definitions from [structures.lmx](LMX_Fn_Receivers/src/structures.lmx) are reproduced in full below. Their dependencies are the existing `parent`, `sys\indexof`, and `merge`; neither integer specialization nor a fixed field count is hardcoded into the helper. `ReceiverParent` is the declared failure when there is no actual owner.

<!-- uncounted-lmx: library-implementation -->
```lmx
RxComposeData:
    @: code
    @: overlay
    return: @
    composeData:
        throws: ReceiverParent
        @: data parent(code)
        if: data = 0
            throw: ReceiverParent()
        int: bodyIndex sys\indexof(code; data)
        @: composed (merge(data; overlay))
        return: composed[bodyIndex]

RxBindFields:
    @: operation
    @: bindings
    return: @
    bindFields:
        throws: ReceiverParent
        return: RxComposeData\composeData(operation; bindings)
```
| Measured part | Non-whitespace characters | Lines |
| --- | ---: | ---: |
| New client, including required throws | 180 | 11 |
| Shared implementation of the two receivers | 353 | 22 |
| Previous client, separate from the new one | 226 | 14 |

The client is **46** characters shorter. No reduction is claimed when counting a standalone program together with the sources of the corresponding core mechanism: its code is presented and measured separately. As before, other languages' standard libraries/runtimes are excluded from the client table.

## 2. Python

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
External invocation: `demo()`. It is excluded from the measurement.

## 3. Java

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
External invocation: `Example.demo()`. It is excluded from the measurement.

## 4. C++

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
External invocation: `demo()`. It is excluded from the measurement.

## 5. C#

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
External invocation: `Example.Demo()`. It is excluded from the measurement.

## 6. TypeScript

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
External invocation: `demo()`. It is excluded from the measurement.

## 7. Go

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
External invocation: `demo()`. It is excluded from the measurement.

## 8. Rust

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
External invocation: `demo()`. It is excluded from the measurement.

## Verification

This revision checks the LMX listing's consistency with the documents in `docs`, explicit grouping of copy/composition results wherever a single object is required, and links to the language rules. The expected LMX result follows from the scenario shown; the core was not run.

The Python, Java, C++, C#, TypeScript, Go, and Rust listings are retained from the original comparison. The original revision's execution reports refer to that verification; this documentation update does not present them as new runs. Sizes are recalculated from the listings in the current file.

## Sources

Online examples were used to check the pattern's roles. The programs shown are independent adaptations of a shared scenario, rather than measurements of the source length on those pages.

- [Refactoring.Guru — Prototype](https://refactoring.guru/design-patterns/prototype)
- [Refactoring.Guru — Prototype in Python](https://refactoring.guru/design-patterns/prototype/python/example)


[S]: ../LMX_semantics.en.md#merge-two-forms
