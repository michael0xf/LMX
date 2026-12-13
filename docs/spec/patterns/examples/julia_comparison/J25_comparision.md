# J25. Калибровка сигнала и отбор по порогу

## Что делает программа

Из одномерного Array xs получить gain*x+bias для каждого отсчёта, затем сохранить значения не ниже limit в исходном порядке. Источник сохраняется; результат — новый внешний Array, включая пустой результат. Полный числовой тип T и его скалярные операции произвольны, при условии что умножение и сложение замкнуты в T, сравнение чистое и входы допускаются выбранным профилем. Никакого ограничения только на int нет; наблюдения выполняются без арифметического переполнения и нехватки ресурсов.

Один прикладной договор: процедурный вариант задаёт алгоритм циклами, функциональный использует общие выражения и операции. Все объявления и throws входят в размер; обе формы требуют нового P0-прогона.

Функциональный LMX объединяет только калибровочное выражение fuse(gain * xs + bias) в один обход. Создание маски >= и compress — следующие самостоятельные операции; вся цепочка не объявляется одним циклом. Julia автоматически объединяет соседние dot-вызовы. Процедурный вариант явно читает, вычисляет и отбирает отсчёты в одном цикле; результат выделяется по фактическому профилю источника. Это сравнение полных исходников, без заявления о выигрыше по времени. В throws отдельно скопированы исходы fuse и выбранных операций: fuse не обещает скрытого union любого RAW-выражения.

## Входные данные и результат

```json
{
  "arguments": {
    "xs": [
      -2,
      0,
      3,
      5
    ],
    "gain": 2,
    "bias": 1,
    "limit": 5
  },
  "result": [
    7,
    11
  ]
}
```

## Размер примеров

| Полный исходник | Непробельные символы | Все Unicode-символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX процедурный | 332 | 545 | 20 |
| LMX функциональный | 217 | 295 | 10 |
| Julia | <span style="color:#176233"><u>93</u></span> | 117 | 4 |

Обе LMX-формы опубликованы и считаются независимо. Все определения, обработчики и ссылки на throws входят в полный размер. Выбор единственного LMX-варианта по длине не выполняется.

## LMX — процедурный

```lmx
Example:
    @: xs
    @: gain
    @: bias
    @: limit
    return: @
    run:
        throws: copy(@FxSeqInfo\get\throws) copy(@FxSeqAllocate\make\throws) copy(@sys\resize\throws)
        @: info := FxSeqInfo\get(xs)
        @: out := FxSeqAllocate\make(info\arrayType, length(xs))
        int: used := 0
        int: i := 0
        while: i < length(xs)
            @: value := gain * xs[i] + bias
            if: value >= limit
                out[used] := value
                used += 1
            i += 1
        sys\resize(out used)
        return: out
```

[Полный исходник](source/lmx/procedural/J25.lm3). 332 непробельных символов; 20 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

```lmx
Example:
    @: xs
    @: gain
    @: bias
    @: limit
    return: @
    run:
        throws: copy(@fuse\throws) copy(@`*`\throws) copy(@`+`\throws) copy(@`>=`\throws) copy(@compress\throws)
        @: calibrated := fuse(gain * xs + bias)
        return: compress(calibrated, calibrated >= limit)
```

[Полный исходник](source/lmx/J25.lm3). 217 непробельных символов; 10 непустых строк. Все объявления и Throws включены.

## Julia

[Полный исходник](source/julia/J25.jl).

```julia
function example(xs, gain, bias, limit)
    calibrated = gain .* xs .+ bias
    calibrated[calibrated .>= limit]
end
```

## Общие библиотечные реализации

- `compress`: [полная пара реализации](library_comparisons/JI02_comparision.md)
- `fuse`: [договор Expression](../../../FUSION.ru.md)
- `* / + / >=`: [договор Expression](../../../ARRAY_EXPRESSIONS.ru.md)
- `depth`: [договор Expression](../../../OPERATOR_DEPTH.ru.md)

Тела библиотечного ядра сохранены в одном общем источнике и не размножаются для двух стилей. Иностранный клиент использует свои настоящие средства; соседние comparison-реализации он не импортирует.

## Первичные источники

- <https://docs.julialang.org/en/v1/manual/functions/#man-vectorized>
- <https://docs.julialang.org/en/v1/manual/arrays/>
