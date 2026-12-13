# 098. Execute Around implementation

Generic acquire/action/release: the resource, useful result, and additional arguments are not tied to int.

## Example

Fully implement the bracket contract for one resource: acquire once, call action once, and, after successful acquisition, release once on success, an allowed error, or normal stopping; preserve an arbitrary result/void. LMX preallocates cleanup arguments, saves the successful acquire result in a prepared cell, and registers finally before preparing action; Haskell uses mask/restore; Scala retains both exceptions under priority and suppression rules, as Using does.

**Result** — Success: log 123 and the action result. Action error: log 123 and error propagation. Acquire error: log 1 without release. The adjacent client encodes these cases as 42123, −123, −1.

Clients: [084. Execute Around](084_execute_around_comparision.en.md). One core body serves both forms.

## LMX — single shared implementation

```lmx
FxAround:
    @: acquire
    @: release
    @: action
    @: arguments := ()
    return: @
    around:
        throws: copy(@FxThrows\traversal)
        @: openResource := acquire
        @: closeResource := release
        @: useResource := action
        @: callArguments := arguments
        @: resourceArgs := (copy(()))
        sys\resize(resourceArgs 1)
        resourceArgs[0] := FxApply\apply(openResource, ())
        finally:
            FxApply\apply(closeResource resourceArgs)
        return: FxApply\apply(useResource, FxAppend\append(resourceArgs callArguments))
```

[Source](examples/lmx/098_execute_around_implementation.lm3)

The main listing contains the exact definitions of FxAround from the current package sources. The public operations are part of the core; shared dependencies are counted separately in the [registry](IMPLEMENTATION_DEPENDENCIES.md). No different library version is selected for this example. This fragment itself is not claimed to be a standalone core implementation.

## Haskell

```haskell
{-# LANGUAGE ScopedTypeVariables #-}
module Around (bracket) where
import Control.Exception (SomeException, mask, throwIO, try)

bracket :: forall resource released result.
           IO resource -> (resource -> IO released) ->
           (resource -> IO result) -> IO result
bracket acquire release action = mask $ \restore -> do
  resource <- acquire
  outcome <- try (restore (action resource)) :: IO (Either SomeException result)
  _ <- release resource
  either throwIO pure outcome
```

A standalone, complete implementation of the API declared below for comparison with LMX; the client does not import it. This is not a copy of the entire standard library.

[Source](examples/haskell/098_execute_around_implementation.hs)

## Scala

```scala
import scala.util.control.{ControlThrowable, NonFatal}

object Around {
  private def severity(error: Throwable): Int = error match {
    case _: VirtualMachineError => 5
    case _: LinkageError => 4
    case _: InterruptedException | _: ThreadDeath => 3
    case _: ControlThrowable => 1
    case NonFatal(_) => 0
    case _ => 2
  }
  private def combine(first: Throwable, second: Throwable): Throwable = {
    val (primary, secondary) =
      if (severity(second) > severity(first)) (second, first)
      else (first, second)
    if (primary ne secondary) primary.addSuppressed(secondary)
    primary
  }
  def bracket[R, A](acquire: () => R,
                    release: R => Unit,
                    action: R => A): A = {
    val resource = acquire()
    if (resource == null) throw new NullPointerException("resource")
    var primary: Throwable = null
    try action(resource)
    catch {
      case error: Throwable => primary = error; throw error
    } finally {
      try release(resource)
      catch {
        case cleanup: Throwable =>
          if (primary == null) throw cleanup
          else throw combine(primary, cleanup)
      }
    }
  }
}
```

[Source](examples/scala/098_execute_around_implementation.scala)

## Complete text count

| Form | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX — shared implementation | 401 | 18 |
| Haskell | <span style="color:#176233"><u>390</u></span> | 11 |
| Scala | 836 | 36 |

Each size includes the shared code, the code specific to that version and all failure declarations. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Semantic boundaries

The API is limited to one resource, three callbacks, and an arbitrary result: this is not a rewrite of all of Using.Manager. Masked Haskell cleanup can be interrupted at an interruptible operation, as with standard bracket. Scala follows JVM exception behavior. In LMX, post sends a complete operation to the owner; if action merely sends other work and returns, the local bracket lifetime has already ended. Abnormal process termination and a runtime/allocation failure when invoking cleanup provide no guarantee of successful external release.

[Failures and Message/post](FAILURE_BOUNDARIES.md). [Shared dependencies](IMPLEMENTATION_DEPENDENCIES.md).

## Sources

- [GHC masking and bracket](https://downloads.haskell.org/ghc/9.6.7.20250131/docs/libraries/base-4.18.3.0/Control-Exception.html)
- [Scala Using exception severity](https://www.scala-lang.org/api/2.13.16/scala/util/Using$.html)
