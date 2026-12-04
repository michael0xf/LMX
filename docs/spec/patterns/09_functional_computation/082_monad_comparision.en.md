# 082. Monad

Maybe: explicit checks of intermediate results and a compact bind chain.

## Common scenario

Execute some(x) bind @half bind @half. The value is stored with its actual type; half receives it through an ordinary call. On None, subsequent continuations are skipped. The checks remain 8, 6, 3, with an additional 0.

**Expected:** 8 → present 2; 6 → absence after the second half; 3 → absence after the first half, with the second half not called. A ready reference to half is not itself a call.

Shared implementations: [091. Maybe container and bind implementation](091_maybe_container_and_bind_implementation_comparision.en.md). These are counted separately; clients in other languages do not import these comparison modules.

## Boundary between the two styles

Both variants call half in order and terminate the chain after none. The procedural code checks present explicitly; the functional code uses the shared bind. some/value capture remains a shared core constructor.

## LMX — procedural

```lmx
Example:
    int: x
    return: @FxMaybe
    half:
        throws: FxRecordArity
        if: x % 2 = 0
            return: some(x / 2)
        return: none()
    run:
        throws: copy(@half\throws)
        @: result half(x)
        if: result\present = 0
            return: result
        return: half(\result\value)
```

[Full source](examples/lmx/procedural/082_monad.lm3). 192 non-whitespace characters; 14 non-empty lines. All declarations and Throws are included.

## LMX — functional

```lmx
Example:
    int: x
    return: @FxMaybe
    half:
        throws: FxRecordArity
        if: x % 2 = 0
            return: some(x / 2)
        return: none()
    run:
        throws: FxRecordArity copy(@FxMaybeBindOperand\bind\throws)
        return: some(x) bind @half bind @half
```

[Full source](examples/lmx/082_monad.lm3). 183 non-whitespace characters; 11 non-empty lines. All declarations and Throws are included.


## Haskell

```haskell
module MonadExample where

half :: Int -> Maybe Int
half x = if even x then Just (x `div` 2) else Nothing

run :: Int -> Maybe Int
run x = Just x >>= half >>= half
```

The client uses an existing language/library facility. The adjacent standalone implementation is a separate comparison and is not imported.

[Source](examples/haskell/082_monad.hs)

## Scala

```scala
object MonadExample {
  def half(x: Int): Option[Int] =
    if (x % 2 == 0) Some(x / 2) else None
  def run(x: Int): Option[Int] = Some(x).flatMap(half).flatMap(half)
}
```

The client uses an existing language/library facility. The adjacent standalone implementation is a separate comparison and is not imported.

[Source](examples/scala/082_monad.scala)

## Complete text count

| Form | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX — procedural | 192 | 14 |
| LMX — functional | 183 | 11 |
| Haskell | <span style="color:#176233"><u>125</u></span> | 5 |
| Scala | 135 | 5 |

The two LMX forms are compared independently. The complete text includes all declarations, local helpers, and Throws; headers and error lists are not subtracted. Shared core bodies are counted once in separate comparisons. The minimum in a comparable row is underlined in green in PDF and XLSX; all winners are marked in a tie.

Explicit Throws and copying a called method's list preserve the precise visible failure contract. The procedural form contains no hidden traversals through map/filter/fold/unique/pipe/bind or elementwise Array arithmetic.

## Semantic boundaries

Parity is a specific task over int; the library constructors and bind are not limited to this type. A prepared context of public families and adaptive input is required. Monad laws apply to valid pure continuations and observable values. The modified LMX example was not executed.

[Failures and Message/post](FAILURE_BOUNDARIES.md). [Shared dependencies](IMPLEMENTATION_DEPENDENCIES.md).

## English explanation

Maybe: explicit intermediate branching and a compact bind chain.

**Scenario.** Evaluate some(x) bind @half bind @half. The payload keeps its actual type and half receives it through ordinary admission. None skips subsequent continuations. The probes include 8, 6, 3 and 0.

**Expected.** 8 yields present 2; 6 yields absence after the second half; 3 yields absence after the first half and skips the second. A prepared reference to half is not itself a call.

**Limits.** Evenness is an integer-specific application; the constructors and bind are generic. Public-family selection and adaptive value admission are part of the prepared context. Monad laws concern admissible pure continuations and observable values. The revised LMX example has not been executed.

Both complete LMX client styles are counted in full. Foreign controls retain the same scenario; 085 removes unused and single-use locals consistently across languages. Implementation comparisons retain one canonical body. Revised LMX source has not been executed.

## Sources

- [Haskell Maybe and Monad instance](https://hackage-content.haskell.org/package/base-4.21.0.0/docs/Data-Maybe.html)
- [Scala Option.flatMap](https://www.scala-lang.org/api/2.13.16/scala/Option.html)

## Validation

[Publication validation](VALIDATION_2026-11-30.md) checks both forms and their mirrors. [Acceptance cases](acceptance_cases.json) specify expected observations; they are not an LMX execution receipt.
