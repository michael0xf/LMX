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
        throws: copy(@(FxThrows\predicate))
        sourceItems :@ items
        FxSeqInfo\get(sourceItems)
        count :int length(sourceItems)
        if: count = 0
            return: 0
        callback :@ accepts
        i :int 0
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
        throws: copy(@(FxThrows\predicate))
        sourceItems :@ items
        FxSeqInfo\get(sourceItems)
        count :int length(sourceItems)
        if: count = 0
            return: 1
        callback :@ accepts
        i :int 0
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
        sourceItems :@ items
        FxSeqInfo\get(sourceItems)
        count :int length(sourceItems)
        if: count = 0
            return: FxNone\none()
        callback :@ accepts
        i :int 0
        while: i < count
            @:
                item := FxSeqRead\read(sourceItems i)
                value := FxApply\apply(callback, FxOne\make(item))
            if: FxSeqPredicate\truth(value) != 0
                return: FxSome\some(value := (FxRecordOperands\record(i)))
            i += 1
        return: FxNone\none()

FxRecordOperands:
    left :@
    required: left
    return: @
    record:
        return: left

FxMaybe:
    present :int 0
    value :@ 0

FxSome:
    value :@
    return: @FxMaybe
    some:
        result :@ (merge(@FxMaybe, ()))
        result\present := 1
        result\value := value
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
| LMX | 1375 | 81 | 2218 |
| Common Lisp | 674 | 24 | 843 |

Это размеры первичных тел, а не замер производительности. [Общие LMX определения](../source/implementations/lmx/shared_dependencies.lmx), [Common Lisp runtime](../source/implementations/common-lisp/runtime.lisp) и [реестр замыкания](../validation/implementation_dependencies.json) учитываются отдельно. Повторно прибавлять общие определения к каждой строке нельзя. Сигнатуры и admission LMX шире общего профиля SI05/SI06; их стоимость оставлена видимой.

## Проверка

Исполнение reference на SBCL: **PASS**. [Протокол](../validation/implementation_execution.json) содержит тесты и hashes проверенных файлов. LMX: **NOT_RUN**, текущий интегрированный исполняемый движок в этом пакете отсутствует. Совпадение текста с ядром и замыкание зависимостей проверяются отдельно; это не заменяет исполнение.

## Происхождение LMX

- `FxSeqAny` — [patterns/LMX_Fn_Receivers/src/sequences.lmx](../../../patterns/LMX_Fn_Receivers/src/sequences.lmx), SHA-256 `f7e033cfd678a6cf738b4c9fe8800651494630b5443a9289468bfb3cb0361875`.
- `FxSeqAll` — [patterns/LMX_Fn_Receivers/src/sequences.lmx](../../../patterns/LMX_Fn_Receivers/src/sequences.lmx), SHA-256 `d8e9eb55f8b020173cf351a3a877502aec7b1c18178200e4a35b7dc81241c9ce`.
- `FxSeqIndex` — [patterns/LMX_Fn_Receivers/src/sequences.lmx](../../../patterns/LMX_Fn_Receivers/src/sequences.lmx), SHA-256 `432e7e9138a876cc5626f723271274e764888019541dbaa0b8e0a97a356c4d81`.
- `FxRecordOperands` — [patterns/LMX_Fn_Receivers/src/generic_functions.lmx](../../../patterns/LMX_Fn_Receivers/src/generic_functions.lmx), SHA-256 `42efcf6bf421a31da2e04ea5e935c1d505f86d2c3fb825cbe0d32991bb5c01e7`.
- `FxMaybe` — [patterns/LMX_Fn_Receivers/src/containers.lmx](../../../patterns/LMX_Fn_Receivers/src/containers.lmx), SHA-256 `a08a56bfade37898f9c5cdf669295e046a52de73d4f6af2b66232bdf5af2b401`.
- `FxSome` — [patterns/LMX_Fn_Receivers/src/containers.lmx](../../../patterns/LMX_Fn_Receivers/src/containers.lmx), SHA-256 `e655fa4cda2fab0af9df54cfe72d55bb23a5c3f5542b78e8925123ca956273f4`.
- `FxNone` — [patterns/LMX_Fn_Receivers/src/containers.lmx](../../../patterns/LMX_Fn_Receivers/src/containers.lmx), SHA-256 `7f07c1090e9e452af223ee8bc13f13c07201137b68c649a412ef5f9f42831407`.

## Первичные источники Common Lisp

- [https://www.lispworks.com/documentation/HyperSpec/Body/f_everyc.htm](https://www.lispworks.com/documentation/HyperSpec/Body/f_everyc.htm)
- [https://www.lispworks.com/documentation/HyperSpec/Body/f_pos_p.htm](https://www.lispworks.com/documentation/HyperSpec/Body/f_pos_p.htm)
- [https://www.lispworks.com/documentation/HyperSpec/Body/f_values.htm](https://www.lispworks.com/documentation/HyperSpec/Body/f_values.htm)
