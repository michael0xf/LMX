# 04. Adapter: LMX and seven other languages

November 21, 2026 · Aligned with the documentation in docs

## Task and scope

As in Python, legacy_subtract accepts right,left; the subtract adapter exposes left,right and explicitly swaps the two values. demo resides in adapter and calls subtract directly.

**Expected result: 5.**

The adapter actually delegates to the legacy method after reordering the arguments. The external single-use callable variable has been removed in every language. Storing an arbitrary replaceable external implementation is not specified as a separate requirement.

## LMX architecture

In Python, legacy_subtract and subtract use different parameter orders. LMX therefore retains two DATA scopes: legacy and adapter. demo resides beside the adapter and calls it directly.

The structure provides the shared DATA of related methods. A method accesses the fields it needs; the remaining fields do not require a separate wrapper for demo. An ordinary reference `@: name method` retains method without calling it; `name(...)` calls the selected Structure. The program still uses the types of declared fields and the rules of specific calls. [Binding and references](../LMX_semantics.en.md#binding-places)

A blank line closes the root syntactic block. An internal `---` is retained where the enclosing structure must continue. `node\` selects a lexical relationship, rather than a traversal to parent. [Block boundaries](../LMX_grammar.en.md#levels)

## Source measurements

The main metric is the **number of non-whitespace characters**: `sum(not ch.isspace() for ch in code)`. Whitespace is excluded only from the measurement; the source retains its required formatting. The total size and number of physical lines are also provided. Normalization: LF, no leading or trailing blank lines, and one LF after the final line.

The entire displayed listing is counted: declarations, imports, required language wrappers, methods, and the demonstration. The external invocation, main, printing, test harness, Markdown, and runtime/standard-library implementation are excluded. Names are not normalized. Python omits optional annotations; equivalent static guarantees are not claimed. The table measures these programs, rather than a theoretical minimum for each language.

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 163 | 251 | 15 | 1.00× |
| Python | 160 | 194 | 10 | 0.98× |
| Java | 203 | 289 | 13 | 1.25× |
| C++ | 165 | 207 | 11 | 1.01× |
| C# | 209 | 308 | 17 | 1.28× |
| TypeScript | 217 | 262 | 11 | 1.33× |
| Go | 179 | 225 | 13 | 1.10× |
| Rust | 165 | 211 | 11 | 1.01× |

A ratio greater than 1 means a longer listing by non-whitespace character count.

## 1. LMX

```lmx
legacy:
    int: right
    int: left
    return: int
    subtract:
        return: left - right

adapter:
    int: left
    int: right
    return: int
    subtract:
        return: legacy\subtract(right; left)
    demo:
        return: subtract(8; 3)
```
External invocation: `adapter\demo()`. It is excluded from the measurement.

The two DATA scopes describe two different input orders. subtract(8;3) in adapter receives left=8,right=3. The call legacy\subtract(right;left) sends 3 to the first legacy input, right, and 8 to the second, left. The result is 8 − 3 = 5. The result and argument declarations are used by the group's methods, including demo. A separate signature description, import, and an additional Demo are unnecessary. Without adaptation, a direct legacy\subtract(8;3) would produce 3 − 8 = −5.

adapter.subtract receives left = 8 and right = 3, then passes the values to legacy in reverse order: right = 3, left = 8. The result is 5. A direct legacy.subtract(8; 3) would produce −5.

## 2. Python

```python
def legacy_subtract(right, left):
    return left - right


def subtract(minuend, subtrahend):
    return legacy_subtract(right=subtrahend, left=minuend)


def demo():
    return subtract(8, 3)
```
External invocation: `demo()`. It is excluded from the measurement.

## 3. Java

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
External invocation: `Example.demo()`. It is excluded from the measurement.

## 4. C++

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
External invocation: `demo()`. It is excluded from the measurement.

## 5. C#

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
External invocation: `Example.Demo()`. It is excluded from the measurement.

## 6. TypeScript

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
External invocation: `demo()`. It is excluded from the measurement.

## 7. Go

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
External invocation: `demo()`. It is excluded from the measurement.

## 8. Rust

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
External invocation: `demo()`. It is excluded from the measurement.

## Changes in this revision

The direct parameter-order adapter is preserved without additional callable wrappers. Links to the rules have been moved to docs.

The other seven listings are unchanged from the uploaded archive.

## Verification

LMX was checked against the rules in docs: DATA/CODE roles, arguments, binding, lexical node, and syntactic boundaries. For copy/merge, the result stream and explicit grouping are taken into account. The expected results refer to this model.

The original revision reported execution of Python, Java, C++, and TypeScript and static inspection of C#, Go, and Rust. Their listings are unchanged; this revision claims no new runs. The LMX core was not run here.

The metrics are recalculated directly from the eight main source blocks. The external invocation and test harness are excluded.

## Sources for rules and examples

- [Binding](../LMX_semantics.en.md#binding-places), [structural calls](../LMX_semantics.en.md#structural-call), and the optional standalone [`Name :: DATA` contract](../LMX_semantics.en.md#fn-signature).
- [Supplied declarations](../LMX_semantics.en.md#declaration-arguments) and [importing root const declarations](../LMX_semantics.en.md#import-receiver).
- [A blank line closes a root block](../LMX_grammar.en.md#levels).

Previously used online examples of the pattern's roles are retained as sources. The programs shown are adaptations of a shared scenario, rather than verbatim copies or measurements of those pages' length.

- [Refactoring.Guru — Adapter in Python, original conceptual examples](https://refactoring.guru/design-patterns/adapter/python/example)
