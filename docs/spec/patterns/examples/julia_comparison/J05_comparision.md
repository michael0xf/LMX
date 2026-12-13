# J05. Энергия отклонений от опорного показания

## Что делает программа

Вычесть baseline из каждого целого измерения и сложить квадраты отклонений. Пустой набор имеет энергию 0, источник не меняется. Домен арифметики выбран без переполнения.

## Входные данные и результат

```json
{
  "arguments": {
    "xs": [
      4,
      7,
      5
    ],
    "baseline": 5
  },
  "result": 5
}
```

## Размер примеров

| Полный исходник | Непробельные символы | Все Unicode-символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX процедурный | 133 | 250 | 12 |
| LMX функциональный | 108 | 167 | 8 |
| Julia | <span style="color:#176233"><u>66</u></span> | 86 | 4 |

Обе LMX-формы опубликованы и считаются независимо. Все определения, обработчики и ссылки на throws входят в полный размер. Выбор единственного LMX-варианта по длине не выполняется.

## LMX — процедурный

```lmx
Example:
    []int: xs
    int: baseline
    return: int
    run:
        int: total := 0
        int: i := 0
        while: i < length(xs)
            int: delta := xs[i] - baseline
            total += delta * delta
            i += 1
        return: total
```

[Полный исходник](source/lmx/procedural/J05.lm3). 133 непробельных символов; 12 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

```lmx
Example:
    []int: xs
    int: baseline
    return: int
    run:
        throws: copy(@sum\throws)
        @: delta := xs - baseline
        return: \sum(delta * delta)
```

[Полный исходник](source/lmx/J05.lm3). 108 непробельных символов; 8 непустых строк. Все объявления и Throws включены.

## Julia

[Полный исходник](source/julia/J05.jl).

```julia
function example(xs, baseline)
    delta = xs .- baseline
    sum(delta .* delta)
end
```

## Общие библиотечные реализации

- `sum`: [полная пара реализации](../../LMX_Fn_Receivers/src/coreStandardNumeric.lmx)

Тела библиотечного ядра сохранены в одном общем источнике и не размножаются для двух стилей. Иностранный клиент использует свои настоящие средства; соседние comparison-реализации он не импортирует.

## Первичные источники

- <https://docs.julialang.org/en/v1/manual/arrays/>
