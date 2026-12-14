# 099. General partial-application implementation

Частичное применение `partial` закрепляет несколько первых аргументов функции и возвращает функцию для остальных аргументов.

## Пример

Реализовать произвольный типизированный префикс без привязки к int и двум входам: сохранить k из N значений в порядке и вернуть callable для N-k входов, не вызывая цель. Haskell Args/Callable и Scala Tuple/Callable задают вектор типов явно; LMX отражает существующий DATA и дополнительно сохраняет его defaults/binding.

**Результат** — общий случай сохраняет порядок и типы входов, точный R и объявленные failures. Для клиента сложения результат — 6,101,6. Для N=0 фабрика возвращает nullary callable; для k>N отказ происходит до публикации результата.

Клиенты: [085. Currying](085_currying_comparision.md), [083. Trampoline](083_trampoline_comparision.md). Одно тело ядра обслуживает обе формы записи.

## LMX — единая общая реализация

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

[Исходник](examples/lmx/099_integer_partial_application_implementation.lm3)

Основной листинг — точные определения FxPartial из действующих исходников пакета. Публичные операции являются частью ядра; общие зависимости посчитаны отдельно в [реестре](IMPLEMENTATION_DEPENDENCIES.md). Другая версия библиотеки для этого примера не выбирается. Сам этот фрагмент не объявлен самостоятельной реализацией ядра.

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

Самостоятельная полная реализация объявленного ниже API для сравнения с LMX; клиент её не импортирует. Это не копия всей стандартной библиотеки.

[Исходник](examples/haskell/099_integer_partial_application_implementation.hs)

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

[Исходник](examples/scala/099_integer_partial_application_implementation.scala)

## Подсчёт полного текста

| Запись | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX — общая реализация | 505 | 16 |
| Haskell | 699 | 17 |
| Scala | <span style="color:#176233"><u>263</u></span> | 7 |

Размер каждой версии включает общую часть, её собственный код и объявления возможных отказов. [Как считать размер](../COMPARISON_METHODOLOGY.ru.md).

## Когда применять

Все три реализации допускают пустой/полный префикс, разнородные значения, независимые захваты, ссылочную идентичность и void/Unit. Haskell/Scala отвергают неверные формы статически, а нулевой вызов получает Nil/EmptyTuple. LMX сохраняет значения по умолчанию и объявления с `context` исходного метода. Известные требования проверяет транслятор. Интерпретатор и нативный L3 проверяют достигнутые операции. Foreign Callable — только сравнение реализации; usage его не импортирует.

[Ошибки и Message/post](FAILURE_BOUNDARIES.md). [Общие зависимости](IMPLEMENTATION_DEPENDENCIES.md).

## Источники

- [GHC GADTs](https://ghc.gitlab.haskell.org/ghc/doc/users_guide/exts/gadt.html)
- [Scala Tuple concatenation](https://www.scala-lang.org/api/3.x/scala/Tuple.html)
