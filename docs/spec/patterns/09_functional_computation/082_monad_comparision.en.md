# 082. Monad

Maybe: explicit checks of intermediate results and a compact bind chain.

## Example

Execute some(x) bind @half bind @half. The value is stored with its actual type; half receives it through an ordinary call. On None, subsequent continuations are skipped. The checks remain 8, 6, 3, with an additional 0.

**Result** — 8 → present 2; 6 → absence after the second half; 3 → absence after the first half, with the second half not called. A ready reference to half is not itself a call.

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
        @: result := half()
        if: result\int\present = 0
            return: result
        return: half(\result\value)
```

[Full source](examples/lmx/procedural/082_monad.lm3). 197 non-whitespace characters; 14 non-empty lines. All declarations and Throws are included.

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

[Source](examples/haskell/082_monad.hs)

## Scala

```scala
object MonadExample {
  def half(x: Int): Option[Int] =
    if (x % 2 == 0) Some(x / 2) else None
  def run(x: Int): Option[Int] = Some(x).flatMap(half).flatMap(half)
}
```

[Source](examples/scala/082_monad.scala)

## Complete text count

| Form | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX — procedural | 197 | 14 |
| LMX — functional | 183 | 11 |
| Haskell | <span style="color:#176233"><u>125</u></span> | 5 |
| Scala | 135 | 5 |

Each size includes the shared code, the code specific to that version and all failure declarations. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Semantic boundaries

Parity is a specific task over int; the library constructors and bind are not limited to this type. A prepared context of public families and adaptive input is required. Monad laws apply to valid pure continuations and observable values.

[Failures and Message/post](FAILURE_BOUNDARIES.md). [Shared dependencies](IMPLEMENTATION_DEPENDENCIES.md).

## Sources

- [Haskell Maybe and Monad instance](https://hackage-content.haskell.org/package/base-4.21.0.0/docs/Data-Maybe.html)
- [Scala Option.flatMap](https://www.scala-lang.org/api/2.13.16/scala/Option.html)
