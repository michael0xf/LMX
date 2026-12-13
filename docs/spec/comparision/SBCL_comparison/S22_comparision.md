# S22. UNWIND-PROTECT: полный жизненный цикл

Полное сравнение на указанном домене.

## Общий договор

Ресурс содержит value=42 и width=8. Acquire/action/release добавляют 1/2/3 к десятичному trace. Mode 0: успех [50,123]; 1: сбой action [-2,123]; 2: сбой acquire [-1,1] без release; 3: сбой release [-3,123]; 4: action и release ошибаются, побеждает release [-3,123]. Вызовы и cleanup выполняются ровно по одному разу.

## Входы и ожидаемые наблюдения

```json
[
  {
    "args": [
      0
    ],
    "expected": [
      50,
      123
    ]
  },
  {
    "args": [
      1
    ],
    "expected": [
      -2,
      123
    ]
  },
  {
    "args": [
      2
    ],
    "expected": [
      -1,
      1
    ]
  },
  {
    "args": [
      3
    ],
    "expected": [
      -3,
      123
    ]
  },
  {
    "args": [
      4
    ],
    "expected": [
      -3,
      123
    ]
  }
]
```

## Размер полных вариантов

| Источник | Без пробельных | Все символы | Непустые строки |
| --- | ---: | ---: | ---: |
| LMX — процедурный | 527 | 863 | 36 |
| LMX — функциональный | 830 | 1257 | 49 |
| Common Lisp / SBCL | 532 | 881 | 19 |

Оба стиля LMX сравниваются независимо по одному договору. Все объявления, вспомогательные определения и Throws входят в размер. Реализация общих библиотечных операций учитывается отдельно один раз.

## LMX — процедурный

```lmx
Resource:
    int:
        value := 42
        width := 8

Event:
    int:
        phase
        failed
        events := 0
    run:
        throws: ResourceFailure
        node\int\events := node\int\events * 10 + phase
        if: failed
            throw: ResourceFailure(phase)

Work:
    int: mode
    return: int
    use:
        throws: ResourceFailure
        Event\run(1, mode = 2)
        @: resource := @Resource
        finally:
            Event\run(3, mode = 3 || mode = 4)
        Event\run(2, mode = 1 || mode = 4)
        return: resource\int\value + resource\int\width

Example:
    int: mode
    return: @
    run:
        Event\int\events := 0
        int: result := Work\use(mode)
        return: (result; Event\int\events)
        catch:
            int: phase
            ResourceFailure:
                return: (-phase; Event\int\events)
```

[Полный исходник](source/lmx/procedural/S22.lm3). 527 непробельных символов; 36 непустых строк. Все объявления и Throws включены.

## LMX — функциональный

```lmx
Resource:
    int:
        value := 42
        width := 8

Event:
    int:
        phase
        failed
        events := 0
        failure := 0
    run:
        throws: ResourceFailure
        node\int\events := node\int\events * 10 + phase
        if: failed
            node\int\failure := phase
            throw: ResourceFailure(phase)

Acquire:
    int: mode
    return: @
    open:
        throws: copy(@Event\run\throws)
        Event\run(1, mode = 2)
        return: Resource

Action:
    int: mode
    @: resource
    return: int
    use:
        throws: copy(@Event\run\throws)
        Event\run(2, mode = 1 || mode = 4)
        return: resource\int\value + resource\int\width

Release:
    int: mode
    @: resource
    close:
        throws: copy(@Event\run\throws)
        Event\run(3, mode = 3 || mode = 4)

Example:
    int: mode
    return: @
    run:
        throws: copy(@bracket\throws) copy(@partial\throws)
        Event\int\events := 0
        int: result := \bracket(partial(@Acquire\open, (mode)), partial(@Release\close, (mode)), partial(@Action\use, (mode)))
        return: (result; Event\int\events)
        catch:
            @: outcome
            FxCallFailure:
                return: (-Event\int\failure; Event\int\events)
```

[Полный исходник](source/lmx/S22.lm3). 830 непробельных символов; 49 непустых строк. Все объявления и Throws включены.

## Common Lisp / SBCL

[Полный исходник](source/common-lisp/S22.lisp).

```common-lisp
(define-condition resource-failure (error)
  ((phase :initarg :phase :reader failure-phase)))

(defstruct resource (value 42) (width 8))

(defun example (mode)
  (let ((trace 0))
    (flet ((event (phase fail)
             (setf trace (+ (* trace 10) phase))
             (when fail (error 'resource-failure :phase phase))))
      (let ((result
              (handler-case
                  (let ((resource (progn (event 1 (= mode 2))
                                         (make-resource))))
                    (unwind-protect
                         (progn (event 2 (member mode '(1 4)))
                                (+ (resource-value resource)
                                   (resource-width resource)))
                      (event 3 (member mode '(3 4)))))
                (resource-failure (failure) (- (failure-phase failure))))))
        (list result trace)))))
```

## Соответствие стилей договору

Обе записи сохраняют полный договор; процедурная раскрывает прикладной обход, функциональная использует общие операции/Expression без копии ядрового алгоритма.

Acquire предшествует установлению cleanup: сбой получения не вызывает release. Сохранены оба поля ресурса, порядок событий и приоритет ошибки release над ошибкой action. Процедурный Work\use получает mode явно; функциональная форма явно фиксирует mode через partial в acquire/action/release. Event хранит trace и конкретный ResourceFailure. Синхронный bracket не подменяется Message.

## Общие операции и реализации

- `bracket`: [тело ядра](../../patterns/LMX_Fn_Receivers/src/generic_wrappers.lmx).

- `partial`: [тело ядра](../../patterns/LMX_Fn_Receivers/src/generic_functions.lmx); отдельное сравнение [SI05](library_comparisons/SI05_comparision.md).

Common Lisp-клиент использует указанные native/standard средства и не импортирует сравнительные реализации.

## Проверка

SBCL: [статус и датированный отчёт](validation/common_lisp.json). Оба LMX-варианта: **NOT_RUN**; проверки текста не доказывают исполнение.

## Первичные источники

- <https://www.lispworks.com/documentation/HyperSpec/Body/s_unwind.htm>
- <https://www.lispworks.com/documentation/HyperSpec/Body/m_hand_1.htm>
