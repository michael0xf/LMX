# J06. Уникальные задания для нечётного раздела

## Что делает программа

Из входного потока целых ID выбрать нечётные, затем убрать повторы, сохранив порядок первых появлений. Отрицательные нечётные ID допустимы; исходный поток не меняется.

## Входные данные и результат

```json
{
  "arguments": {
    "xs": [
      -3,
      -2,
      1,
      5,
      -3,
      1,
      4
    ]
  },
  "result": [
    -3,
    1,
    5
  ]
}
```

## Размер примеров

| Полный исходник | Непробельные символы | Все Unicode-символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX процедурный | 245 | 473 | 17 |
| LMX функциональный | 112 | 156 | 6 |
| Julia | <span style="color:#176233"><u>59</u></span> | 75 | 4 |

Обе LMX-формы опубликованы и считаются независимо. Все определения, обработчики и ссылки на throws входят в полный размер. Выбор единственного LMX-варианта по длине не выполняется.

## LMX — процедурный

```lmx
Example:
    []int: xs
    return: @
    run:
        throws: copy(@FxSeqPush\append\throws) copy(@record\throws)
        []int: out := []
        int: i := 0
        while: i < length(xs)
            if: xs[i] % 2 != 0
                int: j := 0
                while: j < length(out) && out[j] != xs[i]
                    j += 1
                if: j = length(out)
                    FxSeqPush\append(out, (xs[i] record))
            ---
            i += 1
        return: out
```

[Полный исходник](source/lmx/procedural/J06.lm3). 245 непробельных символов; 17 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

```lmx
Example:
    []int: xs
    return: @
    run:
        throws: copy(@compress\throws) copy(@unique\throws)
        return: unique(compress(xs, xs % 2 != 0))
```

[Полный исходник](source/lmx/J06.lm3). 112 непробельных символов; 6 непустых строк. Все объявления и Throws включены.

## Julia

[Полный исходник](source/julia/J06.jl).

```julia
function example(xs)
    routed = filter(isodd, xs)
    unique(routed)
end
```

## Общие библиотечные реализации

- `compress`: [полная пара реализации](library_comparisons/JI02_comparision.md)
- `unique`: [полная пара реализации](library_comparisons/JI04_comparision.md)

Тела библиотечного ядра сохранены в одном общем источнике и не размножаются для двух стилей. Иностранный клиент использует свои настоящие средства; соседние comparison-реализации он не импортирует.

## Первичные источники

- <https://docs.julialang.org/en/v1/base/collections/>
