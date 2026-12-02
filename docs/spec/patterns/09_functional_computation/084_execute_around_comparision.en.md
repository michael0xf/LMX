# 084. Execute Around

The complete local Around and functional bracket preserve one resource lifecycle.

## Common scenario

The resource contains 42. acquire/action/release append 1/2/3 to the log. Both complete LMX variants preserve the success, action-failure, and acquire-failure modes; only an acquired resource is released.

**Expected:** run(0) → 42123: result 42, log 123. run(1) → −123: the body error reaches the client, and release is executed. run(2) → −1: acquisition fails, and release is not executed. The resource is not used after cleanup.

Shared implementations: [098. Execute Around implementation](098_execute_around_implementation_comparision.en.md). These are counted separately; clients in other languages do not import these comparison modules.

## Boundary between the two styles

The procedural variant contains the entire Around and uses finally/catch with the original ResourceFailure. The functional variant calls the shared bracket; its closed set of callback errors is handled without comparing names. The acquire/action/release order and logs are identical. The shared Trace\lib\eval and Trace\lib\code have explicit inputs x and failureMode: acquire calls lib\code(1; 2), action calls lib\code(2; 1), and release calls lib\eval(3). code passes x to eval(x), and the log update explicitly reads and writes Trace\events. The failure contract and resource release are preserved.

## LMX — procedural

```lmx
Around:
    @: acquire
    @: release
    @: action
    return: int
    use:
        throws: ResourceFailure
        @: resource acquire()
        finally:
            release(resource := resource)
        return: action(resource := resource)

Resource:
    int: value 42

Trace:
    int: mode 0
    int: events 0
    lib:
        int: x
        int: failureMode
        eval:
            Trace\events := Trace\events * 10 + x
        code:
            throws: ResourceFailure
            eval(x)
            if: Trace\mode = failureMode
                throw: ResourceFailure()
        end: code
    Acquire:
        return: @
        open:
            throws: ResourceFailure
            lib\code(1; 2)
        return: Resource
    Action:
        @: resource
        return: int
        use:
            throws: ResourceFailure
            lib\code(2; 1)
        return: resource\value
    Release:
        @: resource
        close:
            lib\eval(3)
        end: close
    Example:
        int: mode
        return: int
        run:
            Trace\mode := mode
            Trace\events := 0
            int: value Around\use(@Acquire\open; @Release\close; @Action\use)
            return: value * 1000 + Trace\events
            catch:
                ResourceFailure:
                    return: -Trace\events
```

[Full source](examples/lmx/procedural/084_execute_around.lm3). 748 non-whitespace characters; 56 non-empty lines. All declarations and Throws are included.

## LMX — functional

```lmx
Resource:
    int: value 42

Trace:
    int: mode 0
    int: events 0
    lib:
        int: x
        int: failureMode
        eval:
            Trace\events := Trace\events * 10 + x
        code:
            throws: ResourceFailure
            eval(x)
            if: Trace\mode = failureMode
                throw: ResourceFailure()
        end: code
    Acquire:
        return: @
        open:
            throws: ResourceFailure
            lib\code(1; 2)
        return: Resource
    Action:
        @: resource
        return: int
        use:
            throws: ResourceFailure
            lib\code(2; 1)
        return: resource\value
    Release:
        @: resource
        close:
            lib\eval(3)
        end: close
    Example:
        int: mode
        return: int
        run:
            throws: copy(@FxThrows\sequence)
            Trace\mode := mode
            Trace\events := 0
            int: value \bracket(@Acquire\open; @Release\close; @Action\use)
            return: value * 1000 + Trace\events
            catch:
                @: error
                FxCallFailure:
                    return: -Trace\events
```

[Full source](examples/lmx/084_execute_around.lm3). 626 non-whitespace characters; 47 non-empty lines. All declarations and Throws are included.


## Haskell

```haskell
module ExecuteAroundExample where
import Control.Exception (Exception, bracket, throwIO, try)
import Data.IORef (newIORef, modifyIORef', readIORef)

newtype Resource = Resource Int
data ResourceFailure = ResourceFailure deriving Show
instance Exception ResourceFailure

run :: Int -> IO Int
run mode = do
  events <- newIORef 0
  let note n = modifyIORef' events (\x -> x * 10 + n)
      failure = throwIO ResourceFailure
      acquire = do
        note 1
        if mode == 2 then failure else pure (Resource 42)
      action (Resource value) = do
        note 2
        if mode == 1 then failure else pure value
      release _ = note 3
  result <- try (bracket acquire release action) :: IO (Either ResourceFailure Int)
  logValue <- readIORef events
  pure (either (const (-logValue)) (\value -> value * 1000 + logValue) result)
```

Control.Exception.bracket and try; a custom ResourceFailure type. try catches only that type, as do Scala catch and the main LMX catch; all other exceptions propagate outward. There is no manual text check.

[Source](examples/haskell/084_execute_around.hs)

## Scala

```scala
import scala.util.Using

object ExecuteAroundExample {
  final case class Resource(value: Int)
  final class ResourceFailure extends RuntimeException
  def run(mode: Int): Int = {
    var events = 0
    def note(n: Int): Unit = { events = events * 10 + n }
    given Using.Releasable[Resource] with {
      def release(resource: Resource): Unit = note(3)
    }
    def acquire(): Resource = {
      note(1)
      if (mode == 2) throw new ResourceFailure
      Resource(42)
    }
    try {
      val value = Using.resource(acquire()) { resource =>
        note(2)
        if (mode == 1) throw new ResourceFailure
        resource.value
      }
      value * 1000 + events
    } catch {
      case _: ResourceFailure => -events
    }
  }
}
```

The client uses an existing language/library facility. The adjacent standalone implementation is a separate comparison and is not imported.

[Source](examples/scala/084_execute_around.scala)

## Complete text count

| Form | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX — procedural | 748 | 56 |
| LMX — functional | 626 | 47 |
| Haskell | 642 | 21 |
| Scala | <span style="color:#176233"><u>521</u></span> | 27 |

The two LMX forms are compared independently. The complete text includes all declarations, local helpers, and Throws; headers and error lists are not subtracted. Shared core bodies are counted once in separate comparisons. The minimum in a comparable row is underlined in green in PDF and XLSX; all winners are marked in a tie.

Explicit Throws and copying a called method's list preserve the precise visible failure contract. The procedural form contains no hidden traversals through map/filter/fold/unique/pipe/bind or elementwise Array arithmetic.

## Semantic boundaries

The shared observations check acquisition and action errors. 098 additionally describes release failure and stopping. Haskell masks asynchronous exceptions while setting up and releasing the resource; Scala combines two exceptions according to priority; LMX uses standard finally and Message ownership. The different error policies are stated explicitly.

LMX catches the wrapper only for the closed set {ResourceFailure}; Haskell and Scala catch their custom ResourceFailure. No side checks text. FxKernelFailure/FxTypeToken/ReceiverIndex/SequenceSize and implicit failures are not converted to ResourceFailure and propagate outward. See [proof and boundaries](review/084_failure_boundary.md).

[Failures and Message/post](FAILURE_BOUNDARIES.md). [Shared dependencies](IMPLEMENTATION_DEPENDENCIES.md).

## English explanation

The complete local Around and functional bracket preserve one resource lifecycle.

**Scenario.** The resource holds42. acquire/action/release append1/2/3 to the trace. Both complete LMX styles preserve success, action failure and acquisition failure; only an acquired resource is released.

**Expected.** run(0) yields 42123: result 42 and log 123. run(1) yields −123: body failure reaches the client after release. run(2) yields −1: acquisition failed and no release ran. The resource is not used after cleanup.

**Limits.** The shared observations exercise acquisition and action failure. The full comparison in 098 also specifies release failure and interruption. Haskell masks asynchronous exceptions during setup/cleanup; Scala combines dual failures by severity; LMX uses ordinary finally and Message ownership. These distinct error policies are disclosed, not silently treated as equivalent.

Both complete LMX client styles are counted in full. Foreign controls retain the same scenario; 085 removes unused and single-use locals consistently across languages. Implementation comparisons retain one canonical body. Revised LMX source has not been executed.

## Sources

- [GHC Control.Exception.bracket](https://downloads.haskell.org/ghc/9.6.7.20250131/docs/libraries/base-4.18.3.0/Control-Exception.html)
- [Scala Using.resource](https://www.scala-lang.org/api/2.13.16/scala/util/Using$.html)

## Validation

[Publication validation](VALIDATION_2026-11-30.md) checks both forms and their mirrors. [Acceptance cases](acceptance_cases.json) specify expected observations; they are not an LMX execution receipt.
