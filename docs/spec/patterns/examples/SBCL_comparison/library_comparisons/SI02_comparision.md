# SI02. Короткие предикаты, первый индекс и запись значения

## Общий договор

any/all прекращают обход сразу после определяющего ответа; на пустом входе получают 0/1. index возвращает первый подходящий нулевой индекс либо отсутствие; индекс 0 никогда не означает отсутствие. LMX выражает это Maybe, CL reference — двумя values. record сохраняет принятое значение и его идентичность без копирования полезного объекта.

В CL reference циклы реализованы напрямую, some/every/position-if не вызываются. Родной CL объект уже является динамическим значением; record-value имеет смысл identity. Это не заявление о совпадении физических {type value} LMX и машинных tagged values SBCL.

Полный семантический договор относится к одному предикату над одной конечной последовательностью; опции start/end/key/from-end из всего CL API здесь не заявлены. Predicate-admission принимает integer. Физическое Maybe и multiple values отличаются, поэтому сравнивается признак присутствия и само значение.

Эта самостоятельная reference-реализация не является исходником SBCL и не импортируется ни одним клиентским примером. Сравниваются показанные алгоритмы в указанном профиле; весь ANSI Common Lisp API не заявлен.

## LMX: действующие тела ядра

```lmx
FxSeqAny:
    @: items
    @: accepts
    return: int
    any:
        throws: copy(@FxThrows\predicate)
        @: sourceItems items
        FxSeqInfo\get(sourceItems)
        int: count length(sourceItems)
        if: count = 0
            return: 0
        @: callback accepts
        int: i 0
        while: i < count
            @: item FxSeqRead\read(sourceItems; i)
            @: value FxApply\apply(callback; FxOne\make(item))
            if: FxSeqPredicate\truth(value) != 0
                return: 1
            i += 1
        return: 0

FxSeqAll:
    @: items
    @: accepts
    return: int
    all:
        throws: copy(@FxThrows\predicate)
        @: sourceItems items
        FxSeqInfo\get(sourceItems)
        int: count length(sourceItems)
        if: count = 0
            return: 1
        @: callback accepts
        int: i 0
        while: i < count
            @: item FxSeqRead\read(sourceItems; i)
            @: value FxApply\apply(callback; FxOne\make(item))
            if: FxSeqPredicate\truth(value) = 0
                return: 0
            i += 1
        return: 1

FxSeqIndex:
    @: items
    @: accepts
    return: @
    index:
        throws: FxCallFailure FxKernelFailure FxPredicate FxRecordArity FxTypeToken ReceiverIndex
        @: sourceItems items
        FxSeqInfo\get(sourceItems)
        int: count length(sourceItems)
        if: count = 0
            return: FxNone\none()
        @: callback accepts
        int: i 0
        while: i < count
            @: item FxSeqRead\read(sourceItems; i)
            @: value FxApply\apply(callback; FxOne\make(item))
            if: FxSeqPredicate\truth(value) != 0
                return: FxSome\some(value := (i FxRecordOperands\record))
            i += 1
        return: FxNone\none()

FxRecordOperands:
    @: left
    int: depth
    const: int: PRIORITY sys\priority("+")
    return: @
    record:
        return: left

FxMaybe:
    int: present 0
    @: value 0

FxSome:
    @: value
    return: @FxMaybe
    some:
        @: result (int: present 0; @: value 0)
        result\present := 1
        result\value := value
        return: result

FxNone:
    return: @FxMaybe
    none:
        return: (int: present 0; @: value 0)
```

## Common Lisp: отдельная реализация того же профиля

```lisp
(in-package #:lmx-sbcl-reference)

(defun record-value (value)
  value)

(defun any-value (items accepts)
  (sequence-value items)
  (function-value accepts)
  (let ((source (coerce items 'vector)))
    (dotimes (i (length source) 0)
      (when (integer-truth (funcall accepts (aref source i)))
        (return 1)))))

(defun all-value (items accepts)
  (sequence-value items)
  (function-value accepts)
  (let ((source (coerce items 'vector)))
    (dotimes (i (length source) 1)
      (unless (integer-truth (funcall accepts (aref source i)))
        (return 0)))))

(defun index-value (items accepts)
  (sequence-value items)
  (function-value accepts)
  (let ((source (coerce items 'vector)))
    (dotimes (i (length source) (values nil nil))
      (when (integer-truth (funcall accepts (aref source i)))
        (return (values i t))))))
```

## Размер исходников

| Язык | Без пробельных | Непустые строки | Все Unicode-символы |
| --- | ---: | ---: | ---: |
| LMX | 1409 | 82 | 2221 |
| Common Lisp | 674 | 24 | 843 |

Это размеры первичных тел, а не замер производительности. [Общие LMX определения](../source/implementations/lmx/shared_dependencies.lmx), [Common Lisp runtime](../source/implementations/common-lisp/runtime.lisp) и [реестр замыкания](../validation/implementation_dependencies.json) учитываются отдельно. Повторно прибавлять общие определения к каждой строке нельзя. Сигнатуры и admission LMX шире общего профиля SI05/SI06; их стоимость оставлена видимой.

## Проверка

Исполнение reference на SBCL: **PASS**. [Протокол](../validation/implementation_execution.json) содержит тесты и hashes проверенных файлов. LMX: **NOT_RUN**, текущий интегрированный исполняемый движок в этом пакете отсутствует. Совпадение текста с ядром и замыкание зависимостей проверяются отдельно; это не заменяет исполнение.

## Происхождение LMX

- `FxSeqAny` — [patterns/LMX_Fn_Receivers/src/sequences.lmx](../../../LMX_Fn_Receivers/src/sequences.lmx), SHA-256 `09ec83a6669c1815f8b87e9da90b34a2a2367181f03c7c640efe8f00c9684ea0`.
- `FxSeqAll` — [patterns/LMX_Fn_Receivers/src/sequences.lmx](../../../LMX_Fn_Receivers/src/sequences.lmx), SHA-256 `ada8e50d13232ef5eecbb5b3880f51effb37ce7785750c135ad12af766b581e0`.
- `FxSeqIndex` — [patterns/LMX_Fn_Receivers/src/sequences.lmx](../../../LMX_Fn_Receivers/src/sequences.lmx), SHA-256 `721a65c04cb31ba8b37c22c43d3512cd4db20b52645ff5b3b45325814abf3d43`.
- `FxRecordOperands` — [patterns/LMX_Fn_Receivers/src/generic_functions.lmx](../../../LMX_Fn_Receivers/src/generic_functions.lmx), SHA-256 `30bc6c2b22ac7edff2c7fc128b695c2142e68d490349c41d1f4d8397bd0ec44e`.
- `FxMaybe` — [patterns/LMX_Fn_Receivers/src/containers.lmx](../../../LMX_Fn_Receivers/src/containers.lmx), SHA-256 `664720047844572e08d51e3c2c789c38ae145175e1ebefa63cc034bdecf2f2b5`.
- `FxSome` — [patterns/LMX_Fn_Receivers/src/containers.lmx](../../../LMX_Fn_Receivers/src/containers.lmx), SHA-256 `a57dd72df42f856fa0b3d9def7b793526d05cca3b6f133ed757d05faef14f0aa`.
- `FxNone` — [patterns/LMX_Fn_Receivers/src/containers.lmx](../../../LMX_Fn_Receivers/src/containers.lmx), SHA-256 `b06df3727f1251ec12a504f1a69930f47aa675668743100cc74399656e1381b5`.

## Первичные источники Common Lisp

- [https://www.lispworks.com/documentation/HyperSpec/Body/f_everyc.htm](https://www.lispworks.com/documentation/HyperSpec/Body/f_everyc.htm)
- [https://www.lispworks.com/documentation/HyperSpec/Body/f_pos_p.htm](https://www.lispworks.com/documentation/HyperSpec/Body/f_pos_p.htm)
- [https://www.lispworks.com/documentation/HyperSpec/Body/f_values.htm](https://www.lispworks.com/documentation/HyperSpec/Body/f_values.htm)
