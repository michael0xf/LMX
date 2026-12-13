# 083. Trampoline

Parity: a procedural loop and a functional trampoline for finite nonnegative n.

## Example

Determine parity for nonnegative n. An unfinished step returns more(partial(other_step, (n−1))) without calling the other step. trampoline invokes one saved thunk at a time until done.

**Result** — 0 → true, 1 → false, 100001 → false; LMX returns 1, 0, 0. Each step returns control to the driver; no nested chain of even/odd calls accumulates.

Shared implementations: [092. Trampoline container and runner implementation](092_trampoline_container_and_runner_implementation_comparision.en.md), [099. General partial-application implementation](099_integer_partial_application_implementation_comparision.en.md). These are counted separately; clients in other languages do not import these comparison modules.

## Boundary between the two styles

The client contract is parity of finite nonnegative n: 0→1, 1→0, 100001→0. The procedural loop stores state; the functional variant shows a genuine trampoline and two steps with a shared body. The complete shared trampoline implementation remains separate in 092. The shared step Trampoline\lib\f receives x, n, and next explicitly: evenStep and oddStep call lib\f(1, n, @oddStep) and lib\f(0, n, @evenStep). There is still only one algorithm body.

## LMX — procedural

```lmx
Steps:
    Example:
        int: n
        return: int
        run:
            int: value := 1
            while: n > 0
                value := 1 - value
                n -= 1
            return: value
```

[Full source](examples/lmx/procedural/083_trampoline.lm3). 82 non-whitespace characters; 10 non-empty lines. All declarations and Throws are included.

## LMX — functional

```lmx
Trampoline:
    int: n
    return: @
    Throws: copy(@partial\throws) FxCallFailure
    lib:
        int: x
        int: n
        @: next
        f:
            throws: copy(@Throws)
            if: n = 0
                return: done(x)
            return: more(thunk := partial(next, (n - 1)))
    ---
    evenStep:
        throws: copy(@Throws)
        return: lib\f(1, n, @oddStep)
    oddStep:
        throws: copy(@Throws)
        return: lib\f(0, n, @evenStep)
    Example:
        int: n
        return: int
        run:
            throws: copy(@Throws)
            return: \trampoline(evenStep(n))
```

[Full source](examples/lmx/083_trampoline.lm3). 357 non-whitespace characters; 26 non-empty lines. All declarations and Throws are included.

## Haskell

```haskell
module TrampolineExample where
import Control.Monad.Free (Free(..), iter)
import Data.Functor.Identity (Identity(..))

evenStep, oddStep :: Int -> Free Identity Bool
evenStep 0 = Pure True
evenStep n = Free (Identity (oddStep (n - 1)))
oddStep 0 = Pure False
oddStep n = Free (Identity (evenStep (n - 1)))

parity :: Int -> Bool
parity = iter runIdentity . evenStep
```

[Source](examples/haskell/083_trampoline.hs)

## Scala

```scala
import scala.util.control.TailCalls.*

object TrampolineExample {
  def evenStep(n: Int): TailRec[Boolean] =
    if (n == 0) done(true) else tailcall(oddStep(n - 1))
  def oddStep(n: Int): TailRec[Boolean] =
    if (n == 0) done(false) else tailcall(evenStep(n - 1))
  def parity(n: Int): Boolean = evenStep(n).result
}
```

[Source](examples/scala/083_trampoline.scala)

## Complete text count

| Form | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX — procedural | <span style="color:#176233"><u>82</u></span> | 10 |
| LMX — functional | 357 | 26 |
| Haskell | 307 | 10 |
| Scala | 265 | 8 |

Each size includes the shared code, the code specific to that version and all failure declarations. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Semantic boundaries

The n≥0 restriction belongs to the parity task. The shared trampoline does not restrict the result to int or bool. This is a sequential trampoline; Message, scheduling, and parallel execution are not added. Creating a thunk does not call the original step.

[Failures and Message/post](FAILURE_BOUNDARIES.md). [Shared dependencies](IMPLEMENTATION_DEPENDENCIES.md).

## Sources

- [Haskell free: Free and iter](https://hackage-content.haskell.org/package/free-5.2/docs/Control-Monad-Free.html)
- [Scala TailCalls](https://www.scala-lang.org/api/2.13.16/scala/util/control/TailCalls$.html)
