# J08. История отрицательных остатков

## Что делает программа

Построить все остатки счёта: начальный seed и результат каждого поступления или списания из xs. Вернуть только отрицательные остатки в хронологическом порядке, включая отрицательный начальный остаток. Пустой вход может дать один отрицательный seed; переполнение исключено.

## Входные данные и результат

```json
{
  "arguments": {
    "xs": [
      -8,
      2,
      -5,
      10
    ],
    "seed": 5
  },
  "result": [
    -3,
    -1,
    -6
  ]
}
```

## Размер примеров

| Полный исходник | Непробельные символы | Все Unicode-символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX процедурный | 227 | 413 | 17 |
| LMX функциональный | 211 | 292 | 12 |
| Julia | <span style="color:#176233"><u>90</u></span> | 110 | 4 |

Обе LMX-формы опубликованы и считаются независимо. Все определения, обработчики и ссылки на throws входят в полный размер. Выбор единственного LMX-варианта по длине не выполняется.

## LMX — процедурный

```lmx
Example:
    []int: xs
    int: seed
    return: @
    run:
        throws: copy(@FxSeqPush\append\throws) copy(@record\throws)
        []@: out := []
        int: balance := seed
        int: i := 0
        while: 1
            if: balance < 0
                FxSeqPush\append(out, (balance record))
            if: i = length(xs)
                break
            balance += xs[i]
            i += 1
        return: out
```

[Полный исходник](source/lmx/procedural/J08.lm3). 227 непробельных символов; 17 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

```lmx
Negative:
    int: value
    return: int
    accepts:
        return: value < 0

Example:
    []int: xs
    int: seed
    return: @
    run:
        throws: copy(@scanl\throws) copy(@record\throws) copy(@filter\throws)
        return: filter(scanl(xs, (seed record), `+`), @Negative\accepts)
```

[Полный исходник](source/lmx/J08.lm3). 211 непробельных символов; 12 непустых строк. Все объявления и Throws включены.

## Julia

[Полный исходник](source/julia/J08.jl).

```julia
function example(xs, seed)
    balances = [seed; accumulate(+, xs; init=seed)]
    filter(<(0), balances)
end
```

## Общие библиотечные реализации

- `scanl`: [полная пара реализации](library_comparisons/JI01_comparision.md)
- `record`: [полная пара реализации](library_comparisons/JI01_comparision.md)
- `filter`: [полная пара реализации](library_comparisons/JI01_comparision.md)

Тела библиотечного ядра сохранены в одном общем источнике и не размножаются для двух стилей. Иностранный клиент использует свои настоящие средства; соседние comparison-реализации он не импортирует.

## Первичные источники

- <https://docs.julialang.org/en/v1/base/arrays/>
