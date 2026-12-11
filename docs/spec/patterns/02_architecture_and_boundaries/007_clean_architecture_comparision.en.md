# 007. Clean Architecture

Domain policy and the use case are separated from the external presentation.

## Example

With income 100 and expenses 60, the rule requires a remaining balance of at least 30; the external presenter converts the decision to code 200.

**Result** — 200; for income 70 and expenses 60, 422.

The numeric response is the presenter's work, rather than an HTTP transmission. Authentication, storage, and compile-time module enforcement are not shown.

## LMX

```lmx
Policy:
    int: income
    int: expense
    return: int
    eligible:
        return: income - expense >= 30

Presenter:
    int: decision
    return: int
    render:
        if: decision != 0
            return: 200
        return: 422

UseCase:
    int: income
    int: expense
    @: output
    return: int
    execute:
        return: output(decision := Policy\eligible(income expense))
    demo:
        return: execute(100, 60, @Presenter\render)
```

Call `UseCase\demo()`. output(decision:int)→int is the external presentation port; the business rule does not read the HTTP profile or GUI. November 23 simplification: income/expense use ordinary autofill; the predicate still sees both actual values.

[Separate listing](examples/lmx/007_clean_architecture.lm3)

## Java

```java
class Example {
    interface Output { int present(boolean decision); }
    static boolean eligible(int income, int expense) { return income - expense >= 30; }
    static int execute(int income, int expense, Output output) {
        return output.present(eligible(income, expense));
    }
    static int render(boolean decision) { return decision ? 200 : 422; }
    static int demo() { return execute(100, 60, Example::render); }
}
```

[Separate listing](examples/java/007_clean_architecture.java)

## Go

```go
package main
func eligible(income, expense int) bool { return income-expense >= 30 }
func execute(income, expense int, output func(bool) int) int {
    return output(eligible(income, expense))
}
func render(decision bool) int { if decision { return 200 }; return 422 }
func demo() int { return execute(100, 60, render) }
```

[Separate listing](examples/go/007_clean_architecture.go)

## Comparison

The dependency direction toward policy/use case matters. One file shows the relationships; absence of references into UI is checked using separate modules in a real project.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 300 | 22 |
| Java | 341 | 9 |
| Go | 268 | 7 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Robert C. Martin — The Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html) — The dependency rule and use cases.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
