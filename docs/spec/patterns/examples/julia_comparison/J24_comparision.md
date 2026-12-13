# J24. Пары покупок в пределах бюджета

## Что делает программа

Из двух списков цен построить пары (x,y), для которых x+y не превышает budget. Сначала меняется правый список, затем левый; равные цены и повторные пары не удаляются. Пустой любой вход даёт пустой результат, источники сохраняются; арифметика без переполнения.

## Входные данные и результат

```json
{
  "arguments": {
    "left": [
      2,
      5
    ],
    "right": [
      3,
      6
    ],
    "budget": 8
  },
  "result": [
    [
      2,
      3
    ],
    [
      2,
      6
    ],
    [
      5,
      3
    ]
  ]
}
```

## Размер примеров

| Полный исходник | Непробельные символы | Все Unicode-символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX процедурный | 263 | 459 | 17 |
| LMX функциональный | 404 | 555 | 22 |
| Julia | <span style="color:#176233"><u>78</u></span> | 103 | 3 |

Обе LMX-формы опубликованы и считаются независимо. Все определения, обработчики и ссылки на throws входят в полный размер. Выбор единственного LMX-варианта по длине не выполняется.

## LMX — процедурный

```lmx
Example:
    []int: left
    []int: right
    int: budget
    return: @
    run:
        throws: copy(@FxSeqPush\append\throws) copy(@record\throws)
        []@: out := []
        int: i := 0
        while: i < length(left)
            int: j := 0
            while: j < length(right)
                if: left[i] + right[j] <= budget
                    FxSeqPush\append(out, ((left[i]; right[j]) record))
                j += 1
            i += 1
        return: out
```

[Полный исходник](source/lmx/procedural/J24.lm3). 263 непробельных символов; 17 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

```lmx
Pair:
    int: x
    int: y
    return: @
    make:
        return: (x; y)

Row:
    []int: right
    int: budget
    int: x
    return: @
    expand:
        throws: copy(@map\throws) copy(@compress\throws) copy(@partial\throws)
        return: map(compress(right, x + right <= budget), partial(@Pair\make, (x)))

Example:
    []int: left
    []int: right
    int: budget
    return: @
    run:
        throws: copy(@FxListBind\bind\throws) copy(@Row\expand\throws) copy(@partial\throws)
        return: bind(left, partial(@Row\expand, (right; budget)))
```

[Полный исходник](source/lmx/J24.lm3). 404 непробельных символов; 22 непустых строк. Все объявления и Throws включены.

## Julia

[Полный исходник](source/julia/J24.jl).

```julia
function example(left, right, budget)
    [(x, y) for x in left for y in right if x + y <= budget]
end
```

## Общие библиотечные реализации

- `map`: [полная пара реализации](library_comparisons/JI01_comparision.md)
- `bind`: [полная пара реализации](library_comparisons/JI01_comparision.md)
- `compress`: [полная пара реализации](library_comparisons/JI02_comparision.md)
- `partial`: [полная пара реализации](../../LMX_Fn_Receivers/src/generic_functions.lmx)

Тела библиотечного ядра сохранены в одном общем источнике и не размножаются для двух стилей. Иностранный клиент использует свои настоящие средства; соседние comparison-реализации он не импортирует.

## Первичные источники

- <https://docs.julialang.org/en/v1/manual/arrays/>
- <https://docs.julialang.org/en/v1/base/iterators/>
