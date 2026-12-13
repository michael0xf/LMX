# 098. Execute Around implementation

Три операции образуют общий порядок работы с ресурсом. `acquire` получает его, `action` использует, `release` освобождает.

## Пример

Полностью реализовать контракт bracket для одного ресурса: получить один раз, вызвать action один раз, после успешного получения освободить один раз при успехе, допустимой ошибке и штатной остановке; сохранить произвольный результат/void. LMX заранее выделяет аргументы cleanup, сохраняет успешный результат acquire в готовую ячейку и регистрирует finally перед подготовкой action; Haskell использует mask/restore; Scala сохраняет два исключения по правилам приоритета и suppression, как Using.

**Результат** — успех: журнал 123 и результат action. Ошибка action: журнал 123 и распространение ошибки. Ошибка acquire: журнал 1 без release. Соседний клиент кодирует эти случаи как 42123, −123, −1.

Клиенты: [084. Execute Around](084_execute_around_comparision.md). Одно тело ядра обслуживает обе формы записи.

## LMX — единая общая реализация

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

[Исходник](examples/lmx/098_execute_around_implementation.lm3)

Основной листинг — точные определения FxAround из действующих исходников пакета. Публичные операции являются частью ядра; общие зависимости посчитаны отдельно в [реестре](IMPLEMENTATION_DEPENDENCIES.md). Другая версия библиотеки для этого примера не выбирается. Сам этот фрагмент не объявлен самостоятельной реализацией ядра.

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

Самостоятельная полная реализация объявленного ниже API для сравнения с LMX; клиент её не импортирует. Это не копия всей стандартной библиотеки.

[Исходник](examples/haskell/098_execute_around_implementation.hs)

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

[Исходник](examples/scala/098_execute_around_implementation.scala)

## Подсчёт полного текста

| Запись | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX — общая реализация | 401 | 18 |
| Haskell | <span style="color:#176233"><u>390</u></span> | 11 |
| Scala | 836 | 36 |

Размер каждой версии включает общую часть, её собственный код и объявления возможных отказов. [Как считать размер](../COMPARISON_METHODOLOGY.ru.md).

## Когда применять

API ограничен одним ресурсом, тремя callback и произвольным результатом: это не переписывание всего Using.Manager. Маскированный Haskell cleanup может быть прерван в interruptible operation, как у стандартного bracket. Scala следует исключениям JVM. В LMX post отправляет целую операцию владельцу; если action только послал другую работу и вернулся, локальный срок bracket уже завершён. Аварийное завершение процесса и ошибка runtime/выделения при вызове cleanup не дают гарантии успешного внешнего освобождения.

[Ошибки и Message/post](FAILURE_BOUNDARIES.md). [Общие зависимости](IMPLEMENTATION_DEPENDENCIES.md).

## Источники

- [GHC masking and bracket](https://downloads.haskell.org/ghc/9.6.7.20250131/docs/libraries/base-4.18.3.0/Control-Exception.html)
- [Scala Using exception severity](https://www.scala-lang.org/api/2.13.16/scala/util/Using$.html)
