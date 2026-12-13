# 084. Execute Around

Действию на время нужен ресурс. Общая операция получает ресурс, передаёт его действию и освобождает даже при отказе.

## Пример

Ресурс содержит42. acquire/action/release добавляют1/2/3 в журнал. Оба полных LMX-варианта сохраняют режимы успеха, отказа action и отказа acquire; освобождается только полученный ресурс.

**Результат** — run(0) → 42123: результат 42, журнал 123. run(1) → −123: ошибка тела дошла до клиента и release выполнен. run(2) → −1: acquisition отказал, release не выполнен. Ресурс не используется после cleanup.

Общие реализации: [098. Execute Around implementation](098_execute_around_implementation_comparision.md). Они учитываются отдельно; иностранные клиенты не импортируют эти сравнительные модули.

## Чем отличаются решения

Процедурный вариант содержит весь Around и использует finally/catch с исходным ResourceFailure. Функциональный вызывает общий bracket; его закрытый набор callback-ошибок обрабатывается без сравнения имени. Порядок acquire/action/release и журналы одинаковы. Общие Trace\lib\eval и Trace\lib\code имеют явные входы x и failureMode: acquire вызывает lib\code(1 2), action — lib\code(2 1), release — lib\eval(3). code передаёт x в eval(x), а обновление журнала явно читает и пишет Trace\events. Договор отказов и освобождение ресурса сохранены.

## LMX — процедурный

```lmx
Around:
    @: acquire
    @: release
    @: action
    return: int
    use:
        throws: ResourceFailure
        @: resource := acquire()
        finally:
            release(resource := resource)
        return: action(resource := resource)

Resource:
    int: value := 42

Trace:
    int: mode := 0
    int: events := 0
    lib:
        int: x
        int: failureMode
        eval:
            Trace\int\events := Trace\int\events * 10 + x
        code:
            throws: ResourceFailure
            eval()
            if: Trace\int\mode = failureMode
                throw: ResourceFailure()
        end: code
    Acquire:
        return: @
        open:
            throws: ResourceFailure
            lib\code(1 2)
        return: Resource
    Action:
        @: resource
        return: int
        use:
            throws: ResourceFailure
            lib\code(2 1)
        return: resource\int\value
    Release:
        @: resource
        close:
            lib\eval(3)
        end: close
    Example:
        int: mode
        return: int
        run:
            Trace\int\mode := mode
            Trace\int\events := 0
            int: value := Around\use(@Acquire\open, @Release\close, @Action\use)
            return: value * 1000 + Trace\int\events
            catch:
                ResourceFailure:
                    return: -Trace\int\events
```

[Полный исходник](examples/lmx/procedural/084_execute_around.lm3). 745 непробельных символов; 56 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

```lmx
Resource:
    int: value := 42

Trace:
    int: mode := 0
    int: events := 0
    lib:
        int: x
        int: failureMode
        eval:
            Trace\int\events := Trace\int\events * 10 + x
        code:
            throws: ResourceFailure
            eval()
            if: Trace\int\mode = failureMode
                throw: ResourceFailure()
        end: code
    Acquire:
        return: @
        open:
            throws: ResourceFailure
            lib\code(1 2)
        return: Resource
    Action:
        @: resource
        return: int
        use:
            throws: ResourceFailure
            lib\code(2 1)
        return: resource\int\value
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
            Trace\int\mode := mode
            Trace\int\events := 0
            int: value := \bracket(@Acquire\open, @Release\close, @Action\use)
            return: value * 1000 + Trace\int\events
            catch:
                @: error
                FxCallFailure:
                    return: -Trace\int\events
```

[Полный исходник](examples/lmx/084_execute_around.lm3). 623 непробельных символов; 47 непустых строк. Все объявления и Throws включены.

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

Control.Exception.bracket и try; собственный тип ResourceFailure. try ловит только его, как Scala catch и основной LMX catch; все прочие исключения проходят наружу. Ручной проверки текста нет.

[Исходник](examples/haskell/084_execute_around.hs)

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

Клиент использует существующее средство языка/библиотеки. Соседняя самостоятельная реализация служит отдельным сравнением и не подключается.

[Исходник](examples/scala/084_execute_around.scala)

## Подсчёт полного текста

| Запись | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX — процедурный | 745 | 56 |
| LMX — функциональный | 623 | 47 |
| Haskell | 642 | 21 |
| Scala | <span style="color:#176233"><u>521</u></span> | 27 |

Размер каждой версии включает общую часть, её собственный код и объявления возможных отказов. [Как считать размер](../COMPARISON_METHODOLOGY.ru.md).

## Когда применять

Общие наблюдения проверяют ошибку получения и действия. В 098 дополнительно описаны ошибка освобождения и остановка. Haskell маскирует асинхронные исключения при организации/освобождении ресурса; Scala объединяет два исключения по приоритету; LMX использует штатные finally и владение Message. Разные политики ошибок указаны явно.

LMX ловит оболочку только замкнутого набора {ResourceFailure}; Haskell и Scala ловят собственный ResourceFailure. Проверки текста нет ни на одной стороне. FxKernelFailure/FxTypeToken/ReceiverIndex/SequenceSize и implicit failures не превращаются в ResourceFailure и проходят наружу. См. [доказательство и границы](review/084_failure_boundary.md).

[Ошибки и Message/post](FAILURE_BOUNDARIES.md). [Общие зависимости](IMPLEMENTATION_DEPENDENCIES.md).

## Источники

- [GHC Control.Exception.bracket](https://downloads.haskell.org/ghc/9.6.7.20250131/docs/libraries/base-4.18.3.0/Control-Exception.html)
- [Scala Using.resource](https://www.scala-lang.org/api/2.13.16/scala/util/Using$.html)
