# S23. Мемоизация через HASH-TABLE

Полное сравнение на указанном домене.

## Общий договор

Внутри одного вызова example кешировать квадрат целого по EQL-ключу. Вернуть [список квадратов в порядке запросов, число фактических вычислений]. Повтор нуля должен попадать в кеш. Кеш свежий для каждого example, не разделяется между потоками.

## Входы и ожидаемые наблюдения

```json
[
  {
    "args": [
      [
        2,
        0,
        2,
        0,
        3
      ]
    ],
    "expected": [
      [
        4,
        0,
        4,
        0,
        9
      ],
      3
    ]
  },
  {
    "args": [
      []
    ],
    "expected": [
      [],
      0
    ]
  },
  {
    "args": [
      [
        -2,
        2,
        -2
      ]
    ],
    "expected": [
      [
        4,
        4,
        4
      ],
      2
    ]
  }
]
```

## Размер полных вариантов

| Источник | Без пробельных | Все символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX — процедурный | 366 | 709 | 25 |
| LMX — функциональный | 222 | 336 | 15 |
| Common Lisp / SBCL | 231 | 353 | 8 |

Оба стиля LMX сравниваются независимо по одному договору. Все объявления, вспомогательные определения и Throws входят в размер. Реализация общих библиотечных операций учитывается отдельно один раз.

## LMX — процедурный

```lmx
Example:
    items :[]int
    return: @
    run:
        throws: copy(@(sys.resize\throws))
        cache :[]@ []
        result :[]int []
        sys.resize(result, length(items))
        i :int 0
        while: i < length(items)
            int:
                value := items[i]
                j := 0
            while: j < length(cache)
                row :@ cache[j]
                if: row[0]@ = value
                    break
                j += 1
            if: j = length(cache)
                sys.resize(cache, j + 1)
                cache[j] := (value; value * value)
            found :@ cache[j]
            result[i] := found[1]@
            i += 1
        return: (result; length(cache))
```

[Полный исходник](source/lmx/procedural/S23.lm3). 366 непробельных символов; 25 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

```lmx
Square:
    value :int
    return: int
    run:
        Example\calls += 1
        return: value * value

Example:
    items :[]int
    calls :int 0
    return: @
    run:
        throws: copy(@(memoize\throws)) copy(@(map\throws))
        \calls := 0
        result :@ (map items (memoize Square\run))
        return: (result; \calls)
```

[Полный исходник](source/lmx/S23.lm3). 222 непробельных символов; 15 непустых строк. Все объявления и Throws включены.

## Common Lisp / SBCL

[Полный исходник](source/common-lisp/S23.lisp).

```common-lisp
(defun example (items)
  (let ((cache (make-hash-table :test #'eql)) (calls 0))
    (flet ((square (x)
             (multiple-value-bind (value present) (gethash x cache)
               (if present value
                   (progn (incf calls)
                          (setf (gethash x cache) (* x x)))))))
      (list (mapcar #'square items) calls))))
```

## Соответствие стилей договору

Обе записи сохраняют полный договор; процедурная раскрывает прикладной обход, функциональная использует общие операции/Expression без копии ядрового алгоритма.

В Common Lisp кеш устроен на HASH-TABLE. Процедурная форма LMX хранит локальные пары (ключ, квадрат) и ищет их линейно. Квадрат вычисляется только при добавлении ключа, поэтому длина кеша равна числу вычислений. Нуль считается обычным результатом. В функциональной форме каждый запуск создаёт новый memoize и обнуляет счётчик своего Example. У Square остаётся один вход. После map метод run читает тот же счётчик через node\int\calls.

## Общие операции и реализации

- `memoize`: [тело ядра](../../patterns/LMX_Fn_Receivers/src/generic_combinators.lmx); отдельное сравнение [SI06](library_comparisons/SI06_comparision.md).

- `map`: [тело ядра](../../patterns/LMX_Fn_Receivers/src/collections.lmx); отдельное сравнение [SI01](library_comparisons/SI01_comparision.md).

Common Lisp-клиент использует указанные native/standard средства и не импортирует сравнительные реализации.

## Проверка

SBCL: [статус и датированный отчёт](validation/common_lisp.json). Оба LMX-варианта: **NOT_RUN**; проверки текста не доказывают исполнение.

## Первичные источники

- <https://www.lispworks.com/documentation/HyperSpec/Body/f_gethas.htm>
