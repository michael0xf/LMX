# J16. Доля годных измерений в промилле

## Что делает программа

Посчитать значения в включённом интервале [lo,hi] и вернуть целую долю годных на тысячу: floor(1000*accepted/length). Для пустого входа вернуть 0. Источник сохраняется; произведение 1000*length помещается в int.

## Входные данные и результат

```json
{
  "arguments": {
    "xs": [
      9,
      10,
      11,
      12,
      20
    ],
    "lo": 10,
    "hi": 12
  },
  "result": 600
}
```

## Размер примеров

| Полный исходник | Непробельные символы | Все Unicode-символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX процедурный | 186 | 370 | 17 |
| LMX функциональный | 179 | 302 | 13 |
| Julia | <span style="color:#176233"><u>103</u></span> | 139 | 5 |

Обе LMX-формы опубликованы и считаются независимо. Все определения, обработчики и ссылки на throws входят в полный размер. Выбор единственного LMX-варианта по длине не выполняется.

## LMX — процедурный

```lmx
Example:
    []int: xs
    int: lo
    int: hi
    return: int
    run:
        int: n := length(xs)
        if: n = 0
            return: 0
        int: accepted := 0
        int: i := 0
        while: i < n
            if: xs[i] >= lo && xs[i] <= hi
                accepted += 1
            i += 1
        int: scaled := 1000 * accepted
        return: (scaled - scaled % n) / n
```

[Полный исходник](source/lmx/procedural/J16.lm3). 186 непробельных символов; 17 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

```lmx
Example:
    []int: xs
    int: lo
    int: hi
    return: int
    run:
        throws: copy(@sum\throws)
        int: n := length(xs)
        if: n = 0
            return: 0
        int: accepted := \sum((xs >= lo) * (xs <= hi))
        int: scaled := 1000 * accepted
        return: (scaled - scaled % n) / n
```

[Полный исходник](source/lmx/J16.lm3). 179 непробельных символов; 13 непустых строк. Все объявления и Throws включены.

## Julia

[Полный исходник](source/julia/J16.jl).

```julia
function example(xs, lo, hi)
    isempty(xs) && return 0
    accepted = count(x -> lo <= x <= hi, xs)
    1000 * accepted ÷ length(xs)
end
```

## Общие библиотечные реализации

- `sum`: [полная пара реализации](../../LMX_Fn_Receivers/src/coreStandardNumeric.lmx)

Тела библиотечного ядра сохранены в одном общем источнике и не размножаются для двух стилей. Иностранный клиент использует свои настоящие средства; соседние comparison-реализации он не импортирует.

## Первичные источники

- <https://docs.julialang.org/en/v1/base/collections/>
