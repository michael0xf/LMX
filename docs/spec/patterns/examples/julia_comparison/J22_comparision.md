# J22. Последние четыре цифры нормализованного номера

## Что делает программа

Из ASCII-текста сохранить только символы 0–9, затем вернуть последние четыре цифры или весь результат, если он короче. Ведущие нули в оставшейся части сохраняются; это строковая обработка, не преобразование в число. Пустой набор цифр даёт пустую строку.

## Входные данные и результат

```json
{
  "arguments": {
    "text": "invoice42-ref-09123"
  },
  "result": "9123"
}
```

## Размер примеров

| Полный исходник | Непробельные символы | Все Unicode-символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX процедурный | 317 | 555 | 19 |
| LMX функциональный | 156 | 214 | 7 |
| Julia | <span style="color:#176233"><u>72</u></span> | 95 | 4 |

Обе LMX-формы опубликованы и считаются независимо. Все определения, обработчики и ссылки на throws входят в полный размер. Выбор единственного LMX-варианта по длине не выполняется.

## LMX — процедурный

```lmx
Example:
    []char: text
    return: []char
    run:
        throws: copy(@FxSeqPush\append\throws) copy(@record\throws) copy(@sys\resize\throws)
        []char: out := []
        int: i := 0
        while: i < length(text)
            if: text[i] >= '0' && text[i] <= '9'
                FxSeqPush\append(out, (text[i] record))
            i += 1
        int: drop := length(out) - 4
        if: drop > 0
            i := 0
            while: i < 4
                out[i] := out[drop + i]
                i += 1
            sys\resize(out 4)
        return: out
```

[Полный исходник](source/lmx/procedural/J22.lm3). 317 непробельных символов; 19 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

```lmx
Example:
    []char: text
    return: []char
    run:
        throws: copy(@compress\throws) copy(@last\throws)
        []char: digits := \compress(text, (text >= '0') * (text <= '9'))
        return: \last(digits 4)
```

[Полный исходник](source/lmx/J22.lm3). 156 непробельных символов; 7 непустых строк. Все объявления и Throws включены.

## Julia

[Полный исходник](source/julia/J22.jl).

```julia
function example(text)
    digits = filter(c -> '0' <= c <= '9', text)
    last(digits, 4)
end
```

## Общие библиотечные реализации

- `compress`: [полная пара реализации](library_comparisons/JI02_comparision.md)
- `last`: [полная пара реализации](../../LMX_Fn_Receivers/src/last.lmx)

Тела библиотечного ядра сохранены в одном общем источнике и не размножаются для двух стилей. Иностранный клиент использует свои настоящие средства; соседние comparison-реализации он не импортирует.

## Первичные источники

- <https://docs.julialang.org/en/v1/base/collections/>
- <https://docs.julialang.org/en/v1/base/strings/>
