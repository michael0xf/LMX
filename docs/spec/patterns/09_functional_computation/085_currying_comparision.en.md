# 085. Currying

Independent saved prefixes: a direct environment and shared curry.

## Common scenario

Declare addition and create independent prefixes 5 and 100 through staged curry or partial. add5 is used twice; the one-use branch for 100 is invoked immediately. The reference clients use Haskell application and Scala Function2.curried; the result is 6101006.

**Expected:** 6, 101, 6; demo returns 6101006. The returned function has exactly one explicit int input. The LMX library prototype is unchanged; the two created functions are independent.

Shared implementations: [099. General partial-application implementation](099_integer_partial_application_implementation_comparision.en.md). These are counted separately; clients in other languages do not import these comparison modules.

## Boundary between the two styles

The procedural variant shows its own environments and a direct call in full. The functional variant uses the shared curry. The independence of the saved 5/100 and the residual signature are the same; the shared core bodies in 099 are not duplicated.

## LMX — procedural

```lmx
CapturePrototype:
    int: saved 0
    @: binary 0
    inputs:
        int: second
        return: int
        apply:
            return: node\binary(node\saved; second)

Curry:
    @: binary
    int: first
    return: @
    capture:
        @: instance (merge(@CapturePrototype; ()))
        @: owner parent(@instance\inputs)
        owner\saved := first
        owner\binary := binary
        return: @instance\inputs\apply

Addition:
    int: first
    int: second
    return: int
    apply:
        return: first + second

Demo:
    return: int
    run:
        @: add5 Curry\capture(@Addition\apply; 5)
        @: add100 Curry\capture(@Addition\apply; 100)
        int: saved 1000
        return: add5(1) * 1000000 + add100(1) * 1000 + add5(1)
```

[Full source](examples/lmx/procedural/085_currying.lm3). 502 non-whitespace characters; 31 non-empty lines. All declarations and Throws are included.

## LMX — functional

```lmx
Addition:
    int: first
    int: second
    return: int
    apply:
        return: first + second

Demo:
    return: int
    run:
        throws: copy(@curry\throws) FxRecordArity
        @: add curry(@Addition\apply)
        @: add5 add(5)
        return: add5(1) * 1000000 + add(100)(1) * 1000 + add5(1)
```

[Full source](examples/lmx/085_currying.lm3). 207 non-whitespace characters; 13 non-empty lines. All declarations and Throws are included.


## Haskell

```haskell
module CurryingExample where

add :: Int -> Int -> Int
add first second = first + second

demo :: Int
demo = let add5 = add 5
       in add5 1 * 1000000 + add 100 1 * 1000 + add5 1
```

The client uses an existing language/library facility. The adjacent standalone implementation is a separate comparison and is not imported.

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

The client uses an existing language/library facility. The adjacent standalone implementation is a separate comparison and is not imported.

[Source](examples/scala/085_currying.scala)

## Complete text count

| Form | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX — procedural | 502 | 31 |
| LMX — functional | 207 | 13 |
| Haskell | <span style="color:#176233"><u>131</u></span> | 6 |
| Scala | 169 | 8 |

The two LMX forms are compared independently. The complete text includes all declarations, local helpers, and Throws; headers and error lists are not subtracted. Shared core bodies are counted once in separate comparisons. The minimum in a comparable row is underlined in green in PDF and XLSX; all winners are marked in a tie.

Explicit Throws and copying a called method's list preserve the precise visible failure contract. The procedural form contains no hidden traversals through map/filter/fold/unique/pipe/bind or elementwise Array arithmetic.

## Semantic boundaries

int applies only to the application-specific addition and numerical encoding 6101006. The general partial is not limited to int×int→int. For k=N, it returns a deferred nullary callable and does not invoke the original function during creation.

[Failures and Message/post](FAILURE_BOUNDARIES.md). [Shared dependencies](IMPLEMENTATION_DEPENDENCIES.md).

## English explanation

Independent captured prefixes: direct environments and the common curry operation.

**Scenario.** Declare addition and create independent prefixes 5 and 100 through staged curry or partial. Reuse add5 twice and immediately call the one-use 100 branch. Native Haskell application and Scala Function2.curried provide the control clients; the result is 6101006.

**Expected.** 6, 101, 6; demo returns 6101006. The returned function has exactly one explicit int input. The LMX library prototype is unchanged and the two created functions are independent.

**Limits.** int belongs only to application addition and the numeric observation 6101006. Generic partial is not limited to int×int→int. At k=N it returns a delayed nullary callable without calling the target during construction.

Both complete LMX client styles are counted in full. Foreign controls retain the same scenario; 085 removes unused and single-use locals consistently across languages. Implementation comparisons retain one canonical body. Revised LMX source has not been executed.

## Sources

- [Scala Function2.curried](https://www.scala-lang.org/api/2.13.16/scala/Function2.html)
- [Haskell curried application](https://www.haskell.org/onlinereport/haskell2010/haskellch3.html)

## Validation

[Publication validation](VALIDATION_2026-11-30.md) checks both forms and their mirrors. [Acceptance cases](acceptance_cases.json) specify expected observations; they are not an LMX execution receipt.
