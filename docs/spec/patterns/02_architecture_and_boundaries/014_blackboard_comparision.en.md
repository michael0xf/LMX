# 014. Blackboard

Independent knowledge sources read a shared blackboard and add applicable facts.

## Shared scenario

The board contains raw=4. Expert A derives normalized=5; expert B derives result=10. The scheduler tries B before A.

**Expected observation:** 10; another pass is required after normalized is added.

**Comparison scope:** The scenario's core. Two monotonic rules on a positive fixture. Arbitrary rules require an agenda, conflict, and termination policy; zero is a domain marker for a missing fact, rather than LMX uninit.

## LMX

```lmx
Board:
    int: raw 4
    int: normalized 0
    int: result 0

Experts:
    @: board @Board
    return: int
    normalize:
        if: board\normalized = 0
            board\normalized := board\raw + 1
            return: 1
        return: 0
    derive:
        if: board\normalized != 0 && board\result = 0
            board\result := board\normalized * 2
            return: 1
        return: 0
    demo:
        board\normalized := 0
        board\result := 0
        int: changed 1
        while: changed != 0
            changed := derive() + normalize()
        return: board\result
```

Call Experts\demo(). The board and knowledge sources live in one Message; only its sequential executor changes the shared graph.

[Separate listing](examples/lmx/014_blackboard.lm3)

## Java

```java
class Example {
    static class Board { int raw = 4, normalized, result; }
    static int normalize(Board b) {
        if (b.normalized != 0) return 0;
        b.normalized = b.raw + 1;
        return 1;
    }
    static int derive(Board b) {
        if (b.normalized == 0 || b.result != 0) return 0;
        b.result = b.normalized * 2;
        return 1;
    }
    static int demo() {
        Board b = new Board(); int changed = 1;
        while (changed != 0) changed = derive(b) + normalize(b);
        return b.result;
    }
}
```

Core listing; external call Example.demo(), if defined. External ports are described in the scenario's scope.

[Separate listing](examples/java/014_blackboard.java)

## Go

```go
package main
type Board struct { Raw, Normalized, Result int }
func normalize(b *Board) int {
    if b.Normalized != 0 { return 0 }
    b.Normalized = b.Raw + 1
    return 1
}
func derive(b *Board) int {
    if b.Normalized == 0 || b.Result != 0 { return 0 }
    b.Result = b.Normalized * 2
    return 1
}
func demo() int {
    b := &Board{Raw: 4}
    changed := 1
    for changed != 0 { changed = derive(b) + normalize(b) }
    return b.Result
}
```

Package listing; external call demo(), if defined. main and the transport host are excluded from the measurement.

[Separate listing](examples/go/014_blackboard.go)

## LMX walkthrough

Call Experts\demo(). The board and knowledge sources live in one Message; only its sequential executor changes the shared graph.

## Comparison

The B→A order demonstrates the difference from a fixed filter chain. A knowledge source checks applicability; the controller repeats the pass until no changes occur.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 355 | 24 |
| Java | 351 | 18 |
| Go | 325 | 18 |

The measurement includes all displayed code and comments; only whitespace is excluded. This is the listing size, rather than speed or full system size. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an LMX advantage: each method's possible outcomes are visible. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

Independent knowledge sources read a common board and contribute applicable facts.

**Scenario.** The board starts with raw=4. Expert A derives normalized=5, expert B derives result=10. The scheduler tries B before A.

**Expected observation.** 10; another pass is required after normalized is added.

**LMX.** Call Experts\demo(). The board and knowledge sources live in one Message; only its serial executor mutates the graph.

**Comparison.** The B→A order distinguishes this from a fixed filter chain. Knowledge sources test applicability; the controller repeats until no change.

**Scope and limitations.** Two monotone rules on a positive fixture. Arbitrary rules need agenda, conflict, and termination policies; zero is a domain sentinel, not LMX uninit.

### Dependencies and execution boundaries

- **LMX:** Call Experts\demo(). The board and knowledge sources live in one Message; only its serial executor mutates the graph.
- **Java:** Core listing; call Example.demo() when supplied. External ports are described in the scenario boundary.
- **Go:** Package listing; call demo() when supplied. main and the transport host are excluded.

## Sources

- [Daniel D. Corkill — Blackboard Systems](https://dancorkill.com/pubs/ai-expert.pdf) — The author's article on knowledge sources, the blackboard, and control.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Verification

The documentation archive contains no LMX runtime; execution is not claimed. Applicable separate checks of comparison-language implementations and sources are recorded in the [general report](../VALIDATION.md).
