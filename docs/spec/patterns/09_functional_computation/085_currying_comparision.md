# 085. Currying

Часть аргументов функции можно задать заранее. В примере создаются два независимых способа прибавлять к числу заранее выбранное слагаемое.

## Пример

Объявить сложение и создать независимые префиксы 5 и 100 через поэтапный curry либо partial. add5 используется дважды, однократная ветвь 100 вызывается сразу. Контрольные клиенты используют применение Haskell и Function2.curried Scala; результат 6101006.

**Результат** — 6, 101, 6; demo возвращает 6101006. Возвращённая функция имеет ровно один явный int-вход. Библиотечный LMX-прототип не меняется; две созданные функции независимы.

Общие реализации: [099. General partial-application implementation](099_integer_partial_application_implementation_comparision.md). Они учитываются отдельно; иностранные клиенты не импортируют эти сравнительные модули.

## Чем отличаются решения

Процедурный вариант целиком показывает собственные окружения и прямой вызов. Функциональный использует общий curry. Независимость сохранённых5/100 и остаточная сигнатура одинаковы; общие тела ядра в099 не размножаются.

У `apply` один вход `second`. Его DATA — `inputs`. Вызов `parent()` возвращает родителя `inputs`, поэтому каждому методу доступны операция и первый аргумент именно его копии.

## LMX — процедурный

```lmx
CapturePrototype:
    int: saved := 0
    @: operation := 0
    inputs:
        int: second
        return: int
        apply:
            @: owner := parent()
            return: owner\@\operation(owner\int\saved second)

Curry:
    @: binary
    int: first
    return: @
    capture:
        @: instance := (merge(@CapturePrototype, (int: saved := first; @: operation := binary)))
        return: @instance\inputs\apply

Addition:
    int: first second
    return: int
    apply:
        return: first + second

Demo:
    return: int
    run:
        @:
            add5 := Curry\capture(@Addition\apply, 5)
            add100 := Curry\capture(@Addition\apply, 100)
        int: saved := 1000
        return: add5(1) * 1000000 + add100(1) * 1000 + add5(1)
```

[Полный исходник](examples/lmx/procedural/085_currying.lm3). 505 непробельных символов; 29 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

```lmx
Addition:
    int: first second
    return: int
    apply:
        return: first + second

Demo:
    return: int
    run:
        throws: copy(@curry\throws) FxRecordArity
        @: add := curry(@Addition\apply), add5 := add(5)
        return: add5(1) * 1000000 + add(100)(1) * 1000 + add5(1)
```

[Полный исходник](examples/lmx/085_currying.lm3). 206 непробельных символов; 11 непустых строк. Все объявления и Throws включены.

## Haskell

```haskell
module CurryingExample where

add :: Int -> Int -> Int
add first second = first + second

demo :: Int
demo = let add5 = add 5
       in add5 1 * 1000000 + add 100 1 * 1000 + add5 1
```

Клиент использует существующее средство языка/библиотеки. Соседняя самостоятельная реализация служит отдельным сравнением и не подключается.

[Исходник](examples/haskell/085_currying.hs)

## Scala

```scala
object CurryingExample {
  def add(first: Int, second: Int): Int = first + second
  def demo: Int = {
    val curried = (add _).curried
    val add5 = curried(5)
    add5(1) * 1000000 + curried(100)(1) * 1000 + add5(1)
  }
}
```

[Исходник](examples/scala/085_currying.scala)

## Подсчёт полного текста

| Запись | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX — процедурный | 505 | 29 |
| LMX — функциональный | 206 | 11 |
| Haskell | <span style="color:#176233"><u>131</u></span> | 6 |
| Scala | 169 | 8 |

Размер каждой версии включает общую часть, её собственный код и объявления возможных отказов. [Как считать размер](../COMPARISON_METHODOLOGY.ru.md).

## Когда применять

int относится только к прикладному сложению и числовой кодировке 6101006. Общее partial не ограничено int×int→int. Для k=N оно возвращает отложенный nullary callable и не вызывает исходную функцию при создании.

[Ошибки и Message/post](FAILURE_BOUNDARIES.md). [Общие зависимости](IMPLEMENTATION_DEPENDENCIES.md).

## Источники

- [Scala Function2.curried](https://www.scala-lang.org/api/2.13.16/scala/Function2.html)
- [Haskell curried application](https://www.haskell.org/onlinereport/haskell2010/haskellch3.html)
