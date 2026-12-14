# J15. Первый найденный индекс без sentinel

## Общий наблюдаемый договор

Вернуть первый нулевой индекс x > limit либо отсутствие результата. Настоящий индекс 0 не смешивается с отсутствием.

Обе формы сохраняют один наблюдаемый договор; процедурная запись показывает управление и изменение данных, функциональная использует общие операции ядра.

LMX Maybe.present/value сопоставляется с Julia nothing/Int. Вычитание единицы применяется только к найденному индексу. Контекст помощника передаётся явно через обычные аргументы и partial; у callback остаётся требуемое число незахваченных аргументов. Динамическая передача одноимённых полей не требуется.

## Вход и ожидаемое наблюдение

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

## Размер полных клиентов

| Полный исходник | Непробельные символы | Все Unicode-символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX процедурный | 153 | 270 | 12 |
| LMX функциональный | 194 | 273 | 12 |
| Julia | <span style="color:#176233"><u>90</u></span> | 117 | 4 |

Обе LMX-формы опубликованы и считаются независимо. Все определения, обработчики и ссылки на throws входят в полный размер. Выбор единственного LMX-варианта по длине не выполняется.

## LMX — процедурный

```lmx
Example:
    xs :[]int
    limit :int
    return: @
    run:
        throws: copy(@(some\throws)) copy(@(none\throws))
        i :int 0
        while: i < length(xs)
            if: xs[i] > limit
                return: some(i)
            i += 1
        return: none()
```

[Полный исходник](source/lmx/procedural/J15.lm3). 153 непробельных символов; 12 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

```lmx
Above:
    int: limit value
    return: int
    accepts:
        return: value > limit

Example:
    xs :[]int
    limit :int
    return: @
    run:
        throws: copy(@(partial\throws)) copy(@(index\throws))
        return: index(xs, partial(@(Above\accepts), (limit)))
```

[Полный исходник](source/lmx/J15.lm3). 194 непробельных символов; 12 непустых строк. Все объявления и Throws включены.

## Julia

[Полный исходник](source/julia/J15.jl).

```julia
function example(xs, limit)
    found = findfirst(x -> x > limit, xs)
    isnothing(found) ? nothing : found - 1
end
```

## Общие библиотечные реализации

- `index` [полная пара реализации](library_comparisons/JI01_comparision.md)
- `partial` [полное тело LMX](../../patterns/LMX_Fn_Receivers/src/generic_functions.lmx)

Тела библиотечного ядра сохранены в одном общем источнике и не размножаются для двух стилей. Иностранный клиент использует свои настоящие средства; соседние comparison-реализации он не импортирует.

## Проверка

LMX и Julia runtime: **NOT_RUN** в этой сборке. Проверяются обе LMX-формы как текст и общий независимый oracle; это не языковое исполнение. Численные размеры пересчитаны по текущим полным исходникам.

## Первичные источники

- <https://docs.julialang.org/en/v1/base/arrays/>
