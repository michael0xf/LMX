# 082. Monad

Значение может отсутствовать. Обёртка `Maybe` различает эти два случая, а операция `bind` передаёт следующему шагу только имеющееся значение.

## Пример

Выполнить some(x) bind @half bind @half. Значение хранится со своим фактическим типом, half получает его обычным вызовом. При None следующие продолжения пропускаются. Проверки остаются 8, 6, 3 и дополнительно 0.

**Результат** — 8 → присутствующее 2; 6 → отсутствие после второго half; 3 → отсутствие после первого half, второй half не вызывается. Готовая ссылка на half сама по себе вызовом не является.

Общие реализации: [091. Maybe container and bind implementation](091_maybe_container_and_bind_implementation_comparision.md). Они учитываются отдельно; иностранные клиенты не импортируют эти сравнительные модули.

## Чем отличаются решения

Оба варианта вызывают half по порядку и прекращают цепочку после none. Процедурный код проверяет present явно; функциональный использует общий bind. some/value capture остаётся общим конструктором ядра.

## LMX — процедурный

```lmx
Example:
    int: x
    return: @FxMaybe
    half:
        throws: FxRecordArity
        if: x % 2 = 0
            return: some(x / 2)
        return: none()
    run:
        throws: copy(@half\throws)
        @: result := half()
        if: result\int\present = 0
            return: result
        return: half(\result\value)
```

[Полный исходник](examples/lmx/procedural/082_monad.lm3). 197 непробельных символов; 14 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

```lmx
Example:
    int: x
    return: @FxMaybe
    half:
        throws: FxRecordArity
        if: x % 2 = 0
            return: some(x / 2)
        return: none()
    run:
        throws: FxRecordArity copy(@FxMaybeBindOperand\bind\throws)
        return: some(x) bind @half bind @half
```

[Полный исходник](examples/lmx/082_monad.lm3). 183 непробельных символов; 11 непустых строк. Все объявления и Throws включены.

## Haskell

```haskell
module MonadExample where

half :: Int -> Maybe Int
half x = if even x then Just (x `div` 2) else Nothing

run :: Int -> Maybe Int
run x = Just x >>= half >>= half
```

Клиент использует существующее средство языка/библиотеки. Соседняя самостоятельная реализация служит отдельным сравнением и не подключается.

[Исходник](examples/haskell/082_monad.hs)

## Scala

```scala
object MonadExample {
  def half(x: Int): Option[Int] =
    if (x % 2 == 0) Some(x / 2) else None
  def run(x: Int): Option[Int] = Some(x).flatMap(half).flatMap(half)
}
```

[Исходник](examples/scala/082_monad.scala)

## Подсчёт полного текста

| Запись | Непробельные символы | Непустые строки |
| --- | ---: | ---: |
| LMX — процедурный | 197 | 14 |
| LMX — функциональный | 183 | 11 |
| Haskell | <span style="color:#176233"><u>125</u></span> | 5 |
| Scala | 135 | 5 |

Размер каждой версии включает общую часть, её собственный код и объявления возможных отказов. [Как считать размер](../COMPARISON_METHODOLOGY.ru.md).

## Когда применять

Чётность — конкретная задача над int; библиотечные конструкторы и bind этим типом не ограничены. Требуется подготовленный контекст публичных семейств и адаптивного входа. Законы монады относятся к допустимым чистым продолжениям и наблюдаемым значениям.

[Ошибки и Message/post](FAILURE_BOUNDARIES.md). [Общие зависимости](IMPLEMENTATION_DEPENDENCIES.md).

## Источники

- [Haskell Maybe and Monad instance](https://hackage-content.haskell.org/package/base-4.21.0.0/docs/Data-Maybe.html)
- [Scala Option.flatMap](https://www.scala-lang.org/api/2.13.16/scala/Option.html)
