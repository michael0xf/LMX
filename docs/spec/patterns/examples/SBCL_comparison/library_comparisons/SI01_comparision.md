# SI01. Обходы, фильтрация и свёртка

## Общий договор

Конечные последовательности с произвольными элементами. map и zipWith выдают последовательность результатов, filter сохраняет профиль элементов и порядок, compress выбирает по целочисленной маске ровно той же длины и проверяет всю маску до построения результата, foldl начинает с явного seed. zipWith заканчивает на меньшей длине. Порядок callbacks слева направо; ошибка прерывает обход; частичный результат не возвращается. Пустые входы и ссылочные результаты поддержаны.

Чтение позиции, выделение последовательности и обычный вызов функции — общий нижний уровень. В CL здесь нет вызова map, mapcar, remove-if-not или reduce; показаны сами алгоритмы. В LMX общий вызов включает существующие FxApply/FxKernel и нормальное принятие результата.

Общий профиль исключает изменение входа из callback. CL reference принимает конечные proper lists и векторы; последовательность результатов map/zipWith — общий вектор. filter сохраняет list/vector и actual array element type; родство native типов двух VM не утверждается. Предикат reference намеренно принимает integer truth, чтобы не потерять отличие LMX int от произвольного Lisp truth.

Эта самостоятельная reference-реализация не является исходником SBCL и не импортируется ни одним клиентским примером. Сравниваются показанные алгоритмы в указанном профиле; весь ANSI Common Lisp API не заявлен.

## LMX: действующие тела ядра

```lmx
FxMap:
    @: items
    @: transform
    return: @
    map:
        throws: copy(@FxThrows\traversal)
        @: sourceItems items
        FxSeqInfo\get(sourceItems)
        int: count length(sourceItems)
        @: result FxSeqAllocate\make([]@; count)
        if: count = 0
            return: result
        @: callback transform
        int: i 0
        while: i < count
            @: item FxSeqRead\read(sourceItems; i)
            result[i] := FxApply\apply(callback; FxOne\make(item))
            i += 1
        return: result

FxFilter:
    @: items
    @: accepts
    return: @
    filter:
        throws: copy(@FxThrows\traversal)
        @: sourceItems items
        @: info FxSeqInfo\get(sourceItems)
        int: count length(sourceItems)
        @: result FxSeqAllocate\make(info\arrayType; count)
        int: used 0
        if: count = 0
            return: result
        @: callback accepts
        int: i 0
        while: i < count
            @: item FxSeqRead\read(sourceItems; i)
            @: flagRecord FxApply\apply(callback; FxOne\make(item))
            # Keep filter's established ordinary int-result admission channel.
            int: flag \flagRecord
            if: flag != 0
                FxKernel\arrayWrite(target := result; index := used; value := item)
                used += 1
            i += 1
        sys\resize(result; used)
        return: result

FxSeqCompress:
    @: source
    @: mask
    return: @
    compress:
        throws: FxKernelFailure FxShape FxTypeToken ReceiverIndex SequenceElement SequenceSize
        @: info FxSeqInfo\get(source)
        FxSeqInfo\get(mask)
        int: count length(source)
        if: length(mask) != count
            throw: FxShape()
        @: flags FxSeqAllocate\make([]int; count)
        int: accepted 0
        int: i 0
        # Validate every mask value before constructing the selected result.
        while: i < count
            @: value FxSeqRead\read(mask; i)
            int: flag FxSeqInteger\read(value)
            flags[i] := flag
            if: flag != 0
                accepted += 1
            i += 1
        @: out FxSeqAllocate\make(info\arrayType; accepted)
        int: written 0
        i := 0
        while: i < count
            if: flags[i] != 0
                @: value FxSeqRead\read(source; i)
                FxKernel\arrayWrite(target := out; index := written; value := value)
                written += 1
            i += 1
        return: out

FxFold:
    @: items
    @: seed
    @: step
    return: @
    fold:
        throws: FxCallFailure FxKernelFailure FxTypeToken ReceiverIndex
        @: sourceItems items
        FxSeqInfo\get(sourceItems)
        int: count length(sourceItems)
        @: accumulator seed
        if: count = 0
            return: accumulator
        @: callback step
        int: i 0
        while: i < count
            @: item FxSeqRead\read(sourceItems; i)
            accumulator := FxApply\apply(callback; FxTwo\make(accumulator; item))
            i += 1
        return: accumulator

FxZipWith:
    @: first
    @: second
    @: combine
    return: @
    zipWith:
        throws: copy(@FxThrows\traversal)
        @: leftItems first
        @: rightItems second
        FxSeqInfo\get(leftItems)
        FxSeqInfo\get(rightItems)
        int: count length(leftItems)
        if: length(rightItems) < count
            count := length(rightItems)
        @: result FxSeqAllocate\make([]@; count)
        if: count = 0
            return: result
        @: callback combine
        int: i 0
        while: i < count
            @: leftValue FxSeqRead\read(leftItems; i)
            @: rightValue FxSeqRead\read(rightItems; i)
            result[i] := FxApply\apply(callback; FxTwo\make(leftValue; rightValue))
            i += 1
        return: result
```

## Common Lisp: отдельная реализация того же профиля

```lisp
(in-package #:lmx-sbcl-reference)

(defun map-values (items transform)
  (sequence-value items)
  (function-value transform)
  (let* ((source (coerce items 'vector))
         (out (make-array (length source))))
    (dotimes (i (length source) out)
      (setf (aref out i) (funcall transform (aref source i))))))

(defun filter-values (items accepts)
  (sequence-value items)
  (function-value accepts)
  (let ((source (coerce items 'vector))
        (out (make-array 0 :adjustable t :fill-pointer 0)))
    (dotimes (i (length source))
      (let ((value (aref source i)))
        (when (integer-truth (funcall accepts value))
          (vector-push-extend value out))))
    (same-profile items out)))

(defun fold-values (items seed step)
  (sequence-value items)
  (function-value step)
  (let ((source (coerce items 'vector)) (accumulator seed))
    (dotimes (i (length source) accumulator)
      (setf accumulator (funcall step accumulator (aref source i))))))

(defun compress-values (items mask)
  (sequence-value items)
  (sequence-value mask)
  (unless (= (length items) (length mask))
    (error "Mask and source lengths differ"))
  (let* ((source (coerce items 'vector)) (flags (snapshot mask))
         (accepted 0))
    (dotimes (i (length flags))
      (when (integer-truth (aref flags i)) (incf accepted)))
    (let ((out (make-array accepted)) (written 0))
      (dotimes (i (length source))
        (unless (zerop (aref flags i))
          (setf (aref out written) (aref source i))
          (incf written)))
      (same-profile items out))))

(defun zip-with-values (first second combine)
  (sequence-value first)
  (sequence-value second)
  (function-value combine)
  (let* ((a (coerce first 'vector)) (b (coerce second 'vector))
         (size (min (length a) (length b))) (out (make-array size)))
    (dotimes (i size out)
      (setf (aref out i) (funcall combine (aref a i) (aref b i))))))
```

## Размер исходников

| Язык | Без пробельных | Непустые строки | Все Unicode-символы |
| --- | ---: | ---: | ---: |
| LMX | 2425 | 122 | 3809 |
| Common Lisp | 1503 | 47 | 1912 |

Это размеры первичных тел, а не замер производительности. [Общие LMX определения](../source/implementations/lmx/shared_dependencies.lmx), [Common Lisp runtime](../source/implementations/common-lisp/runtime.lisp) и [реестр замыкания](../validation/implementation_dependencies.json) учитываются отдельно. Повторно прибавлять общие определения к каждой строке нельзя. Сигнатуры и admission LMX шире общего профиля SI05/SI06; их стоимость оставлена видимой.

## Проверка

Исполнение reference на SBCL: **PASS**. [Протокол](../validation/implementation_execution.json) содержит тесты и hashes проверенных файлов. LMX: **NOT_RUN**, текущий интегрированный исполняемый движок в этом пакете отсутствует. Совпадение текста с ядром и замыкание зависимостей проверяются отдельно; это не заменяет исполнение.

## Происхождение LMX

- `FxMap` — [patterns/LMX_Fn_Receivers/src/collections.lmx](../../../LMX_Fn_Receivers/src/collections.lmx), SHA-256 `86099b1fb4a4676e901fb9ff0ed10787f0518c7e16f2b97d9d1e7984464945be`.
- `FxFilter` — [patterns/LMX_Fn_Receivers/src/collections.lmx](../../../LMX_Fn_Receivers/src/collections.lmx), SHA-256 `1b3245b5ef44a95e9311c9a70d96158bde633c593e0356a71e34b6053b08ef86`.
- `FxSeqCompress` — [patterns/LMX_Fn_Receivers/src/sequences.lmx](../../../LMX_Fn_Receivers/src/sequences.lmx), SHA-256 `16d639e3a5679d8ddcc07304eac1426e8ceb81b834e45de2166b95101899e9db`.
- `FxFold` — [patterns/LMX_Fn_Receivers/src/collections.lmx](../../../LMX_Fn_Receivers/src/collections.lmx), SHA-256 `4b9df869c0ecd26706c668bfecff1b8b64131965f354e33054331fe97af34b55`.
- `FxZipWith` — [patterns/LMX_Fn_Receivers/src/collections.lmx](../../../LMX_Fn_Receivers/src/collections.lmx), SHA-256 `55623c2ebd9713fb7fe24be9d2ccd92d2f4df6b479d3e432e8c970a4fc477b18`.

## Первичные источники Common Lisp

- [https://www.lispworks.com/documentation/HyperSpec/Body/f_mapc_.htm](https://www.lispworks.com/documentation/HyperSpec/Body/f_mapc_.htm)
- [https://www.lispworks.com/documentation/HyperSpec/Body/f_rm_rm.htm](https://www.lispworks.com/documentation/HyperSpec/Body/f_rm_rm.htm)
- [https://www.lispworks.com/documentation/HyperSpec/Body/f_reduce.htm](https://www.lispworks.com/documentation/HyperSpec/Body/f_reduce.htm)
