# J07. Последовательные списания и возвраты с нижней границей

## Что делает программа

Начать с неотрицательного seed. Положительное amount списывает средства, отрицательное возвращает их; после каждого шага баланс ограничивается снизу нулём. Порядок важен: превышение доступного баланса не превращается в переносимый долг. Пустой вход сохраняет seed; переполнение исключено.

## Входные данные и результат

```json
{
  "arguments": {
    "xs": [
      13,
      -5,
      3
    ],
    "seed": 10
  },
  "result": 2
}
```

## Размер примеров

| Полный исходник | Непробельные символы | Все Unicode-символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX процедурный | 131 | 264 | 13 |
| LMX функциональный | 230 | 352 | 16 |
| Julia | <span style="color:#176233"><u>95</u></span> | 117 | 4 |

Обе LMX-формы опубликованы и считаются независимо. Все определения, обработчики и ссылки на throws входят в полный размер. Выбор единственного LMX-варианта по длине не выполняется.

## LMX — процедурный

```lmx
Example:
    []int: xs
    int: seed
    return: int
    run:
        int: balance := seed
        int: i := 0
        while: i < length(xs)
            balance -= xs[i]
            if: balance < 0
                balance := 0
            i += 1
        return: balance
```

[Полный исходник](source/lmx/procedural/J07.lm3). 131 непробельных символов; 13 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

```lmx
BudgetStep:
    int: balance
    int: amount
    return: int
    apply:
        int: next := balance - amount
        if: next < 0
            return: 0
        return: next

Example:
    []int: xs
    int: seed
    return: int
    run:
        throws: copy(@foldl\throws) copy(@record\throws)
        return: \foldl(xs, (seed record), @BudgetStep\apply)
```

[Полный исходник](source/lmx/J07.lm3). 230 непробельных символов; 16 непустых строк. Все объявления и Throws включены.

## Julia

[Полный исходник](source/julia/J07.jl).

```julia
function example(xs, seed)
    debit(balance, amount) = max(balance - amount, 0)
    foldl(debit, xs; init=seed)
end
```

## Общие библиотечные реализации

- `foldl`: [полная пара реализации](library_comparisons/JI01_comparision.md)
- `record`: [полная пара реализации](library_comparisons/JI01_comparision.md)

Тела библиотечного ядра сохранены в одном общем источнике и не размножаются для двух стилей. Иностранный клиент использует свои настоящие средства; соседние comparison-реализации он не импортирует.

## Первичные источники

- <https://docs.julialang.org/en/v1/base/collections/>
