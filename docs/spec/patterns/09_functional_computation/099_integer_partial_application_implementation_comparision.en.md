# 099. General partial-application implementation

Shared partial(F prefix) implementation: an arbitrary mixed signature, 0≤k≤N, an exact residual contract, and the original return.

## Example

Implement an arbitrary typed prefix without restriction to int or two inputs: save k of N values in order and return a callable for N-k inputs without invoking the target. Haskell Args/Callable and Scala Tuple/Callable specify the type vector explicitly; LMX reflects the existing DATA and additionally preserves its defaults/binding.

**Result** — The general case preserves input order and types, the exact R, and declared failures. For the addition client, the result is 6,101,6. For N=0, the factory returns a nullary callable; for k>N, failure occurs before the result is published.

Clients: [085. Currying](085_currying_comparision.en.md), [083. Trampoline](083_trampoline_comparision.en.md). One core body serves both forms.

## LMX — single shared implementation

```lmx
FxPartial:
    @: operation prefix
    return: @
    partial:
        throws: copy(@(FxThrows\capture))
        @: target := operation, info := FxKernel\signature(subject := target)
        int: n := length(info\inputTypes), k := length(prefix)
        if: k > n
            throw: FxArity()
        @:
            captured := FxCapturePrefix\capture(info\inputTypes prefix)
            remaining := FxSlice\slice(info\inputTypes, k, n - k)
            contract := FxSignatures\make(remaining info\resultType)
            policy := FxPrefixPolicy\make(target captured)
            emptyPayload := ()
        return: FxWrap\make(contract, @(FxForwardEngine\run), emptyPayload, info\throws, policy)
```

[Source](examples/lmx/099_integer_partial_application_implementation.lm3)

The main listing contains the exact definitions of FxPartial from the current package sources. The public operations are part of the core; shared dependencies are counted separately in the [registry](IMPLEMENTATION_DEPENDENCIES.md). No different library version is selected for this example. This fragment itself is not claimed to be a standalone core implementation.

## Haskell

```haskell
{-# LANGUAGE DataKinds, GADTs, KindSignatures, TypeFamilies, TypeOperators #-}
module Partial (Args(..), Callable(..), Append, appendArgs, partial) where
import Data.Kind (Type)

data Args (types :: [Type]) where
  Nil :: Args '[]
  (:&) :: value -> Args rest -> Args (value ': rest)
infixr 5 :&

type family Append prefix rest where
  Append '[] rest = rest
  Append (value ': prefix) rest = value ': Append prefix rest

appendArgs :: Args prefix -> Args rest -> Args (Append prefix rest)
appendArgs Nil rest = rest
appendArgs (value :& prefix) rest = value :& appendArgs prefix rest

newtype Callable inputs result = Callable { invoke :: Args inputs -> result }

partial :: Callable (Append prefix rest) result -> Args prefix -> Callable rest result
partial (Callable operation) prefix =
  Callable (\rest -> operation (appendArgs prefix rest))
```

A standalone, complete implementation of the API declared below for comparison with LMX; the client does not import it. This is not a copy of the entire standard library.

[Source](examples/haskell/099_integer_partial_application_implementation.hs)

## Scala

```scala
object Partial {
  final case class Callable[Inputs <: Tuple, Result](invoke: Inputs => Result)

  def partial[Prefix <: Tuple, Rest <: Tuple, Result](
      operation: Callable[Tuple.Concat[Prefix, Rest], Result],
      prefix: Prefix): Callable[Rest, Result] =
    Callable(rest => operation.invoke(prefix ++ rest))
}
```

[Source](examples/scala/099_integer_partial_application_implementation.scala)

## Complete text count

| Form | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX — shared implementation | 505 | 16 |
| Haskell | 699 | 17 |
| Scala | <span style="color:#176233"><u>263</u></span> | 7 |

Each size includes the shared code, the code specific to that version and all failure declarations. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Semantic boundaries

All three implementations support an empty/full prefix, heterogeneous values, independent captures, reference identity, and void/Unit. Haskell/Scala reject invalid forms statically, and a zero-argument call receives Nil/EmptyTuple. LMX preserves the original callable’s defaults and `context` declarations. The translator checks known requirements. The interpreter and native L3 check reached operations. The foreign Callable is only an implementation comparison; usage does not import it.

[Failures and Message/post](FAILURE_BOUNDARIES.md). [Shared dependencies](IMPLEMENTATION_DEPENDENCIES.md).

## Sources

- [GHC GADTs](https://ghc.gitlab.haskell.org/ghc/doc/users_guide/exts/gadt.html)
- [Scala Tuple concatenation](https://www.scala-lang.org/api/3.x/scala/Tuple.html)
