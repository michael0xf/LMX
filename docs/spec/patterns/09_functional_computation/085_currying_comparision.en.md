# 085. Currying

Independent saved prefixes: a direct environment and shared curry.

## Example

Declare addition and create independent prefixes 5 and 100 through staged curry or partial. add5 is used twice; the one-use branch for 100 is invoked immediately. The reference clients use Haskell application and Scala Function2.curried; the result is 6101006.

**Result** — 6, 101, 6; demo returns 6101006. The returned function has exactly one explicit int input. The LMX library prototype is unchanged; the two created functions are independent.

Shared implementations: [099. General partial-application implementation](099_integer_partial_application_implementation_comparision.en.md). These are counted separately; clients in other languages do not import these comparison modules.

## Boundary between the two styles

The procedural variant shows its own environments and a direct call in full. The functional variant uses the shared curry. The independence of the saved 5/100 and the residual signature are the same; the shared core bodies in 099 are not duplicated.

`apply` has one input, `second`. Its DATA is `inputs`. `parent()` reads the parent of those inputs, so each call sees the operation and prefix stored in that copy.

## LMX — procedural

```lmx
CapturePrototype:
    int: saved := 0
    @: operation := 0
    inputs:
        int: second
        return: int
        apply:
            @: owner := parent()
            return: owner\@\operation(owner\int\saved second)

Curry:
    @: binary
    int: first
    return: @
    capture:
        @: instance := (merge(@CapturePrototype, (int: saved := first; @: operation := binary)))
        return: @instance\inputs\apply

Addition:
    int: first second
    return: int
    apply:
        return: first + second

Demo:
    return: int
    run:
        @:
            add5 := Curry\capture(@Addition\apply, 5)
            add100 := Curry\capture(@Addition\apply, 100)
        int: saved := 1000
        return: add5(1) * 1000000 + add100(1) * 1000 + add5(1)
```

[Full source](examples/lmx/procedural/085_currying.lm3). 505 non-whitespace characters; 29 non-empty lines. All declarations and Throws are included.

## LMX — functional

```lmx
Addition:
    int: first second
    return: int
    apply:
        return: first + second

Demo:
    return: int
    run:
        throws: copy(@curry\throws) FxRecordArity
        @: add := curry(@Addition\apply), add5 := add(5)
        return: add5(1) * 1000000 + add(100)(1) * 1000 + add5(1)
```

[Full source](examples/lmx/085_currying.lm3). 206 non-whitespace characters; 11 non-empty lines. All declarations and Throws are included.

## Haskell

```haskell
module CurryingExample where

add :: Int -> Int -> Int
add first second = first + second

demo :: Int
demo = let add5 = add 5
       in add5 1 * 1000000 + add 100 1 * 1000 + add5 1
```

[Source](examples/haskell/085_currying.hs)

## Scala

```scala
object CurryingExample {
  def add(first: Int, second: Int): Int = first + second
  def demo: Int = {
    val curried = (add _).curried
    val add5 = curried(5)
    add5(1) * 1000000 + curried(100)(1) * 1000 + add5(1)
  }
}
```

[Source](examples/scala/085_currying.scala)

## Complete text count

| Form | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX — procedural | 505 | 29 |
| LMX — functional | 206 | 11 |
| Haskell | <span style="color:#176233"><u>131</u></span> | 6 |
| Scala | 169 | 8 |

Each size includes the shared code, the code specific to that version and all failure declarations. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Semantic boundaries

int applies only to the application-specific addition and numerical encoding 6101006. The general partial is not limited to int×int→int. For k=N, it returns a deferred nullary callable and does not invoke the original function during creation.

[Failures and Message/post](FAILURE_BOUNDARIES.md). [Shared dependencies](IMPLEMENTATION_DEPENDENCIES.md).

## Sources

- [Scala Function2.curried](https://www.scala-lang.org/api/2.13.16/scala/Function2.html)
- [Haskell curried application](https://www.haskell.org/onlinereport/haskell2010/haskellch3.html)
