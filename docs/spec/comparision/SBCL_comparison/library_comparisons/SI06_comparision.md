# SI06. Мемоизация с явным равенством полного ключа

## Общий договор

Любое конечное число принятых позиционных аргументов, включая ноль; равенство получает весь ключ. Сохраняется внешний снимок аргументов, ссылочные цели не копируются. Кешируются только успешные результаты; nil, отсутствие значений и ссылочный результат сохраняются различимо. Результат ошибки и ошибка сравнения не превращаются в успешную запись.

Это две общие реализации linear-cache memoize с пользовательским равенством, а не подмена ими клиентского hash-table. CL reference сохраняет native multiple values. LMX использует один типизированный результат/void и стандартный frame snapshot; исходные тела его адаптера включены в зависимости.

Ключи должны оставаться стабильны для заданного равенства. Рекурсивный повтор ещё вычисляемого ключа не имеет special in-flight suppression. Кеш локален одному Message/последовательному владельцу; конкурентное разделение mutable cache не заявлено. S23 показывает явный процедурный кеш и функциональный вызов memoize. Общие реализации ниже учитываются один раз. Дополнительное LMX-равенство по умолчанию использует общий equality-контракт; эта пара проверяет профиль с явно переданным сравнением полного ключа.

Эта самостоятельная reference-реализация не является исходником SBCL и не импортируется ни одним клиентским примером. Сравниваются показанные алгоритмы в указанном профиле; весь ANSI Common Lisp API не заявлен.

## LMX: действующие тела ядра

```lmx
FxMemoEntry:
    @:
        key := 0
        value := 0

FxMemoState:
    @:
        operation := 0
        sameKey := 0
        entries := 0

FxMemoEngine:
    @: state frame
    return: @
    run:
        throws: copy(@FxThrows\snapshot) FxPredicate
        @:
            activeState := state
            activeFrame := frame
            key := FxFrameSnapshot\snapshot(activeFrame)
        int: i := 0
        while: i < length(activeState\@\entries)
            @FxMemoEntry: entry := activeState\@\entries[i]
            if: FxValueSame\test(entry\@\key key activeState\@\sameKey) != 0
                return: entry\@\value
            i += 1
        @: value := FxFrameApply\apply(activeFrame), entry := (merge(@FxMemoEntry, ()))
        entry\@\key := key
        entry\@\value := value
        int: count := length(activeState\@\entries)
        sys\resize(activeState\@\entries, count + 1)
        activeState\@\entries[count] := entry
        return: value

FxMemo:
    @: operation sameKey := 0
    return: @
    memo:
        throws: copy(@FxThrows\adapter)
        @:
            info := FxKernel\signature(subject := operation)
            state := (merge(@FxMemoState, ()))
        state\@\operation := operation
        state\@\sameKey := sameKey
        @: emptyEntries := ()
        state\@\entries := emptyEntries
        @:
            contract := FxSignatures\make(info\inputTypes info\resultType)
            failures := info\throws
        if: sameKey != 0
            @: equality := FxKernel\signature(subject := sameKey)
            failures := FxFailures\union(failures equality\throws)
        return: FxWrap\make(contract, @FxMemoEngine\run, state, failures, FxFullPolicy\make(operation))
```

## Common Lisp: отдельная реализация того же профиля

```lisp
(in-package #:lmx-sbcl-reference)

(defun memoize-values (operation same-key)
  (function-value operation)
  (function-value same-key)
  (let ((entries (make-array 0 :adjustable t :fill-pointer 0)))
    (lambda (&rest actuals)
      (let ((key (snapshot actuals)))
        (block lookup
          (dotimes (i (length entries))
            (let ((entry (aref entries i)))
              (when (integer-truth (funcall same-key (car entry) key))
                (return-from lookup (values-list (cdr entry))))))
          (let ((values (multiple-value-list (apply operation actuals))))
            (vector-push-extend (cons key values) entries)
            (values-list values)))))))
```

## Размер исходников

| Язык | Без пробельных | Непустые строки | Все Unicode-символы |
| --- | ---: | ---: | ---: |
| LMX | 1172 | 50 | 1718 |
| Common Lisp | 508 | 15 | 680 |

Это размеры первичных тел, а не замер производительности. [Общие LMX определения](../source/implementations/lmx/shared_dependencies.lmx), [Common Lisp runtime](../source/implementations/common-lisp/runtime.lisp) и [реестр замыкания](../validation/implementation_dependencies.json) учитываются отдельно. Повторно прибавлять общие определения к каждой строке нельзя. Сигнатуры и admission LMX шире общего профиля SI05/SI06; их стоимость оставлена видимой.

## Проверка

Исполнение reference на SBCL: **PASS**. [Протокол](../validation/implementation_execution.json) содержит тесты и hashes проверенных файлов. LMX: **NOT_RUN**, текущий интегрированный исполняемый движок в этом пакете отсутствует. Совпадение текста с ядром и замыкание зависимостей проверяются отдельно; это не заменяет исполнение.

## Происхождение LMX

- `FxMemoEntry` — [patterns/LMX_Fn_Receivers/src/generic_combinators.lmx](../../../patterns/LMX_Fn_Receivers/src/generic_combinators.lmx), SHA-256 `a4122031e1884360dac81eb163ad003edc286bb00cd5884eff8318a471cdf3b8`.
- `FxMemoState` — [patterns/LMX_Fn_Receivers/src/generic_combinators.lmx](../../../patterns/LMX_Fn_Receivers/src/generic_combinators.lmx), SHA-256 `40bc6a91f8219721a46aed3d37d7d9c98a02a6b5a1b4493831f15061cee0e989`.
- `FxMemoEngine` — [patterns/LMX_Fn_Receivers/src/generic_combinators.lmx](../../../patterns/LMX_Fn_Receivers/src/generic_combinators.lmx), SHA-256 `03fb1fa7a535023eeecea83965cf9be95f3b5066d65aeed8470515107d1e044c`.
- `FxMemo` — [patterns/LMX_Fn_Receivers/src/generic_combinators.lmx](../../../patterns/LMX_Fn_Receivers/src/generic_combinators.lmx), SHA-256 `33eb0edd129267d4b57014edb61fd7db4dcc59f007f748f5e18e9b7188791c96`.

## Первичные источники Common Lisp

- [https://www.lispworks.com/documentation/HyperSpec/Body/f_gethas.htm](https://www.lispworks.com/documentation/HyperSpec/Body/f_gethas.htm)
- [https://www.lispworks.com/documentation/HyperSpec/Body/f_apply.htm](https://www.lispworks.com/documentation/HyperSpec/Body/f_apply.htm)
- [https://www.lispworks.com/documentation/HyperSpec/Body/s_fn.htm](https://www.lispworks.com/documentation/HyperSpec/Body/s_fn.htm)
