# J15. Первый найденный индекс без sentinel

## Что делает программа

Вернуть первый нулевой индекс x > limit либо отсутствие результата. Настоящий индекс 0 не смешивается с отсутствием.

Задача в обоих вариантах одна. Процедурная запись показывает управление и изменение данных, функциональная использует общие операции ядра.

LMX Maybe.present/value сопоставляется с Julia nothing/Int. Вычитание единицы применяется только к найденному индексу. Контекст помощника передаётся явно через обычные аргументы и partial; у callback остаётся требуемое число незахваченных аргументов. Динамическая передача одноимённых полей не требуется.

## Входные данные и результат

```json
{
  "arguments": {
    "xs": [
      2,
      8,
      9
    ],
    "limit": 5
  },
  "result": {
    "present": true,
    "value": 1
  }
}
```

## Размер примеров

| Полный исходник | Непробельные символы | Все Unicode-символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX процедурный | 149 | 266 | 12 |
| LMX функциональный | 192 | 276 | 13 |
| Julia | <span style="color:#176233"><u>90</u></span> | 117 | 4 |

Обе LMX-формы опубликованы и считаются независимо. Все определения, обработчики и ссылки на throws входят в полный размер. Выбор единственного LMX-варианта по длине не выполняется.

## LMX — процедурный

```lmx
Example:
    []int: xs
    int: limit
    return: @
    run:
        throws: copy(@some\throws) copy(@none\throws)
        int: i := 0
        while: i < length(xs)
            if: xs[i] > limit
                return: some(i)
            i += 1
        return: none()
```

[Полный исходник](source/lmx/procedural/J15.lm3). 149 непробельных символов; 12 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

```lmx
Above:
    int: limit
    int: value
    return: int
    accepts:
        return: value > limit

Example:
    []int: xs
    int: limit
    return: @
    run:
        throws: copy(@partial\throws) copy(@index\throws)
        return: index(xs, partial(@Above\accepts, (limit)))
```

[Полный исходник](source/lmx/J15.lm3). 192 непробельных символов; 13 непустых строк. Все объявления и Throws включены.

## Julia

[Полный исходник](source/julia/J15.jl).

```julia
function example(xs, limit)
    found = findfirst(x -> x > limit, xs)
    isnothing(found) ? nothing : found - 1
end
```

## Общие библиотечные реализации

- `index`: [полная пара реализации](library_comparisons/JI01_comparision.md)
- `partial`: [полная пара реализации](../../LMX_Fn_Receivers/src/generic_functions.lmx)

Тела библиотечного ядра сохранены в одном общем источнике и не размножаются для двух стилей. Иностранный клиент использует свои настоящие средства; соседние comparison-реализации он не импортирует.

## Первичные источники

- <https://docs.julialang.org/en/v1/base/arrays/>
