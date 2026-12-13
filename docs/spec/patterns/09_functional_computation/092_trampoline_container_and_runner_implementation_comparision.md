# 092. Trampoline container and runner implementation

Вычисление возвращает готовый ответ или действие без аргументов. Цикл выполняет очередное действие до тех пор, пока не получит ответ.

## Пример

Реализовать done(record), more(thunk) и trampoline(bounce). more сохраняет функцию без вызова; runner вызывает её ровно один раз на итерацию и возвращает результат done. Частичное связывание аргументов вынесено в общий partial.

**Результат** — trampoline(done(record)) возвращает ту же запись результата без вызова continuation. Каждый more запускает сохранённый thunk один раз. Пример чётности даёт 1,0,0 в LMX и true,false,false в контролях, не накапливая рекурсивный стек шагов.

Клиенты: [083. Trampoline](083_trampoline_comparision.md). Одно тело ядра обслуживает обе формы записи.

## LMX — единая общая реализация

```lmx
FxBounce:
    int: done := 0
    @: value := 0
    @: next := 0

FxDone:
    @: value
    return: @FxBounce
    done:
        @: result := (int: done := 0; @: value := 0; @: next := 0)
        result\done := 1
        result\@\value := value
        return: result

FxMore:
    @: thunk
    return: @
    more:
        throws: FxArity FxKernelFailure FxTypeToken
        @: shape := FxKernel\signature(subject := thunk)
        if: length(shape\inputTypes) != 0
            throw: FxArity()
        @: result := (int: done := 0; @: value := 0; @: next := 0)
        result\@\next := thunk
        return: result

FxTrampoline:
    @FxBounce: current
    return: @
    trampoline:
        throws: copy(@FxThrows\call)
        @: empty := (copy(()))
        while: current\done = 0
            @: record := FxApply\apply(current\@\next empty)
            current := \record
        return: current\@\value
```

[Исходник](examples/lmx/092_trampoline_container_and_runner_implementation.lm3)

Основной листинг — точные определения FxBounce, FxDone, FxMore, FxTrampoline из действующих исходников пакета. Публичные операции являются частью ядра; общие зависимости посчитаны отдельно в [реестре](IMPLEMENTATION_DEPENDENCIES.md). Другая версия библиотеки для этого примера не выбирается. Сам этот фрагмент не объявлен самостоятельной реализацией ядра.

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

Самостоятельная полная реализация объявленного ниже API для сравнения с LMX; клиент её не импортирует. Это не копия всей стандартной библиотеки.

[Исходник](examples/haskell/092_trampoline_container_and_runner_implementation.hs)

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

[Исходник](examples/scala/092_trampoline_container_and_runner_implementation.scala)

## Подсчёт полного текста

| Запись | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX — общая реализация | 559 | 33 |
| Haskell | <span style="color:#176233"><u>198</u></span> | 9 |
| Scala | 303 | 13 |

Размер каждой версии включает общую часть, её собственный код и объявления возможных отказов. [Как считать размер](../COMPARISON_METHODOLOGY.ru.md).

## Когда применять

Контейнер обобщён по результату, но протокол шага намеренно nullary→Bounce. Это математическая форма батута, а не случайная специализация на одном int-аргументе. У произвольной исходной функции аргументы связывает partial с произвольной сигнатурой. Полный заявленный API здесь — конструкторы/bind либо done/more/runner; весь набор методов Maybe, Option, Free или TailCalls не заявлен.

[Ошибки и Message/post](FAILURE_BOUNDARIES.md). [Общие зависимости](IMPLEMENTATION_DEPENDENCIES.md).

## Источники

- [Scala TailCalls API](https://www.scala-lang.org/api/current/scala/util/control/TailCalls%24.html)
- [Haskell 2010 Report, declarations and bindings](https://www.haskell.org/onlinereport/haskell2010/haskellch4.html)
- [Scala 3 Book, Algebraic Data Types](https://docs.scala-lang.org/scala3/book/types-adts-gadts.html)
- [Scala tailrec annotation](https://www.scala-lang.org/api/current/scala/annotation/tailrec.html)
