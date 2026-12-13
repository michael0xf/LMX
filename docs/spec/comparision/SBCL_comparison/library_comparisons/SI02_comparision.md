# SI02. Короткие предикаты, первый индекс и запись значения

## Общий договор

any/all прекращают обход сразу после определяющего ответа; на пустом входе получают 0/1. index возвращает первый подходящий нулевой индекс либо отсутствие; индекс 0 никогда не означает отсутствие. LMX выражает это Maybe, CL reference — двумя values. record сохраняет принятое значение и его идентичность без копирования полезного объекта.

В CL reference циклы реализованы напрямую, some/every/position-if не вызываются. Родной CL объект уже является динамическим значением; record-value имеет смысл identity. Это не заявление о совпадении физических {type value} LMX и машинных tagged values SBCL.

Полный семантический договор относится к одному предикату над одной конечной последовательностью; опции start/end/key/from-end из всего CL API здесь не заявлены. Predicate-admission принимает integer. Физическое Maybe и multiple values отличаются, поэтому сравнивается признак присутствия и само значение.

Эта самостоятельная reference-реализация не является исходником SBCL и не импортируется ни одним клиентским примером. Сравниваются показанные алгоритмы в указанном профиле; весь ANSI Common Lisp API не заявлен.

## LMX: действующие тела ядра

```lmx
FxSeqAny:
    @: items accepts
    return: int
    any:
        throws: copy(@FxThrows\predicate)
        @: sourceItems := items
        FxSeqInfo\get(sourceItems)
        int: count := length(sourceItems)
        if: count = 0
            return: 0
        @: callback := accepts
        int: i := 0
        while: i < count
            @:
                item := FxSeqRead\read(sourceItems i)
                value := FxApply\apply(callback, FxOne\make(item))
            if: FxSeqPredicate\truth(value) != 0
                return: 1
            i += 1
        return: 0

FxSeqAll:
    @: items accepts
    return: int
    all:
        throws: copy(@FxThrows\predicate)
        @: sourceItems := items
        FxSeqInfo\get(sourceItems)
        int: count := length(sourceItems)
        if: count = 0
            return: 1
        @: callback := accepts
        int: i := 0
        while: i < count
            @:
                item := FxSeqRead\read(sourceItems i)
                value := FxApply\apply(callback, FxOne\make(item))
            if: FxSeqPredicate\truth(value) = 0
                return: 0
            i += 1
        return: 1

FxSeqIndex:
    @: items accepts
    return: @
    index:
        throws: FxCallFailure FxKernelFailure FxPredicate FxRecordArity FxTypeToken ReceiverIndex
        @: sourceItems := items
        FxSeqInfo\get(sourceItems)
        int: count := length(sourceItems)
        if: count = 0
            return: FxNone\none()
        @: callback := accepts
        int: i := 0
        while: i < count
            @:
                item := FxSeqRead\read(sourceItems i)
                value := FxApply\apply(callback, FxOne\make(item))
            if: FxSeqPredicate\truth(value) != 0
                return: FxSome\some(value := (i FxRecordOperands\record))
            i += 1
        return: FxNone\none()

FxRecordOperands:
    lmx: T
    @: left
    operatorPriority: "+"
    required: left
    return: @
    record:
        return: left

FxMaybe:
    int: present := 0
    @: value := 0

FxSome:
    @: value
    return: @FxMaybe
    some:
        @: result := (merge(@FxMaybe, ()))
        result\int\present := 1
        result\@\value := value
        return: result

FxNone:
    return: @FxMaybe
    none:
        return: (merge(@FxMaybe, ()))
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
| LMX | 1430 | 83 | 2301 |
| Common Lisp | 674 | 24 | 843 |

Это размеры первичных тел, а не замер производительности. [Общие LMX определения](../source/implementations/lmx/shared_dependencies.lmx), [Common Lisp runtime](../source/implementations/common-lisp/runtime.lisp) и [реестр замыкания](../validation/implementation_dependencies.json) учитываются отдельно. Повторно прибавлять общие определения к каждой строке нельзя. Сигнатуры и admission LMX шире общего профиля SI05/SI06; их стоимость оставлена видимой.

## Проверка

Исполнение reference на SBCL: **PASS**. [Протокол](../validation/implementation_execution.json) содержит тесты и hashes проверенных файлов. LMX: **NOT_RUN**, текущий интегрированный исполняемый движок в этом пакете отсутствует. Совпадение текста с ядром и замыкание зависимостей проверяются отдельно; это не заменяет исполнение.

## Происхождение LMX

- `FxSeqAny` — [patterns/LMX_Fn_Receivers/src/sequences.lmx](../../../patterns/LMX_Fn_Receivers/src/sequences.lmx), SHA-256 `72dd0dadba16143ef6beff56aa1bbff525ead16d8a86d90fd1e9134590167f85`.
- `FxSeqAll` — [patterns/LMX_Fn_Receivers/src/sequences.lmx](../../../patterns/LMX_Fn_Receivers/src/sequences.lmx), SHA-256 `00a103f233f2b6b50ac8342d6d21e3e127323fc9ed18ae31eac0eb86d13b2226`.
- `FxSeqIndex` — [patterns/LMX_Fn_Receivers/src/sequences.lmx](../../../patterns/LMX_Fn_Receivers/src/sequences.lmx), SHA-256 `2660bc3d9404bfd5aa89a883b68a7b30100705831bfa20d102f3cfd088a6dd36`.
- `FxRecordOperands` — [patterns/LMX_Fn_Receivers/src/generic_functions.lmx](../../../patterns/LMX_Fn_Receivers/src/generic_functions.lmx), SHA-256 `c65e34d1e7ed29fab05cd41cff288e97a9f15033a14b3aa957b5fe5c03b05a67`.
- `FxMaybe` — [patterns/LMX_Fn_Receivers/src/containers.lmx](../../../patterns/LMX_Fn_Receivers/src/containers.lmx), SHA-256 `f2f757a3754daa8ad865e68b0b9c847449f3077df0339375374deecfd50e0aec`.
- `FxSome` — [patterns/LMX_Fn_Receivers/src/containers.lmx](../../../patterns/LMX_Fn_Receivers/src/containers.lmx), SHA-256 `0d965aad112c1a00cd5f9b5e2c766948acb6a0bc4cdb79389d06b5dee8f99cb3`.
- `FxNone` — [patterns/LMX_Fn_Receivers/src/containers.lmx](../../../patterns/LMX_Fn_Receivers/src/containers.lmx), SHA-256 `7f07c1090e9e452af223ee8bc13f13c07201137b68c649a412ef5f9f42831407`.

## Первичные источники Common Lisp

- [https://www.lispworks.com/documentation/HyperSpec/Body/f_everyc.htm](https://www.lispworks.com/documentation/HyperSpec/Body/f_everyc.htm)
- [https://www.lispworks.com/documentation/HyperSpec/Body/f_pos_p.htm](https://www.lispworks.com/documentation/HyperSpec/Body/f_pos_p.htm)
- [https://www.lispworks.com/documentation/HyperSpec/Body/f_values.htm](https://www.lispworks.com/documentation/HyperSpec/Body/f_values.htm)
