# 083. Trampoline

Чтобы не накапливать вложенные вызовы, шаг вычисления возвращает либо ответ, либо описание следующего шага. Цикл повторяет шаги до получения ответа.

## Пример

Для неотрицательного n определить чётность. Незавершённый шаг возвращает more(partial(другой_шаг, (n−1))) без вызова другого шага. trampoline вызывает по одному сохранённому thunk до done.

**Результат** — 0 → true, 1 → false, 100001 → false; LMX возвращает 1, 0, 0. Каждый шаг возвращает управление драйверу; вложенная цепочка вызовов even/odd не накапливается.

Общие реализации: [092. Trampoline container and runner implementation](092_trampoline_container_and_runner_implementation_comparision.md), [099. General partial-application implementation](099_integer_partial_application_implementation_comparision.md). Они учитываются отдельно; иностранные клиенты не импортируют эти сравнительные модули.

## Чем отличаются решения

Договор клиента — parity конечного неотрицательного n: 0→1, 1→0, 100001→0. Процедурный цикл хранит состояние; функциональный вариант показывает настоящий trampoline и два шага с общим телом. Полная общая реализация trampoline остаётся отдельно в092. Общий шаг Trampoline\lib\f получает x, n и next явно: evenStep и oddStep вызывают lib\f(1, n, @oddStep) и lib\f(0, n, @evenStep). Тело алгоритма по-прежнему одно.

## LMX — процедурный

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

[Полный исходник](examples/lmx/procedural/083_trampoline.lm3). 82 непробельных символов; 10 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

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

[Полный исходник](examples/lmx/083_trampoline.lm3). 357 непробельных символов; 26 непустых строк. Все объявления и Throws включены.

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

Клиент использует существующее средство языка/библиотеки. Соседняя самостоятельная реализация служит отдельным сравнением и не подключается.

[Исходник](examples/haskell/083_trampoline.hs)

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

[Исходник](examples/scala/083_trampoline.scala)

## Подсчёт полного текста

| Запись | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX — процедурный | <span style="color:#176233"><u>82</u></span> | 10 |
| LMX — функциональный | 357 | 26 |
| Haskell | 307 | 10 |
| Scala | 265 | 8 |

Размер каждой версии включает общую часть, её собственный код и объявления возможных отказов. [Как считать размер](../COMPARISON_METHODOLOGY.ru.md).

## Когда применять

Ограничение n≥0 принадлежит задаче чётности. Общий trampoline не ограничивает результат int или bool. Это последовательный батут; Message, планирование и параллельное выполнение не добавлены. Создание thunk не вызывает исходный шаг.

[Ошибки и Message/post](FAILURE_BOUNDARIES.md). [Общие зависимости](IMPLEMENTATION_DEPENDENCIES.md).

## Источники

- [Haskell free: Free and iter](https://hackage-content.haskell.org/package/free-5.2/docs/Control-Monad-Free.html)
- [Scala TailCalls](https://www.scala-lang.org/api/2.13.16/scala/util/control/TailCalls$.html)
