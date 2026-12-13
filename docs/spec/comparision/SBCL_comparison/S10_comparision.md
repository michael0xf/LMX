# S10. Замыкание add5

Полное сравнение на указанном домене.

## Общий договор

Фабрика make-adder захватывает любое целое first и возвращает унарную функцию. Пример создаёт add5 и применяет её к value; захват живёт после возврата фабрики.

## Входы и ожидаемые наблюдения

```json
[
  {
    "args": [
      3
    ],
    "expected": 8
  },
  {
    "args": [
      0
    ],
    "expected": 5
  },
  {
    "args": [
      -5
    ],
    "expected": 0
  },
  {
    "args": [
      12
    ],
    "expected": 17
  }
]
```

## Размер полных вариантов

| Источник | Без пробельных | Все символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX — процедурный | 280 | 441 | 20 |
| LMX — функциональный | 166 | 250 | 12 |
| Common Lisp / SBCL | 119 | 146 | 5 |

Оба стиля LMX сравниваются независимо по одному договору. Все объявления, вспомогательные определения и Throws входят в размер. Реализация общих библиотечных операций учитывается отдельно один раз.

## LMX — процедурный

```lmx
AdderPrototype:
    int: saved := 0
    Add:
        int: second
        return: int
        add:
            @: owner := parent()
            return: owner\int\saved + second

MakeAdder:
    int: first
    return: @
    make:
        @: owner := (merge(@AdderPrototype, (int: saved := first)))
        return: @owner\Add\add

Example:
    int: value
    return: int
    run:
        @: add5 := MakeAdder\make(5)
        return: add5(value)
```

[Полный исходник](source/lmx/procedural/S10.lm3). 280 непробельных символов; 20 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

```lmx
Addition:
    int: first second
    return: int
    add:
        return: first + second

Example:
    int: value
    return: int
    run:
        throws: copy(@partial\throws)
        @: add5 := (partial Addition\add (5))
        return: add5(value)
```

[Полный исходник](source/lmx/S10.lm3). 166 непробельных символов; 12 непустых строк. Все объявления и Throws включены.

## Common Lisp / SBCL

[Полный исходник](source/common-lisp/S10.lisp).

```common-lisp
(defun make-adder (first)
  (lambda (second) (+ first second)))

(defun example (value)
  (let ((add5 (make-adder 5)))
    (funcall add5 value)))
```

## Соответствие стилей договору

Обе записи сохраняют полный договор; процедурная раскрывает прикладной обход, функциональная использует общие операции/Expression без копии ядрового алгоритма.

В процедурной форме merge сразу записывает first в скопированную модель. У add один вход second, поэтому сохранённое слагаемое нельзя подменить аргументом вызова. В функциональной форме ту же фабрику реализует partial(Addition\add, (first)). Её исходник и зависимости приведены в SI05.

## Общие операции и реализации

- `partial`: [тело ядра](../../patterns/LMX_Fn_Receivers/src/generic_functions.lmx); отдельное сравнение [SI05](library_comparisons/SI05_comparision.md).

Common Lisp-клиент использует указанные native/standard средства и не импортирует сравнительные реализации.

## Проверка

SBCL: [статус и датированный отчёт](validation/common_lisp.json). Оба LMX-варианта: **NOT_RUN**; проверки текста не доказывают исполнение.

## Первичные источники

- <https://www.lispworks.com/documentation/HyperSpec/Body/s_fn.htm>
