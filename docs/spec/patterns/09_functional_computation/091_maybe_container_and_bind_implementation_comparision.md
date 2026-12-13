# 091. Maybe container and bind implementation

Обёртка `Maybe` хранит признак наличия значения отдельно от самого значения. Благодаря этому даже ноль может быть полноценным результатом.

## Пример

Реализовать some(record), none() и bind(input,next). Полезное значение хранится как запись {type,payload}; отсутствие определяется только флагом present. При наличии next вызывается ровно один раз с полезным значением.

**Результат** — some записи нуля остаётся присутствующим нулём; some записи null остаётся присутствующим null. none не читает value и bind(none,next) не вызывает next. Следующий результат может хранить другой тип.

Клиенты: [082. Monad](082_monad_comparision.md). Одно тело ядра обслуживает обе формы записи.

## LMX — единая общая реализация

```lmx
FxMaybe:
    int: present := 0
    @: value := 0

FxSome:
    @: value
    return: @FxMaybe
    some:
        @: result := (int: present := 0; @: value := 0)
        result\int\present := 1
        result\@\value := value
        return: result

FxNone:
    return: @FxMaybe
    none:
        return: (int: present := 0; @: value := 0)

FxBind:
    @FxMaybe: input
    @: next
    return: @FxMaybe
    bind:
        throws: copy(@FxThrows\call)
        if: input\int\present = 0
            return: input
        @: record := FxApply\apply(next, FxOne\make(input\@\value))
        @FxMaybe: result := \record
        return: result
```

[Исходник](examples/lmx/091_maybe_container_and_bind_implementation.lm3)

Основной листинг — точные определения FxMaybe, FxSome, FxNone, FxBind из действующих исходников пакета. Публичные операции являются частью ядра; общие зависимости посчитаны отдельно в [реестре](IMPLEMENTATION_DEPENDENCIES.md). Другая версия библиотеки для этого примера не выбирается. Сам этот фрагмент не объявлен самостоятельной реализацией ядра.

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

Самостоятельная полная реализация объявленного ниже API для сравнения с LMX; клиент её не импортирует. Это не копия всей стандартной библиотеки.

[Исходник](examples/haskell/091_maybe_container_and_bind_implementation.hs)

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

[Исходник](examples/scala/091_maybe_container_and_bind_implementation.scala)

## Подсчёт полного текста

| Запись | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX — общая реализация | 389 | 26 |
| Haskell | 271 | 10 |
| Scala | <span style="color:#176233"><u>265</u></span> | 12 |

Размер каждой версии включает общую часть, её собственный код и объявления возможных отказов. [Как считать размер](../COMPARISON_METHODOLOGY.ru.md).

## Когда применять

Maybe не исполняет uninit-полезное значение автоматически: попытка передать его продолжению соблюдает обычное правило чтения uninit. Некоторые допустимые записи (например void) могут храниться, но continuation обязан иметь совместимый контракт. Публичная мутация контейнеров исключена договором этой библиотеки. Полный заявленный API здесь — конструкторы/bind либо done/more/runner; весь набор методов Maybe, Option, Free или TailCalls не заявлен.

[Ошибки и Message/post](FAILURE_BOUNDARIES.md). [Общие зависимости](IMPLEMENTATION_DEPENDENCIES.md).

## Источники

- [Haskell 2010 Report, predefined types and Monad](https://www.haskell.org/onlinereport/haskell2010/haskellch6.html)
- [Haskell 2010 Report, declarations and bindings](https://www.haskell.org/onlinereport/haskell2010/haskellch4.html)
- [Scala 3 Book, Algebraic Data Types](https://docs.scala-lang.org/scala3/book/types-adts-gadts.html)
