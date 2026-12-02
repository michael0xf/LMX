# 007. Clean Architecture

Domain policy and the use case are separated from the external presentation.

## Shared scenario

With income 100 and expenses 60, the rule requires a remaining balance of at least 30; the external presenter converts the decision to code 200.

**Expected observation:** 200; for income 70 and expenses 60, 422.

**Comparison scope:** The scenario's core. The numeric response is the presenter's work, rather than an HTTP transmission. Authentication, storage, and compile-time module enforcement are not shown.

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
        return: output(decision := Policy\eligible(income; expense))
    demo:
        return: execute(100; 60; @Presenter\render)
```

Call UseCase\demo(). output(decision:int)→int is the external presentation port; the business rule does not read the HTTP profile or GUI. November 23 simplification: income/expense use ordinary autofill; the predicate still sees both actual values.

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

Core listing; external call Example.demo(), if defined. External ports are described in the scenario's scope.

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

Package listing; external call demo(), if defined. main and the transport host are excluded from the measurement.

[Separate listing](examples/go/007_clean_architecture.go)

## LMX walkthrough

Call UseCase\demo(). output(decision:int)→int is the external presentation port; the business rule does not read the HTTP profile or GUI. November 23 simplification: income/expense use ordinary autofill; the predicate still sees both actual values.

## Comparison

The dependency direction toward policy/use case matters. One file shows the relationships; absence of references into UI is checked using separate modules in a real project.

### Small notation variants

Positional arguments can be written as named arguments, and a Boolean return can use if/return. Such local changes to notation and calls to already displayed leaf methods are not repeated as full listings.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 301 | 22 |
| Java | 341 | 9 |
| Go | 268 | 7 |

The measurement includes all displayed code and comments; only whitespace is excluded. This is the listing size, rather than speed or full system size. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an LMX advantage: each method's possible outcomes are visible. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Domain policy and the use case are separated from the outer presentation.

**Scenario.** For income 100 and expense 60, the policy requires at least 30 remaining; an outer presenter maps the decision to 200.

**Expected observation.** 200; income 70 and expense 60 produce 422.

**LMX.** Call UseCase\demo(). output(decision:int)→int is an outer presentation port; the business rule does not read an HTTP profile or GUI.

**Comparison.** The key is dependency direction toward policy/use cases. The single-file example shows links; project modules enforce the boundary.

**Scope and limitations.** The numeric response belongs to the presenter; it does not send HTTP. Authentication, storage, and compile-time module enforcement are excluded.

### Dependencies and execution boundaries

- **LMX:** Call UseCase\demo(). output(decision:int)→int is an outer presentation port; the business rule does not read an HTTP profile or GUI.
- **Java:** Core listing; call Example.demo() when supplied. External ports are described in the scenario boundary.
- **Go:** Package listing; call demo() when supplied. main and the transport host are excluded.

## Sources

- [Robert C. Martin — The Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html) — The dependency rule and use cases.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Verification

The documentation archive contains no LMX runtime; execution is not claimed. Applicable separate checks of comparison-language implementations and sources are recorded in the [general report](../VALIDATION.md).
