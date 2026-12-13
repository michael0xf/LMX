# 014. Blackboard

Independent knowledge sources read a shared blackboard and add applicable facts.

## Example

The board contains raw=4. Expert A derives normalized=5; expert B derives result=10. The scheduler tries B before A.

**Result** — 10; another pass is required after normalized is added.

Two monotonic rules on a positive fixture. Arbitrary rules require an agenda, conflict, and termination policy; zero is a domain marker for a missing fact, rather than LMX uninit.

## LMX

```lmx
Board:
    int:
        raw := 4
        normalized := 0
        result := 0

Experts:
    @: board := @Board
    return: int
    normalize:
        if: board\int\normalized = 0
            board\int\normalized := board\int\raw + 1
            return: 1
        return: 0
    derive:
        if: board\int\normalized != 0 && board\int\result = 0
            board\int\result := board\int\normalized * 2
            return: 1
        return: 0
    demo:
        board\int\normalized := 0
        board\int\result := 0
        int: changed := 1
        while: changed != 0
            changed := derive() + normalize()
        return: board\int\result
```

Call `Experts\demo()`. The board and knowledge sources live in one Message; only its sequential executor changes the shared graph.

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

[Separate listing](examples/go/014_blackboard.go)

## Comparison

The B→A order demonstrates the difference from a fixed filter chain. A knowledge source checks applicability; the controller repeats the pass until no changes occur.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 397 | 25 |
| Java | 351 | 18 |
| Go | 325 | 18 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Daniel D. Corkill — Blackboard Systems](https://dancorkill.com/pubs/ai-expert.pdf) — The author's article on knowledge sources, the blackboard, and control.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
