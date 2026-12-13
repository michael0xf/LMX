# J09. Общий дефицит по сопоставленным позициям склада

## Что делает программа

Попарно сопоставить требуемое и доступное количество до конца более короткого входа. Излишки одной позиции не компенсируют дефицит другой: сложить max(required-available,0) для сопоставленных позиций. Пустой любой вход даёт 0; входы сохраняются, переполнение исключено.

## Входные данные и результат

```json
{
  "arguments": {
    "left": [
      5,
      2,
      7
    ],
    "right": [
      3,
      4
    ]
  },
  "result": 2
}
```

## Размер примеров

| Полный исходник | Непробельные символы | Все Unicode-символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX процедурный | 153 | 292 | 13 |
| LMX функциональный | 237 | 358 | 16 |
| Julia | <span style="color:#176233"><u>121</u></span> | 146 | 4 |

Обе LMX-формы опубликованы и считаются независимо. Все определения, обработчики и ссылки на throws входят в полный размер. Выбор единственного LMX-варианта по длине не выполняется.

## LMX — процедурный

```lmx
Example:
    []int: left
    []int: right
    return: int
    run:
        int: total := 0
        int: i := 0
        while: i < length(left) && i < length(right)
            int: gap := left[i] - right[i]
            if: gap > 0
                total += gap
            i += 1
        return: total
```

[Полный исходник](source/lmx/procedural/J09.lm3). 153 непробельных символов; 13 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

```lmx
Shortage:
    int: required
    int: available
    return: int
    value:
        int: gap := required - available
        if: gap > 0
            return: gap
        return: 0

Example:
    []int: left
    []int: right
    return: int
    run:
        throws: copy(@zipWith\throws) copy(@sum\throws)
        return: \sum(zipWith(left, right, @Shortage\value))
```

[Полный исходник](source/lmx/J09.lm3). 237 непробельных символов; 16 непустых строк. Все объявления и Throws включены.

## Julia

[Полный исходник](source/julia/J09.jl).

```julia
function example(left, right)
    shortages = [max(required - available, 0) for (required, available) in zip(left, right)]
    sum(shortages)
end
```

## Общие библиотечные реализации

- `zipWith`: [полная пара реализации](library_comparisons/JI01_comparision.md)
- `sum`: [полная пара реализации](../../LMX_Fn_Receivers/src/coreStandardNumeric.lmx)

Тела библиотечного ядра сохранены в одном общем источнике и не размножаются для двух стилей. Иностранный клиент использует свои настоящие средства; соседние comparison-реализации он не импортирует.

## Первичные источники

- <https://docs.julialang.org/en/v1/base/iterators/>
