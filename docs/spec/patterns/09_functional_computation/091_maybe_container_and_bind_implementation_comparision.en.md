# 091. Maybe container and bind implementation

Generic Maybe: presence is distinct from zero, null, void, and physical uninit; bind allows the payload type to change.

## Common scenario

Implement some(record), none(), and bind(input,next). The payload is stored as a record {type,payload}; absence is determined solely by the present flag. When present, next is called exactly once with the payload.

**Expected:** some of a zero record remains a present zero; some of a null record remains a present null. none does not read value, and bind(none,next) does not call next. The next result may store a different type.

Clients: [082. Monad](082_monad_comparision.en.md). One core body serves both forms.

## LMX — single shared implementation

```lmx
FxMaybe:
    int: present 0
    @: value 0

FxSome:
    @: value
    required: value
    return: @FxMaybe
    some:
        @: result (int: present 0; @: value 0)
        result\present := 1
        result\value := value
        return: result

FxNone:
    return: @FxMaybe
    none:
        return: (int: present 0; @: value 0)

FxBind:
    @FxMaybe: input
    @: next
    required: input next
    return: @FxMaybe
    bind:
        throws: copy(@FxThrows\call)
        if: input\present = 0
            return: input
        @: record FxApply\apply(next; FxOne\make(input\value))
        @FxMaybe: result \record
        return: result
```

[Source](examples/lmx/091_maybe_container_and_bind_implementation.lm3)

The main listing contains the exact definitions of FxMaybe, FxSome, FxNone, FxBind from the current package sources. The public operations are part of the core; shared dependencies are counted separately in the [registry](IMPLEMENTATION_DEPENDENCIES.md). No different library version is selected for this example. This fragment itself is not claimed to be a standalone core implementation.

## Haskell

```haskell
module MaybeValue (MaybeValue(..), some, none, bind) where

data MaybeValue a = Absent | Present a deriving (Eq, Show)

some :: a -> MaybeValue a
some = Present

none :: MaybeValue a
none = Absent

infixl 1 `bind`
bind :: MaybeValue a -> (a -> MaybeValue b) -> MaybeValue b
bind Absent _ = Absent
bind (Present value) next = next value
```

A standalone, complete implementation of the API declared below for comparison with LMX; the client does not import it. This is not a copy of the entire standard library.

[Source](examples/haskell/091_maybe_container_and_bind_implementation.hs)

## Scala

```scala
object MaybeValue {
  enum Value[+A] {
    case Absent extends Value[Nothing]
    case Present(value: A)
    def bind[B](next: A => Value[B]): Value[B] = this match {
      case Absent => Absent
      case Present(value) => next(value)
    }
  }
  def some[A](value: A): Value[A] = Value.Present(value)
  def none[A](): Value[A] = Value.Absent
}
```

A standalone, complete implementation of the API declared below for comparison with LMX; the client does not import it. This is not a copy of the entire standard library.

[Source](examples/scala/091_maybe_container_and_bind_implementation.scala)

## Complete text count

| Form | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX — shared implementation | 421 | 28 |
| Haskell | 271 | 10 |
| Scala | <span style="color:#176233"><u>265</u></span> | 12 |

The two LMX forms are compared independently. The complete text includes all declarations, local helpers, and Throws; headers and error lists are not subtracted. Shared core bodies are counted once in separate comparisons. The minimum in a comparable row is underlined in green in PDF and XLSX; all winners are marked in a tie.

Explicit Throws and copying a called method's list preserve the precise visible failure contract. The procedural form contains no hidden traversals through map/filter/fold/unique/pipe/bind or elementwise Array arithmetic.

## Semantic boundaries

Maybe does not automatically execute an uninit payload: attempting to pass it to a continuation follows the ordinary rule for reading uninit. Some valid records (such as void) can be stored, but the continuation must have a compatible contract. Public mutation of the containers is excluded by this library's contract. The complete API claimed here is constructors/bind or done/more/runner; the full set of Maybe, Option, Free, or TailCalls methods is not claimed.

[Failures and Message/post](FAILURE_BOUNDARIES.md). [Shared dependencies](IMPLEMENTATION_DEPENDENCIES.md).

## English explanation

Generic Maybe separates presence from zero, null, void and physical uninit; bind may change the payload type.

**Scenario.** Implement some(record), none() and bind(input,next). The payload is a typed value record; only the present tag determines absence. For presence, next is called exactly once with the payload.

**Expected.** some of zero remains present zero; some of null remains present null. none does not read value and bind(none,next) does not call next. The next result may carry a different type.

**Limits.** Maybe does not automatically execute or initialize an uninitialized payload: passing it to a continuation follows normal uninit-read rules. Records such as void can be represented, but the continuation must accept the corresponding contract. This library excludes external mutation of published containers. The scoped API is the complete constructor/bind or done/more/runner component shown here, not every method of Maybe, Option, Free or TailCalls.

Both complete LMX client styles are counted in full. Foreign controls retain the same scenario; 085 removes unused and single-use locals consistently across languages. Implementation comparisons retain one canonical body. Revised LMX source has not been executed.

## Sources

- [Haskell 2010 Report, predefined types and Monad](https://www.haskell.org/onlinereport/haskell2010/haskellch6.html)
- [Haskell 2010 Report, declarations and bindings](https://www.haskell.org/onlinereport/haskell2010/haskellch4.html)
- [Scala 3 Book, Algebraic Data Types](https://docs.scala-lang.org/scala3/book/types-adts-gadts.html)

## Validation

[Publication validation](VALIDATION_2026-11-30.md) checks both forms and their mirrors. [Acceptance cases](acceptance_cases.json) specify expected observations; they are not an LMX execution receipt.
