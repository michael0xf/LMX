# 092. Trampoline container and runner implementation

A generic Bounce stores a record of an arbitrary result or a nullary thunk; the runner does not know the result type or the original step arity.

## Common scenario

Implement done(record), more(thunk), and trampoline(bounce). more saves the function without calling it; the runner invokes it exactly once per iteration and returns the done result. Partial argument binding is delegated to the shared partial.

**Expected:** trampoline(done(record)) returns the same result record without calling a continuation. Each more runs its saved thunk once. The parity example yields 1,0,0 in LMX and true,false,false in the reference versions, without accumulating a recursive stack of steps.

Clients: [083. Trampoline](083_trampoline_comparision.en.md). One core body serves both forms.

## LMX — single shared implementation

```lmx
FxBounce:
    int: done 0
    @: value 0
    @: next 0

FxDone:
    @: value
    required: value
    return: @FxBounce
    done:
        @: result (int: done 0; @: value 0; @: next 0)
        result\done := 1
        result\value := value
        return: result

FxMore:
    @: thunk
    return: @
    more:
        throws: FxArity FxKernelFailure FxTypeToken
        @: shape FxKernel\signature(subject := thunk)
        if: length(shape\inputTypes) != 0
            throw: FxArity()
        @: result (int: done 0; @: value 0; @: next 0)
        result\next := thunk
        return: result

FxTrampoline:
    @FxBounce: current
    return: @
    trampoline:
        throws: copy(@FxThrows\call)
        @: empty (copy(()))
        while: current\done = 0
            @: record FxApply\apply(current\next; empty)
            current := \record
        return: current\value
```

[Source](examples/lmx/092_trampoline_container_and_runner_implementation.lm3)

The main listing contains the exact definitions of FxBounce, FxDone, FxMore, FxTrampoline from the current package sources. The public operations are part of the core; shared dependencies are counted separately in the [registry](IMPLEMENTATION_DEPENDENCIES.md). No different library version is selected for this example. This fragment itself is not claimed to be a standalone core implementation.

## Haskell

```haskell
module Bounce (Bounce, done, more, run) where

data Bounce a = Done a | More (() -> Bounce a)

done :: a -> Bounce a
done = Done

more :: (() -> Bounce a) -> Bounce a
more = More

run :: Bounce a -> a
run (Done answer) = answer
run (More next) = run (next ())
```

A standalone, complete implementation of the API declared below for comparison with LMX; the client does not import it. This is not a copy of the entire standard library.

[Source](examples/haskell/092_trampoline_container_and_runner_implementation.hs)

## Scala

```scala
object Bounce {
  enum Value[+A] {
    case Done(answer: A)
    case More(next: () => Value[A])
  }
  def done[A](answer: A): Value[A] = Value.Done(answer)
  def more[A](next: () => Value[A]): Value[A] = Value.More(next)
  @annotation.tailrec
  def run[A](current: Value[A]): A = current match {
    case Value.Done(answer) => answer
    case Value.More(next) => run(next())
  }
}
```

A standalone, complete implementation of the API declared below for comparison with LMX; the client does not import it. This is not a copy of the entire standard library.

[Source](examples/scala/092_trampoline_container_and_runner_implementation.scala)

## Complete text count

| Form | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX — shared implementation | 574 | 34 |
| Haskell | <span style="color:#176233"><u>198</u></span> | 9 |
| Scala | 303 | 13 |

The two LMX forms are compared independently. The complete text includes all declarations, local helpers, and Throws; headers and error lists are not subtracted. Shared core bodies are counted once in separate comparisons. The minimum in a comparable row is underlined in green in PDF and XLSX; all winners are marked in a tie.

Explicit Throws and copying a called method's list preserve the precise visible failure contract. The procedural form contains no hidden traversals through map/filter/fold/unique/pipe/bind or elementwise Array arithmetic.

## Semantic boundaries

The container is generic in its result, but the step protocol is deliberately nullary→Bounce. This is the mathematical form of a trampoline, not an incidental specialization to one int argument. For an arbitrary original function, partial with an arbitrary signature binds the arguments. The complete API claimed here is constructors/bind or done/more/runner; the full set of Maybe, Option, Free, or TailCalls methods is not claimed.

[Failures and Message/post](FAILURE_BOUNDARIES.md). [Shared dependencies](IMPLEMENTATION_DEPENDENCIES.md).

## English explanation

Generic Bounce holds an arbitrary result record or a nullary thunk; the runner does not know the result type or the original step arity.

**Scenario.** Implement done(record), more(thunk) and trampoline(bounce). more stores the function without calling it; the runner calls it exactly once per iteration and returns the done result. Argument binding belongs to generic partial.

**Expected.** trampoline(done(record)) returns that result record without invoking a continuation. Each more invokes the retained thunk once. Parity yields 1,0,0 in LMX and true,false,false in the controls without accumulating a recursive step stack.

**Limits.** The result is generic, while the step protocol intentionally remains nullary→Bounce. That is the trampoline protocol, not accidental specialization to one int argument. partial binds arguments of an arbitrary original signature. The scoped API is the complete constructor/bind or done/more/runner component shown here, not every method of Maybe, Option, Free or TailCalls.

Both complete LMX client styles are counted in full. Foreign controls retain the same scenario; 085 removes unused and single-use locals consistently across languages. Implementation comparisons retain one canonical body. Revised LMX source has not been executed.

## Sources

- [Scala TailCalls API](https://www.scala-lang.org/api/current/scala/util/control/TailCalls%24.html)
- [Haskell 2010 Report, declarations and bindings](https://www.haskell.org/onlinereport/haskell2010/haskellch4.html)
- [Scala 3 Book, Algebraic Data Types](https://docs.scala-lang.org/scala3/book/types-adts-gadts.html)
- [Scala tailrec annotation](https://www.scala-lang.org/api/current/scala/annotation/tailrec.html)

## Validation

[Publication validation](VALIDATION_2026-11-30.md) checks both forms and their mirrors. [Acceptance cases](acceptance_cases.json) specify expected observations; they are not an LMX execution receipt.
