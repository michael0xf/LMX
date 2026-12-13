# Composition: usage and implementation are separate

Edition: 2026-12-13. Client: [H06](../haskell_comparision/source/lmx/H06.lm3), [scenario](../../patterns/LMX_examples_and_analogies.ru.md#h06).

## Contract

Construction does not execute stages. The stored callable preserves the first input policy and receives the exact final result. Pure and effectful Haskell variants are separate contracts; all effectful stages execute in order.

LMX public names: `compose`. These names belong to the proposed core; no user library import is needed.

**Foreign usage client:** Native (.) for composition; Data.List.foldl' / Control.Monad.foldM for stage lists. The implementation below is for comparison only. It is not on the client's module search path, and [Analogies.hs](../haskell_comparision/Analogies.hs) does not import it.

## LMX implementation

Complete entry definitions, with no omitted branch:

```lmx
FxCompose:
    @: outer inner
    return: @
    compose:
        throws: copy(@FxThrows\adapter)
        @:
            a := FxKernel\signature(subject := outer)
            b := FxKernel\signature(subject := inner)
        if: length(a\inputTypes) != 1 || b\hasResult = 0
            throw: FxArity()
        @:
            contract := FxSignatures\make(b\inputTypes a\resultType)
            state := (merge(@FxCompositionState, ()))
        state\@\outer := outer
        state\@\inner := inner
        @: failures := FxFailures\union(a\throws b\throws)
        return: FxWrap\make(contract, @FxCompositionEngine\run, state, failures, FxFullPolicy\make(inner))
```

Complete canonical source files for the entry and its LMX dependencies:

- [adapter_frames.lmx](../../patterns/LMX_Fn_Receivers/src/adapter_frames.lmx)
- [coreComparisonGroups.lmx](../../patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx)
- [coreStandardLisp.lmx](../../patterns/LMX_Fn_Receivers/src/coreStandardLisp.lmx)
- [coreStandardText.lmx](../../patterns/LMX_Fn_Receivers/src/coreStandardText.lmx)
- [failures.lmx](../../patterns/LMX_Fn_Receivers/src/failures.lmx)
- [generic_combinators.lmx](../../patterns/LMX_Fn_Receivers/src/generic_combinators.lmx)
- [generic_functions.lmx](../../patterns/LMX_Fn_Receivers/src/generic_functions.lmx)
- [generic_runtime.lmx](../../patterns/LMX_Fn_Receivers/src/generic_runtime.lmx)
- [sequences.lmx](../../patterns/LMX_Fn_Receivers/src/sequences.lmx)
- [sequences_core.lmx](../../patterns/LMX_Fn_Receivers/src/sequences_core.lmx)

The linked files contain the complete shared definitions used by this entry. The same definitions are collected in [LMX_Receivers.lmx](../../patterns/LMX_Fn_Receivers/LMX_Receivers.lmx).

The kernel-provider boundary is explicit in [KERNEL_REQUIREMENTS.md](../../patterns/LMX_Fn_Receivers/KERNEL_REQUIREMENTS.md). The declaration/body bridge and ownership contract are detailed in [CORE_EXAMPLE_HELPERS.md](../../patterns/LMX_Fn_Receivers/CORE_EXAMPLE_HELPERS.md).

## Haskell comparison implementation

[Exact standalone module](../libraries/haskell/IntPipe.hs):

```haskell
module IntPipe (pipe, pipeIO, pipe2, pipeIO2) where

pipe :: a -> [a -> a] -> a
pipe value [] = value
pipe value (stage : rest) =
  let next = stage value
  in next `seq` pipe next rest

pipeIO :: a -> [a -> IO a] -> IO a
pipeIO value [] = pure value
pipeIO value (stage : rest) = do
  next <- stage value
  next `seq` pipeIO next rest

pipe2 :: (a -> b) -> (b -> c) -> a -> c
pipe2 first second = second . first

pipeIO2 :: (a -> IO b) -> (b -> IO c) -> a -> IO c
pipeIO2 first second input = first input >>= second
```

## Size boundaries

| Source boundary | Nonwhitespace characters | Nonblank lines | UTF-8 bytes |
| --- | ---: | ---: | ---: |
| LMX entry definitions shown above | 472 | 17 | 664 |
| All reachable LMX source roots, counted once | 13804 | 708 | 21112 |
| Complete Haskell comparison module | 389 | 15 | 517 |

Every declaration, complete Throws list and copy reference is included in the full source size. Shared definitions are counted once in the declared complete dependency boundary.

На мой взгляд, явные Throws — преимущество LMX: предельно ясно, какие ошибки может породить метод. Общий список и `throws: copy(Throws)` сохраняют этот контракт. Сокращать такие записи ради размера не хочется.

These are implementation sizes, separate from client sizes. They do not compare runtime internals or claim the same type-system representation. A language's built-in function machinery need not be reproduced as a second interpreter just to match LMX's graph representation.

## Ownership and async scope

The reusable helpers here are synchronous computations on their owner. To run an LMX owner operation asynchronously, use existing Message `post`; it already provides delivery and reply handling, including the documented HTTP transport. No cross-Message mutable cache, hidden global scheduler, cancellation guarantee or extra worker pool is claimed. In the Haskell comparison Lazy explicitly checks its owning thread and masks the bookkeeping around an interruptible action.

**Verification:** reproducible source/metric checks only; neither LMX runtime nor GHC execution is claimed. The client dependency list is [lmx-examples.cabal](../haskell_comparision/lmx-examples.cabal).
