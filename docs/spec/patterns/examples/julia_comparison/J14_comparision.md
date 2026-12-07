# J14. Проверка заказа против доступных запасов

## Общий наблюдаемый договор

Принять заказ, если длины required и available равны, каждая заказанная величина положительна и не превышает доступный запас на той же позиции. Любое нарушение даёт ложь; пустой заказ с пустым запасом корректен. После отказа дальнейшие позиции не проверяются.

Обе полные реализации выполняют один новый прикладной сценарий: процедурная задаёт алгоритм явно, функциональная использует общие операции ядра. Изменённые тексты требуют нового P0-прогона.

Сценарий расширен по замечанию автора: показана обработка данных и полезный итог, а не только вызов одной функции. Обе полные реализации выполняют один новый прикладной сценарий: процедурная задаёт алгоритм явно, функциональная использует общие операции ядра. Изменённые тексты требуют нового P0-прогона. Контекст помощника передаётся явно через обычные аргументы и partial; у callback остаётся требуемое число незахваченных аргументов. Динамическая передача одноимённых полей не требуется.

## Вход и ожидаемое наблюдение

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

## Размер полных клиентов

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
        int: i 0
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

## Проверка

Изменённые LMX-исходники: parser/P0 **NOT_RUN**; прежний receipt не переносится на новый хэш. LMX и Julia runtime: **NOT_RUN** в этой сборке. Проверяются обе LMX-формы как текст и общий независимый oracle; это не языковое исполнение. Численные размеры пересчитаны по текущим полным исходникам.

## Первичные источники

- <https://docs.julialang.org/en/v1/base/collections/>
