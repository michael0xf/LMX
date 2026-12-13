# J14. Проверка заказа против доступных запасов

## Что делает программа

Принять заказ, если длины required и available равны, каждая заказанная величина положительна и не превышает доступный запас на той же позиции. Любое нарушение даёт ложь; пустой заказ с пустым запасом корректен. После отказа дальнейшие позиции не проверяются.

## Входные данные и результат

```json
{
  "arguments": {
    "required": [
      2,
      1,
      4
    ],
    "available": [
      3,
      1,
      6
    ]
  },
  "result": true
}
```

## Размер примеров

| Полный исходник | Непробельные символы | Все Unicode-символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX процедурный | 190 | 326 | 13 |
| LMX функциональный | 359 | 483 | 16 |
| Julia | <span style="color:#176233"><u>141</u></span> | 167 | 4 |

Обе LMX-формы опубликованы и считаются независимо. Все определения, обработчики и ссылки на throws входят в полный размер. Выбор единственного LMX-варианта по длине не выполняется.

## LMX — процедурный

```lmx
Example:
    []int: required
    []int: available
    return: int
    run:
        if: length(required) != length(available)
            return: 0
        int: i := 0
        while: i < length(required)
            if: required[i] <= 0 || required[i] > available[i]
                return: 0
            i += 1
        return: 1
```

[Полный исходник](source/lmx/procedural/J14.lm3). 190 непробельных символов; 13 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

```lmx
Fits:
    []int: required
    []int: available
    int: i
    return: int
    accepts:
        return: required[i] > 0 && required[i] <= available[i]

Example:
    []int: required
    []int: available
    return: int
    run:
        throws: copy(@partial\throws) copy(@FxSeqRange\range\throws) copy(@all\throws)
        if: length(required) != length(available)
            return: 0
        return: all(range(0, length(required), 1), partial(@Fits\accepts, (required; available)))
```

[Полный исходник](source/lmx/J14.lm3). 359 непробельных символов; 16 непустых строк. Все объявления и Throws включены.

## Julia

[Полный исходник](source/julia/J14.jl).

```julia
function example(required, available)
    length(required) == length(available) || return false
    all(i -> 0 < required[i] <= available[i], eachindex(required))
end
```

## Общие библиотечные реализации

- `range`: [полная пара реализации](library_comparisons/JI02_comparision.md)
- `all`: [полная пара реализации](library_comparisons/JI01_comparision.md)
- `partial`: [полная пара реализации](../../LMX_Fn_Receivers/src/generic_functions.lmx)

Тела библиотечного ядра сохранены в одном общем источнике и не размножаются для двух стилей. Иностранный клиент использует свои настоящие средства; соседние comparison-реализации он не импортирует.

## Первичные источники

- <https://docs.julialang.org/en/v1/base/collections/>
