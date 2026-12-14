# S17. LOOP: условное накопление

Полное сравнение на указанном домене.

## Общий договор

Сложить квадраты нечётных целых из списка; пустой вход даёт 0. Отрицательные нечётные числа тоже включаются. Вход не меняется.

## Входы и ожидаемые наблюдения

```json
[
  {
    "args": [
      [
        1,
        2,
        3,
        4
      ]
    ],
    "expected": 10
  },
  {
    "args": [
      []
    ],
    "expected": 0
  },
  {
    "args": [
      [
        -3,
        -2,
        0,
        5
      ]
    ],
    "expected": 34
  }
]
```

## Размер полных вариантов

| Источник | Без пробельных | Все символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX — процедурный | 134 | 282 | 13 |
| LMX — функциональный | 145 | 211 | 8 |
| Common Lisp / SBCL | 57 | 74 | 2 |

Оба стиля LMX сравниваются независимо по одному договору. Все объявления, вспомогательные определения и Throws входят в размер. Реализация общих библиотечных операций учитывается отдельно один раз.

## LMX — процедурный

```lmx
Example:
    items :[]int
    return: int
    run:
        int:
            total := 0
            i := 0
        while: i < length(items)
            value :int items[i]
            if: value % 2 != 0
                total += value * value
            i += 1
        return: total
```

[Полный исходник](source/lmx/procedural/S17.lm3). 134 непробельных символов; 13 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

```lmx
Example:
    items :[]int
    return: int
    run:
        throws: copy(@(sum\throws))
        throws: copy(@(compress\throws))
        odd :[]int compress(items, items % 2 != 0)
        return: sum(odd * odd)@
```

[Полный исходник](source/lmx/S17.lm3). 145 непробельных символов; 8 непустых строк. Все объявления и Throws включены.

## Common Lisp / SBCL

[Полный исходник](source/common-lisp/S17.lisp).

```common-lisp
(defun example (items)
  (loop for x in items when (oddp x) sum (* x x)))
```

## Соответствие стилей договору

Обе записи сохраняют полный договор; процедурная раскрывает прикладной обход, функциональная использует общие операции/Expression без копии ядрового алгоритма.

compress сначала выбирает нечётные числа; затем общий Expression складывает квадраты выбранных значений. Чётные элементы не возводятся в квадрат. Сохраняется общий расчёт LOOP без имитации его синтаксического DSL.

## Общие операции и реализации

- `compress`: [тело ядра](../../patterns/LMX_Fn_Receivers/src/sequences.lmx); отдельное сравнение [SI01](library_comparisons/SI01_comparision.md).

Common Lisp-клиент использует указанные native/standard средства и не импортирует сравнительные реализации.

## Проверка

SBCL: [статус и датированный отчёт](validation/common_lisp.json). Оба LMX-варианта: **NOT_RUN**; проверки текста не доказывают исполнение.

## Первичные источники

- <https://www.lispworks.com/documentation/HyperSpec/Body/m_loop.htm>
