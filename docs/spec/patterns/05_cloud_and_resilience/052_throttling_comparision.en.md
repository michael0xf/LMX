# 052. Throttling

Admission limits the number of requests within a fixed time window.

## Example

The limit is two requests per window of length 10. Requests arrive at times 0,1,2,10.

**Result** — allow results: 1,1,0,1.

A fixed window permits a burst at the boundary between adjacent windows. This is not a token bucket, a sliding window, or a distributed quota.

## LMX

```lmx
ThrottleMessage:
    int:
        now
        window := -1
        count := 0
    return: int
    allow:
        int: current := now / 10
        if: current != node\int\window
            node\int\window := current
            node\int\count := 0
        if: node\int\count >= 2
            return: 0
        node\int\count += 1
        return: 1
```

Each [message handler](../MESSAGE_HTTP_PROFILE.md) owns its data and processes requests one at a time. `post` delivers a request to its destination and associates it with the reply.

now:int is nondecreasing integer time; division is integer division. Calls run sequentially within one owner. The HTTP profile maps allow=0 to the chosen admission rejection, such as 429, and does not execute the business operation.

[Standalone listing](examples/lmx/052_throttling.lm3)

## Go

```go
type Throttle struct { window, count int }
func (t *Throttle) Allow(now int) bool {
    current := now / 10
    if current != t.window { t.window = current; t.count = 0 }
    if t.count >= 2 { return false }
    t.count++; return true
}
```

now:int is nondecreasing integer time; division is integer division. Calls run sequentially within one owner. The HTTP profile maps allow=0 to the chosen admission rejection, such as 429, and does not execute the business operation. The Go fragment uses supplied functions/interfaces; the package and test runner remain shared scaffolding.

[Standalone listing](examples/go/052_throttling.go)

## C#

```csharp
sealed class Throttle {
    int window = -1, count;
    public bool Allow(int now) {
        int current = now / 10;
        if (current != window) { window = current; count = 0; }
        if (count >= 2) return false;
        count++; return true;
    }
}
```

now:int is nondecreasing integer time; division is integer division. Calls run sequentially within one owner. The HTTP profile maps allow=0 to the chosen admission rejection, such as 429, and does not execute the business operation. The C# fragment uses supplied delegates; the namespace and test runner remain shared scaffolding.

[Standalone listing](examples/csharp/052_throttling.cs)

## Comparison

The algorithm and state are identical; Message prevents concurrent modification of the counter within this owner. Different owners do not automatically share a single global limit.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 197 | 15 |
| Go | 177 | 7 |
| C# | 170 | 9 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Microsoft Azure — Throttling](https://learn.microsoft.com/en-us/azure/architecture/patterns/throttling) — Admission limits the number of requests within a fixed time window.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
