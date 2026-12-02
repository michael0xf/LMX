# 23. Interpreter: LMX and seven other languages

November 20, 2026. Updated November 21, 2026. Series continuation: patterns 19–23.

## Task

The stored expression `(x + 3) + x` is evaluated first with `x = 2`, then with `x = 5`; the two results are added. It uses a number, one variable, and addition — the grammar is `E := Number(n) | X | Add(E,E)`. For this task, the LMX variable name `n` corresponds to `x` in the other programs.

**External LMX invocation:** `operands\example\demo()`. **Expected result: 20.**

In LMX, the expression structure is written in `calculate` and stored in the language's ordinary graph. The other programs explicitly assemble the same expression from nodes or closures in `demo`. The comparison covers implementing this stored computation with two contexts. This short LMX listing does not demonstrate a universal API for constructing arbitrary trees at runtime.

The values and results fit in int32. A separate text parser, arbitrary variable names, and overflow are outside the task. Python, C++, and Go represent nodes as closures; TypeScript uses objects with a closed-over `eval` method. Java and C# use node objects, and Rust uses an enum. Each version evaluates the inner sum, then the outer sum. No separate traversal for printing or serialization is required.

## LMX architecture

The operand is selected by actual DATA: the two-sided `left`, `depth`, `right` pattern is checked first; one-sided forms have `depth`, `right` or `left`, `depth`. `right` is one argument, including an entire group. The grouper selects occurrences without executing them; an operation consumes a value, place, or source expression according to its contract. `\left` and `\right` read the demanded values; `sys\eval` explicitly executes the source occurrence. Precedence is defined by the separate prepared `PRIORITY` property, and the result by its own `return`. [Current contract](../EXPRESSION_GROUPING.md).

The operand is selected by actual DATA: the two-sided `left`, `depth`, `right` pattern is checked first; one-sided forms have `depth`, `right` or `left`, `depth`. `right` is one argument, including an entire group. The grouper selects occurrences without executing them; an operation consumes a value, place, or source expression according to its contract. `\left` and `\right` read the demanded values; `sys\eval` explicitly executes the source occurrence. Precedence is defined by the separate prepared `PRIORITY` property, and the result by its own `return`. [Current contract](../EXPRESSION_GROUPING.md).

The nested `example` group sees `add` lexically, so no separate `import` is necessary. The DATA of `calculate` and `demo` is `example`; the DATA of `add` itself is `operands`. The `n` field does not require `demo` to read it. The single root declaration contains no blank lines that would prematurely close the block. [Binding](../LMX_semantics.en.md#binding-places) · [Block boundaries](../LMX_grammar.en.md#levels)

The operand is selected by actual DATA: the two-sided `left`, `depth`, `right` pattern is checked first; one-sided forms have `depth`, `right` or `left`, `depth`. `right` is one argument, including an entire group. The grouper selects occurrences without executing them; an operation consumes a value, place, or source expression according to its contract. `\left` and `\right` read the demanded values; `sys\eval` explicitly executes the source occurrence. Precedence is defined by the separate prepared `PRIORITY` property, and the result by its own `return`. [Current contract](../EXPRESSION_GROUPING.md).

## Source measurements

The main metric is **non-whitespace characters**: `sum(not ch.isspace() for ch in code)`. The total size and number of physical lines are also shown. Normalization: LF, no leading or trailing blank lines, and one LF at the end.

The measurement includes each language's application listing, its imports, required language wrappers, and `demo`. For LMX, the `copy: sys\OPERANDS_TEMPLATE` line is also counted, but the separately shown definition of the provided DATA fragment is excluded, just as standard-library internals are excluded for other languages. External invocation, `main`, printing the result, the test harness, and standard-library/runtime implementation are excluded. Names are not normalized. Python is written without optional type annotations. The comparison covers specific implementations of one task; it does not assess performance or equivalent static guarantees.

| Language | Non-whitespace characters | Total characters | Lines | Relative to LMX size |
|---|---:|---:|---:|---:|
| LMX | 159 | 266 | 12 | 1.00× |
| Python | 185 | 247 | 13 | 1.16× |
| Java | 406 | 540 | 23 | 2.55× |
| C++ | 312 | 404 | 21 | 1.96× |
| C# | 379 | 509 | 23 | 2.38× |
| TypeScript | 324 | 421 | 19 | 2.04× |
| Go | 286 | 381 | 21 | 1.80× |
| Rust | 340 | 502 | 24 | 2.14× |

The combined table for these five patterns is available in [Excel](LMX_Comparison_19-23.xlsx) and [PDF](LMX_Comparison_19-23.pdf).

## 1. LMX

### Application code — included in the measurement

<!-- counted-code: LMX -->
```lmx
operands:
    copy: sys\OPERANDS_TEMPLATE
    return: int
    add:
        return: \left + \right
    example:
        int: n
        return: int
        calculate:
            return: (n add 3) add n
        demo:
            return: calculate(2) + calculate(5)
```
External invocation: `operands\example\demo()`. It is excluded from the measurement.

`calculate(2)` produces `(2 + 3) + 2 = 7`, and `calculate(5)` produces `(5 + 3) + 5 = 13`. The `demo` result is `20`. Both calls use the same written expression structure; its evaluation context changes.

### Core template — shown for clarity, excluded from the measurement

<!-- uncounted-code: kernel-reference -->
```lmx
sys:
    OPERANDS_TEMPLATE:
        @: left
        int: depth
        @: right
        const: int: PRIORITY priority("+")
```
This is the DATA fragment with shared references provided in this example, rather than a user helper extracted from the listing to reduce its size. The measurement retains the cost of using it — the `copy` line in application code. Likewise, other languages count the written import but not the imported standard library's sources.

The template does not declare `return`: the result type belongs to the specific operation. Therefore, `return: int` is defined once in `operands`. The shared operand header is reused; copying does not introduce a rule for replacing same-named DATA declarations. [Call result][R] · [Receiving streams][S]

## 2. Python

```python
def number(value):
    return lambda x: value

def variable():
    return lambda x: x

def add(left, right):
    return lambda x: left(x) + right(x)

def demo():
    v = variable()
    tree = add(add(v, number(3)), v)
    return tree(2) + tree(5)
```
External invocation: `demo()`. It is excluded from the measurement.

## 3. Java

```java
interface Expr {
    int eval(int x);
}

record Number(int value) implements Expr {
    public int eval(int x) { return value; }
}

record Variable() implements Expr {
    public int eval(int x) { return x; }
}

record Add(Expr left, Expr right) implements Expr {
    public int eval(int x) { return left.eval(x) + right.eval(x); }
}

class Example {
    static int demo() {
        Expr variable = new Variable();
        Expr tree = new Add(new Add(variable, new Number(3)), variable);
        return tree.eval(2) + tree.eval(5);
    }
}
```
External invocation: `Example.demo()`. It is excluded from the measurement.

## 4. C++

```cpp
#include <functional>

using Expr = std::function<int(int)>;

Expr number(int value) {
    return [value](int) { return value; };
}

Expr variable() {
    return [](int x) { return x; };
}

Expr add(Expr left, Expr right) {
    return [left, right](int x) { return left(x) + right(x); };
}

int demo() {
    auto v = variable();
    auto tree = add(add(v, number(3)), v);
    return tree(2) + tree(5);
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 5. C#

```csharp
interface IExpr {
    int Eval(int x);
}

record Number(int Value) : IExpr {
    public int Eval(int x) => Value;
}

record Variable : IExpr {
    public int Eval(int x) => x;
}

record Add(IExpr Left, IExpr Right) : IExpr {
    public int Eval(int x) => Left.Eval(x) + Right.Eval(x);
}

static class Example {
    public static int Demo() {
        IExpr variable = new Variable();
        IExpr tree = new Add(new Add(variable, new Number(3)), variable);
        return tree.Eval(2) + tree.Eval(5);
    }
}
```
External invocation: `Example.Demo()`. It is excluded from the measurement.

## 6. TypeScript

```typescript
type Expr = { eval(x: number): number };

function number(value: number): Expr {
    return { eval: () => value };
}

function variable(): Expr {
    return { eval: x => x };
}

function add(left: Expr, right: Expr): Expr {
    return { eval: x => left.eval(x) + right.eval(x) };
}

function demo(): number {
    const v = variable();
    const tree = add(add(v, number(3)), v);
    return tree.eval(2) + tree.eval(5);
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 7. Go

```go
package main

type Expr func(int) int

func number(value int) Expr {
    return func(int) int { return value }
}

func variable() Expr {
    return func(x int) int { return x }
}

func add(left, right Expr) Expr {
    return func(x int) int { return left(x) + right(x) }
}

func demo() int {
    v := variable()
    tree := add(add(v, number(3)), v)
    return tree(2) + tree(5)
}
```
External invocation: `demo()`. It is excluded from the measurement.

## 8. Rust

```rust
enum Expr {
    Number(i32),
    Variable,
    Add(Box<Expr>, Box<Expr>),
}

impl Expr {
    fn eval(&self, x: i32) -> i32 {
        match self {
            Self::Number(value) => *value,
            Self::Variable => x,
            Self::Add(left, right) => left.eval(x) + right.eval(x),
        }
    }
}

pub fn demo() -> i32 {
    use Expr::*;
    let tree = Add(
        Box::new(Add(Box::new(Variable), Box::new(Number(3)))),
        Box::new(Variable),
    );
    tree.eval(2) + tree.eval(5)
}
```
External invocation: `demo()`. It is excluded from the measurement.

## Verification

This revision checks the LMX listing's consistency with the documents in `docs`, explicit grouping of copy/composition results wherever a single object is required, and links to the language rules. The expected LMX result follows from the scenario shown; the core was not run.

The Python, Java, C++, C#, TypeScript, Go, and Rust listings are retained from the original comparison. The original revision's execution reports refer to that verification; this documentation update does not present them as new runs. Sizes are recalculated from the listings in the current file.

## Sources

Online examples were used to check the pattern's roles. The programs shown are independent adaptations of a shared scenario, rather than measurements of the source length on those pages.

- [GoF — Interpreter, intent, grammar, participants and sample code (MIT-hosted text)](https://people.csail.mit.edu/addy/pattern/pat5c.htm)



[S]: ../LMX_semantics.en.md#merge-two-forms
[R]: ../LMX_semantics.en.md#return-in-data
