# S20. Макрос: вычислить форму ровно один раз

Полное сравнение на указанном домене.

## Общий договор

Связать результат producer один раз, использовать его дважды в теле и вернуть [двойное значение, число вызовов producer]. Макрос показывает синтаксическое связывание, но сравнение ограничено этим эффектом; это не реализация произвольного MACROEXPAND в LMX.

## Входы и ожидаемые наблюдения

```json
[
  {
    "args": [
      7
    ],
    "expected": [
      14,
      1
    ]
  },
  {
    "args": [
      0
    ],
    "expected": [
      0,
      1
    ]
  },
  {
    "args": [
      -3
    ],
    "expected": [
      -6,
      1
    ]
  }
]
```

## Размер полных вариантов

| Источник | Без пробельных | Все символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX — процедурный | 230 | 345 | 16 |
| LMX — функциональный | 210 | 313 | 15 |
| Common Lisp / SBCL | 169 | 215 | 6 |

Оба стиля LMX сравниваются независимо по одному договору. Все объявления, вспомогательные определения и Throws входят в размер. Реализация общих библиотечных операций учитывается отдельно один раз.

## LMX — процедурный

```lmx
Counter:
    int: calls := 0

Producer:
    @: counter
    int: value
    return: int
    produce:
        counter\int\calls += 1
        return: value

Example:
    int: value
    return: @
    run:
        @: counter := (int: calls := 0)
        int: saved := Producer\produce(counter value)
        return: (saved + saved; counter\int\calls)
```

[Полный исходник](source/lmx/procedural/S20.lm3). 230 непробельных символов; 16 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

```lmx
Counter:
    int: calls := 0

Producer:
    @: counter
    int: value
    return: int
    produce:
        counter\int\calls += 1
        return: value

Example:
    int: value
    return: @
    run:
        @: counter := (int: calls := 0)
        return: (Producer\produce(counter value) * 2; counter\int\calls)
```

[Полный исходник](source/lmx/S20.lm3). 210 непробельных символов; 15 непустых строк. Все объявления и Throws включены.

## Common Lisp / SBCL

[Полный исходник](source/common-lisp/S20.lisp).

```common-lisp
(defmacro with-value ((name expression) &body body)
  `(let ((,name ,expression)) ,@body))

(defun example (value)
  (let ((calls 0))
    (list (with-value (x (progn (incf calls) value)) (+ x x))
          calls)))
```

## Соответствие стилей договору

Один сохранённый результат, использованный дважды, и одно вычисление producer с умножением на 2 дают одинаковый int-результат и число вызовов на заявленном домене; произвольный macroexpand не сравнивается.

WITH-VALUE — локально определённый макрос данного примера, не функция библиотеки Common Lisp; его полное определение входит в сравнение. Producer получает value и ссылку counter явными аргументами. Counter создаётся отдельно для каждого запуска; запись counter\int\calls наблюдается вызывающим. Значение вычисляется один раз и используется дважды, результат сохраняет точное число вызовов.

## Общие операции и реализации

Общий договор выражен базовыми средствами языка и приведёнными прикладными определениями.

Common Lisp-клиент использует указанные native/standard средства и не импортирует сравнительные реализации.

## Проверка

SBCL: [статус и датированный отчёт](validation/common_lisp.json). Оба LMX-варианта: **NOT_RUN**; проверки текста не доказывают исполнение.

## Первичные источники

- <https://www.lispworks.com/documentation/HyperSpec/Body/m_defmac.htm>
