# storage_extra:qcbor — справка по методам

Закреплённая версия исходников: `1.7.0 header/CMake version at pinned snapshot`. Лицензия: BSD-3-Clause.

<a id="example"></a>
## Пример на LMX · `QCBORDecode_GetNthTag`

Прочитаем байты CBOR `D9 03 E8 01` через `QCBORDecode_GetNext`. Последний байт задаёт число 1. Отдельно прочитаем первую метку этого значения.

```lm2
FirstTag:
    context :@document.binary\qcbor\QCBORDecodeContext
    const: item :@document.binary\qcbor\QCBORItem
    return: uint64_t
    run:
        index :uint32_t 0
        return: document.binary\qcbor\QCBORDecode_GetNthTag(context item index)
```

У метки номер 1000. Программа может использовать его для выбора способа толкования числа.

[`QCBORDecode_GetNthTag`](#method-capi_d5ae757195ca7bc1)

## Практические примеры

- [Записать и прочитать массив CBOR через QCBOR](#scenario-more_data_qcbor_array)

## Примеры вызовов

[`QCBOREncode_FinishGetSize`](#worked-capi_a540d99b5d4e2cfc) · [`QCBOREncode_OpenMapIndefiniteLength`](#worked-capi_f5c16c4e87434922) · [`UsefulBuf_FindBytes`](#worked-capi_23e430ef57d7f276) · [`UsefulInputBuf_BytesUnconsumed`](#worked-capi_1ff3f3cbafe681ee)

[`UsefulInputBuf_GetBufferLength`](#worked-capi_1c6121a2b0dd5203) · [`UsefulInputBuf_GetBytes`](#worked-capi_2af1126e5036cbb9)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_68f759436cc20ed5"></a>
## `QCBORDecode_EndCheck`

Укажите, находится ли курсор в конце ввода.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодера. |

**Тип результата LMX:** `QCBORError`.

```c
QCBORError QCBORDecode_EndCheck ( QCBORDecodeContext * pCtx )
```

**Результат:** error code, возможно, указывающий на конец ввода.

Это возвращает то же самое, что и QCBORDecode_GetError(), за исключением того, что @ref QCBOR_ERR_NO_MORE_ITEMS возвращается, если курсор отслеживания находится в конце входных byte CBOR (а не в конце введенного array или карты).

**Форма вызова [`QCBORDecode_EndCheck`](../document.lm2#L13901):**

```lm2
document.binary\qcbor\QCBORDecode_EndCheck(input_pCtx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

</details>

**Реализация C:** [qcbor_decode.c:3218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3218)

Источник: [qcbor_decode.c:3214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3214) · [qcbor_decode.h:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1113) · [LMX adapter: document.lm2:13892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13892) · [qcbor_decode.h:1126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1126) · [LMX adapter: document.lm2:13892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13892)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_a6c23271a94b39e4"></a>
## `QCBORDecode_EnterArray`

Введите array для декодирования в ограниченном режиме.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `pItem` | `@QCBORItem` | [out] Необязательно возвращаемый объект QCBORItem, содержащий метку и теги для array. Может быть `NULL` (обычно так и есть).  Это вводит array для декодирования в ограниченном режиме. Элементы array декодируются в том же порядке, что и в не ограниченном режиме, но декодирование не будет продолжаться за пределами конца array.  Типичный способ перебора элементов array — вызывать QCBORDecode_VGetNext() до тех пор, пока QCBORDecode_GetError() не вернет результат. |

```c
static void QCBORDecode_EnterArray ( QCBORDecodeContext * pCtx , QCBORItem * pItem )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_EnterArray`](../document.lm2#L10369):**

```lm2
document.binary\qcbor\QCBORDecode_EnterArray(input_pCtx input_pItem)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ERR_NO_MORE_ITEMS. Другие method, такие как QCBORDecode_GetInt64(),
QCBORDecode_GetBignum()  и подобные, также могут вызываться до тех пор, пока QCBORDecode_GetError() не вернет QCBOR_SUCCESS.

Другой вариант — получить количество элементов array из pItem->val.uCount, но учтите, что это не будет работать с array неопределенной длины, в отличие от QCBORDecode_GetError().

Вложенное декодирование array может выполняться путем вызова QCBORDecode_EnterArray() или использования QCBORDecode_VGetNext() для спуска во вложенный array и обратно из него.

QCBORDecode_Rewind() можно вызвать для перезапуска декодирования с первого элемента array.

Когда все декодирование в array завершено, необходимо вызвать QCBORDecode_ExitArray(). Отсутствие соответствующего вызова QCBORDecode_ExitArray() для каждого вызова QCBORDecode_EnterArray() является ошибкой декодирования.
В противном случае `QCBOR_ERR_ARRAY_OR_MAP_STILL_OPEN` будет возвращен при вызове QCBORDecode_Finish().

После вызова QCBORDecode_ExitArray() кусор обхода находится в элементе сразу после array. Это справедливо независимо от того, были ли использованы все элементы array. QCBORDecode_ExitArray() можно даже вызвать сразу после QCBORDecode_EnterArray(), чтобы пропустить array и все его содержимое.

Это работает одинаково для array определенной и неопределенной длины.

См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

При попытке ввести элемент данных, который не является array, будет установлен QCBOR_ERR_UNEXPECTED_TYPE.

Вложенные array и карты можно вводить на глубину QCBOR_MAX_ARRAY_NESTING.

См. также QCBORDecode_ExitArray(), QCBORDecode_EnterMap(),
QCBORDecode_EnterBstrWrapped()  и QCBORDecode_GetArray().

</details>

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2256) · [LMX adapter: document.lm2:10358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10358)

Источник: [qcbor_spiffy_decode.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-650) · [LMX adapter: document.lm2:10358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10358) · [qcbor_spiffy_decode.h:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-705) · [LMX adapter: document.lm2:10358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10358)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_84785822a1b275a1"></a>
## `QCBORDecode_EnterArrayFromMapN`

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMe` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `uLabel` | `int64_t` | Целочисленный ключ выбираемого элемента карты CBOR. † |

```c
void QCBORDecode_EnterArrayFromMapN ( QCBORDecodeContext * pMe , int64_t uLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_EnterArrayFromMapN`](../document.lm2#L9778):**

```lm2
document.binary\qcbor\QCBORDecode_EnterArrayFromMapN(input_pMe input_uLabel)
```

**Реализация C:** [qcbor_decode.c:4116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4116)

Источник: [qcbor_decode.c:4112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4112) · [qcbor_spiffy_decode.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-708) · [LMX adapter: document.lm2:9771](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9771) · [qcbor_decode.c:4112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4112)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_72788ab6dad08ce3"></a>
## `QCBORDecode_EnterArrayFromMapSZ`

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMe` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |

```c
void QCBORDecode_EnterArrayFromMapSZ ( QCBORDecodeContext * pMe , const char * szLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_EnterArrayFromMapSZ`](../document.lm2#L9234):**

```lm2
document.binary\qcbor\QCBORDecode_EnterArrayFromMapSZ(input_pMe input_szLabel)
```

**Реализация C:** [qcbor_decode.c:4131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4131)

Источник: [qcbor_decode.c:4127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4127) · [qcbor_spiffy_decode.h:711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-711) · [LMX adapter: document.lm2:9227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9227)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_2928f73f1a1cb071"></a>
## `QCBORDecode_EnterBstrWrapped`

Декодируйте некоторую байтовую string CBOR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uTagRequirement` | `uint8_t` | [in] Один из `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pBstr` | `@UsefulBufC` | [out] pointer и длина байтовой string CBOR (optional).  Это предназначено для использования с некоторыми CBOR, которые были заключены в байтовую string. Это может произойти несколькими способами.  Сначала это тег 24 и тег 63. Тег 24 оборачивает один элемент данных CBOR, а 63 — последовательность CBOR.  Эта реализация не делает различия между ними (это будет больше кода и не кажется важным).  Обсуждение `Tag`-Usage относительно требований к тегу применимо здесь так же, как и к любому другому тегу.  В других случаях CBOR заключен в string byte, но другими способами идентифицируется как CBOR. Содержимое payload COSE является одним из примеров этого. Их можно идентифицировать по type контента COSE или косвенно идентифицировать как CBOR по протоколу, использующему COSE. например, если большой двоичный объект CBOR идентифицирован как CWT, то payload COSE будет CBOR.  Чтобы войти в CBOR этого type, используйте `QCBOR_TAG_REQUIREMENT_NOT_A_TAG` в качестве argument \c uTagRequirement.  Обратите внимание, что байтовая string, завернутая в CBOR, также может быть декодирована путем получения байтовой string с помощью QCBORDecode_GetItem() или QCBORDecode_GetByteString() и передачи ее в другой instance QCBORDecode. Преимущество выполнения этого с помощью этой function заключается в использовании меньшего количества memory, поскольку нет необходимости в другом instance QCBORDecode.  Когда обернутый CBOR вводится с помощью этой function, обход предварительного заказа и тому подобное ограничивается обернутым CBOR. QCBORDecode_ExitBstrWrapped()  и должен быть вызван для возобновления обработки CBOR вне обернутого CBOR.  Это не работает со string неопределенной длины. Будет установлена ​​ошибка `QCBOR_ERR_CANNOT_ENTER_ALLOCATED_STRING`.  Если `pBstr` не `NULL`, будет возвращен pointer и длина завернутого CBOR. Обычно это не требуется, но иногда полезно, особенно в случае проверки подписанных данных, таких как payload COSE. Обычно хешируются либо защищаются MAC именно данные, на которые указывают эти pointer и length.  См. `Decode`-Errors-Overview "Decode Errors Overview".  См. также QCBORDecode_ExitBstrWrapped(), QCBORDecode_EnterMap()  и QCBORDecode_EnterArray(). |

```c
void QCBORDecode_EnterBstrWrapped ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pBstr )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_EnterBstrWrapped`](../document.lm2#L10926):**

```lm2
document.binary\qcbor\QCBORDecode_EnterBstrWrapped(input_pCtx input_uTagRequirement input_pBstr)
```

**Реализация C:** [qcbor_decode.c:4451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4451)

Источник: [qcbor_spiffy_decode.h:1950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1950) · [LMX adapter: document.lm2:10899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10899) · [qcbor_spiffy_decode.h:2002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2002) · [LMX adapter: document.lm2:10899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10899)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_01f4e009dbd3f7e3"></a>
## `QCBORDecode_EnterBstrWrappedFromMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pBstr` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
void QCBORDecode_EnterBstrWrappedFromMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC * pBstr )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_EnterBstrWrappedFromMapN`](../document.lm2#L10135):**

```lm2
document.binary\qcbor\QCBORDecode_EnterBstrWrappedFromMapN(input_pCtx input_nLabel input_uTagRequirement input_pBstr)
```

**Реализация C:** [qcbor_decode.c:4467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4467)

Источник: [qcbor_spiffy_decode.h:2007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2007) · [LMX adapter: document.lm2:10125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10125)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_b37ed48811b60e79"></a>
## `QCBORDecode_EnterBstrWrappedFromMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pBstr` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
void QCBORDecode_EnterBstrWrappedFromMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pBstr )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_EnterBstrWrappedFromMapSZ`](../document.lm2#L9584):**

```lm2
document.binary\qcbor\QCBORDecode_EnterBstrWrappedFromMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pBstr)
```

**Реализация C:** [qcbor_decode.c:4483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4483)

Источник: [qcbor_spiffy_decode.h:2013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2013) · [LMX adapter: document.lm2:9574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9574)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_68d6dd2a23e4c6ca"></a>
## `QCBORDecode_EnterMap`

Введите карту для расшифровки и поиска.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `pItem` | `@QCBORItem` | [out] Необязательно возвращаемый объект QCBORItem, содержащий метку и теги для карты. Может быть `NULL` (обычно так и есть).  Следующим элементом во входных данных CBOR должна быть карта, иначе возникнет ошибка.  Это переводит декодер в ограниченный режим, который сужает декодирование до введенной карты и позволяет получать элементы по меткам.  Все элементы на карте должны иметь правильный формат, чтобы можно было выполнять поиск по меткам, поскольку для каждого поиска выполняется полный обход. В противном случае поиск вернет ошибку для элемента, который имеет неправильный формат. Это будет первый элемент неправильного формата, который может не быть элементом с меткой, являющейся целью поиска.  Вложенные карты можно декодировать таким образом, вводя каждую карту по очереди.  Вызовите QCBORDecode_ExitMap(), чтобы выйти из текущего уровня декодирования карты. Когда все слои декодирования карты выходят, ограниченный режим полностью выходит из режима.  В ограниченном режиме QCBORDecode_GetNext() работает на карте как обычно, и курсор обхода сохраняется. Он начинается с первого пункта на только что введенной карте. Попытки вывести элементы за пределы карты приведут к ошибке `QCBOR_ERR_NO_MORE_ITEMS`, а не к следующему элементу после карты, как это было бы, когда не в ограниченном режиме.  Можно совмещать использование курсора обхода с выборкой элементов на карте по метке, но с оговоркой, что выборка неагрегированных элементов по метке ведет себя иначе, чем ввод подчиненных совокупных элементов по метке.  См. обсуждение в `SpiffyDecode`.  При выходе курсор обхода остается на элементе данных, следующем за последней записью на карте, или в конце ввода CBOR, если после карты ничего нет.  Вход и выход из карты — это способ пропустить всю карту и ее содержимое. После QCBORDecode_ExitMap() курсор обхода будет находиться на первом элементе после карты.  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".  См. также QCBORDecode_EnterArray() и QCBORDecode_EnterBstrWrapped().  Вход и выход из любого вложенного комбинация карт, array и упакованного в bstr CBOR поддерживается до максимума `QCBOR_MAX_ARRAY_NESTING`.  См. также QCBORDecode_GetMap(). |

```c
static void QCBORDecode_EnterMap ( QCBORDecodeContext * pCtx , QCBORItem * pItem )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_EnterMap`](../document.lm2#L10395):**

```lm2
document.binary\qcbor\QCBORDecode_EnterMap(input_pCtx input_pItem)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2251) · [LMX adapter: document.lm2:10358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10358)

Источник: [qcbor_spiffy_decode.h:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-796) · [LMX adapter: document.lm2:10358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10358) · [qcbor_spiffy_decode.h:851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-851) · [LMX adapter: document.lm2:10358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10358)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_aac9a0f6db3def5a"></a>
## `QCBORDecode_EnterMapFromMapN`

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |

```c
void QCBORDecode_EnterMapFromMapN ( QCBORDecodeContext * pCtx , int64_t nLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_EnterMapFromMapN`](../document.lm2#L9755):**

```lm2
document.binary\qcbor\QCBORDecode_EnterMapFromMapN(input_pCtx input_nLabel)
```

**Реализация C:** [qcbor_decode.c:4079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4079)

Источник: [qcbor_decode.c:4075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4075) · [qcbor_spiffy_decode.h:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-854) · [LMX adapter: document.lm2:9748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9748)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_6879d6e6fc80f44e"></a>
## `QCBORDecode_EnterMapFromMapSZ`

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |

```c
void QCBORDecode_EnterMapFromMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_EnterMapFromMapSZ`](../document.lm2#L9211):**

```lm2
document.binary\qcbor\QCBORDecode_EnterMapFromMapSZ(input_pCtx input_szLabel)
```

**Реализация C:** [qcbor_decode.c:4096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4096)

Источник: [qcbor_decode.c:4092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4092) · [qcbor_spiffy_decode.h:857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-857) · [LMX adapter: document.lm2:9204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9204)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_0aca1ce275336039"></a>
## `QCBORDecode_ExitArray`

Выйти из array, который был введен.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования.  Для успеха должен быть введен array.  Для успеха не обязательно, чтобы элементы введенного array были использованы.  Это устанавливает курсор обхода на элемент после выхода из array.  Это приведет к ошибке, если какой-либо элемент array сформирован неправильно (поскольку все элементы array необходимо декодировать, чтобы найти его конец) или в array недостаточно элементов. |

```c
static void QCBORDecode_ExitArray ( QCBORDecodeContext * pCtx )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_ExitArray`](../document.lm2#L13974):**

```lm2
document.binary\qcbor\QCBORDecode_ExitArray(input_pCtx)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2262) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13965)

Источник: [qcbor_spiffy_decode.h:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-714) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13965) · [qcbor_spiffy_decode.h:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-732) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13965)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_e5e2233ceb82b1b7"></a>
## `QCBORDecode_ExitBstrWrapped`

Был введен выход из CBOR, завернутого в bstr.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования.  Для успеха необходимо ввести завернутый в Bstr CBOR.  Чтобы это удалось, элементы в обернутом CBOR, которые были введены, не обязательно были израсходованы.  При этом курсор обхода устанавливается на элемент после байтовой string, из которой был выполнен выход. |

```c
void QCBORDecode_ExitBstrWrapped ( QCBORDecodeContext * pCtx )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_ExitBstrWrapped`](../document.lm2#L13982):**

```lm2
document.binary\qcbor\QCBORDecode_ExitBstrWrapped(input_pCtx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

</details>

**Реализация C:** [qcbor_decode.c:4499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4499)

Источник: [qcbor_decode.c:4495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4495) · [qcbor_spiffy_decode.h:2019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2019) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13965) · [qcbor_spiffy_decode.h:2033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2033) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13965)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_1d9b3ce434185c7f"></a>
## `QCBORDecode_ExitMap`

Выйдите из введенной карты.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования.  Для этого необходимо ввести карту.  Для успеха не обязательно, чтобы элементы на карте были израсходованы.  При этом курсор обхода устанавливается на элемент после выхода из карты.  Это приведет к ошибке, если какой-либо элемент на карте сформирован неправильно (поскольку все элементы на карте должны быть декодированы, чтобы найти его конец) или на карте недостаточно элементов. |

```c
static void QCBORDecode_ExitMap ( QCBORDecodeContext * pCtx )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_ExitMap`](../document.lm2#L13992):**

```lm2
document.binary\qcbor\QCBORDecode_ExitMap(input_pCtx)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2268) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13965)

Источник: [qcbor_spiffy_decode.h:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-860) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13965) · [qcbor_spiffy_decode.h:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-878) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13965)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_c46dc32f0a97fc64"></a>
## `QCBORDecode_Finish`

Убедитесь, что декодирование завершилось успешно.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context для проверки. |

**Тип результата LMX:** `QCBORError`.

```c
QCBORError QCBORDecode_Finish ( QCBORDecodeContext * pCtx )
```

**Результат:** Внутренняя ошибка отслеживаемого декодирования или `QCBOR_SUCCESS`.

См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

Это всегда следует вызывать в конце декодирования, чтобы определить, успешно ли оно завершилось.  Для некоторых протоколов проверка return value может быть единственной необходимой проверкой ошибок.

Это возвращает внутреннюю отслеживаемую ошибку, если декодер находится в состоянии ошибки, ту же самую, которую возвращает QCBORDecode_GetError().  Это выполняет окончательные проверки в конце декодирования и может также вернуть

**Форма вызова [`QCBORDecode_Finish`](../document.lm2#L13912):**

```lm2
document.binary\qcbor\QCBORDecode_Finish(input_pCtx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ERR_ARRAY_OR_MAP_STILL_OPEN или `QCBOR_ERR_EXTRA_BYTES`.

Это вызывает деструктор allocator string, если он используется. По этой причине его нельзя вызывать несколько раз, как QCBORDecode_PartialFinish().

Некоторые протоколы CBOR используют последовательность CBOR, определенную в [RFC 8742]
(https://tools.ietf.org/html/rfc8742). A. Последовательность CBOR обычно не начинается с карты или array. Конец CBOR определяется каким-то другим способом, возможно, внешним кадрированием или появлением какого-либо конкретного элемента данных CBOR или чего-то подобного. buffer, переданный для декодирования, должен начинаться с действительного CBOR, но в конце он может иметь дополнительные byte, отличные от CBOR или CBOR, которые следует игнорировать.

QCBORDecode_Finish() по-прежнему следует вызывать при декодировании последовательностей CBOR, чтобы проверить правильность формирования декодированных входных данных. Если ввод был правильно сформирован и в конце есть лишние byte, будет возвращен @ref QCBOR_ERR_EXTRA_BYTES.  Это можно считать успешным декодированием.  См. также QCBORDecode_PartialFinish().

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

</details>

**Реализация C:** [qcbor_decode.c:2885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2885)

Источник: [qcbor_decode.c:2881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2881) · [qcbor_decode.h:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1189) · [LMX adapter: document.lm2:13892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13892) · [qcbor_decode.h:1228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1228) · [LMX adapter: document.lm2:13892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13892)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_437e63fdca1688e8"></a>
## `QCBORDecode_GetAndResetError`

Получите и сбросьте ошибку декодирования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодера. |

**Тип результата LMX:** `QCBORError`.

```c
static QCBORError QCBORDecode_GetAndResetError ( QCBORDecodeContext * pCtx )
```

**Результат:** Ошибка декодирования.

Это возвращает то же, что и QCBORDecode_GetError(), а также сбрасывает состояние ошибки на `QCBOR_SUCCESS`.

**Форма вызова [`QCBORDecode_GetAndResetError`](../document.lm2#L13920):**

```lm2
document.binary\qcbor\QCBORDecode_GetAndResetError(input_pCtx)
```

**Реализация в заголовке:** [qcbor_decode.h:1662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1662) · [LMX adapter: document.lm2:13892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13892)

Источник: [qcbor_decode.h:1304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1304) · [LMX adapter: document.lm2:13892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13892) · [qcbor_decode.h:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1314) · [LMX adapter: document.lm2:13892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13892)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_9fd894c50f7b67a4"></a>
## `QCBORDecode_GetArray`

Получите закодированные byte, составляющие array.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `pItem` | `@QCBORItem` | [out] Место возврата товара. |
| `pEncodedCBOR` | `@UsefulBufC` | [out] Место для возврата pointer и длины array.  Следующий элемент для декодирования должен быть array.  Будут возвращены закодированные byte array. Они могут быть декодированы другим instance декодера. |

```c
static void QCBORDecode_GetArray ( QCBORDecodeContext * pCtx , QCBORItem * pItem , UsefulBufC * pEncodedCBOR )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetArray`](../document.lm2#L10452):**

```lm2
document.binary\qcbor\QCBORDecode_GetArray(input_pCtx input_pItem input_pEncodedCBOR)
```

<details>
<summary>Подробности из документации библиотеки</summary>

pItem будет содержать метку и теги array. Он заполняется так же, как если бы для элемента array была вызвана QCBORDecode_GetNext(). В частности, счетчик array будет заполнен для array определенной длины и установлен на `UINT16_MAX` для array неопределенной длины.

Это работает как с array определенной, так и с неопределенной длиной (если декодирование array неопределенной длины не отключено).

Возвращаемый pointer указывает на элемент данных, открывающий array. Длина в byte включает его и все элементы данных-member. Если array встречается на другой карте и, следовательно, имеет метку, метка не включается в возвращаемые данные.

Если array предшествуют теги, эти закодированные теги включаются в возвращаемый кодированный CBOR.

QCBORDecode_GetArray() поглощает весь array и оставляет курсор обхода на элементе после array.
QCBORDecode_GetArrayFromMapN() и QCBORDecode_GetArrayFromMapSZ() не влияют на курсор перемещения.

Это проходит по всему array и каждому подчиненному array или карте в нем. Это необходимо для определения длины array.

Это не удастся, если какой-либо элемент array имеет неправильный формат.

При этом используется несколько сотен byte stack, больше, чем у большинства method.

См. также QCBORDecode_EnterArray().

</details>

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2291) · [LMX adapter: document.lm2:10441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10441)

Источник: [qcbor_spiffy_decode.h:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-736) · [LMX adapter: document.lm2:10441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10441) · [qcbor_spiffy_decode.h:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-779) · [LMX adapter: document.lm2:10441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10441)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_dfccf4ca4e04e607"></a>
## `QCBORDecode_GetArrayFromMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `pItem` | `@QCBORItem` | Декодированный элемент CBOR с типом, меткой и значением. † |
| `pEncodedCBOR` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBORDecode_GetArrayFromMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , QCBORItem * pItem , UsefulBufC * pEncodedCBOR )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetArrayFromMapN`](../document.lm2#L9810):**

```lm2
document.binary\qcbor\QCBORDecode_GetArrayFromMapN(input_pCtx input_nLabel input_pItem input_pEncodedCBOR)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2300) · [LMX adapter: document.lm2:9800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9800)

Источник: [qcbor_spiffy_decode.h:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-784) · [LMX adapter: document.lm2:9800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9800)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_106eec530b745175"></a>
## `QCBORDecode_GetArrayFromMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `pItem` | `@QCBORItem` | Декодированный элемент CBOR с типом, меткой и значением. † |
| `pEncodedCBOR` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBORDecode_GetArrayFromMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , QCBORItem * pItem , UsefulBufC * pEncodedCBOR )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetArrayFromMapSZ`](../document.lm2#L9266):**

```lm2
document.binary\qcbor\QCBORDecode_GetArrayFromMapSZ(input_pCtx input_szLabel input_pItem input_pEncodedCBOR)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2316) · [LMX adapter: document.lm2:9256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9256)

Источник: [qcbor_spiffy_decode.h:790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-790) · [LMX adapter: document.lm2:9256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9256)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_48275e1d7760fb04"></a>
## `QCBORDecode_GetB64`

Декодируйте следующий элемент как текст в кодировке base64.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uTagRequirement` | `uint8_t` | [in] Один из `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pB64Text` | `@UsefulBufC` | [out] Декодированный текст в формате base64.  Это декодирует стандартный тег CBOR base64, integer номер тега 34 или закодированный CBOR, который не является тегом, то есть byte в кодировке base64, закодированные в текстовой string.  См. `Decode`-Errors-Overview "Decode Errors Overview".  См. `Tag`-Usage для обсуждения требований к тегам.  Обратите внимание, что это фактически не удаляет кодировку base64.  См. также `CBOR_TAG_B64`, QCBOREncode_AddB64Text(). |

```c
static void QCBORDecode_GetB64 ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pB64Text )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetB64`](../document.lm2#L10883):**

```lm2
document.binary\qcbor\QCBORDecode_GetB64(input_pCtx input_uTagRequirement input_pB64Text)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_TYPE_BASE64.

</details>

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2817) · [LMX adapter: document.lm2:10870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10870)

Источник: [qcbor_spiffy_decode.h:1751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1751) · [LMX adapter: document.lm2:10870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10870) · [qcbor_spiffy_decode.h:1772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1772) · [LMX adapter: document.lm2:10870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10870)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_ef0e3b8ac8d35bdb"></a>
## `QCBORDecode_GetB64InMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pB64Text` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBORDecode_GetB64InMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC * pB64Text )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetB64InMapN`](../document.lm2#L10113):**

```lm2
document.binary\qcbor\QCBORDecode_GetB64InMapN(input_pCtx input_nLabel input_uTagRequirement input_pB64Text)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2832) · [LMX adapter: document.lm2:10103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10103)

Источник: [qcbor_spiffy_decode.h:1777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1777) · [LMX adapter: document.lm2:10103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10103)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_b341e277a9e0c08c"></a>
## `QCBORDecode_GetB64InMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pB64Text` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBORDecode_GetB64InMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pB64Text )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetB64InMapSZ`](../document.lm2#L9562):**

```lm2
document.binary\qcbor\QCBORDecode_GetB64InMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pB64Text)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2848) · [LMX adapter: document.lm2:9552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9552)

Источник: [qcbor_spiffy_decode.h:1783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1783) · [LMX adapter: document.lm2:9552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9552)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_8ec51c10b8f23db6"></a>
## `QCBORDecode_GetB64URL`

Декодируйте следующий элемент как текст в кодировке base64URL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uTagRequirement` | `uint8_t` | [in] Один из `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pB64Text` | `@UsefulBufC` | [out] Декодированный текст в формате base64.  Это декодирует стандартный тег CBOR base64url, integer номер тега 33 или закодированный CBOR, который не является тегом, то есть byte в кодировке base64url, закодированные в текстовой string.  См. `Decode`-Errors-Overview "Decode Errors Overview".  См. `Tag`-Usage для обсуждения требований к тегам.  Обратите внимание, что это фактически не удаляет кодировку base64url.  См. также `CBOR_TAG_B64URL`, QCBOREncode_AddTB64URLText(). |

```c
static void QCBORDecode_GetB64URL ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pB64Text )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetB64URL`](../document.lm2#L10895):**

```lm2
document.binary\qcbor\QCBORDecode_GetB64URL(input_pCtx input_uTagRequirement input_pB64Text)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_TYPE_BASE64URL.

</details>

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2864) · [LMX adapter: document.lm2:10870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10870)

Источник: [qcbor_spiffy_decode.h:1788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1788) · [LMX adapter: document.lm2:10870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10870) · [qcbor_spiffy_decode.h:1809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1809) · [LMX adapter: document.lm2:10870](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10870)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_63a3d6d4803e202d"></a>
## `QCBORDecode_GetB64URLInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pB64Text` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBORDecode_GetB64URLInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC * pB64Text )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetB64URLInMapN`](../document.lm2#L10121):**

```lm2
document.binary\qcbor\QCBORDecode_GetB64URLInMapN(input_pCtx input_nLabel input_uTagRequirement input_pB64Text)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2879) · [LMX adapter: document.lm2:10103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10103)

Источник: [qcbor_spiffy_decode.h:1814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1814) · [LMX adapter: document.lm2:10103](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10103)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_b53fb4b2bbd70442"></a>
## `QCBORDecode_GetB64URLInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pB64Text` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBORDecode_GetB64URLInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pB64Text )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetB64URLInMapSZ`](../document.lm2#L9570):**

```lm2
document.binary\qcbor\QCBORDecode_GetB64URLInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pB64Text)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2895) · [LMX adapter: document.lm2:9552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9552)

Источник: [qcbor_spiffy_decode.h:1820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1820) · [LMX adapter: document.lm2:9552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9552)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_c235b44fb7f0aa02"></a>
## `QCBORDecode_GetBigFloat`

Раскодируйте следующий элемент как большой float.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uTagRequirement` | `uint8_t` | [in] Один из `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pnMantissa` | `@int64_t` | [out] Мантисса. |
| `pnExponent` | `@int64_t` | [out] Базовый показатель степени 2.  При этом декодируется стандартный большой CBOR float, integer номер тега 5 или закодированный CBOR, который не является тегом, но заимствует format содержимого.  Это то же самое, что и QCBORDecode_GetDecimalFraction(), с той важной разницей, что значение вычисляется по следующей формуле:  мантисса * ( 2 ** показатель степени )  Если мантисса представляет собой тег, представляющий собой положительное или отрицательное большое число, будет предпринята попытка вписать ее в int64_t, которым является `pnMantissa`, и установить ошибку переполнения, если она не подходит.  См. также QCBORDecode_GetInt64ConvertAll(), QCBORDecode_GetUInt64ConvertAll()  и QCBORDecode_GetDoubleConvertAll(), которые могут конвертировать большие числа с плавающей запятой.  См. также `CBOR_TAG_BIGFLOAT`, QCBOREncode_AddTBigFloat(), @ref QCBOR_TYPE_BIGFLOAT и QCBORDecode_GetBigFloatBig(). |

```c
void QCBORDecode_GetBigFloat ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , int64_t * pnMantissa , int64_t * pnExponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetBigFloat`](../document.lm2#L11100):**

```lm2
document.binary\qcbor\QCBORDecode_GetBigFloat(input_pCtx input_uTagRequirement input_pnMantissa input_pnExponent)
```

**Реализация C:** [qcbor_decode.c:7191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7191)

Источник: [qcbor_spiffy_decode.h:1612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1612) · [LMX adapter: document.lm2:11083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11083) · [qcbor_spiffy_decode.h:1640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1640) · [LMX adapter: document.lm2:11083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11083)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_649f8d0f0917d253"></a>
## `QCBORDecode_GetBigFloatBig`

Декодируйте следующий элемент как большой float с большой мантиссой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uTagRequirement` | `uint8_t` | [in] Один из `QCBOR_TAG_REQUIREMENT_XXX.` |
| `MantissaBuffer` | `UsefulBuf` | [in] buffer, в который помещается мантисса. |
| `pMantissa` | `@UsefulBufC` | [out] Большое число мантисса. |
| `pbMantissaIsNegative` | `@native_bool` | [out] — это `true`, если `pMantissa` отрицательный. |
| `pnExponent` | `@int64_t` | [out] Базовый показатель степени 2.  Это то же самое, что и QCBORDecode_GetDecimalFractionBig(), с той важной разницей, что значение вычисляется по следующей формуле:  мантисса * ( 2 ** показатель степени )  Здесь та же проблема с отрицательными мантиссами, что и у QCBORDecode_GetDecimalFractionBig().  См. также QCBORDecode_GetInt64ConvertAll(), QCBORDecode_GetUInt64ConvertAll()  и QCBORDecode_GetDoubleConvertAll(), которые могут конвертировать большие числа с плавающей запятой.  См. также `CBOR_TAG_BIGFLOAT`, QCBOREncode_AddTBigFloat(),. |

```c
void QCBORDecode_GetBigFloatBig ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBuf MantissaBuffer , UsefulBufC * pMantissa , bool * pbMantissaIsNegative , int64_t * pnExponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetBigFloatBig`](../document.lm2#L10811):**

```lm2
document.binary\qcbor\QCBORDecode_GetBigFloatBig(input_pCtx input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_TYPE_BIGFLOAT и QCBORDecode_GetBigFloat().

</details>

**Реализация C:** [qcbor_decode.c:7277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7277)

Источник: [qcbor_spiffy_decode.h:1660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1660) · [LMX adapter: document.lm2:10792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10792) · [qcbor_spiffy_decode.h:1686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1686) · [LMX adapter: document.lm2:10792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10792)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_911b17b72d9bfc62"></a>
## `QCBORDecode_GetBigFloatBigInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `MantissaBuffer` | `UsefulBuf` | Представление буфера: адрес данных и их длина. † |
| `pMantissa` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |
| `pbMantissaIsNegative` | `@native_bool` | Принимает признак отрицательного знака декодированного целого произвольной точности или мантиссы. † |
| `pnExponent` | `@int64_t` | Принимает двоичный показатель степени декодированного значения bigfloat. † |

```c
void QCBORDecode_GetBigFloatBigInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBuf MantissaBuffer , UsefulBufC * pMantissa , bool * pbMantissaIsNegative , int64_t * pnExponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetBigFloatBigInMapN`](../document.lm2#L10062):**

```lm2
document.binary\qcbor\QCBORDecode_GetBigFloatBigInMapN(input_pCtx input_nLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
```

**Реализация C:** [qcbor_decode.c:7309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7309)

Источник: [qcbor_spiffy_decode.h:1694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1694) · [LMX adapter: document.lm2:10045](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10045)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_a74b2b12c64faf8e"></a>
## `QCBORDecode_GetBigFloatBigInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `MantissaBuffer` | `UsefulBuf` | Представление буфера: адрес данных и их длина. † |
| `pMantissa` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |
| `pbMantissaIsNegative` | `@native_bool` | Принимает признак отрицательного знака декодированного целого произвольной точности или мантиссы. † |
| `pnExponent` | `@int64_t` | Принимает двоичный показатель степени декодированного значения bigfloat. † |

```c
void QCBORDecode_GetBigFloatBigInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBuf MantissaBuffer , UsefulBufC * pMantissa , bool * pbMantissaIsNegative , int64_t * pnExponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetBigFloatBigInMapSZ`](../document.lm2#L9519):**

```lm2
document.binary\qcbor\QCBORDecode_GetBigFloatBigInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
```

**Реализация C:** [qcbor_decode.c:7342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7342)

Источник: [qcbor_spiffy_decode.h:1703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1703) · [LMX adapter: document.lm2:9502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9502)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_2188b27a74c9fdc2"></a>
## `QCBORDecode_GetBigFloatInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pnMantissa` | `@int64_t` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `pnExponent` | `@int64_t` | Принимает двоичный показатель степени декодированного значения bigfloat. † |

```c
void QCBORDecode_GetBigFloatInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , int64_t * pnMantissa , int64_t * pnExponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetBigFloatInMapN`](../document.lm2#L10279):**

```lm2
document.binary\qcbor\QCBORDecode_GetBigFloatInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnMantissa input_pnExponent)
```

**Реализация C:** [qcbor_decode.c:7219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7219)

Источник: [qcbor_spiffy_decode.h:1646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1646) · [LMX adapter: document.lm2:10268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10268)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_2a9603369b985c79"></a>
## `QCBORDecode_GetBigFloatInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pnMantissa` | `@int64_t` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `pnExponent` | `@int64_t` | Принимает двоичный показатель степени декодированного значения bigfloat. † |

```c
void QCBORDecode_GetBigFloatInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , int64_t * pnMantissa , int64_t * pnExponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetBigFloatInMapSZ`](../document.lm2#L9728):**

```lm2
document.binary\qcbor\QCBORDecode_GetBigFloatInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnMantissa input_pnExponent)
```

**Реализация C:** [qcbor_decode.c:7248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7248)

Источник: [qcbor_spiffy_decode.h:1653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1653) · [LMX adapter: document.lm2:9717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9717)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_3aed8a430d485ca3"></a>
## `QCBORDecode_GetBignum`

Декодируйте следующий элемент как большое число.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uTagRequirement` | `uint8_t` | [in] Один из `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pValue` | `@UsefulBufC` | [out] Возвращаемое большое число. |
| `pbIsNegative` | `@native_bool` | [out] — это `true`, если большое число отрицательное. Это действительно только в том случае, если `uTagRequirement` |

```c
void QCBORDecode_GetBignum ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pValue , bool * pbIsNegative )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetBignum`](../document.lm2#L11037):**

```lm2
document.binary\qcbor\QCBORDecode_GetBignum(input_pCtx input_uTagRequirement input_pValue input_pbIsNegative)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_TAG_REQUIREMENT_TAG.

При этом декодируется стандартное большое число CBOR, integer номер тега 2 или 3 или закодированный CBOR, который не является тегом, но заимствует format содержимого.

См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

Большое число находится в сетевом byte order. Первый byte в @c pValue является старшим byte. Могут быть ведущие нули.

Отрицательное значение вычисляется как -1 - n, где n — положительное большое число в `pValue.`. В C не существует стандартного представления для больших чисел, положительных или отрицательных, поэтому эта реализация оставляет на усмотрение вызывающей стороны применение этого вычисления для больших отрицательных чисел.

RFC 8949 Предпочтительная сериализация требует, чтобы большие числа, соответствующие integer, кодировались как integer. Эта function выдаст ошибку, если входные данные CBOR представляют собой integer type 0 или 1. В будущей версии QCBOR это исправляется, но пока приложение должно обрабатывать это вручную.

См. `Tag`-Usage для обсуждения требований к тегам.

Определение знака большого числа зависит от требований тега протокола, использующего большое число. Если протокол требует маркировки `QCBOR_TAG_REQUIREMENT_TAG`, то указание знака находится в протоколе, а `pbIsNegative` указывает знак. Если протокол не использует тег `QCBOR_TAG_REQUIREMENT_NOT_A_TAG`, то в конструкции протокола должен быть предусмотрен какой-то способ указания знака.

См. также QCBORDecode_GetInt64ConvertAll(),
QCBORDecode_GetUInt64ConvertAll()  и QCBORDecode_GetDoubleConvertAll(), которые могут преобразовывать большие числа.

См. также `CBOR_TAG_POS_BIGNUM`, `CBOR_TAG_NEG_BIGNUM`,
QCBOREncode_AddTPositiveBignum(), QCBOREncode_AddTNegativeBignum(),
QCBOR_TYPE_POSBIGNUM  и `QCBOR_TYPE_NEGBIGNUM`.

</details>

**Реализация C:** [qcbor_decode.c:4957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4957)

Источник: [qcbor_spiffy_decode.h:1402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1402) · [LMX adapter: document.lm2:11025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11025) · [qcbor_spiffy_decode.h:1451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1451) · [LMX adapter: document.lm2:11025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11025)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_08e421a21f242338"></a>
## `QCBORDecode_GetBignumInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pValue` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |
| `pbIsNegative` | `@native_bool` | Принимает признак отрицательного знака декодированного целого произвольной точности или мантиссы. † |

```c
void QCBORDecode_GetBignumInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC * pValue , bool * pbIsNegative )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetBignumInMapN`](../document.lm2#L10232):**

```lm2
document.binary\qcbor\QCBORDecode_GetBignumInMapN(input_pCtx input_nLabel input_uTagRequirement input_pValue input_pbIsNegative)
```

**Реализация C:** [qcbor_decode.c:4979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4979)

Источник: [qcbor_spiffy_decode.h:1457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1457) · [LMX adapter: document.lm2:10220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10220)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_d7edbfc5536ee5b3"></a>
## `QCBORDecode_GetBignumInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pValue` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |
| `pbIsNegative` | `@native_bool` | Принимает признак отрицательного знака декодированного целого произвольной точности или мантиссы. † |

```c
void QCBORDecode_GetBignumInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pValue , bool * pbIsNegative )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetBignumInMapSZ`](../document.lm2#L9681):**

```lm2
document.binary\qcbor\QCBORDecode_GetBignumInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pValue input_pbIsNegative)
```

**Реализация C:** [qcbor_decode.c:5002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5002)

Источник: [qcbor_spiffy_decode.h:1464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1464) · [LMX adapter: document.lm2:9669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9669)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_87927bc4249dc322"></a>
## `QCBORDecode_GetBinaryUUID`

Раскодируйте следующий элемент как UUID.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uTagRequirement` | `uint8_t` | [in] Один из `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pUUID` | `@UsefulBufC` | [out] Раскодированный UUID  При этом декодируется стандартный тег CBOR UUID tag, integer номер тега 37 или закодированный CBOR, который не является тегом, то есть UUID, закодированный в байтовой string.  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".  См. `Tag`-Usage для обсуждения требований к тегам.  См. также `CBOR_TAG_BIN_UUID`, QCBOREncode_AddTBinaryUUID() and. |

```c
static void QCBORDecode_GetBinaryUUID ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pUUID )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetBinaryUUID`](../document.lm2#L11001):**

```lm2
document.binary\qcbor\QCBORDecode_GetBinaryUUID(input_pCtx input_uTagRequirement input_pUUID)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_TYPE_UUID.

</details>

**Реализация в заголовке:** [qcbor_spiffy_decode.h:3021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-3021) · [LMX adapter: document.lm2:10989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10989)

Источник: [qcbor_spiffy_decode.h:1913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1913) · [LMX adapter: document.lm2:10989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10989) · [qcbor_spiffy_decode.h:1932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1932) · [LMX adapter: document.lm2:10989](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10989)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_c36eb74f122f813a"></a>
## `QCBORDecode_GetBinaryUUIDInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pUUID` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBORDecode_GetBinaryUUIDInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC * pUUID )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetBinaryUUIDInMapN`](../document.lm2#L10199):**

```lm2
document.binary\qcbor\QCBORDecode_GetBinaryUUIDInMapN(input_pCtx input_nLabel input_uTagRequirement input_pUUID)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:3036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-3036) · [LMX adapter: document.lm2:10189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10189)

Источник: [qcbor_spiffy_decode.h:1937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1937) · [LMX adapter: document.lm2:10189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10189)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_5cdc575c2bfcd25f"></a>
## `QCBORDecode_GetBinaryUUIDInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pUUID` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBORDecode_GetBinaryUUIDInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pUUID )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetBinaryUUIDInMapSZ`](../document.lm2#L9648):**

```lm2
document.binary\qcbor\QCBORDecode_GetBinaryUUIDInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pUUID)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:3052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-3052) · [LMX adapter: document.lm2:9638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9638)

Источник: [qcbor_spiffy_decode.h:1943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1943) · [LMX adapter: document.lm2:9638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9638)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_27686f8d5cf74f40"></a>
## `QCBORDecode_GetBool`

Декодируйте следующий элемент как boolean значение.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `pbBool` | `@native_bool` | [out] Декодированная string byte.  Элемент CBOR для декодирования должен быть либо простым значением CBOR (type CBOR 7) `true` , либо `false.`).  См. `Decode`-Ошибки-Обзор "Decode Errors Overview". Если элемент CBOR для декодирования не имеет значения true или false, устанавливается ошибка @ref QCBOR_ERR_UNEXPECTED_TYPE. |

```c
void QCBORDecode_GetBool ( QCBORDecodeContext * pCtx , bool * pbBool )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetBool`](../document.lm2#L10599):**

```lm2
document.binary\qcbor\QCBORDecode_GetBool(input_pCtx input_pbBool)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

</details>

**Реализация C:** [qcbor_decode.c:4567](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4567)

Источник: [qcbor_decode.c:4563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4563) · [qcbor_spiffy_decode.h:1127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1127) · [LMX adapter: document.lm2:10590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10590) · [qcbor_spiffy_decode.h:1141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1141) · [LMX adapter: document.lm2:10590](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10590)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_834b21dd3cd1a045"></a>
## `QCBORDecode_GetBoolInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `pbBool` | `@native_bool` | Принимает декодированное логическое значение CBOR. † |

```c
void QCBORDecode_GetBoolInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , bool * pbBool )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetBoolInMapN`](../document.lm2#L9883):**

```lm2
document.binary\qcbor\QCBORDecode_GetBoolInMapN(input_pCtx input_nLabel input_pbBool)
```

**Реализация C:** [qcbor_decode.c:4579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4579)

Источник: [qcbor_spiffy_decode.h:1144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1144) · [LMX adapter: document.lm2:9875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9875)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_a7f35d7f0e950820"></a>
## `QCBORDecode_GetBoolInMapSZ`

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `pbBool` | `@native_bool` | Принимает декодированное логическое значение CBOR. † |

```c
void QCBORDecode_GetBoolInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , bool * pbBool )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetBoolInMapSZ`](../document.lm2#L9340):**

```lm2
document.binary\qcbor\QCBORDecode_GetBoolInMapSZ(input_pCtx input_szLabel input_pbBool)
```

**Реализация C:** [qcbor_decode.c:4593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4593)

Источник: [qcbor_decode.c:4589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4589) · [qcbor_spiffy_decode.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1149) · [LMX adapter: document.lm2:9331](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9331) · [qcbor_decode.c:4589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4589)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_cef7cbad33ab23d6"></a>
## `QCBORDecode_GetByteString`

Декодировать следующий элемент как string byte

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `pBytes` | `@UsefulBufC` | [out] Декодированная string byte.  Элемент CBOR для декодирования должен представлять собой string byte CBOR type 2.  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".  Если декодируемый элемент CBOR не является байтовой string, |

```c
static void QCBORDecode_GetByteString ( QCBORDecodeContext * pCtx , UsefulBufC * pBytes )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetByteString`](../document.lm2#L10491):**

```lm2
document.binary\qcbor\QCBORDecode_GetByteString(input_pCtx input_pBytes)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Установлена ошибка QCBOR_ERR_UNEXPECTED_TYPE.

</details>

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2527) · [LMX adapter: document.lm2:10482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10482)

Источник: [qcbor_spiffy_decode.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-460) · [LMX adapter: document.lm2:10482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10482) · [qcbor_spiffy_decode.h:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-474) · [LMX adapter: document.lm2:10482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10482)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_3c090c61e6666667"></a>
## `QCBORDecode_GetByteStringInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `pBytes` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBORDecode_GetByteStringInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , UsefulBufC * pBytes )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetByteStringInMapN`](../document.lm2#L9831):**

```lm2
document.binary\qcbor\QCBORDecode_GetByteStringInMapN(input_pCtx input_nLabel input_pBytes)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2541) · [LMX adapter: document.lm2:9823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9823)

Источник: [qcbor_spiffy_decode.h:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-478) · [LMX adapter: document.lm2:9823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9823)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_e2b4c2e5e0bbe7f0"></a>
## `QCBORDecode_GetByteStringInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `pBytes` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBORDecode_GetByteStringInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , UsefulBufC * pBytes )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetByteStringInMapSZ`](../document.lm2#L9287):**

```lm2
document.binary\qcbor\QCBORDecode_GetByteStringInMapSZ(input_pCtx input_szLabel input_pBytes)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2555) · [LMX adapter: document.lm2:9279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9279)

Источник: [qcbor_spiffy_decode.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-483) · [LMX adapter: document.lm2:9279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9279)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_112f698b009792ed"></a>
## `QCBORDecode_GetDateString`

Декодируйте следующий элемент как string даты.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uTagRequirement` | `uint8_t` | [in] Один из `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pDateString` | `@UsefulBufC` | [out] Декодированная дата.  При этом декодируется стандартный строковый тег даты/времени CBOR, integer номер тега 0 или закодированный CBOR, который не является тегом, но заимствует format содержимого string даты.  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".  См. `Tag`-Usage для обсуждения требований к тегам.  См. также `CBOR_TAG_DATE_STRING`, QCBOREncode_AddDateString() and. |

```c
static void QCBORDecode_GetDateString ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pDateString )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetDateString`](../document.lm2#L10942):**

```lm2
document.binary\qcbor\QCBORDecode_GetDateString(input_pCtx input_uTagRequirement input_pDateString)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_TYPE_DATE_STRING.

</details>

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2673) · [LMX adapter: document.lm2:10930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10930)

Источник: [qcbor_spiffy_decode.h:1230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1230) · [LMX adapter: document.lm2:10930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10930) · [qcbor_spiffy_decode.h:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1249) · [LMX adapter: document.lm2:10930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10930)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_7bb249e46163df25"></a>
## `QCBORDecode_GetDateStringInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pDateString` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBORDecode_GetDateStringInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC * pDateString )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetDateStringInMapN`](../document.lm2#L10149):**

```lm2
document.binary\qcbor\QCBORDecode_GetDateStringInMapN(input_pCtx input_nLabel input_uTagRequirement input_pDateString)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2688) · [LMX adapter: document.lm2:10139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10139)

Источник: [qcbor_spiffy_decode.h:1254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1254) · [LMX adapter: document.lm2:10139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10139)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_c867b9752a83652e"></a>
## `QCBORDecode_GetDateStringInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pDateString` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBORDecode_GetDateStringInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pDateString )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetDateStringInMapSZ`](../document.lm2#L9598):**

```lm2
document.binary\qcbor\QCBORDecode_GetDateStringInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pDateString)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2704) · [LMX adapter: document.lm2:9588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9588)

Источник: [qcbor_spiffy_decode.h:1260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1260) · [LMX adapter: document.lm2:9588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9588)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_1844462dfbdf800a"></a>
## `QCBORDecode_GetDaysString`

Декодируйте следующий элемент как string только с датой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uTagRequirement` | `uint8_t` | [in] Один из `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pDateString` | `@UsefulBufC` | [out] Декодированная дата.  При этом декодируется строковый тег CBOR, содержащий только дату, integer номер тега 1004 или закодированный CBOR, который не является тегом, но заимствует format строкового содержимого только с датой. Пример format: "1985-04-12".  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".  См. `Tag`-Usage для обсуждения требований к тегам.  См. также `CBOR_TAG_DAYS_STRING`, QCBOREncode_AddDaysString() and. |

```c
static void QCBORDecode_GetDaysString ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pDateString )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetDaysString`](../document.lm2#L10953):**

```lm2
document.binary\qcbor\QCBORDecode_GetDaysString(input_pCtx input_uTagRequirement input_pDateString)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_TYPE_DAYS_STRING.

</details>

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2720) · [LMX adapter: document.lm2:10930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10930)

Источник: [qcbor_spiffy_decode.h:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1266) · [LMX adapter: document.lm2:10930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10930) · [qcbor_spiffy_decode.h:1285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1285) · [LMX adapter: document.lm2:10930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10930)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_a465f4c36b50bb92"></a>
## `QCBORDecode_GetDaysStringInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pDateString` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBORDecode_GetDaysStringInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC * pDateString )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetDaysStringInMapN`](../document.lm2#L10157):**

```lm2
document.binary\qcbor\QCBORDecode_GetDaysStringInMapN(input_pCtx input_nLabel input_uTagRequirement input_pDateString)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2735) · [LMX adapter: document.lm2:10139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10139)

Источник: [qcbor_spiffy_decode.h:1290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1290) · [LMX adapter: document.lm2:10139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10139)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_6b38df4a184f64e1"></a>
## `QCBORDecode_GetDaysStringInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pDateString` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBORDecode_GetDaysStringInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pDateString )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetDaysStringInMapSZ`](../document.lm2#L9606):**

```lm2
document.binary\qcbor\QCBORDecode_GetDaysStringInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pDateString)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2751) · [LMX adapter: document.lm2:9588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9588)

Источник: [qcbor_spiffy_decode.h:1296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1296) · [LMX adapter: document.lm2:9588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9588)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_1cd7f8e99f6b4afb"></a>
## `QCBORDecode_GetDecimalFraction`

Расшифруйте следующий элемент как десятичную дробь.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uTagRequirement` | `uint8_t` | [in] Один из `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pnMantissa` | `@int64_t` | [out] Мантисса. |
| `pnExponent` | `@int64_t` | [out] Базовый показатель степени 10.  При этом декодируется стандартная десятичная дробь CBOR, integer номер тега 4 или закодированный CBOR, который не является тегом, но заимствует format содержимого.  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".  Значение этого рассчитывается по формуле:  мантисса * ( 10 ** показатель степени )  В закодированном CBOR мантисса может иметь type CBOR 0 (положительное integer), type 1 (отрицательное integer), type 2 тег 2 (положительное большое число) или type 2 тег. 3 (большое отрицательное число). Эта реализация попытается преобразовать мантиссу для всех них в @c int64_t. Если значение не подходит, будет установлено `QCBOR_ERR_CONVERSION_UNDER_OVER_FLOW` или `QCBOR_ERR_BAD_EXP_AND_MANTISSA`.  Эта реализация ограничивает показатель степени между `INT64_MIN` и |

```c
void QCBORDecode_GetDecimalFraction ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , int64_t * pnMantissa , int64_t * pnExponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetDecimalFraction`](../document.lm2#L11116):**

```lm2
document.binary\qcbor\QCBORDecode_GetDecimalFraction(input_pCtx input_uTagRequirement input_pnMantissa input_pnExponent)
```

<details>
<summary>Подробности из документации библиотеки</summary>

INT64_MAX, а CBOR допускает диапазон от @c -UINT64_MAX до UINT64_MAX.

Различные проблемы с format и type приведут к установке QCBOR_ERR_BAD_EXP_AND_MANTISSA.

См. `Tag`-Usage для обсуждения требований к тегам.

См. также QCBORDecode_GetInt64ConvertAll(),
QCBORDecode_GetUInt64ConvertAll()  и QCBORDecode_GetDoubleConvertAll(), которые могут преобразовывать большие числа.

См. также `CBOR_TAG_DECIMAL_FRACTION`,
QCBOREncode_AddTDecimalFraction(), `QCBOR_TYPE_DECIMAL_FRACTION`
 и QCBORDecode_GetDecimalFractionBig().

Если установлен QCBOR_DISABLE_TAGS, единственным вводом, который будет декодирован, является array из двух целых чисел. Будет установлена ​​ошибка, если array предшествует номер тега или если мантисса является большим числом.

</details>

**Реализация C:** [qcbor_decode.c:7006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7006)

Источник: [qcbor_spiffy_decode.h:1474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1474) · [LMX adapter: document.lm2:11083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11083) · [qcbor_spiffy_decode.h:1521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1521) · [LMX adapter: document.lm2:11083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11083)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_674286e72af02209"></a>
## `QCBORDecode_GetDecimalFractionBig`

Декодируйте следующий элемент как десятичную дробь с большой мантиссой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uTagRequirement` | `uint8_t` | [in] Один из `QCBOR_TAG_REQUIREMENT_XXX.` |
| `MantissaBuffer` | `UsefulBuf` | [in] buffer, в который помещается мантисса. |
| `pMantissa` | `@UsefulBufC` | [out] Большое число мантисса. |
| `pbMantissaIsNegative` | `@native_bool` | [out] — это `true`, если `pMantissa` отрицательный. |
| `pnExponent` | `@int64_t` | [out] Базовый показатель степени 10.  Это то же самое, что и QCBORDecode_GetDecimalFraction(), за исключением того, что мантисса возвращается в виде большого числа.  В закодированном CBOR мантисса может быть type 0 (положительное integer), type 1 (отрицательное integer), тега type 2 2 (большое положительное число) или тега type 2 3. (отрицательное большое число). Эта реализация преобразует все это в большое число. Ограничением этого преобразования является размер `MantissaBuffer.`.  Возвращенная мантисса не имеет offset, равного единице, если она отрицательная. Чтобы получить истинное значение, необходимо добавить его к `*pMantissa` (что требует некоторых арифметических действий с большими числами и может увеличить его длину на единицу).  Для QCBOR до версии 1.5 в этой function была ошибка, из-за которой к отрицательной мантиссе иногда применялось offset на единицу, что делало эту function несколько бесполезной для отрицательных мантисс. В частности, если декодируемый CBOR было integer type 1, было применено offset, а когда это был тег 3, offset не применялось. Возможно, тег 3 может содержать значение в диапазоне integer type 1. `QCBORExpAndMantissa` верен и может использоваться вместо этого.  См. также QCBORDecode_GetInt64ConvertAll(), QCBORDecode_GetUInt64ConvertAll()  и QCBORDecode_GetDoubleConvertAll(), которые могут преобразовывать десятичные дроби.  См. также `CBOR_TAG_DECIMAL_FRACTION`, QCBOREncode_AddTDecimalFraction(), `QCBOR_TYPE_DECIMAL_FRACTION`  и QCBORDecode_GetDecimalFraction(). |

```c
void QCBORDecode_GetDecimalFractionBig ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBuf MantissaBuffer , UsefulBufC * pMantissa , bool * pbMantissaIsNegative , int64_t * pnExponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetDecimalFractionBig`](../document.lm2#L10835):**

```lm2
document.binary\qcbor\QCBORDecode_GetDecimalFractionBig(input_pCtx input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
```

**Реализация C:** [qcbor_decode.c:7092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7092)

Источник: [qcbor_spiffy_decode.h:1541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1541) · [LMX adapter: document.lm2:10792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10792) · [qcbor_spiffy_decode.h:1586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1586) · [LMX adapter: document.lm2:10792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10792)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_ba9538e5e36ec1a0"></a>
## `QCBORDecode_GetDecimalFractionBigInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `MantissaBuffer` | `UsefulBuf` | Представление буфера: адрес данных и их длина. † |
| `pbMantissaIsNegative` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |
| `pbIsNegative` | `@native_bool` | Принимает признак отрицательного знака декодированного целого произвольной точности или мантиссы. † |
| `pnExponent` | `@int64_t` | Принимает десятичный показатель степени декодированной десятичной дроби. † |

```c
void QCBORDecode_GetDecimalFractionBigInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBuf MantissaBuffer , UsefulBufC * pbMantissaIsNegative , bool * pbIsNegative , int64_t * pnExponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetDecimalFractionBigInMapN`](../document.lm2#L10082):**

```lm2
document.binary\qcbor\QCBORDecode_GetDecimalFractionBigInMapN(input_pCtx input_nLabel input_uTagRequirement input_MantissaBuffer input_pbMantissaIsNegative input_pbIsNegative input_pnExponent)
```

**Реализация C:** [qcbor_decode.c:7124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7124)

Источник: [qcbor_spiffy_decode.h:1594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1594) · [LMX adapter: document.lm2:10066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10066)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_99f1713232cc2a93"></a>
## `QCBORDecode_GetDecimalFractionBigInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `MantissaBuffer` | `UsefulBuf` | Представление буфера: адрес данных и их длина. † |
| `pMantissa` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |
| `pbMantissaIsNegative` | `@native_bool` | Принимает признак отрицательного знака декодированного целого произвольной точности или мантиссы. † |
| `pnExponent` | `@int64_t` | Принимает десятичный показатель степени декодированной десятичной дроби. † |

```c
void QCBORDecode_GetDecimalFractionBigInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBuf MantissaBuffer , UsefulBufC * pMantissa , bool * pbMantissaIsNegative , int64_t * pnExponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetDecimalFractionBigInMapSZ`](../document.lm2#L9531):**

```lm2
document.binary\qcbor\QCBORDecode_GetDecimalFractionBigInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MantissaBuffer input_pMantissa input_pbMantissaIsNegative input_pnExponent)
```

**Реализация C:** [qcbor_decode.c:7158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7158)

Источник: [qcbor_spiffy_decode.h:1603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1603) · [LMX adapter: document.lm2:9502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9502)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_b5bb981e04cc1f85"></a>
## `QCBORDecode_GetDecimalFractionInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pnMantissa` | `@int64_t` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `pnExponent` | `@int64_t` | Принимает десятичный показатель степени декодированной десятичной дроби. † |

```c
void QCBORDecode_GetDecimalFractionInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , int64_t * pnMantissa , int64_t * pnExponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetDecimalFractionInMapN`](../document.lm2#L10288):**

```lm2
document.binary\qcbor\QCBORDecode_GetDecimalFractionInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnMantissa input_pnExponent)
```

**Реализация C:** [qcbor_decode.c:7034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7034)

Источник: [qcbor_spiffy_decode.h:1527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1527) · [LMX adapter: document.lm2:10268](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10268)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_48aee0961251bbd0"></a>
## `QCBORDecode_GetDecimalFractionInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMe` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pnMantissa` | `@int64_t` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `pnExponent` | `@int64_t` | Принимает десятичный показатель степени декодированной десятичной дроби. † |

```c
void QCBORDecode_GetDecimalFractionInMapSZ ( QCBORDecodeContext * pMe , const char * szLabel , uint8_t uTagRequirement , int64_t * pnMantissa , int64_t * pnExponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetDecimalFractionInMapSZ`](../document.lm2#L9743):**

```lm2
document.binary\qcbor\QCBORDecode_GetDecimalFractionInMapSZ(input_pMe input_szLabel input_uTagRequirement input_pnMantissa input_pnExponent)
```

**Реализация C:** [qcbor_decode.c:7063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-7063)

Источник: [qcbor_spiffy_decode.h:1534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1534) · [LMX adapter: document.lm2:9732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9732)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_e27c798bae766011"></a>
## `QCBORDecode_GetDouble`

Декодируйте следующий элемент в значение с плавающей запятой double.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `pValue` | `@double` | [out] Возвращаемое значение с плавающей запятой.  Элемент данных CBOR для декодирования должен быть значением с плавающей запятой половинной точности, single precision или точности double. Если нет |

```c
static void QCBORDecode_GetDouble ( QCBORDecodeContext * pCtx , double * pValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetDouble`](../document.lm2#L10571):**

```lm2
document.binary\qcbor\QCBORDecode_GetDouble(input_pCtx input_pValue)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ERR_UNEXPECTED_TYPE установлен.

Если использование HW с плавающей запятой отключено, при обнаружении числа single precision будет установлен QCBOR_ERR_HW_FLOAT_DISABLED. Если поддержка половинной точности отключена, при обнаружении числа половинной точности будет установлен QCBOR_ERR_HALF_PRECISION_DISABLED.

См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

См. также QCBORDecode_GetDoubleConvert() и QCBORDecode_GetDoubleConvertAll().

</details>

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2494) · [LMX adapter: document.lm2:10563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10563)

Источник: [qcbor_spiffy_decode.h:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-521) · [LMX adapter: document.lm2:10563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10563) · [qcbor_spiffy_decode.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-543) · [LMX adapter: document.lm2:10563](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10563)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_2722a07809cd7d6a"></a>
## `QCBORDecode_GetDoubleConvert`

Декодируйте следующий элемент в число с плавающей запятой double с помощью базового преобразования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uConvertTypes` | `uint32_t` | [in] Параметры integer преобразования. |
| `pdValue` | `@double` | [out] Возвращаемое значение с плавающей запятой.  Это позволит декодировать integer CBOR и числа с плавающей запятой, возвращая их как число double с плавающей запятой. Эта function поддерживает |

```c
static void QCBORDecode_GetDoubleConvert ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , double * pdValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetDoubleConvert`](../document.lm2#L10663):**

```lm2
document.binary\qcbor\QCBORDecode_GetDoubleConvert(input_pCtx input_uConvertTypes input_pdValue)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Преобразования QCBOR_CONVERT_TYPE_XINT64 и `QCBOR_CONVERT_TYPE_FLOAT`. Если закодированный CBOR не является одним из запрошенных type или type, не поддерживаемым этой function, устанавливается `QCBOR_ERR_UNEXPECTED_TYPE`.

См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

Если использование HW с плавающей запятой отключено, при обнаружении числа single precision будет установлен QCBOR_ERR_HW_FLOAT_DISABLED. Если поддержка половинной точности отключена, при обнаружении числа половинной точности будет установлен QCBOR_ERR_HALF_PRECISION_DISABLED.

Положительные и отрицательные integer всегда можно преобразовать в числа с плавающей запятой, поэтому это никогда не приведет к ошибке для основного type CBOR 0 или 1.

Обратите внимание, что большое integer 64 может иметь большую точность (bit 64), чем даже значение с плавающей запятой double (bit 52), поэтому при некоторых преобразованиях происходит потеря точности.

См. также QCBORDecode_GetDouble() и QCBORDecode_GetDoubleConvertAll().

</details>

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2457) · [LMX adapter: document.lm2:10653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10653)

Источник: [qcbor_spiffy_decode.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-557) · [LMX adapter: document.lm2:10653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10653) · [qcbor_spiffy_decode.h:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-589) · [LMX adapter: document.lm2:10653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10653)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_fbc597a058dd8249"></a>
## `QCBORDecode_GetDoubleConvertAll`

Декодируйте следующий элемент как значение с плавающей запятой double с преобразованием.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uConvertTypes` | `uint32_t` | [in] Параметры integer преобразования. |
| `pdValue` | `@double` | [out] Возвращаемое значение с плавающей запятой.  Это то же самое, что и QCBORDecode_GetDoubleConvert(), но поддерживает гораздо больше преобразований за счет привязки большего количества объектного кода. Поддерживаемые type преобразования: `QCBOR_CONVERT_TYPE_XINT64`, |

```c
void QCBORDecode_GetDoubleConvertAll ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , double * pdValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetDoubleConvertAll`](../document.lm2#L10673):**

```lm2
document.binary\qcbor\QCBORDecode_GetDoubleConvertAll(input_pCtx input_uConvertTypes input_pdValue)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_CONVERT_TYPE_FLOAT, `QCBOR_CONVERT_TYPE_BIG_NUM`,
QCBOR_CONVERT_TYPE_DECIMAL_FRACTION  и QCBOR_CONVERT_TYPE_BIGFLOAT.

Большие числа, десятичные дроби и большие числа с плавающей запятой, которые слишком малы или слишком велики для представления в виде числа с плавающей запятой double, будут возвращены как плюс или минус ноль или бесконечность, а не установка ошибки недостаточного или переполнения.

При преобразовании часто происходит потеря точности.

См. также QCBORDecode_GetDoubleConvert() и QCBORDecode_GetDoubleConvert().

</details>

**Реализация C:** [qcbor_decode.c:6606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6606)

Источник: [qcbor_spiffy_decode.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-606) · [LMX adapter: document.lm2:10653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10653) · [qcbor_spiffy_decode.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-630) · [LMX adapter: document.lm2:10653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10653)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_4a600a216af48471"></a>
## `QCBORDecode_GetDoubleConvertAllInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uConvertTypes` | `uint32_t` | Флаги разрешённых преобразований числовых типов. † |
| `pdValue` | `@double` | Принимает декодированное числовое значение с плавающей точкой в формате double. † |

```c
void QCBORDecode_GetDoubleConvertAllInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint32_t uConvertTypes , double * pdValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetDoubleConvertAllInMapN`](../document.lm2#L9926):**

```lm2
document.binary\qcbor\QCBORDecode_GetDoubleConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue)
```

**Реализация C:** [qcbor_decode.c:6635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6635)

Источник: [qcbor_spiffy_decode.h:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-635) · [LMX adapter: document.lm2:9916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9916)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_811c49839eea803e"></a>
## `QCBORDecode_GetDoubleConvertAllInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uConvertTypes` | `uint32_t` | Флаги разрешённых преобразований числовых типов. † |
| `pdValue` | `@double` | Принимает декодированное числовое значение с плавающей точкой в формате double. † |

```c
void QCBORDecode_GetDoubleConvertAllInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , double * pdValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetDoubleConvertAllInMapSZ`](../document.lm2#L9383):**

```lm2
document.binary\qcbor\QCBORDecode_GetDoubleConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue)
```

**Реализация C:** [qcbor_decode.c:6668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6668)

Источник: [qcbor_spiffy_decode.h:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-641) · [LMX adapter: document.lm2:9373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9373)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_0552689181f9a7f1"></a>
## `QCBORDecode_GetDoubleConvertInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uConvertTypes` | `uint32_t` | Флаги разрешённых преобразований числовых типов. † |
| `pdValue` | `@double` | Принимает декодированное числовое значение с плавающей точкой в формате double. † |

```c
static void QCBORDecode_GetDoubleConvertInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint32_t uConvertTypes , double * pdValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetDoubleConvertInMapN`](../document.lm2#L9934):**

```lm2
document.binary\qcbor\QCBORDecode_GetDoubleConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2466) · [LMX adapter: document.lm2:9916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9916)

Источник: [qcbor_spiffy_decode.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-594) · [LMX adapter: document.lm2:9916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9916)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_db27994ce0e48d67"></a>
## `QCBORDecode_GetDoubleConvertInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uConvertTypes` | `uint32_t` | Флаги разрешённых преобразований числовых типов. † |
| `pdValue` | `@double` | Принимает декодированное числовое значение с плавающей точкой в формате double. † |

```c
static void QCBORDecode_GetDoubleConvertInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , double * pdValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetDoubleConvertInMapSZ`](../document.lm2#L9391):**

```lm2
document.binary\qcbor\QCBORDecode_GetDoubleConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2480) · [LMX adapter: document.lm2:9373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9373)

Источник: [qcbor_spiffy_decode.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-600) · [LMX adapter: document.lm2:9373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9373)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_c2df94aaed52fd87"></a>
## `QCBORDecode_GetDoubleInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `pdValue` | `@double` | Принимает декодированное числовое значение с плавающей точкой в формате double. † |

```c
static void QCBORDecode_GetDoubleInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , double * pdValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetDoubleInMapN`](../document.lm2#L9856):**

```lm2
document.binary\qcbor\QCBORDecode_GetDoubleInMapN(input_pCtx input_nLabel input_pdValue)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2500) · [LMX adapter: document.lm2:9848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9848)

Источник: [qcbor_spiffy_decode.h:547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-547) · [LMX adapter: document.lm2:9848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9848)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_3b67c2aa9cc2be09"></a>
## `QCBORDecode_GetDoubleInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `pdValue` | `@double` | Принимает декодированное числовое значение с плавающей точкой в формате double. † |

```c
static void QCBORDecode_GetDoubleInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , double * pdValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetDoubleInMapSZ`](../document.lm2#L9312):**

```lm2
document.binary\qcbor\QCBORDecode_GetDoubleInMapSZ(input_pCtx input_szLabel input_pdValue)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2511) · [LMX adapter: document.lm2:9304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9304)

Источник: [qcbor_spiffy_decode.h:552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-552) · [LMX adapter: document.lm2:9304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9304)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_40416f53ff21db76"></a>
## `QCBORDecode_GetEpochDate`

Декодируйте следующий элемент как дату эпохи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uTagRequirement` | `uint8_t` | [in] Один из `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pnTime` | `@int64_t` | [out] Раскодированная дата эпохи.  Это декодирует стандартный тег даты/времени эпохи CBOR, integer номер тега 1. Это также будет декодировать любое integer или число с плавающей запятой как дату эпохи (тег 1 дата эпохи — это просто integer или число с плавающей запятой).  Это установит `QCBOR_ERR_DATE_OVERFLOW`, если входное integer не помещается в `int64_t.`. Обратите внимание, что `int64_t` может представлять диапазон более 500 миллиардов лет с разрешением в одну секунду.  Даты с плавающей запятой всегда возвращаются в виде `int64_t.`. Дробная часть отбрасывается.  Если входные данные представляют собой дату с плавающей запятой, а библиотека QCBOR скомпилирована с отключенными некоторыми или всеми function плавающей запятой, будут установлены следующие ошибки.  Если ввод имеет половинную точность и половинная точность отключена, устанавливается `QCBOR_ERR_HALF_PRECISION_DISABLED`. Этой function требуется аппаратная поддержка плавающей запятой для преобразования значения с плавающей запятой в integer, поэтому, если плавающая запятая HW отключена, устанавливается `QCBOR_ERR_HW_FLOAT_DISABLED`. Если все операции с плавающей запятой отключены, устанавливается `QCBOR_ERR_ALL_FLOAT_DISABLED`.  Предыдущая версия этой function возвращала |

```c
void QCBORDecode_GetEpochDate ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , int64_t * pnTime )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetEpochDate`](../document.lm2#L11078):**

```lm2
document.binary\qcbor\QCBORDecode_GetEpochDate(input_pCtx input_uTagRequirement input_pnTime)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ERR_FLOAT_DATE_DISABLED в некоторых, но не во всех случаях, когда декодирование с плавающей запятой было отключено.

Даты с плавающей запятой, равные плюс бесконечность, минус бесконечность или NaN (не число), приведут к ошибке `QCBOR_ERR_DATE_OVERFLOW`.

См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

См. `Tag`-Usage для обсуждения требований к тегам.

См. также `CBOR_TAG_DATE_EPOCH`, QCBOREncode_AddTDateEpoch()  и QCBOR_TYPE_DATE_EPOCH.

Открытая function, см. заголовок файла qcbor/qcbor_spiffy_decode.h.

</details>

**Реализация C:** [qcbor_decode.c:4747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4747)

Источник: [qcbor_decode.c:4743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4743) · [qcbor_spiffy_decode.h:1302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1302) · [LMX adapter: document.lm2:11059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11059) · [qcbor_spiffy_decode.h:1346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1346) · [LMX adapter: document.lm2:11059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11059)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_02a1ddd2f526091c"></a>
## `QCBORDecode_GetEpochDateInMapN`

Открытая function, см. заголовок файла qcbor/qcbor_spiffy_decode.h.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pnTime` | `@int64_t` | Принимает дату эпохи как число секунд с 1970-01-01 UTC. † |

```c
void QCBORDecode_GetEpochDateInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , int64_t * pnTime )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetEpochDateInMapN`](../document.lm2#L10263):**

```lm2
document.binary\qcbor\QCBORDecode_GetEpochDateInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnTime)
```

**Реализация C:** [qcbor_decode.c:4761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4761)

Источник: [qcbor_decode.c:4757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4757) · [qcbor_spiffy_decode.h:1351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1351) · [LMX adapter: document.lm2:10252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10252) · [qcbor_decode.c:4757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4757)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_0fa4bd328b692ff6"></a>
## `QCBORDecode_GetEpochDateInMapSZ`

Открытая function, см. заголовок файла qcbor/qcbor_spiffy_decode.h.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pnTime` | `@int64_t` | Принимает дату эпохи как число секунд с 1970-01-01 UTC. † |

```c
void QCBORDecode_GetEpochDateInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , int64_t * pnTime )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetEpochDateInMapSZ`](../document.lm2#L9712):**

```lm2
document.binary\qcbor\QCBORDecode_GetEpochDateInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnTime)
```

**Реализация C:** [qcbor_decode.c:4776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4776)

Источник: [qcbor_decode.c:4772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4772) · [qcbor_spiffy_decode.h:1357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1357) · [LMX adapter: document.lm2:9701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9701) · [qcbor_decode.c:4772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4772)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_5fc43eeaea282276"></a>
## `QCBORDecode_GetEpochDays`

Декодируйте следующий элемент как дату эпохи с подсчетом дней.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uTagRequirement` | `uint8_t` | [in] Один из `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pnDays` | `@int64_t` | [out] Раскодированная дата эпохи.  При этом декодируется тег даты эпохи CBOR, integer номер тега 100 или закодированный CBOR, который не является тегом, но заимствует format содержимого. Дата — это количество дней (а не количество секунд) до или после января 1, 1970.  . См. `Decode`-Ошибки-Обзор "Decode Errors Overview".  См. `Tag`-Usage для обсуждения требований к тегам.  См. также `CBOR_TAG_DAYS_EPOCH`, QCBOREncode_AddTDaysEpoch() and. |

```c
void QCBORDecode_GetEpochDays ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , int64_t * pnDays )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetEpochDays`](../document.lm2#L11055):**

```lm2
document.binary\qcbor\QCBORDecode_GetEpochDays(input_pCtx input_uTagRequirement input_pnDays)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_TYPE_DAYS_EPOCH.

Открытая function, см. заголовок qcbor/qcbor_decode.h.

</details>

**Реализация C:** [qcbor_decode.c:4843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4843)

Источник: [qcbor_decode.c:4839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4839) · [qcbor_spiffy_decode.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1363) · [LMX adapter: document.lm2:11042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11042) · [qcbor_spiffy_decode.h:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1383) · [LMX adapter: document.lm2:11042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11042)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_db441bd5632fbb0b"></a>
## `QCBORDecode_GetEpochDaysInMapN`

Открытая function, см. заголовок qcbor/qcbor_decode.h.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pnDays` | `@int64_t` | Принимает дату эпохи как число дней относительно 1970-01-01. † |

```c
void QCBORDecode_GetEpochDaysInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , int64_t * pnDays )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetEpochDaysInMapN`](../document.lm2#L10248):**

```lm2
document.binary\qcbor\QCBORDecode_GetEpochDaysInMapN(input_pCtx input_nLabel input_uTagRequirement input_pnDays)
```

**Реализация C:** [qcbor_decode.c:4857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4857)

Источник: [qcbor_decode.c:4853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4853) · [qcbor_spiffy_decode.h:1388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1388) · [LMX adapter: document.lm2:10237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10237) · [qcbor_decode.c:4853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4853)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_f5f5771a986bcb2d"></a>
## `QCBORDecode_GetEpochDaysInMapSZ`

Открытая function, см. заголовок qcbor/qcbor_decode.h.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pnDays` | `@int64_t` | Принимает дату эпохи как число дней относительно 1970-01-01. † |

```c
void QCBORDecode_GetEpochDaysInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , int64_t * pnDays )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetEpochDaysInMapSZ`](../document.lm2#L9697):**

```lm2
document.binary\qcbor\QCBORDecode_GetEpochDaysInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pnDays)
```

**Реализация C:** [qcbor_decode.c:4872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4872)

Источник: [qcbor_decode.c:4868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4868) · [qcbor_spiffy_decode.h:1394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1394) · [LMX adapter: document.lm2:9686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9686) · [qcbor_decode.c:4868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4868)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_d98dfc818f786412"></a>
## `QCBORDecode_GetError`

Получите ошибку декодирования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодера. |

**Тип результата LMX:** `QCBORError`.

```c
static QCBORError QCBORDecode_GetError ( QCBORDecodeContext * pCtx )
```

**Результат:** Ошибка декодирования.

См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

Возвращает отслеживаемый код внутренней ошибки. Все function декодирования устанавливают внутреннюю ошибку, кроме QCBORDecode_GetNext() и QCBORDecode_PeekNext().

Для многих протоколов необходимо только проверить код возврата из QCBORDecode_Finish() в конце всего декодирования.  Нет необходимости звонить по этому поводу.

Для некоторых протоколов последовательность декодирования зависит от type, значений или меток элементов данных. Если это так, его необходимо вызвать перед использованием декодированных значений, чтобы знать, что декодирование прошло успешно и type, значение и метка действительны.

Некоторые ошибки, такие как переполнение integer преобразования, format string даты, могут не влиять на поток протокола. Декодер протокола, возможно, захочет продолжить работу, даже если они возникнут. В этом случае QCBORDecode_GetAndResetError() может быть вызван после получения этих элементов данных.

**Форма вызова [`QCBORDecode_GetError`](../document.lm2#L13935):**

```lm2
document.binary\qcbor\QCBORDecode_GetError(input_pCtx)
```

**Реализация в заголовке:** [qcbor_decode.h:1656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1656) · [LMX adapter: document.lm2:13892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13892)

Источник: [qcbor_decode.h:1273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1273) · [LMX adapter: document.lm2:13892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13892) · [qcbor_decode.h:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1301) · [LMX adapter: document.lm2:13892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13892)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_9d8eceb67b66215c"></a>
## `QCBORDecode_GetInt64`

Декодируйте следующий элемент в signed integer 64.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `pnValue` | `@int64_t` | [out] Возвращаемое integer со знаком 64.  Элемент данных CBOR для декодирования должен быть положительным или отрицательным integer (основной type CBOR 0 или 1). В противном случае устанавливается `QCBOR_ERR_UNEXPECTED_TYPE`.  Если integer CBOR слишком велико или слишком мало для размещения в int64_t, появится ошибка `QCBOR_ERR_INT_OVERFLOW` или |

```c
static void QCBORDecode_GetInt64 ( QCBORDecodeContext * pCtx , int64_t * pnValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetInt64`](../document.lm2#L10585):**

```lm2
document.binary\qcbor\QCBORDecode_GetInt64(input_pCtx input_pnValue)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ERR_CONVERSION_UNDER_OVER_FLOW установлен.  Обратите внимание, что integer без знака type 0 могут быть больше, чем помещаются в int64_t, а отрицательные integer type 1 могут быть меньше, чем помещаются в int64_t.

См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

См. также QCBORDecode_GetUInt64(), QCBORDecode_GetInt64Convert(),
QCBORDecode_GetInt64ConvertAll()  и QCBORDecode_GetDoubleConvert().

</details>

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2424) · [LMX adapter: document.lm2:10576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10576)

Источник: [qcbor_spiffy_decode.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-209) · [LMX adapter: document.lm2:10576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10576) · [qcbor_spiffy_decode.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-231) · [LMX adapter: document.lm2:10576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10576)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_970e70b4591166b4"></a>
## `QCBORDecode_GetInt64Convert`

Декодируйте следующий элемент в integer со знаком 64 с помощью базовых преобразований.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uConvertTypes` | `uint32_t` | [in] Параметры integer преобразования. |
| `pnValue` | `@int64_t` | [out] Возвращаемое integer со знаком 64. |

```c
static void QCBORDecode_GetInt64Convert ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , int64_t * pnValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetInt64Convert`](../document.lm2#L10703):**

```lm2
document.binary\qcbor\QCBORDecode_GetInt64Convert(input_pCtx input_uConvertTypes input_pnValue)
```

<details>
<summary>Подробности из документации библиотеки</summary>

uConvertTypes управляет тем, какие преобразования будут выполняться и, следовательно, какие type CBOR будут декодироваться.  `uConvertType` — это битовая карта, в которой перечислены разрешенные преобразования. Эта function поддерживает преобразования QCBOR_CONVERT_TYPE_XINT64 и `QCBOR_CONVERT_TYPE_FLOAT`.

См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

Если datatype CBOR никогда не может быть преобразован с помощью этой function или преобразование не было выбрано в `uConversionTypes`
QCBOR_ERR_UNEXPECTED_TYPE , это установлено.

При преобразовании значений с плавающей запятой integer округляется до ближайшего integer с помощью llround(). По умолчанию поддержка чисел с плавающей запятой включена для QCBOR.

Если использование HW с плавающей запятой отключено, при обнаружении числа single precision будет установлен QCBOR_ERR_HW_FLOAT_DISABLED. Если поддержка половинной точности отключена, при обнаружении числа половинной точности будет установлен QCBOR_ERR_HALF_PRECISION_DISABLED.

Если использование чисел с плавающей запятой отключено, при обнаружении значения с плавающей запятой будет установлен QCBOR_ERR_ALL_FLOAT_DISABLED.

См. также QCBORDecode_GetInt64ConvertAll(), который выполнит те же преобразования, что и этот, и многое другое за счет добавления большего количества объектного кода в ваш исполняемый файл.

</details>

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2387) · [LMX adapter: document.lm2:10694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10694)

Источник: [qcbor_spiffy_decode.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-245) · [LMX adapter: document.lm2:10694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10694) · [qcbor_spiffy_decode.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-283) · [LMX adapter: document.lm2:10694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10694)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_ff1b8edb11b428be"></a>
## `QCBORDecode_GetInt64ConvertAll`

Декодируйте следующий элемент в signed integer 64 с преобразованиями.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uConvertTypes` | `uint32_t` | [in] Параметры integer преобразования. |
| `pnValue` | `@int64_t` | [out] Возвращаемое integer со знаком 64.  Это то же самое, что QCBORDecode_GetInt64Convert(), но дополнительно поддерживает преобразование из положительных и отрицательных больших чисел, десятичных дробей и больших чисел с плавающей запятой, включая десятичные дроби и большие числа с плавающей запятой, которые используют большие числа. Поддерживаемые type преобразования: |

```c
void QCBORDecode_GetInt64ConvertAll ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , int64_t * pnValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetInt64ConvertAll`](../document.lm2#L10714):**

```lm2
document.binary\qcbor\QCBORDecode_GetInt64ConvertAll(input_pCtx input_uConvertTypes input_pnValue)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_CONVERT_TYPE_XINT64, `QCBOR_CONVERT_TYPE_FLOAT`,
QCBOR_CONVERT_TYPE_BIG_NUM,
QCBOR_CONVERT_TYPE_DECIMAL_FRACTION  и QCBOR_CONVERT_TYPE_BIGFLOAT.

См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

Обратите внимание, что большинство этих type могут поддерживать числа, гораздо большие, которые могут быть представлены битовым integer 64, поэтому часто можно встретить QCBOR_ERR_CONVERSION_UNDER_OVER_FLOW.

При преобразовании больших чисел и десятичных дробей QCBOR_ERR_CONVERSION_UNDER_OVER_FLOW будет установлен, если результат ниже 1, если только мантисса не равна нулю, в этом случае покрытие считается успешным и возвращается значение 0.

См. также QCBORDecode_GetInt64ConvertAll(), который выполняет некоторые из этих преобразований, но содержит гораздо меньше объектного кода. См. также QCBORDecode_GetUInt64ConvertAll().

Это использует теги CBOR для идентификации больших чисел, десятичных дробей и больших чисел с плавающей запятой. Он не будет пытаться декодировать CBOR, не являющийся тегом, который может быть одним из них.  (Если установлен QCBOR_DISABLE_TAGS, это фактически то же самое, что и QCBORDecode_GetInt64Convert(), поскольку все дополнительные type чисел, которые этот декодирует, являются тегами).

</details>

**Реализация C:** [qcbor_decode.c:5800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5800)

Источник: [qcbor_spiffy_decode.h:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-300) · [LMX adapter: document.lm2:10694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10694) · [qcbor_spiffy_decode.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-338) · [LMX adapter: document.lm2:10694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10694)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_1adb48ac336f51ca"></a>
## `QCBORDecode_GetInt64ConvertAllInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uConvertTypes` | `uint32_t` | Флаги разрешённых преобразований числовых типов. † |
| `pnValue` | `@int64_t` | Принимает декодированное знаковое целое после преобразования, запрошенного этой операцией декодера. † |

```c
void QCBORDecode_GetInt64ConvertAllInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint32_t uConvertTypes , int64_t * pnValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetInt64ConvertAllInMapN`](../document.lm2#L9968):**

```lm2
document.binary\qcbor\QCBORDecode_GetInt64ConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue)
```

**Реализация C:** [qcbor_decode.c:5828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5828)

Источник: [qcbor_spiffy_decode.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-343) · [LMX adapter: document.lm2:9957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9957)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_ec5424325926d34e"></a>
## `QCBORDecode_GetInt64ConvertAllInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uConvertTypes` | `uint32_t` | Флаги разрешённых преобразований числовых типов. † |
| `pnValue` | `@int64_t` | Принимает декодированное знаковое целое после преобразования, запрошенного этой операцией декодера. † |

```c
void QCBORDecode_GetInt64ConvertAllInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , int64_t * pnValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetInt64ConvertAllInMapSZ`](../document.lm2#L9425):**

```lm2
document.binary\qcbor\QCBORDecode_GetInt64ConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue)
```

**Реализация C:** [qcbor_decode.c:5861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5861)

Источник: [qcbor_spiffy_decode.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-349) · [LMX adapter: document.lm2:9414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9414)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_3d48bfc090753083"></a>
## `QCBORDecode_GetInt64ConvertInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uConvertTypes` | `uint32_t` | Флаги разрешённых преобразований числовых типов. † |
| `pnValue` | `@int64_t` | Принимает декодированное знаковое целое после преобразования, запрошенного этой операцией декодера. † |

```c
static void QCBORDecode_GetInt64ConvertInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint32_t uConvertTypes , int64_t * pnValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetInt64ConvertInMapN`](../document.lm2#L9977):**

```lm2
document.binary\qcbor\QCBORDecode_GetInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2396) · [LMX adapter: document.lm2:9957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9957)

Источник: [qcbor_spiffy_decode.h:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-288) · [LMX adapter: document.lm2:9957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9957)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_fadd33cdeb17846d"></a>
## `QCBORDecode_GetInt64ConvertInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uConvertTypes` | `uint32_t` | Флаги разрешённых преобразований числовых типов. † |
| `pnValue` | `@int64_t` | Принимает декодированное знаковое целое после преобразования, запрошенного этой операцией декодера. † |

```c
static void QCBORDecode_GetInt64ConvertInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , int64_t * pnValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetInt64ConvertInMapSZ`](../document.lm2#L9434):**

```lm2
document.binary\qcbor\QCBORDecode_GetInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2410) · [LMX adapter: document.lm2:9414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9414)

Источник: [qcbor_spiffy_decode.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-294) · [LMX adapter: document.lm2:9414](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9414)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_ee64f8dd8efc3884"></a>
## `QCBORDecode_GetInt64InMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `pnValue` | `@int64_t` | Принимает декодированное знаковое целое после преобразования, запрошенного этой операцией декодера. † |

```c
static void QCBORDecode_GetInt64InMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , int64_t * pnValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetInt64InMapN`](../document.lm2#L9870):**

```lm2
document.binary\qcbor\QCBORDecode_GetInt64InMapN(input_pCtx input_nLabel input_pnValue)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2430) · [LMX adapter: document.lm2:9861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9861)

Источник: [qcbor_spiffy_decode.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-235) · [LMX adapter: document.lm2:9861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9861)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_cd03128b56f6de1f"></a>
## `QCBORDecode_GetInt64InMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `pnValue` | `@int64_t` | Принимает декодированное знаковое целое после преобразования, запрошенного этой операцией декодера. † |

```c
static void QCBORDecode_GetInt64InMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , int64_t * pnValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetInt64InMapSZ`](../document.lm2#L9326):**

```lm2
document.binary\qcbor\QCBORDecode_GetInt64InMapSZ(input_pCtx input_szLabel input_pnValue)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2441) · [LMX adapter: document.lm2:9317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9317)

Источник: [qcbor_spiffy_decode.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-240) · [LMX adapter: document.lm2:9317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9317)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_01056ac818259299"></a>
## `QCBORDecode_GetItemInMapN`

Получите элемент на карте по метке и type.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `nLabel` | `int64_t` | [in] integer метка. |
| `uQcborType` | `uint8_t` | [in] type QCBOR. Один из `QCBOR_TYPE_XXX.` |
| `pItem` | `@QCBORItem` | [out] Возвращенный товар.  Чтобы использовать эту возможность, необходимо ввести карту. Если нет |

```c
void QCBORDecode_GetItemInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uQcborType , QCBORItem * pItem )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetItemInMapN`](../document.lm2#L10098):**

```lm2
document.binary\qcbor\QCBORDecode_GetItemInMapN(input_pCtx input_nLabel input_uQcborType input_pItem)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ERR_MAP_NOT_ENTERED установлен.

На карте осуществляется поиск элемента с запрошенной меткой и type.
QCBOR_TYPE_ANY можно указать для поиска label без проверки type.

Это всегда будет выполнять поиск по всей карте. При этом всегда будет выполняться обнаружение повторяющихся меток с установкой `QCBOR_ERR_DUPLICATE_LABEL`, если искомая метка встречается более одного раза.

Повторяющиеся labels обнаруживаются только для искомого item.

При этом выполняется полное декодирование каждого искомого элемента на карте, что включает в себя полный обход каждого элемента. Для карт с небольшой вложенностью это не имеет большого значения, но может иметь значение для больших глубоко вложенных structure CBOR на медленных CPUs.

Положение курсора перемещения не изменяется.

См. `Decode`-Errors-Overview "Decode Errors Overview".

См. также QCBORDecode_GetItemsInMap() для обсуждения ошибок.

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

</details>

**Реализация C:** [qcbor_decode.c:3535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3535)

Источник: [qcbor_decode.c:3531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3531) · [qcbor_spiffy_decode.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-966) · [LMX adapter: document.lm2:10087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10087) · [qcbor_spiffy_decode.h:1001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1001) · [LMX adapter: document.lm2:10087](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10087)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_b66ba4262de31122"></a>
## `QCBORDecode_GetItemInMapSZ`

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uQcborType` | `uint8_t` | Ожидаемый тип элемента или контейнера QCBOR для проверки выбранного декодируемого элемента. † |
| `pItem` | `@QCBORItem` | Декодированный элемент CBOR с типом, меткой и значением. † |

```c
void QCBORDecode_GetItemInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uQcborType , QCBORItem * pItem )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetItemInMapSZ`](../document.lm2#L9547):**

```lm2
document.binary\qcbor\QCBORDecode_GetItemInMapSZ(input_pCtx input_szLabel input_uQcborType input_pItem)
```

**Реализация C:** [qcbor_decode.c:3574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3574)

Источник: [qcbor_decode.c:3570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3570) · [qcbor_spiffy_decode.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1007) · [LMX adapter: document.lm2:9536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9536) · [qcbor_decode.c:3570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3570)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_a9f0d8abb54d91b2"></a>
## `QCBORDecode_GetItemsInMap`

Эффективно получайте несколько помеченных элементов с карты CBOR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `pItemList` | `@QCBORItem` | [in,out] При вводе элементы для поиска. На выходе возвращаемые элементы. |

```c
void QCBORDecode_GetItemsInMap ( QCBORDecodeContext * pCtx , QCBORItem * pItemList )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetItemsInMap`](../document.lm2#L10354):**

```lm2
document.binary\qcbor\QCBORDecode_GetItemsInMap(input_pCtx input_pItemList)
```

<details>
<summary>Подробности из документации библиотеки</summary>

pItemList — это array, содержащий до `QCBOR_DECODE_MAX_GET_ITEMS` элементов, оканчивающийся элементом с `uLabelType` == `QCBOR_TYPE_NONE`.

. На входе каждый элемент в `pItemList` указывает:
- Метка для поиска (field `uLabelType` и `label`).
- Ожидаемый type CBOR (`uDataType`).
- Чтобы соответствовать любому type, независимо от его type CBOR, установите для `uDataType` значение QCBOR_TYPE_ANY.

При выводе каждый элемент в `pItemList` может содержать найденный элемент:
- `uDataType` — datatype для найденных элементов или `QCBOR_TYPE_NONE`, если метка не совпала.
— `value` — значение найденного предмета.

Это CPU эффективно, поскольку карта просматривается только один раз, а не сканируется для каждой метки отдельно.

Эта function возвращает карты и array, содержащиеся в карте, но не предоставляет возможности спускаться к ним или декодировать их. Для обработки вложенных карт и array используйте function type QCBORDecode_EnterMapFromMapN(), QCBORDecode_EnterArrayFromMapN(),
 и подобные.

Положение курсора в декодере сохраняется; эта function не продвигает его.

См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

Эта function может устанавливать следующие ошибки:

- `QCBOR_ERR_MAP_NOT_ENTERED` --- вызывается перед вводом карты с помощью QCBORDecode_EnterMap() или аналогичного.

- `QCBOR_ERR_DUPLICATE_LABEL` --- Одна из искомых меток дублируется во входных данных CBOR.

- `QCBOR_ERR_HIT_END` ---  и другие ошибки корректности согласно QCBORDecode_IsNotWellFormedError().

- `QCBOR_ERR_UNEXPECTED_TYPE` --- . type найденного элемента не соответствует ожидаемому `uDataType.`

- `QCBOR_ERR_ARRAY_NESTING_TOO_DEEP` ---  и другие ошибки ограничения реализации QCBOR.

Поскольку просматривается вся карта, эти ошибки могут возникать в несвязанных элементах, а не только в тех, которые ищутся.

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

sa: QCBORDecode_GetItemInMapN(), QCBORDecode_GetItemInMapSZ()  и QCBORDecode_GetItemsInMapWithCallback().

</details>

**Реализация C:** [qcbor_decode.c:3986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3986)

Источник: [qcbor_decode.c:3982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3982) · [qcbor_spiffy_decode.h:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1013) · [LMX adapter: document.lm2:10347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10347) · [qcbor_spiffy_decode.h:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1072) · [LMX adapter: document.lm2:10347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10347)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_3b10f3f342b58df9"></a>
## `QCBORDecode_GetItemsInMapWithCallback`

Получите сразу группу помеченных элементов с карты с помощью callback.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `pItemList` | `@QCBORItem` | [in,out] При вводе элементы для поиска. На выходе возвращаются *d элементы. |
| `pCallbackCtx` | `@` | [in,out] pointer на контекстную structure для |
| `pfCB` | `QCBORItemCallback` | [in] pointer на function type |

```c
void QCBORDecode_GetItemsInMapWithCallback ( QCBORDecodeContext * pCtx , QCBORItem * pItemList , void * pCallbackCtx , QCBORItemCallback pfCB )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetItemsInMapWithCallback`](../document.lm2#L10477):**

```lm2
document.binary\qcbor\QCBORDecode_GetItemsInMapWithCallback(input_pCtx input_pItemList input_pCallbackCtx input_pfCB)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBORItemCallback QCBORItemCallback, который вызывается для несовпадающих элементов.

Это ищет карту типа QCBORDecode_GetItemsInMap(), но вызывает callback для несовпадающих элементов, а не игнорирует их. Если @c pItemList пуст, callback будет вызываться для каждого элемента на карте.

Как и QCBORDecode_GetItemsInMap(), он находит и выполняет callback только для элементов на верхнем уровне введенной карты. Элементы во вложенных картах и ​​array пропускаются и не являются кандидатами на сопоставление или callback.

См. QCBORItemCallback() для обработки ошибок.

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

</details>

**Реализация C:** [qcbor_decode.c:3996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3996)

Источник: [qcbor_decode.c:3992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3992) · [qcbor_spiffy_decode.h:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1094) · [LMX adapter: document.lm2:10466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10466) · [qcbor_spiffy_decode.h:1119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1119) · [LMX adapter: document.lm2:10466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10466)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_4b045a9ddc743e7a"></a>
## `QCBORDecode_GetMIMEMessage`

Декодируйте следующий элемент как сообщение MIME.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uTagRequirement` | `uint8_t` | [in] Один из `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pMessage` | `@UsefulBufC` | [out] Декодированное регулярное выражение. |
| `pbIsTag257` | `@native_bool` | [out] `true` если тег был 257. Может быть `NULL.`  При этом декодируются стандартные теги CBOR MIME  и двоичные теги MIME, integer номера тегов 36 или 257 или закодированный CBOR, который не является тегом, то есть сообщение MIME, закодированное в текстовой или двоичной string.  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".  См. `Tag`-Usage для обсуждения требований к тегам.  Само сообщение MIME не анализируется.  Это декодирует оба тега 36 и 257. Если это тег 257, pbIsTag257 is |

```c
static void QCBORDecode_GetMIMEMessage ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pMessage , bool * pbIsTag257 )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetMIMEMessage`](../document.lm2#L11021):**

```lm2
document.binary\qcbor\QCBORDecode_GetMIMEMessage(input_pCtx input_uTagRequirement input_pMessage input_pbIsTag257)
```

<details>
<summary>Подробности из документации библиотеки</summary>

правда. Разница между ними заключается в том, что тег 36 — это utf8, а тег 257 — это байтовая строка, которая может содержать двоичные файлы. MIME. QCBOR
 обрабатывает их точно так же. Возможно, разницу можно игнорировать.  NULL может быть передан без возврата значения.

См. также `CBOR_TAG_MIME`, `CBOR_TAG_BINARY_MIME`,
QCBOREncode_AddTMIMEData(), `QCBOR_TYPE_MIME`  и QCBOR_TYPE_BINARY_MIME.

Это не переводит окончания строк. См. QCBOREncode_AddText() для обсуждения окончания строк в CBOR.

</details>

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2960) · [LMX adapter: document.lm2:11006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11006)

Источник: [qcbor_spiffy_decode.h:1861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1861) · [LMX adapter: document.lm2:11006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11006) · [qcbor_spiffy_decode.h:1893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1893) · [LMX adapter: document.lm2:11006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11006)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_ea5e1eb3196af387"></a>
## `QCBORDecode_GetMIMEMessageInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pMessage` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |
| `pbIsTag257` | `@native_bool` | Принимает признак использования тега CBOR 257 для MIME-сообщения вместо тега текстового MIME. † |

```c
static void QCBORDecode_GetMIMEMessageInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC * pMessage , bool * pbIsTag257 )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetMIMEMessageInMapN`](../document.lm2#L10216):**

```lm2
document.binary\qcbor\QCBORDecode_GetMIMEMessageInMapN(input_pCtx input_nLabel input_uTagRequirement input_pMessage input_pbIsTag257)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2984) · [LMX adapter: document.lm2:10204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10204)

Источник: [qcbor_spiffy_decode.h:1899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1899) · [LMX adapter: document.lm2:10204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10204)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_89e0775921dbb7e4"></a>
## `QCBORDecode_GetMIMEMessageInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pMessage` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |
| `pbIsTag257` | `@native_bool` | Принимает признак использования тега CBOR 257 для MIME-сообщения вместо тега текстового MIME. † |

```c
static void QCBORDecode_GetMIMEMessageInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pMessage , bool * pbIsTag257 )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetMIMEMessageInMapSZ`](../document.lm2#L9665):**

```lm2
document.binary\qcbor\QCBORDecode_GetMIMEMessageInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pMessage input_pbIsTag257)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:3002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-3002) · [LMX adapter: document.lm2:9653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9653)

Источник: [qcbor_spiffy_decode.h:1907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1907) · [LMX adapter: document.lm2:9653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9653)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_3033a66d80253bbf"></a>
## `QCBORDecode_GetMap`

Получите byte, составляющие карту.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `pItem` | `@QCBORItem` | [out] Место возврата товара. |
| `pEncodedCBOR` | `@UsefulBufC` | [out] Место для возврата pointer и длины карты.  Следующим предметом для декодирования должна быть карта.  Будут возвращены закодированные byte карты. Они могут быть декодированы другим instance декодера. |

```c
static void QCBORDecode_GetMap ( QCBORDecodeContext * pCtx , QCBORItem * pItem , UsefulBufC * pEncodedCBOR )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetMap`](../document.lm2#L10461):**

```lm2
document.binary\qcbor\QCBORDecode_GetMap(input_pCtx input_pItem input_pEncodedCBOR)
```

<details>
<summary>Подробности из документации библиотеки</summary>

pItem будет содержать метку и теги array. Он заполняется так же, как если бы к элементу карты был вызван QCBORDecode_GetNext(). В частности, счетчик карт будет заполнен для карт определенной длины и установлен на `UINT16_MAX` для карт неопределенной длины.

Это работает как с картами определенной, так и с неопределенной длиной (если декодирование карты неопределенной длины не отключено).

Возвращаемый pointer указывает на элемент данных, который открывает карту. Длина в byte включает его и все элементы данных-member. Если карта встречается на другой карте и, следовательно, имеет метку, метка не включается в возвращаемые данные.

Если карте предшествуют теги, эти закодированные теги включаются в возвращаемый закодированный CBOR.

QCBORDecode_GetMap() поглощает весь array и оставляет курсор обхода на элементе после карты.
QCBORDecode_GetMapFromMapN() и QCBORDecode_GetMapFromMapSZ() не влияют на курсор перемещения.

Это проходит по всей карте и каждому подчиненному array или карте в ней. Это необходимо для определения длины карты. Курсор обхода остается на первом элементе после карты.

Это не удастся, если какой-либо элемент на карте сформирован неправильно.

При этом используется несколько сотен byte stack, больше, чем у большинства method.

См. также QCBORDecode_EnterMap().

</details>

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2338) · [LMX adapter: document.lm2:10441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10441)

Источник: [qcbor_spiffy_decode.h:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-881) · [LMX adapter: document.lm2:10441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10441) · [qcbor_spiffy_decode.h:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-925) · [LMX adapter: document.lm2:10441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10441)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_fd9c983236d57170"></a>
## `QCBORDecode_GetMapFromMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `pItem` | `@QCBORItem` | Декодированный элемент CBOR с типом, меткой и значением. † |
| `pEncodedCBOR` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBORDecode_GetMapFromMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , QCBORItem * pItem , UsefulBufC * pEncodedCBOR )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetMapFromMapN`](../document.lm2#L9818):**

```lm2
document.binary\qcbor\QCBORDecode_GetMapFromMapN(input_pCtx input_nLabel input_pItem input_pEncodedCBOR)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2347) · [LMX adapter: document.lm2:9800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9800)

Источник: [qcbor_spiffy_decode.h:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-930) · [LMX adapter: document.lm2:9800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9800)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_d5e71383d045ac66"></a>
## `QCBORDecode_GetMapFromMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `pItem` | `@QCBORItem` | Декодированный элемент CBOR с типом, меткой и значением. † |
| `pEncodedCBOR` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBORDecode_GetMapFromMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , QCBORItem * pItem , UsefulBufC * pEncodedCBOR )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetMapFromMapSZ`](../document.lm2#L9274):**

```lm2
document.binary\qcbor\QCBORDecode_GetMapFromMapSZ(input_pCtx input_szLabel input_pItem input_pEncodedCBOR)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2363) · [LMX adapter: document.lm2:9256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9256)

Источник: [qcbor_spiffy_decode.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-936) · [LMX adapter: document.lm2:9256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9256)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_b0a224d1ec3e7b28"></a>
## `QCBORDecode_GetNext`

Обход предварительного заказа, например QCBORDecode_VGetNext(), без использования состояния внутренней ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодера. |
| `pDecodedItem` | `@QCBORItem` | [out] Декодированный элемент CBOR. |

**Тип результата LMX:** `QCBORError`.

```c
QCBORError QCBORDecode_GetNext ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem )
```

**Результат:** См. таблицу ошибок декодирования, установленных QCBORDecode_VGetNext().

Это то же самое, что и QCBORDecode_VGetNext(), за исключением того, что он не устанавливает внутреннюю ошибку декодирования и пытается выполнить декодирование, даже если декодер находится в состоянии ошибки.

**Форма вызова [`QCBORDecode_GetNext`](../document.lm2#L10304):**

```lm2
document.binary\qcbor\QCBORDecode_GetNext(input_pCtx input_pDecodedItem)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

</details>

**Реализация C:** [qcbor_decode.c:2705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2705)

Источник: [qcbor_decode.c:2701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2701) · [qcbor_decode.h:982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-982) · [LMX adapter: document.lm2:10293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10293) · [qcbor_decode.h:996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-996) · [LMX adapter: document.lm2:10293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10293)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_cb8e2c52bfe288b2"></a>
## `QCBORDecode_GetNextWithTags`

Устарело — получает следующий элемент, включая полный список тегов для элемента.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодера. |
| `pDecodedItem` | `@QCBORItem` | [out] Содержит только что декодированный элемент CBOR. |
| `pTagList` | `@QCBORTagListOut` | [in,out] Входной array для размещения тегов; при выводе тегов этого элемента. См. |

**Тип результата LMX:** `QCBORError`.

```c
QCBORError QCBORDecode_GetNextWithTags ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem , QCBORTagListOut * pTagList )
```

**Результат:** См. return value для QCBORDecode_GetNext().

QCBOR_ERR_TOO_MANY_TAGS  . Размер `pTagList` слишком мал.

Это сохранено для обратной совместимости. Его заменяет QCBORDecode_GetNthTag(), который также возвращает все декодированные теги.

Это не имеет обратной совместимости по двум причинам. Во-первых, он ограничен элементами `QCBOR_MAX_TAGS_PER_ITEM`, тогда как раньше он был неограничен. Во-вторых, он не будет включать теги, которые QCBOR декодирует внутренне.

Это работает так же, как QCBORDecode_GetNext(), за исключением того, что он также возвращает список тегов для элемента данных в `pTagList.`.

Возвращенный здесь нулевой тег является самым дальним от элемента данных. Это противоположно порядку для QCBORDecode_GetNthTag().

CBOR : у него нет верхней границы или ограничения на количество тегов, которые могут быть связаны с элементом данных, но на практике количество тегов в элементе обычно будет небольшим. Это вернет @ref QCBOR_ERR_TOO_MANY_TAGS, если array в `pTagList` слишком мал, чтобы вместить все теги элемента.

**Форма вызова [`QCBORDecode_GetNextWithTags`](../document.lm2#L10436):**

```lm2
document.binary\qcbor\QCBORDecode_GetNextWithTags(input_pCtx input_pDecodedItem input_pTagList)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBORTagListOut.

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

</details>

**Реализация C:** [qcbor_decode.c:2783](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2783)

Источник: [qcbor_decode.c:2779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2779) · [qcbor_decode.h:1587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1587) · [LMX adapter: document.lm2:10416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10416) · [qcbor_decode.h:1622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1622) · [LMX adapter: document.lm2:10416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10416)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_d5ae757195ca7bc1"></a>
## `QCBORDecode_GetNthTag`

Возвращает номера тегов для элемента.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодера. |
| `pItem` | `const: @QCBORItem` | [in] Элемент CBOR, для которого требуется получить тег. |
| `uIndex` | `uint32_t` | [in] index тега, который требуется получить. |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t QCBORDecode_GetNthTag ( QCBORDecodeContext * pCtx , const QCBORItem * pItem , uint32_t uIndex )
```

**Результат:** N-й номер тега или CBOR_TAG_INVALID64.

Когда QCBOR декодирует элемент, являющийся тегом, он полностью декодирует теги, на которые способен. Теги, которые он не может обработать, помещаются в список в QCBORItem.

Гнездо тегов. Здесь тег с index 0 содержит элемент данных. Тег с index 1 имеет тег с index 0 и т. д.

Глубокая вложенность тегов встречается редко, поэтому эта реализация накладывает ограничение на

**Форма вызова [`QCBORDecode_GetNthTag`](../document.lm2#L10523):**

```lm2
document.binary\qcbor\QCBORDecode_GetNthTag(input_pCtx input_pItem input_uIndex)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_MAX_TAGS_PER_ITEM при вложении и возвращает @ref QCBOR_ERR_TOO_MANY_TAGS, если их больше. Это ограничение данной реализации, а не CBOR. (Чтобы иметь возможность обрабатывать более глубокую вложенность, константу можно увеличить и перекомпилировать библиотеку. Она будет использовать больше memory).

См. также `CBORTags`, `Tag`-Usage и `Tags`-Обзор.

Чтобы уменьшить объем memory, используемой QCBORItem, номера тегов, превышающие UINT16_MAX, отображаются, поэтому к номерам тегов в `uTags` следует обращаться с помощью этой function, а не напрямую.

Это возвращает `CBOR_TAG_INVALID64`, если при получении элемента произошла какая-либо ошибка. Это также возвращается, если у элемента нет тегов или нет тега по адресу `uIndex.`.

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

</details>

**Реализация C:** [qcbor_decode.c:2902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2902)

Источник: [qcbor_decode.c:2898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2898) · [qcbor_decode.h:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1129) · [LMX adapter: document.lm2:10509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10509) · [qcbor_decode.h:1163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1163) · [LMX adapter: document.lm2:10509](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10509)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_cc95a573f602c605"></a>
## `QCBORDecode_GetNthTagOfLast`

Возвращает номера тегов для последнего декодированного элемента.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `const: @QCBORDecodeContext` | [in] context декодера. |
| `uIndex` | `uint32_t` | [in] index тега, который требуется получить. |

**Тип результата LMX:** `uint64_t`.

```c
uint64_t QCBORDecode_GetNthTagOfLast ( const QCBORDecodeContext * pCtx , uint32_t uIndex )
```

**Результат:** N-й номер тега или CBOR_TAG_INVALID64.

Это возвращает теги последнего декодированного элемента.  См. QCBORDecode_GetNthTag(). Это особенно полезно для изящных function декодирования, которые не возвращают `QCBORItem`.

Это не работает для QCBORDecode_GetNext(),
QCBORDecode_PeekNext(), QCBORDecode_VPeekNext()  или QCBORDecode_VGetNextConsume(), но все они возвращают

**Форма вызова [`QCBORDecode_GetNthTagOfLast`](../document.lm2#L13870):**

```lm2
document.binary\qcbor\QCBORDecode_GetNthTagOfLast(input_pCtx input_uIndex)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBORItem, поэтому в этом нет необходимости.

Если установлена ​​ошибка декодирования, возвращается CBOR_TAG_INVALID64.

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

</details>

**Реализация C:** [qcbor_decode.c:2929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2929)

Источник: [qcbor_decode.c:2925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2925) · [qcbor_decode.h:1166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1166) · [LMX adapter: document.lm2:13858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13858) · [qcbor_decode.h:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1186) · [LMX adapter: document.lm2:13858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13858)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_db2cb44ee7e57ee0"></a>
## `QCBORDecode_GetNull`

Декодируйте следующий элемент как нуль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования.  Элемент CBOR для декодирования должен быть простым значением CBOR (type CBOR 7). |

```c
static void QCBORDecode_GetNull ( QCBORDecodeContext * pCtx )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetNull`](../document.lm2#L13999):**

```lm2
document.binary\qcbor\QCBORDecode_GetNull(input_pCtx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

ноль. Причина вызова — проверить, возвращается ли ошибка или нет, указывая, является ли элемент нулевым CBOR. Если это не так, то выставляется ошибка `QCBOR_ERR_UNEXPECTED_TYPE`.

</details>

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2617) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13965)

Источник: [qcbor_spiffy_decode.h:1154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1154) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13965) · [qcbor_spiffy_decode.h:1165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1165) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13965)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_695e6a75d6ff24cd"></a>
## `QCBORDecode_GetNullInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBORDecode_GetNullInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetNullInMapN`](../document.lm2#L9761):**

```lm2
document.binary\qcbor\QCBORDecode_GetNullInMapN(input_pCtx input_nLabel)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2628) · [LMX adapter: document.lm2:9748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9748)

Источник: [qcbor_spiffy_decode.h:1168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1168) · [LMX adapter: document.lm2:9748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9748)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_f5bd69e163543174"></a>
## `QCBORDecode_GetNullInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBORDecode_GetNullInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetNullInMapSZ`](../document.lm2#L9217):**

```lm2
document.binary\qcbor\QCBORDecode_GetNullInMapSZ(input_pCtx input_szLabel)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2636) · [LMX adapter: document.lm2:9204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9204)

Источник: [qcbor_spiffy_decode.h:1172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1172) · [LMX adapter: document.lm2:9204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9204)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_9032818cd0eabe55"></a>
## `QCBORDecode_GetRegex`

Декодируйте следующий элемент как регулярное выражение.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uTagRequirement` | `uint8_t` | [in] Один из `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pRegex` | `@UsefulBufC` | [out] Декодированное регулярное выражение.  Это декодирует стандартный тег регулярного выражения CBOR, integer номер тега 35 или закодированный CBOR, который не является тегом, то есть регулярное выражение, совместимое с PERL, закодированное в текстовой string.  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".  См. `Tag`-Usage для обсуждения требований к тегам.  См. также `CBOR_TAG_REGEX`, QCBOREncode_AddTRegex() and. |

```c
static void QCBORDecode_GetRegex ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pRegex )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetRegex`](../document.lm2#L10969):**

```lm2
document.binary\qcbor\QCBORDecode_GetRegex(input_pCtx input_uTagRequirement input_pRegex)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_TYPE_REGEX.

</details>

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2912) · [LMX adapter: document.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10957)

Источник: [qcbor_spiffy_decode.h:1825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1825) · [LMX adapter: document.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10957) · [qcbor_spiffy_decode.h:1844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1844) · [LMX adapter: document.lm2:10957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10957)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_c7bc51f1783517d2"></a>
## `QCBORDecode_GetRegexInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pRegex` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBORDecode_GetRegexInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC * pRegex )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetRegexInMapN`](../document.lm2#L10171):**

```lm2
document.binary\qcbor\QCBORDecode_GetRegexInMapN(input_pCtx input_nLabel input_uTagRequirement input_pRegex)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2927) · [LMX adapter: document.lm2:10161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10161)

Источник: [qcbor_spiffy_decode.h:1849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1849) · [LMX adapter: document.lm2:10161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10161)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_a140aa3aab0ab591"></a>
## `QCBORDecode_GetRegexInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pRegex` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBORDecode_GetRegexInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pRegex )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetRegexInMapSZ`](../document.lm2#L9620):**

```lm2
document.binary\qcbor\QCBORDecode_GetRegexInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pRegex)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2943) · [LMX adapter: document.lm2:9610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9610)

Источник: [qcbor_spiffy_decode.h:1855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1855) · [LMX adapter: document.lm2:9610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9610)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_9fda14ebdc9eacf6"></a>
## `QCBORDecode_GetSimple`

Декодируйте следующий элемент как простое значение CBOR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `puSimpleValue` | `@uint8_t` | [out] Возвращается простое значение.  Целью этого является получение простого значения CBOR, отличного от boolean, NULL или "undefined", но это работает со всеми простыми значениями. См. QCBOREncode_AddSimple() для получения более подробной информации о простых значениях в целом.  См. QCBORDecode_GetBool(), QCBORDecode_GetNull(), QCBORDecode_GetUndefined()  для получения информации о предпочтительном способе получения этих простых значений. |

```c
void QCBORDecode_GetSimple ( QCBORDecodeContext * pCtx , uint8_t * puSimpleValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetSimple`](../document.lm2#L10648):**

```lm2
document.binary\qcbor\QCBORDecode_GetSimple(input_pCtx input_puSimpleValue)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

</details>

**Реализация C:** [qcbor_decode.c:4657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4657)

Источник: [qcbor_decode.c:4653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4653) · [qcbor_spiffy_decode.h:1199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1199) · [LMX adapter: document.lm2:10638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10638) · [qcbor_spiffy_decode.h:1215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1215) · [LMX adapter: document.lm2:10638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10638)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_04e2d4372bf0581d"></a>
## `QCBORDecode_GetSimpleInMapN`

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `puSimpleValue` | `@uint8_t` | Принимает код простого значения CBOR. † |

```c
void QCBORDecode_GetSimpleInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t * puSimpleValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetSimpleInMapN`](../document.lm2#L9911):**

```lm2
document.binary\qcbor\QCBORDecode_GetSimpleInMapN(input_pCtx input_nLabel input_puSimpleValue)
```

**Реализация C:** [qcbor_decode.c:4668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4668)

Источник: [qcbor_decode.c:4664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4664) · [qcbor_spiffy_decode.h:1218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1218) · [LMX adapter: document.lm2:9902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9902) · [qcbor_decode.c:4664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4664)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_7b6bcef90ca90c5c"></a>
## `QCBORDecode_GetSimpleInMapSZ`

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `puSimpleValue` | `@uint8_t` | Принимает код простого значения CBOR. † |

```c
void QCBORDecode_GetSimpleInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t * puSimpleValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetSimpleInMapSZ`](../document.lm2#L9368):**

```lm2
document.binary\qcbor\QCBORDecode_GetSimpleInMapSZ(input_pCtx input_szLabel input_puSimpleValue)
```

**Реализация C:** [qcbor_decode.c:4681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4681)

Источник: [qcbor_decode.c:4677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4677) · [qcbor_spiffy_decode.h:1223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1223) · [LMX adapter: document.lm2:9359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9359) · [qcbor_decode.c:4677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4677)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_c752c68d97cb1a7c"></a>
## `QCBORDecode_GetTextString`

Декодируйте следующий элемент как текстовую string.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `pText` | `@UsefulBufC` | [out] Декодированная string byte.  Элемент CBOR для декодирования должен представлять собой текстовую string CBOR type 3.  См. `Decode`-Ошибки-Обзор "Decode Errors Overview". Если декодируемый элемент CBOR не является текстовой string, |

```c
static void QCBORDecode_GetTextString ( QCBORDecodeContext * pCtx , UsefulBufC * pText )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetTextString`](../document.lm2#L10504):**

```lm2
document.binary\qcbor\QCBORDecode_GetTextString(input_pCtx input_pText)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Установлена ошибка QCBOR_ERR_UNEXPECTED_TYPE.

Это не переводит окончания строк. См. QCBOREncode_AddText() для обсуждения окончания строк в CBOR.

</details>

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2571) · [LMX adapter: document.lm2:10495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10495)

Источник: [qcbor_spiffy_decode.h:488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-488) · [LMX adapter: document.lm2:10495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10495) · [qcbor_spiffy_decode.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-504) · [LMX adapter: document.lm2:10495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10495)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_b6d5d2cfd99dec7a"></a>
## `QCBORDecode_GetTextStringInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `pText` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBORDecode_GetTextStringInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , UsefulBufC * pText )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetTextStringInMapN`](../document.lm2#L9843):**

```lm2
document.binary\qcbor\QCBORDecode_GetTextStringInMapN(input_pCtx input_nLabel input_pText)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2585) · [LMX adapter: document.lm2:9835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9835)

Источник: [qcbor_spiffy_decode.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-508) · [LMX adapter: document.lm2:9835](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9835)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_2560018ff2cb1db7"></a>
## `QCBORDecode_GetTextStringInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `pText` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBORDecode_GetTextStringInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , UsefulBufC * pText )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetTextStringInMapSZ`](../document.lm2#L9299):**

```lm2
document.binary\qcbor\QCBORDecode_GetTextStringInMapSZ(input_pCtx input_szLabel input_pText)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2602) · [LMX adapter: document.lm2:9291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9291)

Источник: [qcbor_spiffy_decode.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-513) · [LMX adapter: document.lm2:9291](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9291)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_51538dae0c49d0db"></a>
## `QCBORDecode_GetUInt64`

Декодируйте следующий элемент в unsigned integer 64.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `puValue` | `@uint64_t` | [out] Возвращенное 64-битное integer без знака.  Это то же самое, что QCBORDecode_GetInt64(), но возвращает integer без знака и, следовательно, может декодировать только положительные integer CBOR. |

```c
static void QCBORDecode_GetUInt64 ( QCBORDecodeContext * pCtx , uint64_t * puValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetUInt64`](../document.lm2#L10633):**

```lm2
document.binary\qcbor\QCBORDecode_GetUInt64(input_pCtx input_puValue)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ERR_NUMBER_SIGN_CONVERSION устанавливается, если входное значение представляет собой отрицательное integer.

См. `Decode`-Ошибки-Обзор "Decode Errors Overview".

См. также QCBORDecode_GetUInt64Convert() и QCBORDecode_GetUInt64ConvertAll().

</details>

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2222) · [LMX adapter: document.lm2:10625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10625)

Источник: [qcbor_spiffy_decode.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-355) · [LMX adapter: document.lm2:10625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10625) · [qcbor_spiffy_decode.h:371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-371) · [LMX adapter: document.lm2:10625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10625)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_801c46144f508163"></a>
## `QCBORDecode_GetUInt64Convert`

Декодируйте следующий элемент как unsigned 64-битное integer с помощью базовых преобразований.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uConvertTypes` | `uint32_t` | [in] Параметры integer преобразования. |
| `puValue` | `@uint64_t` | [out] Возвращенное 64-битное integer без знака.  Это то же самое, что и QCBORDecode_GetInt64Convert(), но возвращает integer без знака и, таким образом, устанавливает `QCBOR_ERR_NUMBER_SIGN_CONVERSION`, если декодируемое значение отрицательно.  Если использование HW с плавающей запятой отключено, будет установлено |

```c
static void QCBORDecode_GetUInt64Convert ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , uint64_t * puValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetUInt64Convert`](../document.lm2#L10747):**

```lm2
document.binary\qcbor\QCBORDecode_GetUInt64Convert(input_pCtx input_uConvertTypes input_puValue)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ERR_HW_FLOAT_DISABLED, если встречается число single precision. Если поддержка половинной точности отключена, при обнаружении числа половинной точности будет установлен QCBOR_ERR_HALF_PRECISION_DISABLED.

Если использование чисел с плавающей запятой отключено, при обнаружении значения с плавающей запятой будет установлен QCBOR_ERR_ALL_FLOAT_DISABLED.

См. также QCBORDecode_GetUInt64Convert() и QCBORDecode_GetUInt64ConvertAll().

</details>

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2185) · [LMX adapter: document.lm2:10735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10735)

Источник: [qcbor_spiffy_decode.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-385) · [LMX adapter: document.lm2:10735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10735) · [qcbor_spiffy_decode.h:410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-410) · [LMX adapter: document.lm2:10735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10735)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_ec2820adcacffe4e"></a>
## `QCBORDecode_GetUInt64ConvertAll`

Декодировать следующий элемент в unsigned 64-битное integer с преобразованиями.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uConvertTypes` | `uint32_t` | [in] Параметры integer преобразования. |
| `puValue` | `@uint64_t` | [out] Возвращенное 64-битное integer без знака.  Это то же самое, что и QCBORDecode_GetInt64ConvertAll(), но возвращает integer без знака и, таким образом, устанавливает `QCBOR_ERR_NUMBER_SIGN_CONVERSION`, если декодируемое значение отрицательно.  См. также QCBORDecode_GetUInt64() и QCBORDecode_GetUInt64Convert(). |

```c
void QCBORDecode_GetUInt64ConvertAll ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , uint64_t * puValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetUInt64ConvertAll`](../document.lm2#L10758):**

```lm2
document.binary\qcbor\QCBORDecode_GetUInt64ConvertAll(input_pCtx input_uConvertTypes input_puValue)
```

**Реализация C:** [qcbor_decode.c:6195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6195)

Источник: [qcbor_spiffy_decode.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-427) · [LMX adapter: document.lm2:10735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10735) · [qcbor_spiffy_decode.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-441) · [LMX adapter: document.lm2:10735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10735)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_310a2dfb181804d0"></a>
## `QCBORDecode_GetUInt64ConvertAllInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uConvertTypes` | `uint32_t` | Флаги разрешённых преобразований числовых типов. † |
| `puValue` | `@uint64_t` | Принимает декодированное беззнаковое целое после преобразования, запрошенного этой операцией декодера. † |

```c
void QCBORDecode_GetUInt64ConvertAllInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint32_t uConvertTypes , uint64_t * puValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetUInt64ConvertAllInMapN`](../document.lm2#L10012):**

```lm2
document.binary\qcbor\QCBORDecode_GetUInt64ConvertAllInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue)
```

**Реализация C:** [qcbor_decode.c:6223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6223)

Источник: [qcbor_spiffy_decode.h:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-446) · [LMX adapter: document.lm2:10001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10001)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_9ad6ff6216da4f4d"></a>
## `QCBORDecode_GetUInt64ConvertAllInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uConvertTypes` | `uint32_t` | Флаги разрешённых преобразований числовых типов. † |
| `puValue` | `@uint64_t` | Принимает декодированное беззнаковое целое после преобразования, запрошенного этой операцией декодера. † |

```c
void QCBORDecode_GetUInt64ConvertAllInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , uint64_t * puValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetUInt64ConvertAllInMapSZ`](../document.lm2#L9469):**

```lm2
document.binary\qcbor\QCBORDecode_GetUInt64ConvertAllInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue)
```

**Реализация C:** [qcbor_decode.c:6256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6256)

Источник: [qcbor_spiffy_decode.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-452) · [LMX adapter: document.lm2:9458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9458)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_8ca8f441ec027697"></a>
## `QCBORDecode_GetUInt64ConvertInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uConvertTypes` | `uint32_t` | Флаги разрешённых преобразований числовых типов. † |
| `puValue` | `@uint64_t` | Принимает декодированное беззнаковое целое после преобразования, запрошенного этой операцией декодера. † |

```c
static void QCBORDecode_GetUInt64ConvertInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint32_t uConvertTypes , uint64_t * puValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetUInt64ConvertInMapN`](../document.lm2#L10021):**

```lm2
document.binary\qcbor\QCBORDecode_GetUInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2194) · [LMX adapter: document.lm2:10001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10001)

Источник: [qcbor_spiffy_decode.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-415) · [LMX adapter: document.lm2:10001](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10001)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_da46b3f11f7aa5ed"></a>
## `QCBORDecode_GetUInt64ConvertInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uConvertTypes` | `uint32_t` | Флаги разрешённых преобразований числовых типов. † |
| `puValue` | `@uint64_t` | Принимает декодированное беззнаковое целое после преобразования, запрошенного этой операцией декодера. † |

```c
static void QCBORDecode_GetUInt64ConvertInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , uint64_t * puValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetUInt64ConvertInMapSZ`](../document.lm2#L9478):**

```lm2
document.binary\qcbor\QCBORDecode_GetUInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2208) · [LMX adapter: document.lm2:9458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9458)

Источник: [qcbor_spiffy_decode.h:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-421) · [LMX adapter: document.lm2:9458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9458)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_2fb9c759a0a3e8e9"></a>
## `QCBORDecode_GetUInt64InMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `puValue` | `@uint64_t` | Принимает декодированное беззнаковое целое после преобразования, запрошенного этой операцией декодера. † |

```c
static void QCBORDecode_GetUInt64InMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint64_t * puValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetUInt64InMapN`](../document.lm2#L9897):**

```lm2
document.binary\qcbor\QCBORDecode_GetUInt64InMapN(input_pCtx input_nLabel input_puValue)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2228) · [LMX adapter: document.lm2:9888](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9888)

Источник: [qcbor_spiffy_decode.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-375) · [LMX adapter: document.lm2:9888](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9888)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_563fe7284d056dfe"></a>
## `QCBORDecode_GetUInt64InMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `puValue` | `@uint64_t` | Принимает декодированное беззнаковое целое после преобразования, запрошенного этой операцией декодера. † |

```c
static void QCBORDecode_GetUInt64InMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint64_t * puValue )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetUInt64InMapSZ`](../document.lm2#L9354):**

```lm2
document.binary\qcbor\QCBORDecode_GetUInt64InMapSZ(input_pCtx input_szLabel input_puValue)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2239) · [LMX adapter: document.lm2:9345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9345)

Источник: [qcbor_spiffy_decode.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-380) · [LMX adapter: document.lm2:9345](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9345)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_c29ae75e9a8d8d5a"></a>
## `QCBORDecode_GetURI`

Раскодируйте следующий элемент как URI.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uTagRequirement` | `uint8_t` | [in] Один из `QCBOR_TAG_REQUIREMENT_XXX.` |
| `pURI` | `@UsefulBufC` | [out] Раскодированный URI.  Это декодирует стандартный тег CBOR URI tag, integer номер тега 32 или закодированный CBOR, который не является тегом, то есть URI, закодированный в текстовой string.  См. `Decode`-Ошибки-Обзор "Decode Errors Overview".  См. `Tag`-Usage для обсуждения требований к тегам.  См. также `CBOR_TAG_URI`, QCBOREncode_AddTURI() and. |

```c
static void QCBORDecode_GetURI ( QCBORDecodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC * pURI )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetURI`](../document.lm2#L10985):**

```lm2
document.binary\qcbor\QCBORDecode_GetURI(input_pCtx input_uTagRequirement input_pURI)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_TYPE_URI.

</details>

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2769) · [LMX adapter: document.lm2:10973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10973)

Источник: [qcbor_spiffy_decode.h:1715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1715) · [LMX adapter: document.lm2:10973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10973) · [qcbor_spiffy_decode.h:1734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1734) · [LMX adapter: document.lm2:10973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10973)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_6ccdaf0d4de17daa"></a>
## `QCBORDecode_GetURIInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pURI` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBORDecode_GetURIInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC * pURI )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetURIInMapN`](../document.lm2#L10185):**

```lm2
document.binary\qcbor\QCBORDecode_GetURIInMapN(input_pCtx input_nLabel input_uTagRequirement input_pURI)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2784) · [LMX adapter: document.lm2:10175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10175)

Источник: [qcbor_spiffy_decode.h:1739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1739) · [LMX adapter: document.lm2:10175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10175)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_fb62d6ebba42dfff"></a>
## `QCBORDecode_GetURIInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pURI` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBORDecode_GetURIInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC * pURI )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetURIInMapSZ`](../document.lm2#L9634):**

```lm2
document.binary\qcbor\QCBORDecode_GetURIInMapSZ(input_pCtx input_szLabel input_uTagRequirement input_pURI)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2800) · [LMX adapter: document.lm2:9624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9624)

Источник: [qcbor_spiffy_decode.h:1745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1745) · [LMX adapter: document.lm2:9624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9624)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_7d2eb9efd5c3f890"></a>
## `QCBORDecode_GetUndefined`

Декодируйте следующий элемент как CBOR "undefined" item.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования.  Элемент CBOR для декодирования должен быть простым значением CBOR (type CBOR 7). |

```c
static void QCBORDecode_GetUndefined ( QCBORDecodeContext * pCtx )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetUndefined`](../document.lm2#L14006):**

```lm2
document.binary\qcbor\QCBORDecode_GetUndefined(input_pCtx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

неопределенный. Причиной этого вызова является проверка того, возвращается ли ошибка или нет, указывающая, является ли элемент неопределенным элементом CBOR. Если это не так, то выставляется ошибка `QCBOR_ERR_UNEXPECTED_TYPE`.

</details>

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2644) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13965)

Источник: [qcbor_spiffy_decode.h:1176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1176) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13965) · [qcbor_spiffy_decode.h:1188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1188) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13965)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_90bbd4741ef9d6a1"></a>
## `QCBORDecode_GetUndefinedInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBORDecode_GetUndefinedInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetUndefinedInMapN`](../document.lm2#L9767):**

```lm2
document.binary\qcbor\QCBORDecode_GetUndefinedInMapN(input_pCtx input_nLabel)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2655) · [LMX adapter: document.lm2:9748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9748)

Источник: [qcbor_spiffy_decode.h:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1191) · [LMX adapter: document.lm2:9748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9748)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_26f242b70a10b3c6"></a>
## `QCBORDecode_GetUndefinedInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBORDecode_GetUndefinedInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_GetUndefinedInMapSZ`](../document.lm2#L9223):**

```lm2
document.binary\qcbor\QCBORDecode_GetUndefinedInMapSZ(input_pCtx input_szLabel)
```

**Реализация в заголовке:** [qcbor_spiffy_decode.h:2663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2663) · [LMX adapter: document.lm2:9204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9204)

Источник: [qcbor_spiffy_decode.h:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-1195) · [LMX adapter: document.lm2:9204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9204)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_65483e9b2ce7864a"></a>
## `QCBORDecode_Init`

Инициализируйте context декодера CBOR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context для инициализации. |
| `EncodedCBOR` | `UsefulBufC` | [in] buffer с byte, закодированными CBOR, которые необходимо декодировать. |
| `nMode` | `QCBORDecodeMode` | [in] См. ниже и `QCBORDecodeMode`.  Инициализировать context для предварительного обхода закодированного дерева CBOR.  Большую часть декодирования CBOR можно завершить, вызвав эту function для запуска и QCBORDecode_GetNext() в цикле.  Если необходимо декодировать строки неопределенной длины, необходимо вызвать QCBORDecode_SetMemPool() или QCBORDecode_SetUpAllocator() для настройки allocator строк.  Поддерживаются три режима декодирования.  В обычном режиме @ref QCBOR_DECODE_MODE_NORMAL карты декодируются, а в качестве меток карты принимаются строки и integer. Если метка отличается от этих, QCBORDecode_GetNext() возвращает ошибку `QCBOR_ERR_MAP_LABEL_TYPE`.  В режиме только строк, `QCBOR_DECODE_MODE_MAP_STRINGS_ONLY`, для надписей карты принимаются только текстовые строки.  Это соответствует CBOR, который преобразуется в JSON. Ошибка `QCBOR_ERR_MAP_LABEL_TYPE` возвращается function QCBORDecode_GetNext(), если встречается что-либо, кроме метки текстовой строки.  В `QCBOR_DECODE_MODE_MAP_AS_ARRAY` карты рассматриваются как специальные array.  Они будут возвращены со специальными `uDataType` @ref QCBOR_TYPE_MAP_AS_ARRAY и `uCount`, количество элементов будет равно double, как и для обычной карты, поскольку метки также учитываются. Этот режим полезен для декодирования CBOR, метки которого не являются integer или текстовыми строками, но вызывающая сторона должна управлять большей частью декодирования карты. |

```c
void QCBORDecode_Init ( QCBORDecodeContext * pCtx , UsefulBufC EncodedCBOR , QCBORDecodeMode nMode )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_Init`](../document.lm2#L9167):**

```lm2
document.binary\qcbor\QCBORDecode_Init(input_pCtx input_EncodedCBOR input_nMode)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function, см. заголовочный файл.

</details>

**Реализация C:** [qcbor_decode.c:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-656)

Источник: [qcbor_decode.c:652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-652) · [qcbor_decode.h:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-666) · [LMX adapter: document.lm2:9146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9146) · [qcbor_decode.h:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-704) · [LMX adapter: document.lm2:9146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9146)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_f90a71f4dabd3f9b"></a>
## `QCBORDecode_IsNotWellFormedError`

Указывает ли ошибка на неправильно сформированный CBOR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uErr` | `QCBORError` | [in] error code QCBOR. |

**Тип результата LMX:** `native_bool`.

```c
static bool QCBORDecode_IsNotWellFormedError ( QCBORError uErr )
```

**Результат:** `true`, если error code указывает на неправильный формат CBOR.

**Форма вызова [`QCBORDecode_IsNotWellFormedError`](../document.lm2#L8671):**

```lm2
document.binary\qcbor\QCBORDecode_IsNotWellFormedError(input_uErr)
```

**Реализация в заголовке:** [qcbor_decode.h:1670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1670) · [LMX adapter: document.lm2:8664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8664)

Источник: [qcbor_decode.h:1317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1317) · [LMX adapter: document.lm2:8664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8664) · [qcbor_decode.h:1324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1324) · [LMX adapter: document.lm2:8664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8664)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_571879618416c0c7"></a>
## `QCBORDecode_IsTagged`

Устарело. Определите, является ли элемент CBOR определенным тегом.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодера. |
| `pItem` | `const: @QCBORItem` | [in] Элемент CBOR для проверки. |
| `uTag` | `uint64_t` | [in] Тег для проверки, один из `CBOR_TAG_XXX`, например `CBOR_TAG_DATE_STRING`. |

**Тип результата LMX:** `native_bool`.

```c
bool QCBORDecode_IsTagged ( QCBORDecodeContext * pCtx , const QCBORItem * pItem , uint64_t uTag )
```

**Результат:** true, если он был помечен, и false, если нет.

См. QCBORDecode_GetNext() для основного описания обработки тегов. Для тегов, которые не полностью декодированы, bit, соответствующий тегу, устанавливается в `uTagBits` в `QCBORItem`. Конкретный bit зависит от внутренней таблицы сопоставлений. Эта function проверяет наличие установленных bit в таблице сопоставлений.

Обычно реализация протокола просто хочет знать, присутствует ли конкретный тег. Вот что это дает. Чтобы получить полный список тегов элемента данных, см. QCBORDecode_GetNextWithTags().

Также см. QCBORDecode_SetCallerConfiguredTagList(), чтобы узнать о способах добавления новых тегов во внутренний список, чтобы их можно было проверить с помощью этой function.

**Форма вызова [`QCBORDecode_IsTagged`](../document.lm2#L10545):**

```lm2
document.binary\qcbor\QCBORDecode_IsTagged(input_pCtx input_pItem input_uTag)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

</details>

**Реализация C:** [qcbor_decode.c:2826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2826)

Источник: [qcbor_decode.c:2822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2822) · [qcbor_decode.h:1556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1556) · [LMX adapter: document.lm2:10528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10528) · [qcbor_decode.h:1582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1582) · [LMX adapter: document.lm2:10528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10528)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_7a39bb14e002db6a"></a>
## `QCBORDecode_IsUnrecoverableError`

Устранима ли ошибка декодирования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uErr` | `QCBORError` | [in] error code QCBOR. |

**Тип результата LMX:** `native_bool`.

```c
static bool QCBORDecode_IsUnrecoverableError ( QCBORError uErr )
```

**Результат:** `true`, если error code указывает на неустранимую ошибку.

Если ошибка неустранима, дальнейшее декодирование ввода невозможно.  CBOR — это компактный format, практически не имеющий избыточности, поэтому такие ошибки, как неправильная длина или количество array, невозможно исправить. Неустранимые ошибки также возникают при обнаружении ограничений реализации, таких как ограничение на вложенность array и карт.
Когда встроенное декодирование тега, такого как дата эпохи, обнаруживает ошибку, например элемент данных неожиданного type, это также является неисправимой ошибкой, поскольку внутреннее декодирование не пытается декодировать все в теге.

Неустранимые ошибки – это совокупность ошибок в

**Форма вызова [`QCBORDecode_IsUnrecoverableError`](../document.lm2#L8684):**

```lm2
document.binary\qcbor\QCBORDecode_IsUnrecoverableError(input_uErr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBORError.

</details>

**Реализация в заголовке:** [qcbor_decode.h:1681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1681) · [LMX adapter: document.lm2:8664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8664)

Источник: [qcbor_decode.h:1327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1327) · [LMX adapter: document.lm2:8664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8664) · [qcbor_decode.h:1347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1347) · [LMX adapter: document.lm2:8664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8664)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_d951d800ddd3c79e"></a>
## `QCBORDecode_PartialFinish`

Возвращает количество byte, израсходованных на данный момент.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context для проверки. |
| `puConsumed` | `@size_t` | [out] Количество byte, израсходованных на данный момент. Может быть `NULL.` |

**Тип результата LMX:** `QCBORError`.

```c
QCBORError QCBORDecode_PartialFinish ( QCBORDecodeContext * pCtx , size_t * puConsumed )
```

**Результат:** То же, что QCBORDecode_Finish();

Это в первую очередь предназначено для частичного декодирования последовательностей CBOR. Он аналогичен QCBORDecode_Finish(), за исключением того, что возвращает количество использованных byte и не вызывает деструктор для allocator string (см. `QCBORDecode_SetMemPool`()).

Когда это вызывается до того, как все входные byte будут использованы, @ref QCBOR_ERR_EXTRA_BYTES будет возвращен, как это делает QCBORDecode_Finish(). При типичном использовании эта конкретная ошибка игнорируется.

Декодирование с помощью того же `QCBORDecodeContext` может продолжаться после вызова this, и его можно вызывать много раз.

Другой способ возобновить декодирование — вызвать QCBORDecode_Init() с недекодированными byte, но это работает только с последовательностями CBOR, когда декодирование остановлено без открытых array, карт или string byte.

**Форма вызова [`QCBORDecode_PartialFinish`](../document.lm2#L10620):**

```lm2
document.binary\qcbor\QCBORDecode_PartialFinish(input_pCtx input_puConsumed)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

</details>

**Реализация C:** [qcbor_decode.c:2853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2853)

Источник: [qcbor_decode.c:2849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2849) · [qcbor_decode.h:1231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1231) · [LMX adapter: document.lm2:10604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10604) · [qcbor_decode.h:1257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1257) · [LMX adapter: document.lm2:10604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10604)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_f87265f93f97a317"></a>
## `QCBORDecode_PeekNext`

Получите следующий элемент данных, не потребляя его, без использования состояния внутренней ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодера. |
| `pDecodedItem` | `@QCBORItem` | [out] Декодированный элемент CBOR.  Это то же самое, что и QCBORDecode_VPeekNext(), за исключением того, что он не устанавливает внутреннюю ошибку декодирования и пытается выполнить декодирование, даже если декодер находится в состоянии ошибки. |

**Тип результата LMX:** `QCBORError`.

```c
QCBORError QCBORDecode_PeekNext ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem )
```

**Нативный результат:** `QCBORError`.

**Форма вызова [`QCBORDecode_PeekNext`](../document.lm2#L10312):**

```lm2
document.binary\qcbor\QCBORDecode_PeekNext(input_pCtx input_pDecodedItem)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

</details>

**Реализация C:** [qcbor_decode.c:2721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2721)

Источник: [qcbor_decode.c:2717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2717) · [qcbor_decode.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1052) · [LMX adapter: document.lm2:10293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10293) · [qcbor_decode.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1064) · [LMX adapter: document.lm2:10293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10293)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_5b008b01cfe3c1ed"></a>
## `QCBORDecode_Private_EnterBoundedMapOrArray`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `uType` | `uint8_t` | Ожидаемый тип элемента или контейнера QCBOR для проверки выбранного декодируемого элемента. † |
| `pItem` | `@QCBORItem` | Декодированный элемент CBOR с типом, меткой и значением. † |

```c
void QCBORDecode_Private_EnterBoundedMapOrArray ( QCBORDecodeContext * pCtx , uint8_t uType , QCBORItem * pItem )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_Private_EnterBoundedMapOrArray`](../document.lm2#L10849):**

```lm2
document.binary\qcbor\QCBORDecode_Private_EnterBoundedMapOrArray(input_pCtx input_uType input_pItem)
```

**Реализация C:** [qcbor_decode.c:4160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4160)

Источник: [qcbor_spiffy_decode.h:2068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2068) · [LMX adapter: document.lm2:10840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10840) · [qcbor_spiffy_decode.h:2070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2070) · [LMX adapter: document.lm2:10840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10840) · [qcbor_spiffy_decode.h:2068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2068) · [LMX adapter: document.lm2:10840](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10840)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_7a15f3ff18fbde70"></a>
## `QCBORDecode_Private_ExitBoundedMapOrArray`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `uType` | `uint8_t` | Ожидаемый тип элемента или контейнера QCBOR для проверки выбранного декодируемого элемента. † |

```c
void QCBORDecode_Private_ExitBoundedMapOrArray ( QCBORDecodeContext * pCtx , uint8_t uType )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_Private_ExitBoundedMapOrArray`](../document.lm2#L10787):**

```lm2
document.binary\qcbor\QCBORDecode_Private_ExitBoundedMapOrArray(input_pCtx input_uType)
```

**Реализация C:** [qcbor_decode.c:4299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4299)

Источник: [qcbor_spiffy_decode.h:2074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2074) · [LMX adapter: document.lm2:10780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10780) · [qcbor_spiffy_decode.h:2076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2076) · [LMX adapter: document.lm2:10780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10780) · [qcbor_spiffy_decode.h:2074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2074) · [LMX adapter: document.lm2:10780](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10780)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_56d2907f64f7d6f7"></a>
## `QCBORDecode_Private_GetArrayOrMap`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `uType` | `uint8_t` | Ожидаемый тип элемента или контейнера QCBOR для проверки выбранного декодируемого элемента. † |
| `pItem` | `@QCBORItem` | Декодированный элемент CBOR с типом, меткой и значением. † |
| `pEncodedCBOR` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
void QCBORDecode_Private_GetArrayOrMap ( QCBORDecodeContext * pCtx , uint8_t uType , QCBORItem * pItem , UsefulBufC * pEncodedCBOR )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_Private_GetArrayOrMap`](../document.lm2#L10865):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetArrayOrMap(input_pCtx input_uType input_pItem input_pEncodedCBOR)
```

**Реализация C:** [qcbor_decode.c:3637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3637)

Источник: [qcbor_spiffy_decode.h:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2274) · [LMX adapter: document.lm2:10854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10854) · [qcbor_spiffy_decode.h:2276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2276) · [LMX adapter: document.lm2:10854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10854) · [qcbor_spiffy_decode.h:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2274) · [LMX adapter: document.lm2:10854](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10854)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_5664cafa407a243a"></a>
## `QCBORDecode_Private_GetDoubleConvert`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `uConvertTypes` | `uint32_t` | Флаги разрешённых преобразований числовых типов. † |
| `pValue` | `@double` | Принимает декодированное числовое значение с плавающей точкой в формате double. † |
| `pItem` | `@QCBORItem` | Декодированный элемент CBOR с типом, меткой и значением. † |

```c
void QCBORDecode_Private_GetDoubleConvert ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , double * pValue , QCBORItem * pItem )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_Private_GetDoubleConvert`](../document.lm2#L10689):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetDoubleConvert(input_pCtx input_uConvertTypes input_pValue input_pItem)
```

**Реализация C:** [qcbor_decode.c:6376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6376)

Источник: [qcbor_spiffy_decode.h:2105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2105) · [LMX adapter: document.lm2:10678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10678) · [qcbor_spiffy_decode.h:2107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2107) · [LMX adapter: document.lm2:10678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10678) · [qcbor_spiffy_decode.h:2105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2105) · [LMX adapter: document.lm2:10678](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10678)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_f7b3fd051f9181b8"></a>
## `QCBORDecode_Private_GetDoubleConvertInMapN`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uConvertTypes` | `uint32_t` | Флаги разрешённых преобразований числовых типов. † |
| `pdValue` | `@double` | Принимает декодированное числовое значение с плавающей точкой в формате double. † |
| `pItem` | `@QCBORItem` | Декодированный элемент CBOR с типом, меткой и значением. † |

```c
void QCBORDecode_Private_GetDoubleConvertInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint32_t uConvertTypes , double * pdValue , QCBORItem * pItem )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_Private_GetDoubleConvertInMapN`](../document.lm2#L9952):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetDoubleConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pdValue input_pItem)
```

**Реализация C:** [qcbor_decode.c:6404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6404)

Источник: [qcbor_spiffy_decode.h:2112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2112) · [LMX adapter: document.lm2:9939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9939) · [qcbor_spiffy_decode.h:2114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2114) · [LMX adapter: document.lm2:9939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9939) · [qcbor_spiffy_decode.h:2112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2112) · [LMX adapter: document.lm2:9939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9939)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_eebb4071c7a5f6cc"></a>
## `QCBORDecode_Private_GetDoubleConvertInMapSZ`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uConvertTypes` | `uint32_t` | Флаги разрешённых преобразований числовых типов. † |
| `pdValue` | `@double` | Принимает декодированное числовое значение с плавающей точкой в формате double. † |
| `pItem` | `@QCBORItem` | Декодированный элемент CBOR с типом, меткой и значением. † |

```c
void QCBORDecode_Private_GetDoubleConvertInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , double * pdValue , QCBORItem * pItem )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_Private_GetDoubleConvertInMapSZ`](../document.lm2#L9409):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetDoubleConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pdValue input_pItem)
```

**Реализация C:** [qcbor_decode.c:6433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6433)

Источник: [qcbor_spiffy_decode.h:2120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2120) · [LMX adapter: document.lm2:9396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9396) · [qcbor_spiffy_decode.h:2122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2122) · [LMX adapter: document.lm2:9396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9396) · [qcbor_spiffy_decode.h:2120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2120) · [LMX adapter: document.lm2:9396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9396)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_0522e8e7ca85bde7"></a>
## `QCBORDecode_Private_GetInt64Convert`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `uConvertTypes` | `uint32_t` | [in] Список битовых масок параметров преобразования. |
| `pnValue` | `@int64_t` | [out] Результат преобразования. |
| `pItem` | `@QCBORItem` | [in,out] Временное место для хранения предмета, возвращенного предмета.  См. QCBORDecode_GetInt64Convert(). |

```c
void QCBORDecode_Private_GetInt64Convert ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , int64_t * pnValue , QCBORItem * pItem )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_Private_GetInt64Convert`](../document.lm2#L10730):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetInt64Convert(input_pCtx input_uConvertTypes input_pnValue input_pItem)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Почти общедоступный method декодирования числа и преобразования в int64_t (получастный).

</details>

**Реализация C:** [qcbor_decode.c:5590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5590)

Источник: [qcbor_decode.c:5579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5579) · [qcbor_spiffy_decode.h:2080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2080) · [LMX adapter: document.lm2:10719](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10719) · [qcbor_spiffy_decode.h:2082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2082) · [LMX adapter: document.lm2:10719](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10719)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_1d18962b5ec167d0"></a>
## `QCBORDecode_Private_GetInt64ConvertInMapN`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `nLabel` | `int64_t` | [in] Метка, которую нужно найти на карте. |
| `uConvertTypes` | `uint32_t` | [in] Список битовых масок параметров преобразования. |
| `pnValue` | `@int64_t` | [out] Результат преобразования. |
| `pItem` | `@QCBORItem` | [in,out] Временное место для хранения предмета, возвращенного предмета.  См. QCBORDecode_GetInt64ConvertInMapN(). |

```c
void QCBORDecode_Private_GetInt64ConvertInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint32_t uConvertTypes , int64_t * pnValue , QCBORItem * pItem )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_Private_GetInt64ConvertInMapN`](../document.lm2#L9996):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_pnValue input_pItem)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Почти общедоступный method декодирования числа и преобразования в int64_t (получастный).

</details>

**Реализация C:** [qcbor_decode.c:5617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5617)

Источник: [qcbor_decode.c:5605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5605) · [qcbor_spiffy_decode.h:2087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2087) · [LMX adapter: document.lm2:9982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9982) · [qcbor_spiffy_decode.h:2089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2089) · [LMX adapter: document.lm2:9982](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9982)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_f6d5c30954f1a357"></a>
## `QCBORDecode_Private_GetInt64ConvertInMapSZ`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `szLabel` | `const: @char` | [in] Метка, которую нужно найти на карте. |
| `uConvertTypes` | `uint32_t` | [in] Список битовых масок параметров преобразования. |
| `pnValue` | `@int64_t` | [out] Результат преобразования. |
| `pItem` | `@QCBORItem` | [in,out] Временное место для хранения предмета, возвращенного предмета.  См. QCBORDecode_GetInt64ConvertInMapSZ(). |

```c
void QCBORDecode_Private_GetInt64ConvertInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , int64_t * pnValue , QCBORItem * pItem )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_Private_GetInt64ConvertInMapSZ`](../document.lm2#L9453):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_pnValue input_pItem)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Почти общедоступный method декодирования числа и преобразования в int64_t (получастный).

</details>

**Реализация C:** [qcbor_decode.c:5645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5645)

Источник: [qcbor_decode.c:5633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5633) · [qcbor_spiffy_decode.h:2095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2095) · [LMX adapter: document.lm2:9439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9439) · [qcbor_spiffy_decode.h:2097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2097) · [LMX adapter: document.lm2:9439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9439)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_302e9db6f3f24ce6"></a>
## `QCBORDecode_Private_GetMIME`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `pItem` | `const: @QCBORItem` | Декодированный элемент CBOR с типом, меткой и значением. † |
| `pMessage` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |
| `pbIsTag257` | `@native_bool` | Принимает признак использования тега CBOR 257 для MIME-сообщения вместо тега текстового MIME. † |

**Тип результата LMX:** `QCBORError`.

```c
QCBORError QCBORDecode_Private_GetMIME ( uint8_t uTagRequirement , const QCBORItem * pItem , UsefulBufC * pMessage , bool * pbIsTag257 )
```

**Нативный результат:** `QCBORError`.

**Форма вызова [`QCBORDecode_Private_GetMIME`](../document.lm2#L13887):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetMIME(input_uTagRequirement input_pItem input_pMessage input_pbIsTag257)
```

**Реализация C:** [qcbor_decode.c:5035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-5035)

Источник: [qcbor_spiffy_decode.h:2173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2173) · [LMX adapter: document.lm2:13875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13875) · [qcbor_spiffy_decode.h:2175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2175) · [LMX adapter: document.lm2:13875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13875) · [qcbor_spiffy_decode.h:2173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2173) · [LMX adapter: document.lm2:13875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13875)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_f0cecab83943d12d"></a>
## `QCBORDecode_Private_GetTaggedString`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `TagSpec` | `QCBOR_Private_TagSpec` | Допустимые сочетания тега и типа CBOR для декодирования этой строки с тегом. † |
| `pBstr` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
void QCBORDecode_Private_GetTaggedString ( QCBORDecodeContext * pCtx , QCBOR_Private_TagSpec TagSpec , UsefulBufC * pBstr )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_Private_GetTaggedString`](../document.lm2#L9141):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetTaggedString(input_pCtx input_TagSpec input_pBstr)
```

**Реализация C:** [qcbor_decode.c:4888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-4888)

Источник: [qcbor_spiffy_decode.h:2151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2151) · [LMX adapter: document.lm2:9131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9131) · [qcbor_spiffy_decode.h:2153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2153) · [LMX adapter: document.lm2:9131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9131) · [qcbor_spiffy_decode.h:2151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2151) · [LMX adapter: document.lm2:9131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9131)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_c80661fbe60b893c"></a>
## `QCBORDecode_Private_GetTaggedStringInMapN`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `TagSpec` | `QCBOR_Private_TagSpec` | Допустимые сочетания тега и типа CBOR для декодирования этой строки с тегом. † |
| `pString` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
void QCBORDecode_Private_GetTaggedStringInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , QCBOR_Private_TagSpec TagSpec , UsefulBufC * pString )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_Private_GetTaggedStringInMapN`](../document.lm2#L9795):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetTaggedStringInMapN(input_pCtx input_nLabel input_TagSpec input_pString)
```

**Реализация C:** [qcbor_decode.c:3944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3944)

Источник: [qcbor_spiffy_decode.h:2158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2158) · [LMX adapter: document.lm2:9783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9783) · [qcbor_spiffy_decode.h:2160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2160) · [LMX adapter: document.lm2:9783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9783) · [qcbor_spiffy_decode.h:2158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2158) · [LMX adapter: document.lm2:9783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9783)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_2428de3807fdc886"></a>
## `QCBORDecode_Private_GetTaggedStringInMapSZ`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `TagSpec` | `QCBOR_Private_TagSpec` | Допустимые сочетания тега и типа CBOR для декодирования этой строки с тегом. † |
| `pString` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
void QCBORDecode_Private_GetTaggedStringInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , QCBOR_Private_TagSpec TagSpec , UsefulBufC * pString )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_Private_GetTaggedStringInMapSZ`](../document.lm2#L9251):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetTaggedStringInMapSZ(input_pCtx input_szLabel input_TagSpec input_pString)
```

**Реализация C:** [qcbor_decode.c:3969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3969)

Источник: [qcbor_spiffy_decode.h:2165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2165) · [LMX adapter: document.lm2:9239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9239) · [qcbor_spiffy_decode.h:2167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2167) · [LMX adapter: document.lm2:9239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9239) · [qcbor_spiffy_decode.h:2165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2165) · [LMX adapter: document.lm2:9239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9239)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_ae754ec887b38f9d"></a>
## `QCBORDecode_Private_GetUInt64Convert`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `uConvertTypes` | `uint32_t` | Флаги разрешённых преобразований числовых типов. † |
| `puValue` | `@uint64_t` | Принимает декодированное беззнаковое целое после преобразования, запрошенного этой операцией декодера. † |
| `pItem` | `@QCBORItem` | Декодированный элемент CBOR с типом, меткой и значением. † |

```c
void QCBORDecode_Private_GetUInt64Convert ( QCBORDecodeContext * pCtx , uint32_t uConvertTypes , uint64_t * puValue , QCBORItem * pItem )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_Private_GetUInt64Convert`](../document.lm2#L10775):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetUInt64Convert(input_pCtx input_uConvertTypes input_puValue input_pItem)
```

**Реализация C:** [qcbor_decode.c:6000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6000)

Источник: [qcbor_spiffy_decode.h:2043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2043) · [LMX adapter: document.lm2:10763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10763) · [qcbor_spiffy_decode.h:2045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2045) · [LMX adapter: document.lm2:10763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10763) · [qcbor_spiffy_decode.h:2043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2043) · [LMX adapter: document.lm2:10763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10763)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_b2b95ee9d6aa6758"></a>
## `QCBORDecode_Private_GetUInt64ConvertInMapN`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uConvertTypes` | `uint32_t` | Флаги разрешённых преобразований числовых типов. † |
| `puValue` | `@uint64_t` | Принимает декодированное беззнаковое целое после преобразования, запрошенного этой операцией декодера. † |
| `pItem` | `@QCBORItem` | Декодированный элемент CBOR с типом, меткой и значением. † |

```c
void QCBORDecode_Private_GetUInt64ConvertInMapN ( QCBORDecodeContext * pCtx , int64_t nLabel , uint32_t uConvertTypes , uint64_t * puValue , QCBORItem * pItem )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_Private_GetUInt64ConvertInMapN`](../document.lm2#L10040):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetUInt64ConvertInMapN(input_pCtx input_nLabel input_uConvertTypes input_puValue input_pItem)
```

**Реализация C:** [qcbor_decode.c:6028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6028)

Источник: [qcbor_spiffy_decode.h:2051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2051) · [LMX adapter: document.lm2:10026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10026) · [qcbor_spiffy_decode.h:2053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2053) · [LMX adapter: document.lm2:10026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10026) · [qcbor_spiffy_decode.h:2051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2051) · [LMX adapter: document.lm2:10026](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10026)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_3a96df8b7b7e60e0"></a>
## `QCBORDecode_Private_GetUInt64ConvertInMapSZ`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | Контекст декодера CBOR: закодированные входные данные и текущая позиция разбора. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uConvertTypes` | `uint32_t` | Флаги разрешённых преобразований числовых типов. † |
| `puValue` | `@uint64_t` | Принимает декодированное беззнаковое целое после преобразования, запрошенного этой операцией декодера. † |
| `pItem` | `@QCBORItem` | Декодированный элемент CBOR с типом, меткой и значением. † |

```c
void QCBORDecode_Private_GetUInt64ConvertInMapSZ ( QCBORDecodeContext * pCtx , const char * szLabel , uint32_t uConvertTypes , uint64_t * puValue , QCBORItem * pItem )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_Private_GetUInt64ConvertInMapSZ`](../document.lm2#L9497):**

```lm2
document.binary\qcbor\QCBORDecode_Private_GetUInt64ConvertInMapSZ(input_pCtx input_szLabel input_uConvertTypes input_puValue input_pItem)
```

**Реализация C:** [qcbor_decode.c:6057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-6057)

Источник: [qcbor_spiffy_decode.h:2060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2060) · [LMX adapter: document.lm2:9483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9483) · [qcbor_spiffy_decode.h:2062](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2062) · [LMX adapter: document.lm2:9483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9483) · [qcbor_spiffy_decode.h:2060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2060) · [LMX adapter: document.lm2:9483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9483)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_8203417f995bc9ca"></a>
## `QCBORDecode_Private_SearchAndGetArrayOrMap`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_decode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `pTarget` | `@QCBORItem` | [in] Метка и type извлекаемого array или карты. |
| `pItem` | `@QCBORItem` | [out] Элемент array/карты. |
| `pEncodedCBOR` | `@UsefulBufC` | [out] pointer и длина закодированной карты или array.  Когда это будет завершено, курсор перемещения не изменится. |

```c
void QCBORDecode_Private_SearchAndGetArrayOrMap ( QCBORDecodeContext * pCtx , QCBORItem * pTarget , QCBORItem * pItem , UsefulBufC * pEncodedCBOR )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_Private_SearchAndGetArrayOrMap`](../document.lm2#L10411):**

```lm2
document.binary\qcbor\QCBORDecode_Private_SearchAndGetArrayOrMap(input_pCtx input_pTarget input_pItem input_pEncodedCBOR)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Получастный. Получите pointer, длину и количество элементов array или карты.

</details>

**Реализация C:** [qcbor_decode.c:3736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3736)

Источник: [qcbor_decode.c:3725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3725) · [qcbor_spiffy_decode.h:2282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2282) · [LMX adapter: document.lm2:10400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10400) · [qcbor_spiffy_decode.h:2284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-2284) · [LMX adapter: document.lm2:10400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10400)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_76ff5b7be265bff9"></a>
## `QCBORDecode_RetrieveUndecodedInput`

Получите некодированный input buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |

**Тип результата LMX:** `UsefulBufC`.

```c
static UsefulBufC QCBORDecode_RetrieveUndecodedInput ( QCBORDecodeContext * pCtx )
```

**Результат:** Входные данные, переданные в функцию QCBORDecode_Init().

Простой удобный method, если будет полезно вернуть исходный ввод.

**Форма вызова [`QCBORDecode_RetrieveUndecodedInput`](../document.lm2#L13947):**

```lm2
document.binary\qcbor\QCBORDecode_RetrieveUndecodedInput(input_pCtx)
```

**Реализация в заголовке:** [qcbor_decode.h:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1650) · [LMX adapter: document.lm2:13939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13939)

Источник: [qcbor_decode.h:1260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1260) · [LMX adapter: document.lm2:13939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13939) · [qcbor_decode.h:1270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1270) · [LMX adapter: document.lm2:13939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13939)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_ccbcbd1666b2789f"></a>
## `QCBORDecode_Rewind`

Сбросьте курсор обхода в начало карты, array, байтовой string, завернутой в CBOR, или в начало ввода.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования.  Если был введен array, карта или string byte-оберток, это устанавливает курсор обхода в его начало. Если было введено несколько array, карт или string byte, курсор обхода устанавливается в начало того, который был введен последним.  Если карта или array не были введены, курсор перемещения сбрасывается в начало ввода CBOR.  Это также сбрасывает состояние ошибки. |

```c
void QCBORDecode_Rewind ( QCBORDecodeContext * pCtx )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_Rewind`](../document.lm2#L14016):**

```lm2
document.binary\qcbor\QCBORDecode_Rewind(input_pCtx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

</details>

**Реализация C:** [qcbor_decode.c:3263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3263)

Источник: [qcbor_decode.c:3259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3259) · [qcbor_spiffy_decode.h:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-942) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13965) · [qcbor_spiffy_decode.h:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_spiffy_decode.h&lang=ru#line-959) · [LMX adapter: document.lm2:13965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13965)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_0167fbf710a5c6d6"></a>
## `QCBORDecode_SetCallerConfiguredTagList`

Устарело — настройте список распознаваемых тегов, выбранных вызывающим абонентом.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `pTagList` | `const: @QCBORTagListIn` | [out] structure, содержащая список тегов для настройки.  Обработка тегов была пересмотрена, и в ее использовании больше нет необходимости.  См. QCBORDecode_GetNthTag(). |

```c
void QCBORDecode_SetCallerConfiguredTagList ( QCBORDecodeContext * pCtx , const QCBORTagListIn * pTagList )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_SetCallerConfiguredTagList`](../document.lm2#L10558):**

```lm2
document.binary\qcbor\QCBORDecode_SetCallerConfiguredTagList(input_pCtx input_pTagList)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Устаревшая общедоступная function, см. заголовочный файл.

</details>

**Реализация C:** [qcbor_decode.c:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-698)

Источник: [qcbor_decode.c:694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-694) · [qcbor_decode.h:1542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1542) · [LMX adapter: document.lm2:10550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10550) · [qcbor_decode.h:1552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1552) · [LMX adapter: document.lm2:10550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10550)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_d11ccf369440d35e"></a>
## `QCBORDecode_SetError`

Вручную установите условие ошибки или установите определяемую пользователем ошибку.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодера. |
| `uError` | `QCBORError` | [in] error code, который необходимо установить.  После установки ни один из method QCBORDecode не будет ничего делать, и установленный error code останется до тех пор, пока не будет очищен с помощью QCBORDecode_GetAndResetError().  Определенная пользователем ошибка может быть установлена ​​глубоко на некоторых уровнях декодирования, чтобы препятствовать дальнейшему декодированию и распространяться вверх.  Если установлено условие ошибки, QCBORDecode_VGetNext() всегда будет возвращать элемент с данными и type метки как `QCBOR_TYPE_NONE`.  Основная цель этого — установить пользовательский error code в диапазоне `QCBOR_ERR_FIRST_USER_DEFINED` для |

```c
static void QCBORDecode_SetError ( QCBORDecodeContext * pCtx , QCBORError uError )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_SetError`](../document.lm2#L9103):**

```lm2
document.binary\qcbor\QCBORDecode_SetError(input_pCtx input_uError)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ERR_LAST_USER_DEFINED, но OK также устанавливает error code, определенные QCBOR.

</details>

**Реализация в заголовке:** [qcbor_decode.h:1693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1693) · [LMX adapter: document.lm2:9091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9091)

Источник: [qcbor_decode.h:1350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1350) · [LMX adapter: document.lm2:9091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9091) · [qcbor_decode.h:1371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1371) · [LMX adapter: document.lm2:9091](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9091)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_d264ed79f438c7c1"></a>
## `QCBORDecode_SetMemPool`

Настройте allocator string MemPool для string неопределенной длины.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодирования. |
| `MemPool` | `UsefulBuf` | [in] pointer и длина пула memory. |
| `bAllStrings` | `native_bool` | [in] Если true, все string, даже определенной длины, будут выделены с помощью allocator string. |

**Тип результата LMX:** `QCBORError`.

```c
QCBORError QCBORDecode_SetMemPool ( QCBORDecodeContext * pCtx , UsefulBuf MemPool , bool bAllStrings )
```

**Результат:** Ошибка, если MemPool был больше `UINT32_MAX` или меньше `QCBOR_DECODE_MIN_MEM_POOL_SIZE`.

string неопределенной длины (текст и byte) не могут быть декодированы, если не настроен allocator string. MemPool — это простой встроенный allocator string, который выделяет byte из переданного ему пула memory путем вызова этой function.  Пул memory — это просто pointer и длина некоторого блока memory, который будет использоваться для выделения string. Он может поступать из stack, heap или чего-то еще.

Пул memory должен иметь размер `QCBOR_DECODE_MIN_MEM_POOL_SIZE` плюс место для всех выделенных string.  Накладные расходы на каждую выделенную string отсутствуют. Консервативный способ изменить размер этого buffer — сделать его таким же, как декодируемый CBOR плюс @ref QCBOR_DECODE_MIN_MEM_POOL_SIZE.

Этот пул memory используется для всех string неопределенной длины, которые являются текстовыми string или string byte, включая string, используемые в качестве меток.

pointer на string в `QCBORItem` будут указывать на установленный здесь пул memory. Их не нужно освобождать индивидуально. Просто выбросьте buffer, когда он больше не нужен.

Если установлен `bAllStrings`, то размер будет состоять из служебных данных плюс пространство для хранения **всех** string определенной и неопределенной длины, значения или метки. Преимущество этого заключается в том, что после завершения декодирования исходная memory, содержащая закодированный CBOR, не обязательно должна оставаться действительной.

Этот простой allocator не связан жестко с декодером QCBOR.
Предполагая, что выполняется удаление неиспользуемых символов, этот простой allocator не будет подключен, пока не будет вызван QCBORDecode_SetMemPool().

См. также QCBORDecode_SetUpAllocator(), чтобы настроить собственный allocator, если этого недостаточно.

**Форма вызова [`QCBORDecode_SetMemPool`](../document.lm2#L9199):**

```lm2
document.binary\qcbor\QCBORDecode_SetMemPool(input_pCtx input_MemPool input_bAllStrings)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

</details>

**Реализация C:** [qcbor_decode.c:3105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3105)

Источник: [qcbor_decode.c:3101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3101) · [qcbor_decode.h:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-707) · [LMX adapter: document.lm2:9172](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9172) · [qcbor_decode.h:754](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-754) · [LMX adapter: document.lm2:9172](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9172)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_825025ca7b5c0f11"></a>
## `QCBORDecode_SetUpAllocator`

Устанавливает собственный allocator string для string неопределенной длины.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодера, для которого необходимо настроить allocator. |
| `pfAllocateFunction` | `QCBORStringAllocate` | [in] pointer на function, которая будет вызываться QCBOR для выделения и освобождения. |
| `pAllocateContext` | `@` | [in] context передан @c pfAllocateFunction. |
| `bAllStrings` | `native_bool` | [in] Если true, все string, даже определенной длины, будут выделены с помощью allocator string.  string неопределенной длины (текст и byte) не могут быть декодированы, если не настроен allocator string. QCBORDecode_SetUpAllocator() позволяет вызывающей стороне настроить реализацию внешнего allocator string, если внутренний allocator string не подходит. См. QCBORDecode_SetMemPool() для настройки внутреннего allocator.  Настроенный здесь allocator string является настраиваемым, разработанным и реализованным вызывающей стороной.  См. `QCBORStringAllocate` для требований к реализации allocator string.  Внешний allocator string на основе malloc можно получить, вызвав |

```c
void QCBORDecode_SetUpAllocator ( QCBORDecodeContext * pCtx , QCBORStringAllocate pfAllocateFunction , void * pAllocateContext , bool bAllStrings )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_SetUpAllocator`](../document.lm2#L9126):**

```lm2
document.binary\qcbor\QCBORDecode_SetUpAllocator(input_pCtx input_pfAllocateFunction input_pAllocateContext input_bAllStrings)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBORDecode_MakeMallocStringAllocator(). Он вернет function и pointer, которые можно указать здесь как `pAllocatorFunction` и `pAllocatorContext.`. Он использует стандарт `malloc`(), поэтому `free`() необходимо вызывать для всех string, отмеченных `uDataAlloc` @c == `1` или uLabelAlloc @c == `1` в `QCBORItem`. Обратите внимание, что это находится в отдельном репозитории GitHub.

Открытая function, см. заголовочный файл.

</details>

**Реализация C:** [qcbor_decode.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-680)

Источник: [qcbor_decode.c:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-676) · [qcbor_decode.h:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-759) · [LMX adapter: document.lm2:9108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9108) · [qcbor_decode.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-793) · [LMX adapter: document.lm2:9108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9108)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_41e3bf8a693424ba"></a>
## `QCBORDecode_Tell`

Получите текущее offset курсора перемещения во входных данных CBOR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодера. |

**Тип результата LMX:** `uint32_t`.

```c
static uint32_t QCBORDecode_Tell ( QCBORDecodeContext * pCtx )
```

**Результат:** offset курсора перемещения или `UINT32_MAX.`

Возвращаемая позиция всегда является началом следующего элемента, который будет декодирован с помощью QCBORDecode_VGetNext(). Возвращенный курсор может находиться в конце ввода, и в этом случае следующий вызов QCBORDecode_VGetNext() приведет к @ref QCBOR_ERR_NO_MORE_ITEMS. См. также QCBORDecode_AtEnd().

Если декодер находится в состоянии ошибки предыдущего декодирования,

**Форма вызова [`QCBORDecode_Tell`](../document.lm2#L13961):**

```lm2
document.binary\qcbor\QCBORDecode_Tell(input_pCtx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

UINT32_MAX возвращается.

При декодировании элементов карты возвращаемая позиция всегда соответствует метке, а не значению.

Для array и карт неопределенной длины byte разрыва используется, когда потребляется последний элемент в array или карте, поэтому курсор находится на следующем элементе, который должен быть декодирован, как ожидалось.

Существуют специальные правила для курсора обхода при выборе элементов карты по метке. См. описание `SpiffyDecode`.

Если обход ограничен, поскольку был введен array или карта (например, QCBORDecode_EnterMap()) и все элементы в array или карте были использованы, возвращаемая позиция будет относиться к элементу вне array или карты. Прежде чем QCBORDecode_VGetNext() декодирует array или карту, необходимо выйти из него.

Во многих случаях возвращаемая позиция будет находиться в середине array или карты. Невозможно будет начать декодирование в этом месте другим instance декодера и перейти к концу. Это недействительно CBOR. Если входные данные представляют собой последовательность CBOR и позиция не находится в модуле array или карты, то можно декодировать до конца.

Соответствующего method поиска не существует, поскольку восстановить состояние внутреннего декодера, отслеживающего вложение, слишком сложно.

</details>

**Реализация в заголовке:** [qcbor_decode.h:1639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1639) · [LMX adapter: document.lm2:13951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13951)

Источник: [qcbor_decode.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1067) · [LMX adapter: document.lm2:13951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13951) · [qcbor_decode.h:1110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1110) · [LMX adapter: document.lm2:13951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13951)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_0abfc7e49af93ae4"></a>
## `QCBORDecode_VGetNext`

Получите следующий элемент (integer, string byte, array...) при предварительном обходе дерева CBOR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодера. |
| `pDecodedItem` | `@QCBORItem` | [out] Декодированный элемент CBOR. |

```c
void QCBORDecode_VGetNext ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem )
```

**Нативный результат:** `void`.

**Пример из документации:**

```c
Data Item           Nesting Level
integer                     0
byte string                 0
```

**Пример из документации:**

```c
Data Item           Nesting Level
integer                     0
array with 2 items          0
   byte string              1
   byte string              1
integer                     0
```

**Форма вызова [`QCBORDecode_VGetNext`](../document.lm2#L10323):**

```lm2
document.binary\qcbor\QCBORDecode_VGetNext(input_pCtx input_pDecodedItem)
```

<details>
<summary>Подробности из документации библиотеки</summary>

pDecodedItem заполняется из декодированного элемента. Обычно в structure возвращаются следующие данные:

- `uDataType`, который указывает, в каком member объединения `val` находятся данные. Этот декодер определяет type на основе основного type CBOR, CBOR "additionalInfo", , дополнительных тегов CBOR и значения integer.

- Значение элемента, которое может быть integer, pointer и длиной, количеством элементов в array, числом с плавающей запятой или другим.

- Уровень вложенности карт и array.

— Метка элемента на карте, которая может быть текстовой, байтовой string или integer.

- Номера необработанных тегов, для которых элемент является содержимым тега.

См. `QCBORItem` для получения всех подробностей о том, что возвращается.

Эта function обрабатывает array и карты. При первом обнаружении array или карты `QCBORItem` будет возвращен с основным type QCBOR_TYPE_ARRAY или `QCBOR_TYPE_MAP`.  @c QCBORItem.val.uNestLevel указывает уровень вложенности открытия array или карты. Когда будет выбран следующий элемент, он будет первым в array или карте, и его `QCBORItem.val.uNestLevel` будет на один больше, чем у открытия array или карты.

Уровень вложенности 0 — это самый верхний уровень вложенности. Первый декодированный элемент всегда имеет уровень вложенности 0. Карта или array верхнего уровня имеет уровень вложенности 0, а элементы array или карты имеют уровень вложенности 1.

Вот пример того, как сообщается об уровне вложенности для последовательности CBOR вообще без array или карт.

Ниже приведен пример того, как сообщается уровень вложенности для последовательности CBOR с простым array и некоторыми элементами верхнего уровня.

Вот более сложный пример, который не является последовательностью CBOR.

В `QCBORItem`, `uNextNestLevel`  — уровень вложенности для следующего вызова QCBORDecode_VGetNext(). Он указывает, были ли закрыты какие-либо карты или array во время обработки только что полученного объекта QCBORItem. Эта обработка включает в себя просмотр всех разрывов, закрывающих array или карты неопределенной длины.

Это значение необходимо для понимания иерархической structure. Если uNextNestLevel не равен `uNestLevel`, это означает, что обнаружен конец текущей карты или array. Это работает как для array определенной, так и для неопределенной длины, поэтому это лучший способ найти конец карты или array.

В качестве альтернативы для array определенной длины QCBORItem.val.uCount содержит количество элементов в array. Для array неопределенной длины `QCBORItem.val.uCount` — `UINT16_MAX.`.

Все теги, определенные в RFC 8949 a, автоматически полностью декодируются. Для них есть QCBOR_TYPES и member `QCBORItem`. Например, тег 9 будет отображаться в `QCBORItem` как type QCBOR_TYPE_POSBIGNUM со значением в QCBORItem.val.bignum. Также имеется поддержка некоторых тегов из реестра тегов IANA.

Большинство тегов с CBOR_TAG_XXX, определенных в qcbor_common.h, например @ref CBOR_TAG_DATE_STRING, автоматически декодируются QCBOR. Так отмечают те, которые определены, но не декодированы.

Теги, которые не декодируются QCBOR, будут идентифицированы и записаны в `QCBORItem`. Используйте QCBORDecode_GetNthTag(), чтобы получить их. Для каждого элемента записываются только теги QCBOR_MAX_TAGS_PER_ITEM, и если их больше, возвращается ошибка.

Предыдущие версии QCBOR обрабатывали теги более сложным способом, используя QCBORDecode_SetCallerConfiguredTagList() и QCBORDecode_GetNextWithTags().  Эта версия в значительной степени совместима, но накладывает ограничение на количество тегов `QCBOR_MAX_TAGS_PER_ITEM` на элемент.

См. `Tags`-Overview для описания того, как создавать пользовательские теги.

Эта конструкция декодирования тегов должна быть открытой и гибкой, чтобы иметь возможность обрабатывать вновь определенные теги, используя при этом очень мало memory, в частности, сохраняя как можно меньше размера `QCBORItem`.

См. [Обзор ошибок декодирования](#Decode-Errors-Overview).

Если возникает или возникала ранее ошибка декодирования, `uDataType` и
uLabelType будет установлен на `QCBOR_TYPE_NONE`. Если нет необходимости знать конкретную ошибку, достаточно проверить @ref QCBOR_TYPE_NONE.

Ошибки делятся на несколько категорий:

- Некорректно сформированные ошибки — это ошибки, в которых есть что-то синтаксически и фундаментально неправильное в декодируемом CBOR. Декодирование должно полностью прекратиться.

- Неверный CBOR правильно сформирован, но все равно неверен. Вероятно, лучше всего прекратить декодирование, но это не обязательно.

- Эта реализация имеет некоторые ограничения по размеру. Их следует встречать редко. Если да, то это может быть связано с тем, что с CBOR что-то не так, например, неправильный размер array.

— Есть несколько конструкций CBOR, которые не обрабатываются без дополнительной настройки. Это string неопределенной длины и карты с метками, которые не являются string или integer. См. QCBORDecode_Init().  Кроме того, библиотека QCBOR могла быть скомпилирована с отключенными некоторыми function для уменьшения размера кода, что может привести к некоторым ошибкам.

- Исчерпание ресурсов. Это происходит только в том случае, если allocator string настроен на обработку string неопределенной длины, кроме этого, эта реализация не выполняет динамическое memory allocation.

| Ошибка | Описание |
| ---- | ---- |
| __Not правильно сформированный errors__  ||
| `QCBOR_ERR_HIT_END`                 | Частичный элемент данных; нужно больше входных byte для завершения декодирования |
| `QCBOR_ERR_UNSUPPORTED` | Ввод содержит CBOR с зарезервированными значениями дополнительной информации |
| `QCBOR_ERR_BAD_TYPE_7` | Простое значение, закодированное как двухбайтовое integer, а не как одно |
| `QCBOR_ERR_BAD_BREAK` | Разрыв произошел за пределами карты неопределенной длины или чего-то подобного |
| `QCBOR_ERR_BAD_INT` | Неправильная длина integer |
| `QCBOR_ERR_INDEFINITE_STRING_CHUNK` | Один из фрагментов string неопределенной длины имеет неправильный type |
| __Invalid CBOR__  ||
| `QCBOR_ERR_NO_MORE_ITEMS`        | Нужно больше элементов входных данных для декодирования |
| `QCBOR_ERR_BAD_EXP_AND_MANTISSA` | structure большого float или большого числа недействительна |
| `QCBOR_ERR_UNRECOVERABLE_TAG_CONTENT` | Содержимое тега имеет неверный type |
| __Implementation Limits__  ||
| `QCBOR_ERR_INT_OVERFLOW`                  | Введите integer, меньшее INT64_MIN |
| `QCBOR_ERR_ARRAY_DECODE_TOO_LONG`         | Array или карта содержит больше элементов, чем можно обработать |
| `QCBOR_ERR_DATE_OVERFLOW` | Дата больше, чем можно обработать |
| `QCBOR_ERR_ARRAY_DECODE_NESTING_TOO_DEEP` | Вложение глубже, чем можно выполнить |
| `QCBOR_ERR_STRING_TOO_LONG` | Обнаружена string длиннее size_t, которая может содержать меньше 4 byte |
| `QCBOR_ERR_TOO_MANY_TAGS` | Вложенность тегов превышает лимит, обычно 4 |
| __Configuration errors__  ||
| `QCBOR_ERR_NO_STRING_ALLOCATOR`        | Встречается string неопределенной длины без настроенного allocator |
| `QCBOR_ERR_MAP_LABEL_TYPE` | Метка карты, не являющаяся string integer |
| `QCBOR_ERR_HALF_PRECISION_DISABLED` | Ввод половинной точности, но отключен в библиотеке QCBOR |
| `QCBOR_ERR_INDEF_LEN_ARRAYS_DISABLED` | Ввод неопределенной длины, но отключен в библиотеке QCBOR |
| `QCBOR_ERR_INDEF_LEN_STRINGS_DISABLED` | Ввод неопределенной длины, но отключен в библиотеке QCBOR |
| `QCBOR_ERR_ALL_FLOAT_DISABLED` | Библиотека, скомпилированная с отключенной поддержкой чисел с плавающей запятой. |
| __Resource исчерпание ресурсов errors__  ||
| `QCBOR_ERR_STRING_ALLOCATE` | allocator string не может выделить больше memory |

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

</details>

**Реализация C:** [qcbor_decode.c:2766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2766)

Источник: [qcbor_decode.c:2762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2762) · [qcbor_decode.h:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-799) · [LMX adapter: document.lm2:10316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10316) · [qcbor_decode.h:979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-979) · [LMX adapter: document.lm2:10316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10316)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_d45699224b6002f6"></a>
## `QCBORDecode_VGetNextConsume`

Получите следующий элемент, полностью воспользовавшись им, если это карта или array.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодера. |
| `pDecodedItem` | `@QCBORItem` | [out] Декодированный элемент CBOR. |

```c
void QCBORDecode_VGetNextConsume ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_VGetNextConsume`](../document.lm2#L10330):**

```lm2
document.binary\qcbor\QCBORDecode_VGetNextConsume(input_pCtx input_pDecodedItem)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращенный pItem аналогичен QCBORDecode_VGetNext(). Если элемент является array или картой, все содержимое array или карты будет использовано, а курсор останется после array или карты.

Если этим используется array или карта, произойдет ошибка, если какой-либо из элементов array или карты окажется ошибочным.

Если элемент является тегом, содержимым которого является array или карта, например, большой float, `pItem` , он будет идентифицировать его как таковой, и содержимое будет использовано, но достоверность тега не будет проверяться, кроме как на предмет правильности формирования.

Чтобы вернуться к декодированию использованного этим содержимого array или карты, декодер необходимо перемотать с помощью QCBORDecode_Rewind().

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

</details>

**Реализация C:** [qcbor_decode.c:3203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3203)

Источник: [qcbor_decode.c:3199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-3199) · [qcbor_decode.h:999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-999) · [LMX adapter: document.lm2:10316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10316) · [qcbor_decode.h:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1022) · [LMX adapter: document.lm2:10316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10316)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_a3fcb4a007d8fc69"></a>
## `QCBORDecode_VPeekNext`

Получите следующий элемент данных, не потребляя его.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBORDecodeContext` | [in] context декодера. |
| `pDecodedItem` | `@QCBORItem` | [out] Декодированный элемент CBOR.  Это то же самое, что QCBORDecode_VGetNext(), но не использует элемент данных. Это смотрит только вперед на один элемент. Повторный вызов будет просто возвращать один и тот же элемент снова и снова.  При этом используется около 200 byte stack, гораздо больше, чем что-либо еще здесь, в qcbor_decode.h, поскольку при этом временно сохраняется копия большей части context декодирования.  Это полезно для того, чтобы заглянуть вперед и определить type элемента данных, чтобы узнать, какую изящную function декодирования для конкретного type следует вызвать или протоколы декодирования, где type более поздних элементов данных зависят от type более ранних.  Ошибка должна быть получена с помощью QCBORDecode_GetError() и проверена на успешность просмотра, прежде чем обращаться к содержимому |

```c
void QCBORDecode_VPeekNext ( QCBORDecodeContext * pCtx , QCBORItem * pDecodedItem )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBORDecode_VPeekNext`](../document.lm2#L10343):**

```lm2
document.binary\qcbor\QCBORDecode_VPeekNext(input_pCtx input_pDecodedItem)
```

<details>
<summary>Подробности из документации библиотеки</summary>

pDecodedItem.

Открытая function, см. заголовок файла qcbor/qcbor_decode.h.

</details>

**Реализация C:** [qcbor_decode.c:2739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2739)

Источник: [qcbor_decode.c:2735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_decode.c&lang=ru#line-2735) · [qcbor_decode.h:1025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1025) · [LMX adapter: document.lm2:10316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10316) · [qcbor_decode.h:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1049) · [LMX adapter: document.lm2:10316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-10316)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_a616d2201b55f6ca"></a>
## `QCBOREncode_AddB64Text`

Вместо этого используйте QCBOREncode_AddTB64Text().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `B64Text` | `UsefulBufC` | Текст Base64 в строке CBOR с семантическим тегом. † |

```c
static void QCBOREncode_AddB64Text ( QCBOREncodeContext * pCtx , UsefulBufC B64Text )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddB64Text`](../document.lm2#L11158):**

```lm2
document.binary\qcbor\QCBOREncode_AddB64Text(input_pCtx input_B64Text)
```

**Реализация в заголовке:** [qcbor_encode.h:3750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3750) · [LMX adapter: document.lm2:11151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11151)

Источник: [qcbor_encode.h:2422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2422) · [LMX adapter: document.lm2:11151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11151) · [qcbor_encode.h:2424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2424) · [LMX adapter: document.lm2:11151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11151)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_7ba1112261d1cc6d"></a>
## `QCBOREncode_AddB64TextToMap`

Вместо этого используйте QCBOREncode_AddTB64TextToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `B64Text` | `UsefulBufC` | Текст Base64 в строке CBOR с семантическим тегом. † |

```c
static void QCBOREncode_AddB64TextToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC B64Text )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddB64TextToMap`](../document.lm2#L11453):**

```lm2
document.binary\qcbor\QCBOREncode_AddB64TextToMap(input_pCtx input_szLabel input_B64Text)
```

**Реализация в заголовке:** [qcbor_encode.h:3756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3756) · [LMX adapter: document.lm2:11444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11444)

Источник: [qcbor_encode.h:2426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2426) · [LMX adapter: document.lm2:11444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11444) · [qcbor_encode.h:2428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2428) · [LMX adapter: document.lm2:11444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11444)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_3b823661a0dadfe3"></a>
## `QCBOREncode_AddB64TextToMapN`

Вместо этого используйте QCBOREncode_AddTB64TextToMapN().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `B64Text` | `UsefulBufC` | Текст Base64 в строке CBOR с семантическим тегом. † |

```c
static void QCBOREncode_AddB64TextToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC B64Text )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddB64TextToMapN`](../document.lm2#L12356):**

```lm2
document.binary\qcbor\QCBOREncode_AddB64TextToMapN(input_pCtx input_nLabel input_B64Text)
```

**Реализация в заголовке:** [qcbor_encode.h:3764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3764) · [LMX adapter: document.lm2:12347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12347)

Источник: [qcbor_encode.h:2430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2430) · [LMX adapter: document.lm2:12347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12347) · [qcbor_encode.h:2432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2432) · [LMX adapter: document.lm2:12347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12347)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_64240c88dd3bdd07"></a>
## `QCBOREncode_AddB64URLText`

Вместо этого используйте QCBOREncode_AddTB64URLText().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `B64Text` | `UsefulBufC` | Текст Base64 в строке CBOR с семантическим тегом. † |

```c
static void QCBOREncode_AddB64URLText ( QCBOREncodeContext * pCtx , UsefulBufC B64Text )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddB64URLText`](../document.lm2#L11165):**

```lm2
document.binary\qcbor\QCBOREncode_AddB64URLText(input_pCtx input_B64Text)
```

**Реализация в заголовке:** [qcbor_encode.h:3805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3805) · [LMX adapter: document.lm2:11151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11151)

Источник: [qcbor_encode.h:2434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2434) · [LMX adapter: document.lm2:11151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11151) · [qcbor_encode.h:2436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2436) · [LMX adapter: document.lm2:11151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11151)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_121a34921b0888d9"></a>
## `QCBOREncode_AddB64URLTextToMap`

Вместо этого используйте QCBOREncode_AddTB64URLTextToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `B64Text` | `UsefulBufC` | Текст Base64 в строке CBOR с семантическим тегом. † |

```c
static void QCBOREncode_AddB64URLTextToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC B64Text )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddB64URLTextToMap`](../document.lm2#L11461):**

```lm2
document.binary\qcbor\QCBOREncode_AddB64URLTextToMap(input_pCtx input_szLabel input_B64Text)
```

**Реализация в заголовке:** [qcbor_encode.h:3811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3811) · [LMX adapter: document.lm2:11444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11444)

Источник: [qcbor_encode.h:2438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2438) · [LMX adapter: document.lm2:11444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11444) · [qcbor_encode.h:2440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2440) · [LMX adapter: document.lm2:11444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11444)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_1c1b9df43a2c9bf8"></a>
## `QCBOREncode_AddB64URLTextToMapN`

Вместо этого используйте QCBOREncode_AddTB64URLTextToMapN().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `B64Text` | `UsefulBufC` | Текст Base64 в строке CBOR с семантическим тегом. † |

```c
static void QCBOREncode_AddB64URLTextToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC B64Text )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddB64URLTextToMapN`](../document.lm2#L12364):**

```lm2
document.binary\qcbor\QCBOREncode_AddB64URLTextToMapN(input_pCtx input_nLabel input_B64Text)
```

**Реализация в заголовке:** [qcbor_encode.h:3822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3822) · [LMX adapter: document.lm2:12347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12347)

Источник: [qcbor_encode.h:2444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2444) · [LMX adapter: document.lm2:12347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12347) · [qcbor_encode.h:2446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2446) · [LMX adapter: document.lm2:12347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12347)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_8c3310b3d1c98fb6"></a>
## `QCBOREncode_AddBigFloat`

Вместо этого используйте QCBOREncode_AddTBigFloat().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nMantissa` | `int64_t` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `nBase2Exponent` | `int64_t` | Двоичный показатель степени значения big-float в CBOR. † |

```c
static void QCBOREncode_AddBigFloat ( QCBOREncodeContext * pCtx , int64_t nMantissa , int64_t nBase2Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddBigFloat`](../document.lm2#L12629):**

```lm2
document.binary\qcbor\QCBOREncode_AddBigFloat(input_pCtx input_nMantissa input_nBase2Exponent)
```

**Реализация в заголовке:** [qcbor_encode.h:3527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3527) · [LMX adapter: document.lm2:12621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12621)

Источник: [qcbor_encode.h:2366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2366) · [LMX adapter: document.lm2:12621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12621) · [qcbor_encode.h:2368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2368) · [LMX adapter: document.lm2:12621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12621)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_8db36298ed9b31f1"></a>
## `QCBOREncode_AddBigFloatBigNum`

Вместо этого используйте QCBOREncode_AddTBigFloatBigNum().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `Mantissa` | `UsefulBufC` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `bIsNegative` | `native_bool` | Знак кодируемого или декодируемого большого числового значения. † |
| `nBase2Exponent` | `int64_t` | Двоичный показатель степени значения big-float в CBOR. † |

```c
static void QCBOREncode_AddBigFloatBigNum ( QCBOREncodeContext * pCtx , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase2Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddBigFloatBigNum`](../document.lm2#L11321):**

```lm2
document.binary\qcbor\QCBOREncode_AddBigFloatBigNum(input_pCtx input_Mantissa input_bIsNegative input_nBase2Exponent)
```

**Реализация в заголовке:** [qcbor_encode.h:3620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3620) · [LMX adapter: document.lm2:11310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11310)

Источник: [qcbor_encode.h:2386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2386) · [LMX adapter: document.lm2:11310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11310) · [qcbor_encode.h:2388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2388) · [LMX adapter: document.lm2:11310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11310)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_37ca9dadc56ab263"></a>
## `QCBOREncode_AddBigFloatBigNumToMap`

Вместо этого используйте QCBOREncode_AddTBigFloatBigNumToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `Mantissa` | `UsefulBufC` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `bIsNegative` | `native_bool` | Знак кодируемого или декодируемого большого числового значения. † |
| `nBase2Exponent` | `int64_t` | Двоичный показатель степени значения big-float в CBOR. † |

```c
static void QCBOREncode_AddBigFloatBigNumToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase2Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddBigFloatBigNumToMap`](../document.lm2#L11631):**

```lm2
document.binary\qcbor\QCBOREncode_AddBigFloatBigNumToMap(input_pCtx input_szLabel input_Mantissa input_bIsNegative input_nBase2Exponent)
```

**Реализация в заголовке:** [qcbor_encode.h:3632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3632) · [LMX adapter: document.lm2:11618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11618)

Источник: [qcbor_encode.h:2393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2393) · [LMX adapter: document.lm2:11618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11618) · [qcbor_encode.h:2395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2395) · [LMX adapter: document.lm2:11618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11618)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_8cc94a0cb03f6ac6"></a>
## `QCBOREncode_AddBigFloatBigNumToMapN`

Вместо этого используйте QCBOREncode_AddTBigFloatBigNumToMapN().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `Mantissa` | `UsefulBufC` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `bIsNegative` | `native_bool` | Знак кодируемого или декодируемого большого числового значения. † |
| `nBase2Exponent` | `int64_t` | Двоичный показатель степени значения big-float в CBOR. † |

```c
static void QCBOREncode_AddBigFloatBigNumToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase2Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddBigFloatBigNumToMapN`](../document.lm2#L12510):**

```lm2
document.binary\qcbor\QCBOREncode_AddBigFloatBigNumToMapN(input_pCtx input_nLabel input_Mantissa input_bIsNegative input_nBase2Exponent)
```

**Реализация в заголовке:** [qcbor_encode.h:3647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3647) · [LMX adapter: document.lm2:12497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12497)

Источник: [qcbor_encode.h:2401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2401) · [LMX adapter: document.lm2:12497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12497) · [qcbor_encode.h:2403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2403) · [LMX adapter: document.lm2:12497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12497)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_27d3ed680c38701d"></a>
## `QCBOREncode_AddBigFloatToMap`

Вместо этого используйте QCBOREncode_AddTBigFloatToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `nMantissa` | `int64_t` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `nBase2Exponent` | `int64_t` | Двоичный показатель степени значения big-float в CBOR. † |

```c
static void QCBOREncode_AddBigFloatToMap ( QCBOREncodeContext * pCtx , const char * szLabel , int64_t nMantissa , int64_t nBase2Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddBigFloatToMap`](../document.lm2#L11819):**

```lm2
document.binary\qcbor\QCBOREncode_AddBigFloatToMap(input_pCtx input_szLabel input_nMantissa input_nBase2Exponent)
```

**Реализация в заголовке:** [qcbor_encode.h:3538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3538) · [LMX adapter: document.lm2:11809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11809)

Источник: [qcbor_encode.h:2372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2372) · [LMX adapter: document.lm2:11809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11809) · [qcbor_encode.h:2374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2374) · [LMX adapter: document.lm2:11809](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11809)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_2ddc351002304c94"></a>
## `QCBOREncode_AddBigFloatToMapN`

Вместо этого используйте QCBOREncode_AddTBigFloatToMapN().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `nMantissa` | `int64_t` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `nBase2Exponent` | `int64_t` | Двоичный показатель степени значения big-float в CBOR. † |

```c
static void QCBOREncode_AddBigFloatToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , int64_t nMantissa , int64_t nBase2Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddBigFloatToMapN`](../document.lm2#L12656):**

```lm2
document.binary\qcbor\QCBOREncode_AddBigFloatToMapN(input_pCtx input_nLabel input_nMantissa input_nBase2Exponent)
```

**Реализация в заголовке:** [qcbor_encode.h:3551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3551) · [LMX adapter: document.lm2:12647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12647)

Источник: [qcbor_encode.h:2379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2379) · [LMX adapter: document.lm2:12647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12647) · [qcbor_encode.h:2381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2381) · [LMX adapter: document.lm2:12647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12647)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_b3c4a47ced47db59"></a>
## `QCBOREncode_AddBinaryUUID`

Вместо этого используйте QCBOREncode_AddTBinaryUUID().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `Bytes` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddBinaryUUID ( QCBOREncodeContext * pCtx , UsefulBufC Bytes )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddBinaryUUID`](../document.lm2#L11194):**

```lm2
document.binary\qcbor\QCBOREncode_AddBinaryUUID(input_pCtx input_Bytes)
```

**Реализация в заголовке:** [qcbor_encode.h:3149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3149) · [LMX adapter: document.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11187)

Источник: [qcbor_encode.h:2280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2280) · [LMX adapter: document.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11187) · [qcbor_encode.h:2282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2282) · [LMX adapter: document.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11187)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_f96b159b6b25f8b2"></a>
## `QCBOREncode_AddBinaryUUIDToMap`

Вместо этого используйте QCBOREncode_AddTBinaryUUIDToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `Bytes` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddBinaryUUIDToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Bytes )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddBinaryUUIDToMap`](../document.lm2#L11495):**

```lm2
document.binary\qcbor\QCBOREncode_AddBinaryUUIDToMap(input_pCtx input_szLabel input_Bytes)
```

**Реализация в заголовке:** [qcbor_encode.h:3155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3155) · [LMX adapter: document.lm2:11486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11486)

Источник: [qcbor_encode.h:2284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2284) · [LMX adapter: document.lm2:11486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11486) · [qcbor_encode.h:2286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2286) · [LMX adapter: document.lm2:11486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11486)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_fdfa761053be03b3"></a>
## `QCBOREncode_AddBinaryUUIDToMapN`

Вместо этого используйте QCBOREncode_AddTBinaryUUIDToMapN().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `Bytes` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddBinaryUUIDToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC Bytes )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddBinaryUUIDToMapN`](../document.lm2#L12398):**

```lm2
document.binary\qcbor\QCBOREncode_AddBinaryUUIDToMapN(input_pCtx input_nLabel input_Bytes)
```

**Реализация в заголовке:** [qcbor_encode.h:3163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3163) · [LMX adapter: document.lm2:12389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12389)

Источник: [qcbor_encode.h:2288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2288) · [LMX adapter: document.lm2:12389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12389) · [qcbor_encode.h:2290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2290) · [LMX adapter: document.lm2:12389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12389)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_8163573b9a7410f4"></a>
## `QCBOREncode_AddBool`

Добавьте стандартное boolean значение.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, к которому нужно добавить boolean значение. |
| `b` | `native_bool` | [in] true или false из @c <stdbool.h>.  Добавляет boolean значение как основной type CBOR 7.  Обработка ошибок аналогична QCBOREncode_AddInt64(). |

```c
static void QCBOREncode_AddBool ( QCBOREncodeContext * pCtx , bool b )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddBool`](../document.lm2#L12929):**

```lm2
document.binary\qcbor\QCBOREncode_AddBool(input_pCtx input_b)
```

**Реализация в заголовке:** [qcbor_encode.h:4068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4068) · [LMX adapter: document.lm2:12921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12921)

Источник: [qcbor_encode.h:1540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1540) · [LMX adapter: document.lm2:12921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12921) · [qcbor_encode.h:1551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1551) · [LMX adapter: document.lm2:12921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12921)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_0ed7036221e72333"></a>
## `QCBOREncode_AddBoolToMap`

Вместо этого используйте QCBOREncode_AddBoolToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `b` | `native_bool` | Логическое значение, добавляемое в кодирование CBOR. † |

```c
static void QCBOREncode_AddBoolToMap ( QCBOREncodeContext * pCtx , const char * szLabel , bool b )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddBoolToMap`](../document.lm2#L11833):**

```lm2
document.binary\qcbor\QCBOREncode_AddBoolToMap(input_pCtx input_szLabel input_b)
```

**Реализация в заголовке:** [qcbor_encode.h:4085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4085) · [LMX adapter: document.lm2:11824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11824)

Источник: [qcbor_encode.h:2498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2498) · [LMX adapter: document.lm2:11824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11824) · [qcbor_encode.h:2500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2500) · [LMX adapter: document.lm2:11824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11824)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_5a9877ad6416b160"></a>
## `QCBOREncode_AddBoolToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `b` | `native_bool` | Логическое значение, добавляемое в кодирование CBOR. † |

```c
static void QCBOREncode_AddBoolToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , bool b )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddBoolToMapN`](../document.lm2#L12669):**

```lm2
document.binary\qcbor\QCBOREncode_AddBoolToMapN(input_pCtx input_nLabel input_b)
```

**Реализация в заголовке:** [qcbor_encode.h:4091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4091) · [LMX adapter: document.lm2:12661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12661)

Источник: [qcbor_encode.h:1557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1557) · [LMX adapter: document.lm2:12661](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12661)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_0053932039d23dda"></a>
## `QCBOREncode_AddBoolToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `b` | `native_bool` | Логическое значение, добавляемое в кодирование CBOR. † |

```c
static void QCBOREncode_AddBoolToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , bool b )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddBoolToMapSZ`](../document.lm2#L11840):**

```lm2
document.binary\qcbor\QCBOREncode_AddBoolToMapSZ(input_pCtx input_szLabel input_b)
```

**Реализация в заголовке:** [qcbor_encode.h:4078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4078) · [LMX adapter: document.lm2:11824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11824)

Источник: [qcbor_encode.h:1554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1554) · [LMX adapter: document.lm2:11824](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11824)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_123eb2a2fe9749e8"></a>
## `QCBOREncode_AddBytes`

Добавьте string byte в закодированный вывод.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, в который добавляются byte. |
| `Bytes` | `UsefulBufC` | [in] pointer и длина входных данных.  Просто добавляет byte к закодированному выводу как основной type CBOR 2.  При вызове с `Bytes.len`, равным 0, будет добавлена ​​пустая string. Когда `Bytes.len` — 0, `Bytes.ptr` , может быть `NULL.`  Обработка ошибок аналогична QCBOREncode_AddInt64(). |

```c
static void QCBOREncode_AddBytes ( QCBOREncodeContext * pCtx , UsefulBufC Bytes )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddBytes`](../document.lm2#L11203):**

```lm2
document.binary\qcbor\QCBOREncode_AddBytes(input_pCtx input_Bytes)
```

**Реализация в заголовке:** [qcbor_encode.h:3042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3042) · [LMX adapter: document.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11187)

Источник: [qcbor_encode.h:868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-868) · [LMX adapter: document.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11187) · [qcbor_encode.h:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-882) · [LMX adapter: document.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11187)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_da18987150e50bfc"></a>
## `QCBOREncode_AddBytesLenOnly`

Полуприватный method, позволяющий добавить только type и длину байтовой string.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context для инициализации. |
| `Bytes` | `UsefulBufC` | [in] pointer и длина входных данных.  Это будет удалено в QCBOR 2.0. . Это никогда не было публичной function.  Это то же самое, что и QCBOREncode_AddBytes(), за исключением того, что добавляется только кодировка CBOR для type и длины. На самом деле он не добавляет byte. На самом деле вы не можете создать правильный CBOR с помощью этого и остальной части этого API. Он используется только в особом случае, когда действительный CBOR создается вручную путем ввода этого type и длины, а затем добавления фактических byte. В частности, когда необходим только хэш закодированного CBOR, где type и заголовок хэшируются отдельно, а затем хэшируются byte. Это позволяет реализовать COSE Sign1 только с одной копией payload в output buffer, а не с двумя, что примерно вдвое сокращает использование memory.  Это используется только в этом странном случае, но это поддерживаемая протестированная function для QCBOR 1.0.  . См. также QCBOREncode_EncodeHead(). |

```c
static void QCBOREncode_AddBytesLenOnly ( QCBOREncodeContext * pCtx , UsefulBufC Bytes )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddBytesLenOnly`](../document.lm2#L11218):**

```lm2
document.binary\qcbor\QCBOREncode_AddBytesLenOnly(input_pCtx input_Bytes)
```

**Реализация в заголовке:** [qcbor_encode.h:3092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3092) · [LMX adapter: document.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11187)

Источник: [qcbor_encode.h:2637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2637) · [LMX adapter: document.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11187) · [qcbor_encode.h:2662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2662) · [LMX adapter: document.lm2:11187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11187)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_8da220cfb562480a"></a>
## `QCBOREncode_AddBytesLenOnlyToMap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `Bytes` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddBytesLenOnlyToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Bytes )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddBytesLenOnlyToMap`](../document.lm2#L11502):**

```lm2
document.binary\qcbor\QCBOREncode_AddBytesLenOnlyToMap(input_pCtx input_szLabel input_Bytes)
```

**Реализация в заголовке:** [qcbor_encode.h:3099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3099) · [LMX adapter: document.lm2:11486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11486)

Источник: [qcbor_encode.h:2666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2666) · [LMX adapter: document.lm2:11486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11486)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_b2b48ccfc2b1282e"></a>
## `QCBOREncode_AddBytesLenOnlyToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `Bytes` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddBytesLenOnlyToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC Bytes )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddBytesLenOnlyToMapN`](../document.lm2#L12405):**

```lm2
document.binary\qcbor\QCBOREncode_AddBytesLenOnlyToMapN(input_pCtx input_nLabel input_Bytes)
```

**Реализация в заголовке:** [qcbor_encode.h:3108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3108) · [LMX adapter: document.lm2:12389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12389)

Источник: [qcbor_encode.h:2671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2671) · [LMX adapter: document.lm2:12389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12389)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_b183e9e1084f0b3a"></a>
## `QCBOREncode_AddBytesToMap`

Вместо этого используйте QCBOREncode_AddBytesToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `Bytes` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddBytesToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Bytes )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddBytesToMap`](../document.lm2#L11510):**

```lm2
document.binary\qcbor\QCBOREncode_AddBytesToMap(input_pCtx input_szLabel input_Bytes)
```

**Реализация в заголовке:** [qcbor_encode.h:3058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3058) · [LMX adapter: document.lm2:11486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11486)

Источник: [qcbor_encode.h:2276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2276) · [LMX adapter: document.lm2:11486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11486) · [qcbor_encode.h:2278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2278) · [LMX adapter: document.lm2:11486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11486)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_719be8c075a64963"></a>
## `QCBOREncode_AddBytesToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `Bytes` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddBytesToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC Bytes )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddBytesToMapN`](../document.lm2#L12412):**

```lm2
document.binary\qcbor\QCBOREncode_AddBytesToMapN(input_pCtx input_nLabel input_Bytes)
```

**Реализация в заголовке:** [qcbor_encode.h:3064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3064) · [LMX adapter: document.lm2:12389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12389)

Источник: [qcbor_encode.h:888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-888) · [LMX adapter: document.lm2:12389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12389)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_f436095f1c2aca57"></a>
## `QCBOREncode_AddBytesToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `Bytes` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddBytesToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Bytes )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddBytesToMapSZ`](../document.lm2#L11517):**

```lm2
document.binary\qcbor\QCBOREncode_AddBytesToMapSZ(input_pCtx input_szLabel input_Bytes)
```

**Реализация в заголовке:** [qcbor_encode.h:3049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3049) · [LMX adapter: document.lm2:11486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11486)

Источник: [qcbor_encode.h:885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-885) · [LMX adapter: document.lm2:11486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11486)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_e7c7fa8af9fc6ed3"></a>
## `QCBOREncode_AddDateEpoch`

Вместо этого используйте QCBOREncode_AddTDateEpoch().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nDate` | `int64_t` | Дата эпохи для кодирования, измеренная в секундах с 1970-01-01 UTC. † |

```c
static void QCBOREncode_AddDateEpoch ( QCBOREncodeContext * pCtx , int64_t nDate )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddDateEpoch`](../document.lm2#L12269):**

```lm2
document.binary\qcbor\QCBOREncode_AddDateEpoch(input_pCtx input_nDate)
```

**Реализация в заголовке:** [qcbor_encode.h:2984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2984) · [LMX adapter: document.lm2:12262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12262)

Источник: [qcbor_encode.h:2264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2264) · [LMX adapter: document.lm2:12262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12262) · [qcbor_encode.h:2266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2266) · [LMX adapter: document.lm2:12262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12262) · [qcbor_encode.h:2264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2264) · [LMX adapter: document.lm2:12262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12262)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_16382eae73da181b"></a>
## `QCBOREncode_AddDateEpochToMap`

Вместо этого используйте QCBOREncode_AddTDateEpochToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `nDate` | `int64_t` | Дата эпохи для кодирования, измеренная в секундах с 1970-01-01 UTC. † |

```c
static void QCBOREncode_AddDateEpochToMap ( QCBOREncodeContext * pCtx , const char * szLabel , int64_t nDate )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddDateEpochToMap`](../document.lm2#L11770):**

```lm2
document.binary\qcbor\QCBOREncode_AddDateEpochToMap(input_pCtx input_szLabel input_nDate)
```

**Реализация в заголовке:** [qcbor_encode.h:2991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2991) · [LMX adapter: document.lm2:11761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11761)

Источник: [qcbor_encode.h:2268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2268) · [LMX adapter: document.lm2:11761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11761) · [qcbor_encode.h:2270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2270) · [LMX adapter: document.lm2:11761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11761) · [qcbor_encode.h:2268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2268) · [LMX adapter: document.lm2:11761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11761)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_035901e701535699"></a>
## `QCBOREncode_AddDateEpochToMapN`

Вместо этого используйте QCBOREncode_AddTDateEpochToMapN().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `nDate` | `int64_t` | Дата эпохи для кодирования, измеренная в секундах с 1970-01-01 UTC. † |

```c
static void QCBOREncode_AddDateEpochToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , int64_t nDate )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddDateEpochToMapN`](../document.lm2#L12594):**

```lm2
document.binary\qcbor\QCBOREncode_AddDateEpochToMapN(input_pCtx input_nLabel input_nDate)
```

**Реализация в заголовке:** [qcbor_encode.h:3000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3000) · [LMX adapter: document.lm2:12586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12586)

Источник: [qcbor_encode.h:2272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2272) · [LMX adapter: document.lm2:12586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12586) · [qcbor_encode.h:2274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2274) · [LMX adapter: document.lm2:12586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12586) · [qcbor_encode.h:2272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2272) · [LMX adapter: document.lm2:12586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12586)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_552b731ae8681f2c"></a>
## `QCBOREncode_AddDateString`

Вместо этого используйте QCBOREncode_AddTDateString().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szDate` | `const: @char` | Текст даты и времени для строки даты CBOR. † |

```c
static void QCBOREncode_AddDateString ( QCBOREncodeContext * pCtx , const char * szDate )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddDateString`](../document.lm2#L11333):**

```lm2
document.binary\qcbor\QCBOREncode_AddDateString(input_pCtx input_szDate)
```

**Реализация в заголовке:** [qcbor_encode.h:3972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3972) · [LMX adapter: document.lm2:11326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11326)

Источник: [qcbor_encode.h:2482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2482) · [LMX adapter: document.lm2:11326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11326) · [qcbor_encode.h:2484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2484) · [LMX adapter: document.lm2:11326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11326)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_3fc331892ef1abe2"></a>
## `QCBOREncode_AddDateStringToMap`

Вместо этого используйте QCBOREncode_AddTDateStringToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `szDate` | `const: @char` | Текст даты и времени для строки даты CBOR. † |

```c
static void QCBOREncode_AddDateStringToMap ( QCBOREncodeContext * pCtx , const char * szLabel , const char * szDate )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddDateStringToMap`](../document.lm2#L11644):**

```lm2
document.binary\qcbor\QCBOREncode_AddDateStringToMap(input_pCtx input_szLabel input_szDate)
```

**Реализация в заголовке:** [qcbor_encode.h:3978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3978) · [LMX adapter: document.lm2:11636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11636)

Источник: [qcbor_encode.h:2486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2486) · [LMX adapter: document.lm2:11636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11636) · [qcbor_encode.h:2488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2488) · [LMX adapter: document.lm2:11636](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11636)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_0344642129de2da8"></a>
## `QCBOREncode_AddDateStringToMapN`

Вместо этого используйте QCBOREncode_AddTDateStringToMapN.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `szDate` | `const: @char` | Текст даты и времени для строки даты CBOR. † |

```c
static void QCBOREncode_AddDateStringToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , const char * szDate )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddDateStringToMapN`](../document.lm2#L12524):**

```lm2
document.binary\qcbor\QCBOREncode_AddDateStringToMapN(input_pCtx input_nLabel input_szDate)
```

**Реализация в заголовке:** [qcbor_encode.h:3986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3986) · [LMX adapter: document.lm2:12515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12515)

Источник: [qcbor_encode.h:2492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2492) · [LMX adapter: document.lm2:12515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12515) · [qcbor_encode.h:2494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2494) · [LMX adapter: document.lm2:12515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12515)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_de03b68b2e90f32d"></a>
## `QCBOREncode_AddDecimalFraction`

Вместо этого используйте QCBOREncode_AddTDecimalFraction().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nMantissa` | `int64_t` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `nBase10Exponent` | `int64_t` | Десятичный показатель степени дробного значения CBOR. † |

```c
static void QCBOREncode_AddDecimalFraction ( QCBOREncodeContext * pCtx , int64_t nMantissa , int64_t nBase10Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddDecimalFraction`](../document.lm2#L12617):**

```lm2
document.binary\qcbor\QCBOREncode_AddDecimalFraction(input_pCtx input_nMantissa input_nBase10Exponent)
```

**Реализация в заголовке:** [qcbor_encode.h:3346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3346) · [LMX adapter: document.lm2:12609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12609)

Источник: [qcbor_encode.h:2323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2323) · [LMX adapter: document.lm2:12609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12609) · [qcbor_encode.h:2325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2325) · [LMX adapter: document.lm2:12609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12609)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_67abd936248ab31a"></a>
## `QCBOREncode_AddDecimalFractionBigNum`

Вместо этого используйте QCBOREncode_AddTDecimalFractionBigNum().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `Mantissa` | `UsefulBufC` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `bIsNegative` | `native_bool` | Знак кодируемого или декодируемого большого числового значения. † |
| `nBase10Exponent` | `int64_t` | Десятичный показатель степени дробного значения CBOR. † |

```c
static void QCBOREncode_AddDecimalFractionBigNum ( QCBOREncodeContext * pCtx , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase10Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddDecimalFractionBigNum`](../document.lm2#L11306):**

```lm2
document.binary\qcbor\QCBOREncode_AddDecimalFractionBigNum(input_pCtx input_Mantissa input_bIsNegative input_nBase10Exponent)
```

**Реализация в заголовке:** [qcbor_encode.h:3438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3438) · [LMX adapter: document.lm2:11295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11295)

Источник: [qcbor_encode.h:2343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2343) · [LMX adapter: document.lm2:11295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11295) · [qcbor_encode.h:2345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2345) · [LMX adapter: document.lm2:11295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11295)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_3ce5209b9d31312a"></a>
## `QCBOREncode_AddDecimalFractionBigNumToMapN`

Вместо этого используйте QCBOREncode_AddTDecimalFractionBigNumToMapN().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `Mantissa` | `UsefulBufC` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `bIsNegative` | `native_bool` | Знак кодируемого или декодируемого большого числового значения. † |
| `nBase10Exponent` | `int64_t` | Десятичный показатель степени дробного значения CBOR. † |

```c
static void QCBOREncode_AddDecimalFractionBigNumToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase10Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddDecimalFractionBigNumToMapN`](../document.lm2#L12493):**

```lm2
document.binary\qcbor\QCBOREncode_AddDecimalFractionBigNumToMapN(input_pCtx input_nLabel input_Mantissa input_bIsNegative input_nBase10Exponent)
```

**Реализация в заголовке:** [qcbor_encode.h:3466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3466) · [LMX adapter: document.lm2:12480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12480)

Источник: [qcbor_encode.h:2358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2358) · [LMX adapter: document.lm2:12480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12480) · [qcbor_encode.h:2360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2360) · [LMX adapter: document.lm2:12480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12480)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_44f8bfbd2287a318"></a>
## `QCBOREncode_AddDecimalFractionBigNumToMapSZ`

Вместо этого используйте QCBOREncode_AddTDecimalFractionBigNumToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `Mantissa` | `UsefulBufC` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `bIsNegative` | `native_bool` | Знак кодируемого или декодируемого большого числового значения. † |
| `nBase10Exponent` | `int64_t` | Десятичный показатель степени дробного значения CBOR. † |

```c
static void QCBOREncode_AddDecimalFractionBigNumToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase10Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddDecimalFractionBigNumToMapSZ`](../document.lm2#L11614):**

```lm2
document.binary\qcbor\QCBOREncode_AddDecimalFractionBigNumToMapSZ(input_pCtx input_szLabel input_Mantissa input_bIsNegative input_nBase10Exponent)
```

**Реализация в заголовке:** [qcbor_encode.h:3451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3451) · [LMX adapter: document.lm2:11601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11601)

Источник: [qcbor_encode.h:2350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2350) · [LMX adapter: document.lm2:11601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11601) · [qcbor_encode.h:2352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2352) · [LMX adapter: document.lm2:11601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11601)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_7a7cb70cfd82e704"></a>
## `QCBOREncode_AddDecimalFractionToMap`

Вместо этого используйте QCBOREncode_AddTDecimalFractionToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `nMantissa` | `int64_t` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `nBase10Exponent` | `int64_t` | Десятичный показатель степени дробного значения CBOR. † |

```c
static void QCBOREncode_AddDecimalFractionToMap ( QCBOREncodeContext * pCtx , const char * szLabel , int64_t nMantissa , int64_t nBase10Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddDecimalFractionToMap`](../document.lm2#L11805):**

```lm2
document.binary\qcbor\QCBOREncode_AddDecimalFractionToMap(input_pCtx input_szLabel input_nMantissa input_nBase10Exponent)
```

**Реализация в заголовке:** [qcbor_encode.h:3357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3357) · [LMX adapter: document.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11795)

Источник: [qcbor_encode.h:2329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2329) · [LMX adapter: document.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11795) · [qcbor_encode.h:2331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2331) · [LMX adapter: document.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11795)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_b0ed83355d8a7fbf"></a>
## `QCBOREncode_AddDecimalFractionToMapN`

Вместо этого используйте QCBOREncode_AddTDecimalFractionToMapN().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `nMantissa` | `int64_t` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `nBase10Exponent` | `int64_t` | Десятичный показатель степени дробного значения CBOR. † |

```c
static void QCBOREncode_AddDecimalFractionToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , int64_t nMantissa , int64_t nBase10Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddDecimalFractionToMapN`](../document.lm2#L12643):**

```lm2
document.binary\qcbor\QCBOREncode_AddDecimalFractionToMapN(input_pCtx input_nLabel input_nMantissa input_nBase10Exponent)
```

**Реализация в заголовке:** [qcbor_encode.h:3370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3370) · [LMX adapter: document.lm2:12634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12634)

Источник: [qcbor_encode.h:2336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2336) · [LMX adapter: document.lm2:12634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12634) · [qcbor_encode.h:2338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2338) · [LMX adapter: document.lm2:12634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12634)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_22e9f0f1c56f8760"></a>
## `QCBOREncode_AddDouble`

Добавьте число с плавающей запятой точностью double к закодированному выводу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, в который нужно добавить double. |
| `dNum` | `double` | [in] Добавляемый номер точности double.  При этом кодируется и выводится число с плавающей запятой с точностью double. Используется основной type CBOR 7.  Это реализует предпочтительную сериализацию, выборочно кодируя число с плавающей запятой с точностью double как с точностью double, single precision или половинной точностью. Бесконечность, NaN и ноль всегда кодируются с половинной точностью. Если при преобразовании в половинную точность точность не будет потеряна, то она будет преобразована и закодирована. Если нет и при преобразовании в single precision точность не будет потеряна, то она будет преобразована и закодирована. Если нет, то преобразование не выполняется и кодируется с точностью double.  Числа с плавающей запятой половинной точности занимают два byte, что вдвое меньше, чем у single precision, и четверть точности double. Таким образом, предпочтительная сериализация может уменьшить размер сообщения до четверти исходного, если большинство значений равны нулю, бесконечности или NaN.  При декодировании QCBOR возвращает эти значения с точностью double, даже если они были закодированы с одинарной или половинной точностью.  При компиляции QCBOR можно отключить предпочтительную сериализацию. В этом случае это работает так же, как QCBOREncode_AddDoubleNoPreferred().  Обработка ошибок аналогична QCBOREncode_AddInt64().  См. также QCBOREncode_AddDoubleNoPreferred(), QCBOREncode_AddFloat()  и QCBOREncode_AddFloatNoPreferred() и `Floating`-Point. |

```c
static void QCBOREncode_AddDouble ( QCBOREncodeContext * pCtx , double dNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddDouble`](../document.lm2#L12224):**

```lm2
document.binary\qcbor\QCBOREncode_AddDouble(input_pCtx input_dNum)
```

**Реализация в заголовке:** [qcbor_encode.h:2831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2831) · [LMX adapter: document.lm2:12204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12204)

Источник: [qcbor_encode.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-630) · [LMX adapter: document.lm2:12204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12204) · [qcbor_encode.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-667) · [LMX adapter: document.lm2:12204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12204)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_44f541a9cdb257ab"></a>
## `QCBOREncode_AddDoubleNoPreferred`

Добавьте число с плавающей запятой точностью double без предпочтительной кодировки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, в который нужно добавить double. |
| `dNum` | `double` | [in] Добавляемый номер точности double.  При этом число всегда выводится с точностью 64-bit double. Предпочтительная сериализация не используется.  Обработка ошибок аналогична QCBOREncode_AddInt64().  См. также QCBOREncode_AddDouble(), QCBOREncode_AddFloat(),  и QCBOREncode_AddFloatNoPreferred() и `Floating`-Point. |

```c
static void QCBOREncode_AddDoubleNoPreferred ( QCBOREncodeContext * pCtx , double dNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddDoubleNoPreferred`](../document.lm2#L12233):**

```lm2
document.binary\qcbor\QCBOREncode_AddDoubleNoPreferred(input_pCtx input_dNum)
```

**Реализация в заголовке:** [qcbor_encode.h:2814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2814) · [LMX adapter: document.lm2:12204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12204)

Источник: [qcbor_encode.h:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-699) · [LMX adapter: document.lm2:12204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12204) · [qcbor_encode.h:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-714) · [LMX adapter: document.lm2:12204](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12204)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_a50fb9c72b6b14b7"></a>
## `QCBOREncode_AddDoubleNoPreferredToMap`

Вместо этого используйте QCBOREncode_AddDoubleNoPreferredToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `dNum` | `double` | Число с плавающей точкой для кодирования как элемент CBOR или значение элемента карты. † |

```c
static void QCBOREncode_AddDoubleNoPreferredToMap ( QCBOREncodeContext * pCtx , const char * szLabel , double dNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddDoubleNoPreferredToMap`](../document.lm2#L11698):**

```lm2
document.binary\qcbor\QCBOREncode_AddDoubleNoPreferredToMap(input_pCtx input_szLabel input_dNum)
```

**Реализация в заголовке:** [qcbor_encode.h:2909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2909) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11689)

Источник: [qcbor_encode.h:2255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2255) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11689) · [qcbor_encode.h:2257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2257) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11689) · [qcbor_encode.h:2255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2255) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11689)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_e7c6824ddc443109"></a>
## `QCBOREncode_AddDoubleNoPreferredToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `dNum` | `double` | Число с плавающей точкой для кодирования как элемент CBOR или значение элемента карты. † |

```c
static void QCBOREncode_AddDoubleNoPreferredToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , double dNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddDoubleNoPreferredToMapN`](../document.lm2#L12549):**

```lm2
document.binary\qcbor\QCBOREncode_AddDoubleNoPreferredToMapN(input_pCtx input_nLabel input_dNum)
```

**Реализация в заголовке:** [qcbor_encode.h:2915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2915) · [LMX adapter: document.lm2:12541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12541)

Источник: [qcbor_encode.h:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-720) · [LMX adapter: document.lm2:12541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12541)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_01747b87feefaf81"></a>
## `QCBOREncode_AddDoubleNoPreferredToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `dNum` | `double` | Число с плавающей точкой для кодирования как элемент CBOR или значение элемента карты. † |

```c
static void QCBOREncode_AddDoubleNoPreferredToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , double dNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddDoubleNoPreferredToMapSZ`](../document.lm2#L11705):**

```lm2
document.binary\qcbor\QCBOREncode_AddDoubleNoPreferredToMapSZ(input_pCtx input_szLabel input_dNum)
```

**Реализация в заголовке:** [qcbor_encode.h:2900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2900) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11689)

Источник: [qcbor_encode.h:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-717) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11689)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_ad97eb14f1dd8dfc"></a>
## `QCBOREncode_AddDoubleToMap`

Вместо этого используйте QCBOREncode_AddDoubleToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `dNum` | `double` | Число с плавающей точкой для кодирования как элемент CBOR или значение элемента карты. † |

```c
static void QCBOREncode_AddDoubleToMap ( QCBOREncodeContext * pCtx , const char * szLabel , double dNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddDoubleToMap`](../document.lm2#L11713):**

```lm2
document.binary\qcbor\QCBOREncode_AddDoubleToMap(input_pCtx input_szLabel input_dNum)
```

**Реализация в заголовке:** [qcbor_encode.h:2850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2850) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11689)

Источник: [qcbor_encode.h:2247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2247) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11689) · [qcbor_encode.h:2249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2249) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11689) · [qcbor_encode.h:2247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2247) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11689)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_df866b18f70bbfd8"></a>
## `QCBOREncode_AddDoubleToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `dNum` | `double` | Число с плавающей точкой для кодирования как элемент CBOR или значение элемента карты. † |

```c
static void QCBOREncode_AddDoubleToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , double dNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddDoubleToMapN`](../document.lm2#L12556):**

```lm2
document.binary\qcbor\QCBOREncode_AddDoubleToMapN(input_pCtx input_nLabel input_dNum)
```

**Реализация в заголовке:** [qcbor_encode.h:2856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2856) · [LMX adapter: document.lm2:12541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12541)

Источник: [qcbor_encode.h:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-673) · [LMX adapter: document.lm2:12541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12541)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_de62b74a3fea9251"></a>
## `QCBOREncode_AddDoubleToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `dNum` | `double` | Число с плавающей точкой для кодирования как элемент CBOR или значение элемента карты. † |

```c
static void QCBOREncode_AddDoubleToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , double dNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddDoubleToMapSZ`](../document.lm2#L11720):**

```lm2
document.binary\qcbor\QCBOREncode_AddDoubleToMapSZ(input_pCtx input_szLabel input_dNum)
```

**Реализация в заголовке:** [qcbor_encode.h:2841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2841) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11689)

Источник: [qcbor_encode.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-670) · [LMX adapter: document.lm2:11689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11689)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_975fb575b95f18af"></a>
## `QCBOREncode_AddEncoded`

Добавьте несколько уже закодированных byte CBOR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, в который нужно добавить уже закодированный CBOR. |
| `Encoded` | `UsefulBufC` | [in] Уже закодированный CBOR для добавления в context.  Добавляемый закодированный CBOR должен полностью соответствовать CBOR. Он должен быть полным, без каких-либо неполных array или карт. это OK для необработанного CBOR, добавленного сюда, чтобы иметь неопределенную длину.  Добавленный здесь необработанный CBOR в любом случае не проверяется. Если он не соответствует требованиям или имеет открытые array или что-то в этом роде, окончательный код CBOR, вероятно, будет неправильным или не таким, как предполагалось.  Если добавляемый сюда закодированный CBOR содержит несколько элементов, их необходимо заключить в карту или array. На верхнем уровне необработанный CBOR должен быть одним элементом данных. |

```c
void QCBOREncode_AddEncoded ( QCBOREncodeContext * pCtx , UsefulBufC Encoded )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddEncoded`](../document.lm2#L11234):**

```lm2
document.binary\qcbor\QCBOREncode_AddEncoded(input_pCtx input_Encoded)
```

**Реализация C:** [qcbor_encode.c:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-635)

Источник: [qcbor_encode.h:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1948) · [LMX adapter: document.lm2:11222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11222) · [qcbor_encode.h:1967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1967) · [LMX adapter: document.lm2:11222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11222)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_2a8f5b6a50d16cbb"></a>
## `QCBOREncode_AddEncodedToMap`

Вместо этого используйте QCBOREncode_AddEncodedToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `Encoded` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddEncodedToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Encoded )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddEncodedToMap`](../document.lm2#L11530):**

```lm2
document.binary\qcbor\QCBOREncode_AddEncodedToMap(input_pCtx input_szLabel input_Encoded)
```

**Реализация в заголовке:** [qcbor_encode.h:4334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4334) · [LMX adapter: document.lm2:11521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11521)

Источник: [qcbor_encode.h:2538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2538) · [LMX adapter: document.lm2:11521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11521) · [qcbor_encode.h:2540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2540) · [LMX adapter: document.lm2:11521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11521)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_90cfce567cc18a69"></a>
## `QCBOREncode_AddEncodedToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `Encoded` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddEncodedToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC Encoded )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddEncodedToMapN`](../document.lm2#L12424):**

```lm2
document.binary\qcbor\QCBOREncode_AddEncodedToMapN(input_pCtx input_nLabel input_Encoded)
```

**Реализация в заголовке:** [qcbor_encode.h:4340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4340) · [LMX adapter: document.lm2:12416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12416)

Источник: [qcbor_encode.h:1973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1973) · [LMX adapter: document.lm2:12416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12416)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_164ad9d8effa5cb0"></a>
## `QCBOREncode_AddEncodedToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `Encoded` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddEncodedToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Encoded )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddEncodedToMapSZ`](../document.lm2#L11537):**

```lm2
document.binary\qcbor\QCBOREncode_AddEncodedToMapSZ(input_pCtx input_szLabel input_Encoded)
```

**Реализация в заголовке:** [qcbor_encode.h:4325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4325) · [LMX adapter: document.lm2:11521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11521)

Источник: [qcbor_encode.h:1970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1970) · [LMX adapter: document.lm2:11521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11521)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_599b14a0d22fed9c"></a>
## `QCBOREncode_AddFloat`

Добавьте число single precision с плавающей запятой к закодированному выводу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, к которому нужно добавить сингл. |
| `fNum` | `float` | [in] Добавляемое число single precision.  Это идентично QCBOREncode_AddDouble(), за исключением того, что входные данные имеют single precision. Предпочтительный результат сериализации будет иметь одинарную или половинную точность.  См. также QCBOREncode_AddDouble(), QCBOREncode_AddDoubleNoPreferred(),  и QCBOREncode_AddFloatNoPreferred() и `Floating`-Point. |

```c
static void QCBOREncode_AddFloat ( QCBOREncodeContext * pCtx , float fNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddFloat`](../document.lm2#L12248):**

```lm2
document.binary\qcbor\QCBOREncode_AddFloat(input_pCtx input_fNum)
```

**Реализация в заголовке:** [qcbor_encode.h:2866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2866) · [LMX adapter: document.lm2:12238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12238)

Источник: [qcbor_encode.h:676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-676) · [LMX adapter: document.lm2:12238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12238) · [qcbor_encode.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-690) · [LMX adapter: document.lm2:12238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12238)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_f8379f8076741be0"></a>
## `QCBOREncode_AddFloatNoPreferred`

Добавьте число с плавающей запятой single precision без предпочтительной кодировки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, в который нужно добавить double. |
| `fNum` | `float` | [in] Добавляемое число single precision.  Это всегда выводит число как 32-bit single precision. Предпочтительная сериализация не используется.  Обработка ошибок аналогична QCBOREncode_AddInt64().  См. также QCBOREncode_AddDouble(), QCBOREncode_AddFloat(),  и QCBOREncode_AddDoubleNoPreferred() и `Floating`-Point. |

```c
static void QCBOREncode_AddFloatNoPreferred ( QCBOREncodeContext * pCtx , float fNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddFloatNoPreferred`](../document.lm2#L12257):**

```lm2
document.binary\qcbor\QCBOREncode_AddFloatNoPreferred(input_pCtx input_fNum)
```

**Реализация в заголовке:** [qcbor_encode.h:2822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2822) · [LMX adapter: document.lm2:12238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12238)

Источник: [qcbor_encode.h:723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-723) · [LMX adapter: document.lm2:12238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12238) · [qcbor_encode.h:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-738) · [LMX adapter: document.lm2:12238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12238)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_93aa7cc12143f2de"></a>
## `QCBOREncode_AddFloatNoPreferredToMap`

Вместо этого используйте QCBOREncode_AddFloatNoPreferredToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `fNum` | `float` | Число с плавающей точкой для кодирования как элемент CBOR или значение элемента карты. † |

```c
static void QCBOREncode_AddFloatNoPreferredToMap ( QCBOREncodeContext * pCtx , const char * szLabel , float fNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddFloatNoPreferredToMap`](../document.lm2#L11734):**

```lm2
document.binary\qcbor\QCBOREncode_AddFloatNoPreferredToMap(input_pCtx input_szLabel input_fNum)
```

**Реализация в заголовке:** [qcbor_encode.h:2933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2933) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11725)

Источник: [qcbor_encode.h:2259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2259) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11725) · [qcbor_encode.h:2261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2261) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11725) · [qcbor_encode.h:2259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2259) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11725)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_51e6c154aa3ab369"></a>
## `QCBOREncode_AddFloatNoPreferredToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `fNum` | `float` | Число с плавающей точкой для кодирования как элемент CBOR или значение элемента карты. † |

```c
static void QCBOREncode_AddFloatNoPreferredToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , float fNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddFloatNoPreferredToMapN`](../document.lm2#L12581):**

```lm2
document.binary\qcbor\QCBOREncode_AddFloatNoPreferredToMapN(input_pCtx input_nLabel input_fNum)
```

**Реализация в заголовке:** [qcbor_encode.h:2939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2939) · [LMX adapter: document.lm2:12573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12573)

Источник: [qcbor_encode.h:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-744) · [LMX adapter: document.lm2:12573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12573)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_a95d01768ccc2e78"></a>
## `QCBOREncode_AddFloatNoPreferredToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `fNum` | `float` | Число с плавающей точкой для кодирования как элемент CBOR или значение элемента карты. † |

```c
static void QCBOREncode_AddFloatNoPreferredToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , float fNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddFloatNoPreferredToMapSZ`](../document.lm2#L11741):**

```lm2
document.binary\qcbor\QCBOREncode_AddFloatNoPreferredToMapSZ(input_pCtx input_szLabel input_fNum)
```

**Реализация в заголовке:** [qcbor_encode.h:2924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2924) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11725)

Источник: [qcbor_encode.h:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-741) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11725)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_19607bfd5af0e6f4"></a>
## `QCBOREncode_AddFloatToMap`

Вместо этого используйте QCBOREncode_AddFloatToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `fNum` | `float` | Число с плавающей точкой для кодирования как элемент CBOR или значение элемента карты. † |

```c
static void QCBOREncode_AddFloatToMap ( QCBOREncodeContext * pCtx , const char * szLabel , float fNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddFloatToMap`](../document.lm2#L11749):**

```lm2
document.binary\qcbor\QCBOREncode_AddFloatToMap(input_pCtx input_szLabel input_fNum)
```

**Реализация в заголовке:** [qcbor_encode.h:2885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2885) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11725)

Источник: [qcbor_encode.h:2251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2251) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11725) · [qcbor_encode.h:2253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2253) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11725) · [qcbor_encode.h:2251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2251) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11725)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_3502ecff52828ed9"></a>
## `QCBOREncode_AddFloatToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `dNum` | `float` | Число с плавающей точкой для кодирования как элемент CBOR или значение элемента карты. † |

```c
static void QCBOREncode_AddFloatToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , float dNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddFloatToMapN`](../document.lm2#L12569):**

```lm2
document.binary\qcbor\QCBOREncode_AddFloatToMapN(input_pCtx input_nLabel input_dNum)
```

**Реализация в заголовке:** [qcbor_encode.h:2891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2891) · [LMX adapter: document.lm2:12561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12561)

Источник: [qcbor_encode.h:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-696) · [LMX adapter: document.lm2:12561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12561)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_344730ac5fbda747"></a>
## `QCBOREncode_AddFloatToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `fNum` | `float` | Число с плавающей точкой для кодирования как элемент CBOR или значение элемента карты. † |

```c
static void QCBOREncode_AddFloatToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , float fNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddFloatToMapSZ`](../document.lm2#L11756):**

```lm2
document.binary\qcbor\QCBOREncode_AddFloatToMapSZ(input_pCtx input_szLabel input_fNum)
```

**Реализация в заголовке:** [qcbor_encode.h:2876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2876) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11725)

Источник: [qcbor_encode.h:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-693) · [LMX adapter: document.lm2:11725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11725)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_7d4a38de93f55aba"></a>
## `QCBOREncode_AddInt64`

Добавьте битовое integer 64 со знаком в закодированный вывод.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, к которому нужно добавить integer. |
| `nNum` | `int64_t` | [in] integer, которое нужно добавить.  integer будет закодировано и добавлено к выводу CBOR.  Эта function определяет размер и знак и кодирует правильный минимальный CBOR. В частности, он выберет основной type CBOR 0 или 1 на основе знака и закодирует byte 1, 2, 4  или 8 в зависимости от значения integer. Значения меньше 24 эффективно кодируются в один byte, поскольку они закодированы с помощью основного type CBOR.  Это изящная и эффективная особенность CBOR, которой можно воспользоваться при разработке протоколов на основе CBOR. Если integer, такие как теги, могут храниться между -23 и 23, они будут закодированы в один byte, включая основной type.  Если вы передадите меньшее integer, например `int16_t`, или небольшое значение, например 100, кодировка CBOR все равно будет самой компактной, которая может представлять значение.  Например, CBOR всегда кодирует значение 0 как один byte, 0x00. Представление 0x00 также включает идентификацию type как integer, поскольку основным type integer является 0. См. [RFC 8949 Приложение A] (https://www.rfc-editor.org/rfc/rfc8949.html#section-appendix.a) для получения дополнительных примеров кодировки CBOR. Эта компактная кодировка является предпочтительной сериализацией CBOR согласно [RFC 8949 section 4.1] (https://www.rfc-editor.org/rfc/rfc8949.html#section-4.1)  . Нет function для добавления `int16_t` или `int32_t`, потому что они не нужны, поскольку при этом всегда кодируется наименьшее количество byte в зависимости от значения.  Если context кодирования находится в состоянии ошибки, это ничего не даст. Если при добавлении этого integer возникает ошибка, будет установлен внутренний flag ошибки, и ошибка будет возвращена при вызове QCBOREncode_Finish().  См. также QCBOREncode_AddUInt64(). |

```c
void QCBOREncode_AddInt64 ( QCBOREncodeContext * pCtx , int64_t nNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddInt64`](../document.lm2#L12342):**

```lm2
document.binary\qcbor\QCBOREncode_AddInt64(input_pCtx input_nNum)
```

**Реализация C:** [qcbor_encode.c:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-585)

Источник: [qcbor_encode.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-489) · [LMX adapter: document.lm2:12319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12319) · [qcbor_encode.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-530) · [LMX adapter: document.lm2:12319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12319)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_780cfb63070e7bf0"></a>
## `QCBOREncode_AddInt64ToMap`

Вместо этого используйте QCBOREncode_AddInt64ToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `nNum` | `int64_t` | Знаковое целое для кодирования как значение элемента карты CBOR. † |

```c
static void QCBOREncode_AddInt64ToMap ( QCBOREncodeContext * pCtx , const char * szLabel , int64_t nNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddInt64ToMap`](../document.lm2#L11783):**

```lm2
document.binary\qcbor\QCBOREncode_AddInt64ToMap(input_pCtx input_szLabel input_nNum)
```

**Реализация в заголовке:** [qcbor_encode.h:2693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2693) · [LMX adapter: document.lm2:11774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11774)

Источник: [qcbor_encode.h:2230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2230) · [LMX adapter: document.lm2:11774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11774) · [qcbor_encode.h:2232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2232) · [LMX adapter: document.lm2:11774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11774) · [qcbor_encode.h:2230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2230) · [LMX adapter: document.lm2:11774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11774)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_13ef46b2b70f4cf4"></a>
## `QCBOREncode_AddInt64ToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `nNum` | `int64_t` | Знаковое целое для кодирования как значение элемента карты CBOR. † |

```c
static void QCBOREncode_AddInt64ToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , int64_t nNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddInt64ToMapN`](../document.lm2#L12605):**

```lm2
document.binary\qcbor\QCBOREncode_AddInt64ToMapN(input_pCtx input_nLabel input_nNum)
```

**Реализация в заголовке:** [qcbor_encode.h:2699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2699) · [LMX adapter: document.lm2:12598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12598)

Источник: [qcbor_encode.h:536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-536) · [LMX adapter: document.lm2:12598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12598)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_1557746cbd4a3ba4"></a>
## `QCBOREncode_AddInt64ToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `nNum` | `int64_t` | Знаковое целое для кодирования как значение элемента карты CBOR. † |

```c
static void QCBOREncode_AddInt64ToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , int64_t nNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddInt64ToMapSZ`](../document.lm2#L11790):**

```lm2
document.binary\qcbor\QCBOREncode_AddInt64ToMapSZ(input_pCtx input_szLabel input_nNum)
```

**Реализация в заголовке:** [qcbor_encode.h:2684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2684) · [LMX adapter: document.lm2:11774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11774)

Источник: [qcbor_encode.h:533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-533) · [LMX adapter: document.lm2:11774](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11774)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_2825120695121111"></a>
## `QCBOREncode_AddMIMEData`

Вместо этого используйте QCBOREncode_AddTMIMEData().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `MIMEData` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddMIMEData ( QCBOREncodeContext * pCtx , UsefulBufC MIMEData )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddMIMEData`](../document.lm2#L11245):**

```lm2
document.binary\qcbor\QCBOREncode_AddMIMEData(input_pCtx input_MIMEData)
```

**Реализация в заголовке:** [qcbor_encode.h:3918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3918) · [LMX adapter: document.lm2:11238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11238)

Источник: [qcbor_encode.h:2466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2466) · [LMX adapter: document.lm2:11238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11238) · [qcbor_encode.h:2468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2468) · [LMX adapter: document.lm2:11238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11238)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_6f8cc28fcd3defb0"></a>
## `QCBOREncode_AddMIMEDataToMap`

Вместо этого используйте QCBOREncode_AddTMIMEDataToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `MIMEData` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddMIMEDataToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC MIMEData )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddMIMEDataToMap`](../document.lm2#L11550):**

```lm2
document.binary\qcbor\QCBOREncode_AddMIMEDataToMap(input_pCtx input_szLabel input_MIMEData)
```

**Реализация в заголовке:** [qcbor_encode.h:3924](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3924) · [LMX adapter: document.lm2:11541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11541)

Источник: [qcbor_encode.h:2470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2470) · [LMX adapter: document.lm2:11541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11541) · [qcbor_encode.h:2472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2472) · [LMX adapter: document.lm2:11541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11541)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_fb5a5f99edd33a09"></a>
## `QCBOREncode_AddMIMEDataToMapN`

Вместо этого используйте QCBOREncode_AddTMIMEDataToMapN().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `MIMEData` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddMIMEDataToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC MIMEData )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddMIMEDataToMapN`](../document.lm2#L12437):**

```lm2
document.binary\qcbor\QCBOREncode_AddMIMEDataToMapN(input_pCtx input_nLabel input_MIMEData)
```

**Реализация в заголовке:** [qcbor_encode.h:3932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3932) · [LMX adapter: document.lm2:12428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12428)

Источник: [qcbor_encode.h:2476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2476) · [LMX adapter: document.lm2:12428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12428) · [qcbor_encode.h:2478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2478) · [LMX adapter: document.lm2:12428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12428)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_50773885ba193c4d"></a>
## `QCBOREncode_AddNULL`

Добавьте NULL к закодированному выводу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, в который нужно добавить NULL.  Добавляет значение NULL как основной type CBOR 7.  Этот NULL не имеет какого-либо специального значения в CBOR, например, завершающего значения для string или пустого значения.  Обработка ошибок аналогична QCBOREncode_AddInt64(). |

```c
static void QCBOREncode_AddNULL ( QCBOREncodeContext * pCtx )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddNULL`](../document.lm2#L14087):**

```lm2
document.binary\qcbor\QCBOREncode_AddNULL(input_pCtx)
```

**Реализация в заголовке:** [qcbor_encode.h:4099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4099) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

Источник: [qcbor_encode.h:1560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1560) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1573) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_7b0023d2366f2dfa"></a>
## `QCBOREncode_AddNULLToMap`

Вместо этого используйте QCBOREncode_AddNULLToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBOREncode_AddNULLToMap ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddNULLToMap`](../document.lm2#L11344):**

```lm2
document.binary\qcbor\QCBOREncode_AddNULLToMap(input_pCtx input_szLabel)
```

**Реализация в заголовке:** [qcbor_encode.h:4112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4112) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

Источник: [qcbor_encode.h:2502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2502) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337) · [qcbor_encode.h:2504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2504) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_c981bce2b549e8e1"></a>
## `QCBOREncode_AddNULLToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBOREncode_AddNULLToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddNULLToMapN`](../document.lm2#L12279):**

```lm2
document.binary\qcbor\QCBOREncode_AddNULLToMapN(input_pCtx input_nLabel)
```

**Реализация в заголовке:** [qcbor_encode.h:4118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4118) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

Источник: [qcbor_encode.h:1579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1579) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_2899ce3d63222ee0"></a>
## `QCBOREncode_AddNULLToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBOREncode_AddNULLToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddNULLToMapSZ`](../document.lm2#L11350):**

```lm2
document.binary\qcbor\QCBOREncode_AddNULLToMapSZ(input_pCtx input_szLabel)
```

**Реализация в заголовке:** [qcbor_encode.h:4105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4105) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

Источник: [qcbor_encode.h:1576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1576) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_3ae51b14838e83af"></a>
## `QCBOREncode_AddNegativeBignum`

Вместо этого используйте QCBOREncode_AddTNegativeBignum().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `BigNumber` | `UsefulBufC` | Байты абсолютного значения большого целого числа CBOR. † |

```c
static void QCBOREncode_AddNegativeBignum ( QCBOREncodeContext * pCtx , UsefulBufC BigNumber )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddNegativeBignum`](../document.lm2#L11176):**

```lm2
document.binary\qcbor\QCBOREncode_AddNegativeBignum(input_pCtx input_BigNumber)
```

**Реализация в заголовке:** [qcbor_encode.h:3266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3266) · [LMX adapter: document.lm2:11169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11169)

Источник: [qcbor_encode.h:2308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2308) · [LMX adapter: document.lm2:11169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11169) · [qcbor_encode.h:2310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2310) · [LMX adapter: document.lm2:11169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11169)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_4b2b1b01655d335a"></a>
## `QCBOREncode_AddNegativeBignumToMap`

Вместо этого используйте QCBOREncode_AddTNegativeBignumToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `BigNumber` | `UsefulBufC` | Байты абсолютного значения большого целого числа CBOR. † |

```c
static void QCBOREncode_AddNegativeBignumToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC BigNumber )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddNegativeBignumToMap`](../document.lm2#L11474):**

```lm2
document.binary\qcbor\QCBOREncode_AddNegativeBignumToMap(input_pCtx input_szLabel input_BigNumber)
```

**Реализация в заголовке:** [qcbor_encode.h:3272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3272) · [LMX adapter: document.lm2:11465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11465)

Источник: [qcbor_encode.h:2312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2312) · [LMX adapter: document.lm2:11465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11465) · [qcbor_encode.h:2314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2314) · [LMX adapter: document.lm2:11465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11465)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_e11bb083eaaca0cf"></a>
## `QCBOREncode_AddNegativeBignumToMapN`

Вместо этого используйте QCBOREncode_AddTNegativeBignumToMapN().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `BigNumber` | `UsefulBufC` | Байты абсолютного значения большого целого числа CBOR. † |

```c
static void QCBOREncode_AddNegativeBignumToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC BigNumber )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddNegativeBignumToMapN`](../document.lm2#L12377):**

```lm2
document.binary\qcbor\QCBOREncode_AddNegativeBignumToMapN(input_pCtx input_nLabel input_BigNumber)
```

**Реализация в заголовке:** [qcbor_encode.h:3283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3283) · [LMX adapter: document.lm2:12368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12368)

Источник: [qcbor_encode.h:2316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2316) · [LMX adapter: document.lm2:12368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12368) · [qcbor_encode.h:2318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2318) · [LMX adapter: document.lm2:12368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12368)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_e9d11a8d13690ba7"></a>
## `QCBOREncode_AddPositiveBignum`

Вместо этого используйте QCBOREncode_AddTPositiveBignum().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `BigNumber` | `UsefulBufC` | Байты абсолютного значения большого целого числа CBOR. † |

```c
static void QCBOREncode_AddPositiveBignum ( QCBOREncodeContext * pCtx , UsefulBufC BigNumber )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddPositiveBignum`](../document.lm2#L11183):**

```lm2
document.binary\qcbor\QCBOREncode_AddPositiveBignum(input_pCtx input_BigNumber)
```

**Реализация в заголовке:** [qcbor_encode.h:3206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3206) · [LMX adapter: document.lm2:11169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11169)

Источник: [qcbor_encode.h:2292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2292) · [LMX adapter: document.lm2:11169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11169) · [qcbor_encode.h:2294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2294) · [LMX adapter: document.lm2:11169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11169)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_56f5c3d79d6014ae"></a>
## `QCBOREncode_AddPositiveBignumToMap`

QCBOREncode_AddTPositiveBignumToMapSZ() вместо этого

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `BigNumber` | `UsefulBufC` | Байты абсолютного значения большого целого числа CBOR. † |

```c
static void QCBOREncode_AddPositiveBignumToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC BigNumber )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddPositiveBignumToMap`](../document.lm2#L11482):**

```lm2
document.binary\qcbor\QCBOREncode_AddPositiveBignumToMap(input_pCtx input_szLabel input_BigNumber)
```

**Реализация в заголовке:** [qcbor_encode.h:3212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3212) · [LMX adapter: document.lm2:11465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11465)

Источник: [qcbor_encode.h:2296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2296) · [LMX adapter: document.lm2:11465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11465) · [qcbor_encode.h:2298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2298) · [LMX adapter: document.lm2:11465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11465)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_ec2badffec5df847"></a>
## `QCBOREncode_AddPositiveBignumToMapN`

Вместо этого используйте QCBOREncode_AddTPositiveBignumToMapN().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `BigNumber` | `UsefulBufC` | Байты абсолютного значения большого целого числа CBOR. † |

```c
static void QCBOREncode_AddPositiveBignumToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC BigNumber )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddPositiveBignumToMapN`](../document.lm2#L12385):**

```lm2
document.binary\qcbor\QCBOREncode_AddPositiveBignumToMapN(input_pCtx input_nLabel input_BigNumber)
```

**Реализация в заголовке:** [qcbor_encode.h:3223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3223) · [LMX adapter: document.lm2:12368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12368)

Источник: [qcbor_encode.h:2302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2302) · [LMX adapter: document.lm2:12368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12368) · [qcbor_encode.h:2304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2304) · [LMX adapter: document.lm2:12368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12368)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_2f82fea169b5d45a"></a>
## `QCBOREncode_AddRegex`

Вместо этого используйте QCBOREncode_AddTRegex().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `Regex` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddRegex ( QCBOREncodeContext * pCtx , UsefulBufC Regex )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddRegex`](../document.lm2#L11256):**

```lm2
document.binary\qcbor\QCBOREncode_AddRegex(input_pCtx input_Regex)
```

**Реализация в заголовке:** [qcbor_encode.h:3863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3863) · [LMX adapter: document.lm2:11249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11249)

Источник: [qcbor_encode.h:2450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2450) · [LMX adapter: document.lm2:11249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11249) · [qcbor_encode.h:2452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2452) · [LMX adapter: document.lm2:11249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11249)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_327e3989f317dfc0"></a>
## `QCBOREncode_AddRegexToMap`

Вместо этого используйте QCBOREncode_AddTRegexToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `Regex` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddRegexToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Regex )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddRegexToMap`](../document.lm2#L11563):**

```lm2
document.binary\qcbor\QCBOREncode_AddRegexToMap(input_pCtx input_szLabel input_Regex)
```

**Реализация в заголовке:** [qcbor_encode.h:3869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3869) · [LMX adapter: document.lm2:11554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11554)

Источник: [qcbor_encode.h:2454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2454) · [LMX adapter: document.lm2:11554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11554) · [qcbor_encode.h:2456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2456) · [LMX adapter: document.lm2:11554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11554)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_a71ba1905f96956f"></a>
## `QCBOREncode_AddRegexToMapN`

Вместо этого используйте QCBOREncode_AddTRegexToMapN().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `Regex` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddRegexToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC Regex )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddRegexToMapN`](../document.lm2#L12450):**

```lm2
document.binary\qcbor\QCBOREncode_AddRegexToMapN(input_pCtx input_nLabel input_Regex)
```

**Реализация в заголовке:** [qcbor_encode.h:3877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3877) · [LMX adapter: document.lm2:12441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12441)

Источник: [qcbor_encode.h:2460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2460) · [LMX adapter: document.lm2:12441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12441) · [qcbor_encode.h:2462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2462) · [LMX adapter: document.lm2:12441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12441)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_ae049ff88c80597f"></a>
## `QCBOREncode_AddSZString`

Добавьте текстовую string UTF-8  к закодированному выводу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодировки, в который нужно добавить текст. |
| `szString` | `const: @char` | [in] Добавляемый текст с нулем в конце.  Это работает так же, как QCBOREncode_AddText(). |

```c
static void QCBOREncode_AddSZString ( QCBOREncodeContext * pCtx , const char * szString )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddSZString`](../document.lm2#L11439):**

```lm2
document.binary\qcbor\QCBOREncode_AddSZString(input_pCtx input_szString)
```

**Реализация в заголовке:** [qcbor_encode.h:2772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2772) · [LMX adapter: document.lm2:11432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11432)

Источник: [qcbor_encode.h:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-611) · [LMX adapter: document.lm2:11432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11432) · [qcbor_encode.h:620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-620) · [LMX adapter: document.lm2:11432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11432)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_054857e7d082c95e"></a>
## `QCBOREncode_AddSZStringToMap`

Вместо этого используйте QCBOREncode_AddSZStringToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `szString` | `const: @char` | UTF-8-текст с завершающим NUL для кодирования как строковое значение CBOR. † |

```c
static void QCBOREncode_AddSZStringToMap ( QCBOREncodeContext * pCtx , const char * szLabel , const char * szString )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddSZStringToMap`](../document.lm2#L11656):**

```lm2
document.binary\qcbor\QCBOREncode_AddSZStringToMap(input_pCtx input_szLabel input_szString)
```

**Реализация в заголовке:** [qcbor_encode.h:2787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2787) · [LMX adapter: document.lm2:11648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11648)

Источник: [qcbor_encode.h:2242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2242) · [LMX adapter: document.lm2:11648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11648) · [qcbor_encode.h:2244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2244) · [LMX adapter: document.lm2:11648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11648) · [qcbor_encode.h:2242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2242) · [LMX adapter: document.lm2:11648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11648)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_2e8210011507e0c3"></a>
## `QCBOREncode_AddSZStringToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `szString` | `const: @char` | UTF-8-текст с завершающим NUL для кодирования как строковое значение CBOR. † |

```c
static void QCBOREncode_AddSZStringToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , const char * szString )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddSZStringToMapN`](../document.lm2#L12536):**

```lm2
document.binary\qcbor\QCBOREncode_AddSZStringToMapN(input_pCtx input_nLabel input_szString)
```

**Реализация в заголовке:** [qcbor_encode.h:2793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2793) · [LMX adapter: document.lm2:12528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12528)

Источник: [qcbor_encode.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-626) · [LMX adapter: document.lm2:12528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12528)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_65fc61bb01abb08c"></a>
## `QCBOREncode_AddSZStringToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `szString` | `const: @char` | UTF-8-текст с завершающим NUL для кодирования как строковое значение CBOR. † |

```c
static void QCBOREncode_AddSZStringToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , const char * szString )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddSZStringToMapSZ`](../document.lm2#L11663):**

```lm2
document.binary\qcbor\QCBOREncode_AddSZStringToMapSZ(input_pCtx input_szLabel input_szString)
```

**Реализация в заголовке:** [qcbor_encode.h:2778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2778) · [LMX adapter: document.lm2:11648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11648)

Источник: [qcbor_encode.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-623) · [LMX adapter: document.lm2:11648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11648)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_11786bd6aa0f684a"></a>
## `QCBOREncode_AddSimple`

Добавьте простое значение.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования. |
| `uNum` | `const: uint8_t` | [in] Простое значение.  QCBOREncode_AddBool(), QCBOREncode_AddUndef()  и QCBOREncode_AddNull() предпочтительнее для простых значений, определенных в RFC 8949, , но это можно использовать и для них.  Основная цель этого — добавить простые значения помимо тех, которые определены в RFC 8949. . Обратите внимание, что простые значения должны быть зарегистрированы в IANA. Те, которые находятся в диапазоне от 0 до 19, должны быть стандартизированы.  Те, которые находятся в диапазоне от 32 до 255, не требуют стандарта, но должны быть публично указаны. Для частного использования не существует диапазона значений. См. https://www.iana.org/assignments/cbor-simple-values/cbor-simple-values.xhtml. |

```c
static void QCBOREncode_AddSimple ( QCBOREncodeContext * pCtx , const uint8_t uNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddSimple`](../document.lm2#L12165):**

```lm2
document.binary\qcbor\QCBOREncode_AddSimple(input_pCtx input_uNum)
```

**Реализация в заголовке:** [qcbor_encode.h:4027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4027) · [LMX adapter: document.lm2:12153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12153)

Источник: [qcbor_encode.h:1606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1606) · [LMX adapter: document.lm2:12153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12153) · [qcbor_encode.h:1625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1625) · [LMX adapter: document.lm2:12153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12153)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_32bcf6e5b214ea13"></a>
## `QCBOREncode_AddSimpleToMap`

Вместо этого используйте QCBOREncode_AddSimpleToMapSZ.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uSimple` | `const: uint8_t` | Код простого значения CBOR для кодирования. † |

```c
static void QCBOREncode_AddSimpleToMap ( QCBOREncodeContext * pCtx , const char * szLabel , const uint8_t uSimple )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddSimpleToMap`](../document.lm2#L11677):**

```lm2
document.binary\qcbor\QCBOREncode_AddSimpleToMap(input_pCtx input_szLabel input_uSimple)
```

**Реализация в заголовке:** [qcbor_encode.h:4050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4050) · [LMX adapter: document.lm2:11668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11668)

Источник: [qcbor_encode.h:2510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2510) · [LMX adapter: document.lm2:11668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11668) · [qcbor_encode.h:2512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2512) · [LMX adapter: document.lm2:11668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11668) · [qcbor_encode.h:2510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2510) · [LMX adapter: document.lm2:11668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11668)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_bc99b056ae0b42f2"></a>
## `QCBOREncode_AddSimpleToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `const: int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uSimple` | `const: uint8_t` | Код простого значения CBOR для кодирования. † |

```c
static void QCBOREncode_AddSimpleToMapN ( QCBOREncodeContext * pCtx , const int64_t nLabel , const uint8_t uSimple )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddSimpleToMapN`](../document.lm2#L12134):**

```lm2
document.binary\qcbor\QCBOREncode_AddSimpleToMapN(input_pCtx input_nLabel input_uSimple)
```

**Реализация в заголовке:** [qcbor_encode.h:4058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4058) · [LMX adapter: document.lm2:12126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12126)

Источник: [qcbor_encode.h:1633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1633) · [LMX adapter: document.lm2:12126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12126)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_251619d97d4d44b1"></a>
## `QCBOREncode_AddSimpleToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uSimple` | `const: uint8_t` | Код простого значения CBOR для кодирования. † |

```c
static void QCBOREncode_AddSimpleToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , const uint8_t uSimple )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddSimpleToMapSZ`](../document.lm2#L11684):**

```lm2
document.binary\qcbor\QCBOREncode_AddSimpleToMapSZ(input_pCtx input_szLabel input_uSimple)
```

**Реализация в заголовке:** [qcbor_encode.h:4041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4041) · [LMX adapter: document.lm2:11668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11668)

Источник: [qcbor_encode.h:1628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1628) · [LMX adapter: document.lm2:11668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11668)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_9c53e670c0032226"></a>
## `QCBOREncode_AddTB64Text`

Добавьте текст в кодировке Base64 в закодированный вывод.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодировки, в который нужно добавить базовый текст 64. |
| `uTagRequirement` | `uint8_t` | [in] Либо `QCBOR_ENCODE_AS_TAG`, либо |
| `B64Text` | `UsefulBufC` | [in] pointer и длина текста, закодированного в базе 64.  Текстовое содержимое представляет собой данные в кодировке Base64 согласно [RFC 4648] (https://www.rfc-editor.org/rfc/rfc4648.html).  . Оно выводится как основной type CBOR 3, текстовая string с тегом @ref CBOR_TAG_B64, указывающим, что текстовая string имеет кодировку Base64. |

```c
static void QCBOREncode_AddTB64Text ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC B64Text )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTB64Text`](../document.lm2#L13159):**

```lm2
document.binary\qcbor\QCBOREncode_AddTB64Text(input_pCtx input_uTagRequirement input_B64Text)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ENCODE_AS_BORROWED.

</details>

**Реализация в заголовке:** [qcbor_encode.h:3719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3719) · [LMX adapter: document.lm2:13148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13148)

Источник: [qcbor_encode.h:1313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1313) · [LMX adapter: document.lm2:13148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13148) · [qcbor_encode.h:1328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1328) · [LMX adapter: document.lm2:13148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13148)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_12c5ac79b6ced970"></a>
## `QCBOREncode_AddTB64TextToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `B64Text` | `UsefulBufC` | Текст Base64 в строке CBOR с семантическим тегом. † |

```c
static void QCBOREncode_AddTB64TextToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC B64Text )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTB64TextToMapN`](../document.lm2#L12710):**

```lm2
document.binary\qcbor\QCBOREncode_AddTB64TextToMapN(input_pCtx input_nLabel input_uTagRequirement input_B64Text)
```

**Реализация в заголовке:** [qcbor_encode.h:3740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3740) · [LMX adapter: document.lm2:12700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12700)

Источник: [qcbor_encode.h:1339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1339) · [LMX adapter: document.lm2:12700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12700)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_04a385c5d41c0474"></a>
## `QCBOREncode_AddTB64TextToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `B64Text` | `UsefulBufC` | Текст Base64 в строке CBOR с семантическим тегом. † |

```c
static void QCBOREncode_AddTB64TextToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC B64Text )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTB64TextToMapSZ`](../document.lm2#L11889):**

```lm2
document.binary\qcbor\QCBOREncode_AddTB64TextToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_B64Text)
```

**Реализация в заголовке:** [qcbor_encode.h:3730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3730) · [LMX adapter: document.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11879)

Источник: [qcbor_encode.h:1333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1333) · [LMX adapter: document.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11879)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_b4d69e1d64986e22"></a>
## `QCBOREncode_AddTB64URLText`

Добавьте данные в кодировке base64url в закодированный вывод.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, к которому нужно добавить base64url. |
| `uTagRequirement` | `uint8_t` | [in] Либо `QCBOR_ENCODE_AS_TAG`, либо |
| `B64Text` | `UsefulBufC` | [in] pointer и длина текста в кодировке base64url.  Текстовое содержимое представляет собой текст в кодировке base64URL согласно [RFC 4648] (https://www.rfc-editor.org/rfc/rfc4648.html).  . Он выводится как основной type CBOR 3, текстовая string с тегом. |

```c
static void QCBOREncode_AddTB64URLText ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC B64Text )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTB64URLText`](../document.lm2#L13169):**

```lm2
document.binary\qcbor\QCBOREncode_AddTB64URLText(input_pCtx input_uTagRequirement input_B64Text)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ENCODE_AS_BORROWED.
CBOR_TAG_B64URL  указывает, что текстовая string имеет кодировку Base64url.

</details>

**Реализация в заголовке:** [qcbor_encode.h:3774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3774) · [LMX adapter: document.lm2:13148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13148)

Источник: [qcbor_encode.h:1345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1345) · [LMX adapter: document.lm2:13148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13148) · [qcbor_encode.h:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1361) · [LMX adapter: document.lm2:13148](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13148)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_f688b0cdb69025f0"></a>
## `QCBOREncode_AddTB64URLTextToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `B64Text` | `UsefulBufC` | Текст Base64 в строке CBOR с семантическим тегом. † |

```c
static void QCBOREncode_AddTB64URLTextToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC B64Text )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTB64URLTextToMapN`](../document.lm2#L12718):**

```lm2
document.binary\qcbor\QCBOREncode_AddTB64URLTextToMapN(input_pCtx input_nLabel input_uTagRequirement input_B64Text)
```

**Реализация в заголовке:** [qcbor_encode.h:3795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3795) · [LMX adapter: document.lm2:12700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12700)

Источник: [qcbor_encode.h:1372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1372) · [LMX adapter: document.lm2:12700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12700)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_4a268222c72eb58e"></a>
## `QCBOREncode_AddTB64URLTextToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `B64Text` | `UsefulBufC` | Текст Base64 в строке CBOR с семантическим тегом. † |

```c
static void QCBOREncode_AddTB64URLTextToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC B64Text )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTB64URLTextToMapSZ`](../document.lm2#L11897):**

```lm2
document.binary\qcbor\QCBOREncode_AddTB64URLTextToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_B64Text)
```

**Реализация в заголовке:** [qcbor_encode.h:3785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3785) · [LMX adapter: document.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11879)

Источник: [qcbor_encode.h:1366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1366) · [LMX adapter: document.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11879)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_b7ba66835d6933f7"></a>
## `QCBOREncode_AddTBigFloat`

Добавьте большое число с плавающей запятой к закодированному выводу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, к которому нужно добавить bigfloat. |
| `uTagRequirement` | `uint8_t` | [in] Либо `QCBOR_ENCODE_AS_TAG`, либо |
| `nMantissa` | `int64_t` | [in] Мантисса. |
| `nBase2Exponent` | `int64_t` | [in] Показатель степени.  Значение `nMantissa` * 2 ^ `nBase2Exponent.`  "Bigfloats", , как их называет CBOR, похоже на числа с плавающей запятой IEEE, поскольку имеет мантиссу и показатель степени 2 по основанию, но они не поддерживаются аппаратным обеспечением и не кодируются одинаково. Они явно используют два integer, закодированных CBOR, для передачи мантиссы и показателя степени, каждое из которых может быть bit 8, 16, 32  или 64. Используя bit мантиссы и экспоненты 64, они могут выражать большую точность и больший диапазон, чем число IEEE double  с плавающей запятой. См. QCBOREncode_AddTBigFloatBigNum() для еще большей точности.  Например, 1.5 будет представлен мантиссой 3 и показателем -1.  Показатель степени и мантисса имеют диапазон от `INT64_MIN` до |

```c
static void QCBOREncode_AddTBigFloat ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , int64_t nMantissa , int64_t nBase2Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTBigFloat`](../document.lm2#L13408):**

```lm2
document.binary\qcbor\QCBOREncode_AddTBigFloat(input_pCtx input_uTagRequirement input_nMantissa input_nBase2Exponent)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ENCODE_AS_BORROWED.
INT64_MAX  для кодирования и декодирования (CBOR позволяет @c
от -UINT64_MAX до `UINT64_MAX`, но эта реализация не поддерживает этот диапазон, чтобы немного уменьшить размер кода и сложность интерфейса).

Предпочтительная сериализация используется, когда мантисса или показатель степени являются integer, поэтому они будут закодированы наименьшим количеством byte.

Это также можно использовать для представления чисел с плавающей запятой в средах, которые не поддерживают IEEE 754.

. Декодированное представление см. в `expAndMantissa`.

</details>

**Реализация в заголовке:** [qcbor_encode.h:3485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3485) · [LMX adapter: document.lm2:13392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13392)

Источник: [qcbor_encode.h:1171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1171) · [LMX adapter: document.lm2:13392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13392) · [qcbor_encode.h:1209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1209) · [LMX adapter: document.lm2:13392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13392)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_6ed93b9ce87ba9bb"></a>
## `QCBOREncode_AddTBigFloatBigNum`

Добавьте в закодированный вывод большое число с плавающей запятой и большой мантиссой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, к которому нужно добавить bigfloat. |
| `uTagRequirement` | `uint8_t` | [in] Либо `QCBOR_ENCODE_AS_TAG`, либо |
| `Mantissa` | `UsefulBufC` | [in] Мантисса. |
| `bIsNegative` | `native_bool` | [in] false, если мантисса положительная, и true, если отрицательная. |
| `nBase2Exponent` | `int64_t` | [in] Показатель степени.  Это то же самое, что QCBOREncode_AddTBigFloat(), за исключением того, что мантисса представляет собой большое число (см. QCBOREncode_AddTPositiveBignum()), допускающее произвольную точность.  RFC 8949 Предпочтительная сериализация требует сокращения больших чисел, которые могут вписаться в integer, и кодироваться как целые, а не большие числа. Данная реализация этого не делает.  См. `expAndMantissa` для декодированного представления. |

```c
static void QCBOREncode_AddTBigFloatBigNum ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase2Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTBigFloatBigNum`](../document.lm2#L13293):**

```lm2
document.binary\qcbor\QCBOREncode_AddTBigFloatBigNum(input_pCtx input_uTagRequirement input_Mantissa input_bIsNegative input_nBase2Exponent)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ENCODE_AS_BORROWED.

</details>

**Реализация в заголовке:** [qcbor_encode.h:3566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3566) · [LMX adapter: document.lm2:13277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13277)

Источник: [qcbor_encode.h:1229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1229) · [LMX adapter: document.lm2:13277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13277) · [qcbor_encode.h:1251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1251) · [LMX adapter: document.lm2:13277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13277)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_9a72ba79a2b5f37e"></a>
## `QCBOREncode_AddTBigFloatBigNumToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `Mantissa` | `UsefulBufC` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `bIsNegative` | `native_bool` | Знак кодируемого или декодируемого большого числового значения. † |
| `nBase2Exponent` | `int64_t` | Двоичный показатель степени значения big-float в CBOR. † |

```c
static void QCBOREncode_AddTBigFloatBigNumToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase2Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTBigFloatBigNumToMapN`](../document.lm2#L12833):**

```lm2
document.binary\qcbor\QCBOREncode_AddTBigFloatBigNumToMapN(input_pCtx input_nLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase2Exponent)
```

**Реализация в заголовке:** [qcbor_encode.h:3603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3603) · [LMX adapter: document.lm2:12819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12819)

Источник: [qcbor_encode.h:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1266) · [LMX adapter: document.lm2:12819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12819)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_eb006b3997d8ea59"></a>
## `QCBOREncode_AddTBigFloatBigNumToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `Mantissa` | `UsefulBufC` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `bIsNegative` | `native_bool` | Знак кодируемого или декодируемого большого числового значения. † |
| `nBase2Exponent` | `int64_t` | Двоичный показатель степени значения big-float в CBOR. † |

```c
static void QCBOREncode_AddTBigFloatBigNumToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase2Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTBigFloatBigNumToMapSZ`](../document.lm2#L12012):**

```lm2
document.binary\qcbor\QCBOREncode_AddTBigFloatBigNumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase2Exponent)
```

**Реализация в заголовке:** [qcbor_encode.h:3587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3587) · [LMX adapter: document.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11998)

Источник: [qcbor_encode.h:1258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1258) · [LMX adapter: document.lm2:11998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11998)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_5e8829f96465394a"></a>
## `QCBOREncode_AddTBigFloatToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `nMantissa` | `int64_t` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `nBase2Exponent` | `int64_t` | Двоичный показатель степени значения big-float в CBOR. † |

```c
static void QCBOREncode_AddTBigFloatToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , int64_t nMantissa , int64_t nBase2Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTBigFloatToMapN`](../document.lm2#L12916):**

```lm2
document.binary\qcbor\QCBOREncode_AddTBigFloatToMapN(input_pCtx input_nLabel input_uTagRequirement input_nMantissa input_nBase2Exponent)
```

**Реализация в заголовке:** [qcbor_encode.h:3516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3516) · [LMX adapter: document.lm2:12905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12905)

Источник: [qcbor_encode.h:1222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1222) · [LMX adapter: document.lm2:12905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12905)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_631048c2ebae9c9b"></a>
## `QCBOREncode_AddTBigFloatToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `nMantissa` | `int64_t` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `nBase2Exponent` | `int64_t` | Двоичный показатель степени значения big-float в CBOR. † |

```c
static void QCBOREncode_AddTBigFloatToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , int64_t nMantissa , int64_t nBase2Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTBigFloatToMapSZ`](../document.lm2#L12095):**

```lm2
document.binary\qcbor\QCBOREncode_AddTBigFloatToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nMantissa input_nBase2Exponent)
```

**Реализация в заголовке:** [qcbor_encode.h:3505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3505) · [LMX adapter: document.lm2:12084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12084)

Источник: [qcbor_encode.h:1215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1215) · [LMX adapter: document.lm2:12084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12084)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_3553f495834444ec"></a>
## `QCBOREncode_AddTBinaryUUID`

Добавьте двоичный код UUID к закодированному выводу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, в который нужно добавить UUID. |
| `uTagRequirement` | `uint8_t` | [in] Либо `QCBOR_ENCODE_AS_TAG`, либо |
| `Bytes` | `UsefulBufC` | [in] pointer и длина двоичного файла UUID.  К выходным данным добавляется двоичный файл UUID, определенный в [RFC 4122] (https://www.rfc-editor.org/rfc/rfc4122.html) .  Он выводится как основной type CBOR 2, двоичная string, с тегом @ref CBOR_TAG_BIN_UUID, указывающим, что двоичная string является UUID. |

```c
static void QCBOREncode_AddTBinaryUUID ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC Bytes )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTBinaryUUID`](../document.lm2#L13205):**

```lm2
document.binary\qcbor\QCBOREncode_AddTBinaryUUID(input_pCtx input_uTagRequirement input_Bytes)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ENCODE_AS_BORROWED.

</details>

**Реализация в заголовке:** [qcbor_encode.h:3118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3118) · [LMX adapter: document.lm2:13194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13194)

Источник: [qcbor_encode.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-954) · [LMX adapter: document.lm2:13194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13194) · [qcbor_encode.h:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-970) · [LMX adapter: document.lm2:13194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13194)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_aa0be28e832b35a3"></a>
## `QCBOREncode_AddTBinaryUUIDToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `Bytes` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddTBinaryUUIDToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC Bytes )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTBinaryUUIDToMapN`](../document.lm2#L12754):**

```lm2
document.binary\qcbor\QCBOREncode_AddTBinaryUUIDToMapN(input_pCtx input_nLabel input_uTagRequirement input_Bytes)
```

**Реализация в заголовке:** [qcbor_encode.h:3139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3139) · [LMX adapter: document.lm2:12744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12744)

Источник: [qcbor_encode.h:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-981) · [LMX adapter: document.lm2:12744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12744)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_0fd299e8e665ce3e"></a>
## `QCBOREncode_AddTBinaryUUIDToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `Bytes` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddTBinaryUUIDToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC Bytes )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTBinaryUUIDToMapSZ`](../document.lm2#L11933):**

```lm2
document.binary\qcbor\QCBOREncode_AddTBinaryUUIDToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Bytes)
```

**Реализация в заголовке:** [qcbor_encode.h:3129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3129) · [LMX adapter: document.lm2:11923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11923)

Источник: [qcbor_encode.h:975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-975) · [LMX adapter: document.lm2:11923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11923)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_65e617a5631f727e"></a>
## `QCBOREncode_AddTDateEpoch`

Добавьте дату на основе эпохи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодировки, к которому нужно добавить дату. |
| `uTagRequirement` | `uint8_t` | [in] Либо `QCBOR_ENCODE_AS_TAG`, либо |
| `nDate` | `int64_t` | [in] Количество секунд с момента 1970-01-01T00:00Z во времени UTC.  Согласно RFC 8949 , это похоже на даты UNIX/Linux/POSIX. Это самый компактный способ указать дату и время в CBOR. Обратите внимание, что это всегда UTC и не включает часовой пояс.  Используйте QCBOREncode_AddDateString(), если вы хотите включить часовой пояс.  Здесь применяются предпочтительные правила integer сериализации, поэтому дата будет закодирована минимальным количеством byte. Примерно до года 2106 эти даты будут кодироваться в byte 6 — один byte для тега, один byte для type и byte 4 для integer. После этого он будет закодирован в byte 10.  Отрицательные значения поддерживаются для дат до 1970.  Если вас волнуют дополнительные секунды и такой уровень точности, убедитесь, что система, в которой вы запускаете этот код, делает это правильно. Этот код просто принимает переданное значение.  Эта реализация не может кодировать доли секунды с помощью float или double, хотя это разрешено CBOR, но вы можете закодировать их, если хотите, вызвав QCBOREncode_AddTag() и QCBOREncode_AddDouble().  Обработка ошибок аналогична QCBOREncode_AddInt64().  См. также QCBOREncode_AddTDaysEpoch(). |

```c
static void QCBOREncode_AddTDateEpoch ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , int64_t nDate )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTDateEpoch`](../document.lm2#L13351):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDateEpoch(input_pCtx input_uTagRequirement input_nDate)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ENCODE_AS_BORROWED.

</details>

**Реализация в заголовке:** [qcbor_encode.h:2953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2953) · [LMX adapter: document.lm2:13332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13332)

Источник: [qcbor_encode.h:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-775) · [LMX adapter: document.lm2:13332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13332) · [qcbor_encode.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-810) · [LMX adapter: document.lm2:13332](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13332)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_fc5cf2b1b9973869"></a>
## `QCBOREncode_AddTDateEpochToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `nDate` | `int64_t` | Дата эпохи для кодирования, измеренная в секундах с 1970-01-01 UTC. † |

```c
static void QCBOREncode_AddTDateEpochToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , int64_t nDate )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTDateEpochToMapN`](../document.lm2#L12871):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDateEpochToMapN(input_pCtx input_nLabel input_uTagRequirement input_nDate)
```

**Реализация в заголовке:** [qcbor_encode.h:2974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2974) · [LMX adapter: document.lm2:12861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12861)

Источник: [qcbor_encode.h:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-821) · [LMX adapter: document.lm2:12861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12861)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_8e2d4a933906cc86"></a>
## `QCBOREncode_AddTDateEpochToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `nDate` | `int64_t` | Дата эпохи для кодирования, измеренная в секундах с 1970-01-01 UTC. † |

```c
static void QCBOREncode_AddTDateEpochToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , int64_t nDate )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTDateEpochToMapSZ`](../document.lm2#L12050):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDateEpochToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nDate)
```

**Реализация в заголовке:** [qcbor_encode.h:2964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2964) · [LMX adapter: document.lm2:12040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12040)

Источник: [qcbor_encode.h:815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-815) · [LMX adapter: document.lm2:12040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12040)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_ee6cb086fff05157"></a>
## `QCBOREncode_AddTDateString`

Добавьте string RFC 3339 date.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодировки, к которому нужно добавить дату. |
| `uTagRequirement` | `uint8_t` | [in] Либо `QCBOR_ENCODE_AS_TAG`, либо |
| `szDate` | `const: @char` | [in] string, завершающаяся нулем, с датой для добавления.  string szDate должна иметь форму [RFC 3339] (https://www.rfc-editor.org/rfc/rfc3339.html) , определенную в разделе 3.3 в [RFC 4287] (https://www.rfc-editor.org/rfc/rfc4287.html). ). Это описано в разделе 3.4.1  в [RFC 8949] (https://www.rfc-editor.org/rfc/rfc8949.html#section3.1.4).  . Обратите внимание, что эта function вообще не проверяет format string даты. Если вы добавите string даты в неправильном format, сгенерированный CBOR будет неверным, и получатель может не справиться с ним.  Обработка ошибок аналогична QCBOREncode_AddInt64().  См. также QCBOREncode_AddTDayString(). |

```c
static void QCBOREncode_AddTDateString ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , const char * szDate )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTDateString`](../document.lm2#L13313):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDateString(input_pCtx input_uTagRequirement input_szDate)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ENCODE_AS_BORROWED.

</details>

**Реализация в заголовке:** [qcbor_encode.h:3941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3941) · [LMX adapter: document.lm2:13298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13298)

Источник: [qcbor_encode.h:1456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1456) · [LMX adapter: document.lm2:13298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13298) · [qcbor_encode.h:1480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1480) · [LMX adapter: document.lm2:13298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13298)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_53f42ccb6e963166"></a>
## `QCBOREncode_AddTDateStringToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `szDate` | `const: @char` | Текст даты и времени для строки даты CBOR. † |

```c
static void QCBOREncode_AddTDateStringToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , const char * szDate )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTDateStringToMapN`](../document.lm2#L12848):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDateStringToMapN(input_pCtx input_nLabel input_uTagRequirement input_szDate)
```

**Реализация в заголовке:** [qcbor_encode.h:3962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3962) · [LMX adapter: document.lm2:12838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12838)

Источник: [qcbor_encode.h:1491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1491) · [LMX adapter: document.lm2:12838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12838)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_6f25c1a7900b4275"></a>
## `QCBOREncode_AddTDateStringToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `szDate` | `const: @char` | Текст даты и времени для строки даты CBOR. † |

```c
static void QCBOREncode_AddTDateStringToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , const char * szDate )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTDateStringToMapSZ`](../document.lm2#L12027):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDateStringToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_szDate)
```

**Реализация в заголовке:** [qcbor_encode.h:3952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3952) · [LMX adapter: document.lm2:12017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12017)

Источник: [qcbor_encode.h:1485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1485) · [LMX adapter: document.lm2:12017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12017)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_ebd59f7fcb0761ea"></a>
## `QCBOREncode_AddTDaysEpoch`

Добавьте дату отсчета дней на основе эпохи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодировки, к которому нужно добавить дату. |
| `uTagRequirement` | `uint8_t` | [in] Либо `QCBOR_ENCODE_AS_TAG`, либо |
| `nDays` | `int64_t` | [in] Количество дней до или после 1970-01-0.  Этот format даты описан в [RFC 8943] (https://www.rfc-editor.org/rfc/rfc8943.html).  . Здесь применяются предпочтительные правила сериализации целых чисел, поэтому дата будет закодирована в минимальном количестве byte. Примерно до года 2149 эти даты будут кодироваться в byte 4 — один byte для тега, один byte для type и byte 2 для integer.  См. также QCBOREncode_AddTDateEpoch(). |

```c
static void QCBOREncode_AddTDaysEpoch ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , int64_t nDays )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTDaysEpoch`](../document.lm2#L13368):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDaysEpoch(input_pCtx input_uTagRequirement input_nDays)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ENCODE_AS_BORROWED.

</details>

**Реализация в заголовке:** [qcbor_encode.h:3010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3010) · [LMX adapter: document.lm2:13355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13355)

Источник: [qcbor_encode.h:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-830) · [LMX adapter: document.lm2:13355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13355) · [qcbor_encode.h:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-849) · [LMX adapter: document.lm2:13355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13355)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_ba5fa92b55736a95"></a>
## `QCBOREncode_AddTDaysEpochToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `nDays` | `int64_t` | Дата эпохи для кодирования, измеренная в днях относительно 1970-01-01. † |

```c
static void QCBOREncode_AddTDaysEpochToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , int64_t nDays )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTDaysEpochToMapN`](../document.lm2#L12885):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDaysEpochToMapN(input_pCtx input_nLabel input_uTagRequirement input_nDays)
```

**Реализация в заголовке:** [qcbor_encode.h:3031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3031) · [LMX adapter: document.lm2:12875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12875)

Источник: [qcbor_encode.h:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-860) · [LMX adapter: document.lm2:12875](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12875)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_9e8a656d658d3f65"></a>
## `QCBOREncode_AddTDaysEpochToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `nDays` | `int64_t` | Дата эпохи для кодирования, измеренная в днях относительно 1970-01-01. † |

```c
static void QCBOREncode_AddTDaysEpochToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , int64_t nDays )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTDaysEpochToMapSZ`](../document.lm2#L12064):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDaysEpochToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nDays)
```

**Реализация в заголовке:** [qcbor_encode.h:3021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3021) · [LMX adapter: document.lm2:12054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12054)

Источник: [qcbor_encode.h:854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-854) · [LMX adapter: document.lm2:12054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12054)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_f0a3b53923ac2f85"></a>
## `QCBOREncode_AddTDaysString`

Добавьте string только с датой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодировки, к которому нужно добавить дату. |
| `uTagRequirement` | `uint8_t` | [in] Либо `QCBOR_ENCODE_AS_TAG`, либо |
| `szDate` | `const: @char` | [in] string, завершающаяся нулем, с датой для добавления.  Этот format даты описан в [RFC 8943] (https://www.rfc-editor.org/rfc/rfc8943.html), , но в основном он ссылается на RFC 3339.  . string szDate должна быть в format, указанном ABNF для полной даты в [RFC 3339] (https://www.rfc-editor.org/rfc/rfc3339.html). . Примерами этого являются "1985-04-12" и "1937-01-01".  Время и часовой пояс никогда не включаются.  Обратите внимание, что эта function вообще не проверяет format string даты. Если вы добавите string даты в неправильном format, сгенерированный CBOR будет неверным, и получатель может не справиться с ним.  Обработка ошибок аналогична QCBOREncode_AddInt64().  См. также QCBOREncode_AddTDateString(). |

```c
static void QCBOREncode_AddTDaysString ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , const char * szDate )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTDaysString`](../document.lm2#L13327):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDaysString(input_pCtx input_uTagRequirement input_szDate)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ENCODE_AS_BORROWED.

</details>

**Реализация в заголовке:** [qcbor_encode.h:3995](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3995) · [LMX adapter: document.lm2:13298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13298)

Источник: [qcbor_encode.h:1497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1497) · [LMX adapter: document.lm2:13298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13298) · [qcbor_encode.h:1523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1523) · [LMX adapter: document.lm2:13298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13298)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_2c5c1eb91c14e6ba"></a>
## `QCBOREncode_AddTDaysStringToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `szDate` | `const: @char` | Текст даты и времени для строки даты CBOR. † |

```c
static void QCBOREncode_AddTDaysStringToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , const char * szDate )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTDaysStringToMapN`](../document.lm2#L12856):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDaysStringToMapN(input_pCtx input_nLabel input_uTagRequirement input_szDate)
```

**Реализация в заголовке:** [qcbor_encode.h:4016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4016) · [LMX adapter: document.lm2:12838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12838)

Источник: [qcbor_encode.h:1534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1534) · [LMX adapter: document.lm2:12838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12838)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_0544e969399f74e6"></a>
## `QCBOREncode_AddTDaysStringToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `szDate` | `const: @char` | Текст даты и времени для строки даты CBOR. † |

```c
static void QCBOREncode_AddTDaysStringToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , const char * szDate )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTDaysStringToMapSZ`](../document.lm2#L12035):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDaysStringToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_szDate)
```

**Реализация в заголовке:** [qcbor_encode.h:4006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4006) · [LMX adapter: document.lm2:12017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12017)

Источник: [qcbor_encode.h:1528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1528) · [LMX adapter: document.lm2:12017](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12017)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_5541db1b82b5e91a"></a>
## `QCBOREncode_AddTDecimalFraction`

Добавьте десятичную дробь к закодированному выводу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, к которому нужно добавить десятичную дробь. |
| `uTagRequirement` | `uint8_t` | [in] Либо `QCBOR_ENCODE_AS_TAG`, либо |
| `nMantissa` | `int64_t` | [in] Мантисса. |
| `nBase10Exponent` | `int64_t` | [in] Показатель степени.  Значение: `nMantissa` * 10 ^ `nBase10Exponent.`.  Десятичная дробь хороша для точного представления некоторых значений, которые невозможно точно представить с помощью стандарта C (IEEE 754)  числа с плавающей запятой. Числа большего и меньшего размера также могут быть представлены, чем числа с плавающей запятой, из-за большего количества bit в показателе степени.  Десятичная дробь передается в виде двух целых чисел: мантиссы и масштабного коэффициента по основанию 10.  Например, 273.15 представлен двумя integer 27315 и -2.  Показатель степени и мантисса имеют диапазон от `INT64_MIN` до |

```c
static void QCBOREncode_AddTDecimalFraction ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , int64_t nMantissa , int64_t nBase10Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTDecimalFraction`](../document.lm2#L13388):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDecimalFraction(input_pCtx input_uTagRequirement input_nMantissa input_nBase10Exponent)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ENCODE_AS_BORROWED.
INT64_MAX  для кодирования и декодирования (CBOR позволяет
от -UINT64_MAX до `UINT64_MAX`, но эта реализация не поддерживает этот диапазон, чтобы немного уменьшить размер кода и сложность интерфейса).

Предпочтительная сериализация используется, когда мантисса или показатель степени являются integer, поэтому они будут закодированы наименьшим количеством byte.

См. также QCBOREncode_AddTDecimalFractionBigNum() для десятичной дроби с произвольно большой точностью и QCBOREncode_AddTBigFloat().

Не существует представления положительной или отрицательной бесконечности или NaN (не числа). Используйте QCBOREncode_AddDouble() для их кодирования.

См. `expAndMantissa` для декодированного представления.

</details>

**Реализация в заголовке:** [qcbor_encode.h:3298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3298) · [LMX adapter: document.lm2:13373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13373)

Источник: [qcbor_encode.h:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1067) · [LMX adapter: document.lm2:13373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13373) · [qcbor_encode.h:1108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1108) · [LMX adapter: document.lm2:13373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13373)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_36cba87e48d12ce3"></a>
## `QCBOREncode_AddTDecimalFractionBigNum`

Добавьте десятичную дробь с большой мантиссой к закодированному выводу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, к которому нужно добавить десятичную дробь. |
| `uTagRequirement` | `uint8_t` | [in] Либо `QCBOR_ENCODE_AS_TAG`, либо |
| `Mantissa` | `UsefulBufC` | [in] Мантисса. |
| `bIsNegative` | `native_bool` | [in] false, если мантисса положительная, и true, если отрицательная. |
| `nBase10Exponent` | `int64_t` | [in] Показатель степени.  Это то же самое, что и QCBOREncode_AddTDecimalFraction(), за исключением того, что мантисса представляет собой большое число (см. QCBOREncode_AddTPositiveBignum()), что обеспечивает сколь угодно большую точность.  RFC 8949 Предпочтительная сериализация требует сокращения больших чисел, которые могут вписаться в integer, и кодироваться как целые, а не большие числа. Данная реализация этого не делает.  См. `expAndMantissa` для декодированного представления. |

```c
static void QCBOREncode_AddTDecimalFractionBigNum ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase10Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTDecimalFractionBigNum`](../document.lm2#L13273):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDecimalFractionBigNum(input_pCtx input_uTagRequirement input_Mantissa input_bIsNegative input_nBase10Exponent)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ENCODE_AS_BORROWED.

</details>

**Реализация в заголовке:** [qcbor_encode.h:3385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3385) · [LMX adapter: document.lm2:13256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13256)

Источник: [qcbor_encode.h:1128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1128) · [LMX adapter: document.lm2:13256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13256) · [qcbor_encode.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1149) · [LMX adapter: document.lm2:13256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13256)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_0932281b956ed610"></a>
## `QCBOREncode_AddTDecimalFractionBigNumToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `Mantissa` | `UsefulBufC` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `bIsNegative` | `native_bool` | Знак кодируемого или декодируемого большого числового значения. † |
| `nBase10Exponent` | `int64_t` | Десятичный показатель степени дробного значения CBOR. † |

```c
static void QCBOREncode_AddTDecimalFractionBigNumToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase10Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTDecimalFractionBigNumToMapN`](../document.lm2#L12815):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDecimalFractionBigNumToMapN(input_pCtx input_nLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase10Exponent)
```

**Реализация в заголовке:** [qcbor_encode.h:3422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3422) · [LMX adapter: document.lm2:12801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12801)

Источник: [qcbor_encode.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1164) · [LMX adapter: document.lm2:12801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12801)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_d48f6656486f4ed6"></a>
## `QCBOREncode_AddTDecimalFractionBigNumToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `Mantissa` | `UsefulBufC` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `bIsNegative` | `native_bool` | Знак кодируемого или декодируемого большого числового значения. † |
| `nBase10Exponent` | `int64_t` | Десятичный показатель степени дробного значения CBOR. † |

```c
static void QCBOREncode_AddTDecimalFractionBigNumToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC Mantissa , bool bIsNegative , int64_t nBase10Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTDecimalFractionBigNumToMapSZ`](../document.lm2#L11994):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDecimalFractionBigNumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Mantissa input_bIsNegative input_nBase10Exponent)
```

**Реализация в заголовке:** [qcbor_encode.h:3406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3406) · [LMX adapter: document.lm2:11980](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11980)

Источник: [qcbor_encode.h:1156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1156) · [LMX adapter: document.lm2:11980](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11980)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_bd3164b3a6d4b966"></a>
## `QCBOREncode_AddTDecimalFractionToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `nMantissa` | `int64_t` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `nBase10Exponent` | `int64_t` | Десятичный показатель степени дробного значения CBOR. † |

```c
static void QCBOREncode_AddTDecimalFractionToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , int64_t nMantissa , int64_t nBase10Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTDecimalFractionToMapN`](../document.lm2#L12901):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDecimalFractionToMapN(input_pCtx input_nLabel input_uTagRequirement input_nMantissa input_nBase10Exponent)
```

**Реализация в заголовке:** [qcbor_encode.h:3332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3332) · [LMX adapter: document.lm2:12890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12890)

Источник: [qcbor_encode.h:1121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1121) · [LMX adapter: document.lm2:12890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12890)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_00bb7e43f37c89d1"></a>
## `QCBOREncode_AddTDecimalFractionToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `nMantissa` | `int64_t` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `nBase10Exponent` | `int64_t` | Десятичный показатель степени дробного значения CBOR. † |

```c
static void QCBOREncode_AddTDecimalFractionToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , int64_t nMantissa , int64_t nBase10Exponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTDecimalFractionToMapSZ`](../document.lm2#L12080):**

```lm2
document.binary\qcbor\QCBOREncode_AddTDecimalFractionToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_nMantissa input_nBase10Exponent)
```

**Реализация в заголовке:** [qcbor_encode.h:3318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3318) · [LMX adapter: document.lm2:12069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12069)

Источник: [qcbor_encode.h:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1114) · [LMX adapter: document.lm2:12069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12069)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_f776ee8e2d65153d"></a>
## `QCBOREncode_AddTMIMEData`

MIME закодированные данные на закодированный вывод.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, в который нужно добавить данные MIME. |
| `uTagRequirement` | `uint8_t` | [in] Либо `QCBOR_ENCODE_AS_TAG`, либо |
| `MIMEData` | `UsefulBufC` | [in] pointer и длина данных MIME.  Текстовое содержимое имеет format MIME согласно [RFC 2045] (https://www.rfc-editor.org/rfc/rfc2045.html) , включая заголовки.  Он выводится как CBOR основного type 2, двоичная string с тегом |

```c
static void QCBOREncode_AddTMIMEData ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC MIMEData )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTMIMEData`](../document.lm2#L13220):**

```lm2
document.binary\qcbor\QCBOREncode_AddTMIMEData(input_pCtx input_uTagRequirement input_MIMEData)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ENCODE_AS_BORROWED.
CBOR_TAG_BINARY_MIME , указывающая, что строка представляет собой данные MIME.  В результате выводится тег 257, а не тег 36, поскольку он может содержать любой type двоичного файла MIME, bit 7, bit 8, цитируемый-печатный и base64, где тег 36 не может.

Предыдущие версии QCBOR, те, что были до быстрого декодирования, выводили тег 36. Декодирование поддерживает оба тега 36 и 257.  (если необходимо старое поведение с тегом 36, скопируйте встроенные function ниже и измените номер тега).

См. также QCBORDecode_GetMIMEMessage() и QCBOR_TYPE_BINARY_MIME.

Это не переводит окончания строк. См. QCBOREncode_AddText() для обсуждения окончания строк в CBOR.

</details>

**Реализация в заголовке:** [qcbor_encode.h:3887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3887) · [LMX adapter: document.lm2:13209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13209)

Источник: [qcbor_encode.h:1410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1410) · [LMX adapter: document.lm2:13209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13209) · [qcbor_encode.h:1439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1439) · [LMX adapter: document.lm2:13209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13209)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_b9eb0d9d2734316d"></a>
## `QCBOREncode_AddTMIMEDataToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `MIMEData` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddTMIMEDataToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC MIMEData )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTMIMEDataToMapN`](../document.lm2#L12768):**

```lm2
document.binary\qcbor\QCBOREncode_AddTMIMEDataToMapN(input_pCtx input_nLabel input_uTagRequirement input_MIMEData)
```

**Реализация в заголовке:** [qcbor_encode.h:3908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3908) · [LMX adapter: document.lm2:12758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12758)

Источник: [qcbor_encode.h:1450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1450) · [LMX adapter: document.lm2:12758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12758)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_cc7195ca69a186e1"></a>
## `QCBOREncode_AddTMIMEDataToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `MIMEData` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddTMIMEDataToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC MIMEData )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTMIMEDataToMapSZ`](../document.lm2#L11947):**

```lm2
document.binary\qcbor\QCBOREncode_AddTMIMEDataToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_MIMEData)
```

**Реализация в заголовке:** [qcbor_encode.h:3898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3898) · [LMX adapter: document.lm2:11937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11937)

Источник: [qcbor_encode.h:1444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1444) · [LMX adapter: document.lm2:11937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11937)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_469a5eb2fc0558ed"></a>
## `QCBOREncode_AddTNegativeBignum`

Добавьте отрицательное большое число к закодированному выводу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования. |
| `uTagRequirement` | `uint8_t` | [in] Либо `QCBOR_ENCODE_AS_TAG`, либо |
| `BigNumber` | `UsefulBufC` | [in] pointer и длина большого числа. |

```c
static void QCBOREncode_AddTNegativeBignum ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC BigNumber )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTNegativeBignum`](../document.lm2#L13182):**

```lm2
document.binary\qcbor\QCBOREncode_AddTNegativeBignum(input_pCtx input_uTagRequirement input_BigNumber)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ENCODE_AS_BORROWED.
BigNumber представляет собой integer произвольной точности в сетевом/обратном byte order.  Первый byte является самым значимым.

Он закодирован как основной type CBOR 2, двоичная string, возможно, с тегом `CBOR_TAG_NEG_BIGNUM`. См. раздел RFC 8949  3.4.3]
(https://www.rfc-editor.org/rfc/rfc8949.html#section-3.4.3). . Никакая обработка, такая как удаление ведущих нулей или необходимое offset 1 для отрицательных значений, не выполняется.

RFC 8949 Предпочтительная сериализация требует больших чисел, которые
будет соответствовать integer и будет закодирован как integer. Это не выполняется.

</details>

**Реализация в заголовке:** [qcbor_encode.h:3235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3235) · [LMX adapter: document.lm2:13173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13173)

Источник: [qcbor_encode.h:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1026) · [LMX adapter: document.lm2:13173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13173) · [qcbor_encode.h:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1049) · [LMX adapter: document.lm2:13173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13173)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_830f5bc244fe9a88"></a>
## `QCBOREncode_AddTNegativeBignumToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `BigNumber` | `UsefulBufC` | Байты абсолютного значения большого целого числа CBOR. † |

```c
static void QCBOREncode_AddTNegativeBignumToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC BigNumber )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTNegativeBignumToMapN`](../document.lm2#L12732):**

```lm2
document.binary\qcbor\QCBOREncode_AddTNegativeBignumToMapN(input_pCtx input_nLabel input_uTagRequirement input_BigNumber)
```

**Реализация в заголовке:** [qcbor_encode.h:3256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3256) · [LMX adapter: document.lm2:12722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12722)

Источник: [qcbor_encode.h:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1060) · [LMX adapter: document.lm2:12722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12722)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_ea6b018e598b18a9"></a>
## `QCBOREncode_AddTNegativeBignumToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `BigNumber` | `UsefulBufC` | Байты абсолютного значения большого целого числа CBOR. † |

```c
static void QCBOREncode_AddTNegativeBignumToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC BigNumber )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTNegativeBignumToMapSZ`](../document.lm2#L11911):**

```lm2
document.binary\qcbor\QCBOREncode_AddTNegativeBignumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_BigNumber)
```

**Реализация в заголовке:** [qcbor_encode.h:3246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3246) · [LMX adapter: document.lm2:11901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11901)

Источник: [qcbor_encode.h:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1054) · [LMX adapter: document.lm2:11901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11901)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_5c76516daae9f2c8"></a>
## `QCBOREncode_AddTPositiveBignum`

Добавьте положительное большое число к закодированному выводу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования. |
| `uTagRequirement` | `uint8_t` | [in] Либо `QCBOR_ENCODE_AS_TAG`, либо |
| `BigNumber` | `UsefulBufC` | [in] pointer и длина большого числа. |

```c
static void QCBOREncode_AddTPositiveBignum ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC BigNumber )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTPositiveBignum`](../document.lm2#L13190):**

```lm2
document.binary\qcbor\QCBOREncode_AddTPositiveBignum(input_pCtx input_uTagRequirement input_BigNumber)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ENCODE_AS_BORROWED.
BigNumber представляет собой integer произвольной точности в сетевом/обратном byte order.  Первый byte является самым значимым.

Он закодирован как основной type CBOR 2, двоичная string, возможно, с тегом `CBOR_TAG_POS_BIGNUM`. См. [RFC 8949 раздел 3.4.3]
(https://www.rfc-editor.org/rfc/rfc8949.html#section-3.4.3). . Никакая обработка, такая как удаление ведущих нулей, не выполняется.

RFC 8949 Предпочтительная сериализация требует, чтобы большие числа, которые помещаются в integer, были закодированы как integer. Это не выполняется.

</details>

**Реализация в заголовке:** [qcbor_encode.h:3175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3175) · [LMX adapter: document.lm2:13173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13173)

Источник: [qcbor_encode.h:987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-987) · [LMX adapter: document.lm2:13173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13173) · [qcbor_encode.h:1009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1009) · [LMX adapter: document.lm2:13173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13173)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_9798afdfb6834e41"></a>
## `QCBOREncode_AddTPositiveBignumToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `BigNumber` | `UsefulBufC` | Байты абсолютного значения большого целого числа CBOR. † |

```c
static void QCBOREncode_AddTPositiveBignumToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC BigNumber )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTPositiveBignumToMapN`](../document.lm2#L12740):**

```lm2
document.binary\qcbor\QCBOREncode_AddTPositiveBignumToMapN(input_pCtx input_nLabel input_uTagRequirement input_BigNumber)
```

**Реализация в заголовке:** [qcbor_encode.h:3196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3196) · [LMX adapter: document.lm2:12722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12722)

Источник: [qcbor_encode.h:1020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1020) · [LMX adapter: document.lm2:12722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12722)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_acf9068428c074a6"></a>
## `QCBOREncode_AddTPositiveBignumToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `BigNumber` | `UsefulBufC` | Байты абсолютного значения большого целого числа CBOR. † |

```c
static void QCBOREncode_AddTPositiveBignumToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC BigNumber )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTPositiveBignumToMapSZ`](../document.lm2#L11919):**

```lm2
document.binary\qcbor\QCBOREncode_AddTPositiveBignumToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_BigNumber)
```

**Реализация в заголовке:** [qcbor_encode.h:3186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3186) · [LMX adapter: document.lm2:11901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11901)

Источник: [qcbor_encode.h:1014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1014) · [LMX adapter: document.lm2:11901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11901)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_aaa8ed91f7428828"></a>
## `QCBOREncode_AddTRegex`

Добавьте регулярное выражение, совместимое с Perl.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, в который нужно добавить регулярное выражение. |
| `uTagRequirement` | `uint8_t` | [in] Либо `QCBOR_ENCODE_AS_TAG`, либо |
| `Regex` | `UsefulBufC` | [in] pointer и длина регулярного выражения.  Текстовое содержимое представляет собой регулярные выражения, совместимые с Perl (PCRE)/синтаксис JavaScript [ECMA262].  Он выводится как основной type CBOR 3, текстовая string, с тегом @ref CBOR_TAG_REGEX, указывающим, что текстовая string является регулярным выражением. |

```c
static void QCBOREncode_AddTRegex ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC Regex )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTRegex`](../document.lm2#L13235):**

```lm2
document.binary\qcbor\QCBOREncode_AddTRegex(input_pCtx input_uTagRequirement input_Regex)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ENCODE_AS_BORROWED.

</details>

**Реализация в заголовке:** [qcbor_encode.h:3832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3832) · [LMX adapter: document.lm2:13224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13224)

Источник: [qcbor_encode.h:1378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1378) · [LMX adapter: document.lm2:13224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13224) · [qcbor_encode.h:1393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1393) · [LMX adapter: document.lm2:13224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13224)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_61a5a3fc23665851"></a>
## `QCBOREncode_AddTRegexToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `Regex` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddTRegexToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC Regex )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTRegexToMapN`](../document.lm2#L12782):**

```lm2
document.binary\qcbor\QCBOREncode_AddTRegexToMapN(input_pCtx input_nLabel input_uTagRequirement input_Regex)
```

**Реализация в заголовке:** [qcbor_encode.h:3853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3853) · [LMX adapter: document.lm2:12772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12772)

Источник: [qcbor_encode.h:1404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1404) · [LMX adapter: document.lm2:12772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12772)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_5460369e61ce1a73"></a>
## `QCBOREncode_AddTRegexToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `Regex` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddTRegexToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC Regex )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTRegexToMapSZ`](../document.lm2#L11961):**

```lm2
document.binary\qcbor\QCBOREncode_AddTRegexToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_Regex)
```

**Реализация в заголовке:** [qcbor_encode.h:3843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3843) · [LMX adapter: document.lm2:11951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11951)

Источник: [qcbor_encode.h:1398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1398) · [LMX adapter: document.lm2:11951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11951)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_cdd691ed25ea22df"></a>
## `QCBOREncode_AddTURI`

Добавьте текст URI к закодированному выводу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, в который нужно добавить URI. |
| `uTagRequirement` | `uint8_t` | [in] Либо `QCBOR_ENCODE_AS_TAG`, либо |
| `URI` | `UsefulBufC` | [in] pointer и длина URI.  format URI должен соответствовать [RFC 3986] (https://www.rfc-editor.org/rfc/rfc3986.html).  . Он выводится как основной type CBOR 3, текстовая string с тегом @ref CBOR_TAG_URI, указывающим, что текстовая string является URI.  URI в string NULL, завершающейся `szURI`, можно легко добавить с помощью этого кода:  QCBOREncode_AddTURI(pCtx, QCBOR_ENCODE_AS_TAG, UsefulBuf_FromSZ(szURI)); |

```c
static void QCBOREncode_AddTURI ( QCBOREncodeContext * pCtx , uint8_t uTagRequirement , UsefulBufC URI )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTURI`](../document.lm2#L13251):**

```lm2
document.binary\qcbor\QCBOREncode_AddTURI(input_pCtx input_uTagRequirement input_URI)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ENCODE_AS_BORROWED.

</details>

**Реализация в заголовке:** [qcbor_encode.h:3664](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3664) · [LMX adapter: document.lm2:13239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13239)

Источник: [qcbor_encode.h:1276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1276) · [LMX adapter: document.lm2:13239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13239) · [qcbor_encode.h:1296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1296) · [LMX adapter: document.lm2:13239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13239)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_cf888e74f3f54918"></a>
## `QCBOREncode_AddTURIToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `URI` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddTURIToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint8_t uTagRequirement , UsefulBufC URI )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTURIToMapN`](../document.lm2#L12796):**

```lm2
document.binary\qcbor\QCBOREncode_AddTURIToMapN(input_pCtx input_nLabel input_uTagRequirement input_URI)
```

**Реализация в заголовке:** [qcbor_encode.h:3685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3685) · [LMX adapter: document.lm2:12786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12786)

Источник: [qcbor_encode.h:1307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1307) · [LMX adapter: document.lm2:12786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12786)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_d9d8366878588873"></a>
## `QCBOREncode_AddTURIToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uTagRequirement` | `uint8_t` | Правило обязательности, допустимости или запрета семантического тега CBOR. † |
| `URI` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddTURIToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint8_t uTagRequirement , UsefulBufC URI )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTURIToMapSZ`](../document.lm2#L11975):**

```lm2
document.binary\qcbor\QCBOREncode_AddTURIToMapSZ(input_pCtx input_szLabel input_uTagRequirement input_URI)
```

**Реализация в заголовке:** [qcbor_encode.h:3675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3675) · [LMX adapter: document.lm2:11965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11965)

Источник: [qcbor_encode.h:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1301) · [LMX adapter: document.lm2:11965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11965)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_9c30bd0346293e21"></a>
## `QCBOREncode_AddTag`

Добавьте номер тега.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодировки, к которому нужно добавить тег. |
| `uTag` | `uint64_t` | [in] Добавляемый тег.  В результате выводится элемент основного type CBOR 6, который помечает следующий элемент данных, который обычно выводится, чтобы указать, что это какой-то новый datatype.  Для многих распространенных стандартных тегов предусмотрена function кодирования данных с их помощью, но в этом нет необходимости. Например, QCBOREncode_AddTDateEpoch() уже существует для вывода целых чисел, представляющих даты с правильным тегом.  Тег применяется к следующему элементу данных, добавляемому в закодированный вывод. Элемент данных, который должен быть помечен, может относиться к любому основному type CBOR. К элементу данных можно добавить любое количество тегов, вызвав это несколько раз перед добавлением элемента данных.  См. `Tags`-Обзор для обсуждения создания новых нестандартных тегов. См. QCBORDecode_GetNext() для обсуждения декодирования пользовательских тегов. |

```c
static void QCBOREncode_AddTag ( QCBOREncodeContext * pCtx , uint64_t uTag )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTag`](../document.lm2#L13077):**

```lm2
document.binary\qcbor\QCBOREncode_AddTag(input_pCtx input_uTag)
```

**Реализация в заголовке:** [qcbor_encode.h:2803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2803) · [LMX adapter: document.lm2:13063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13063)

Источник: [qcbor_encode.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-748) · [LMX adapter: document.lm2:13063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13063) · [qcbor_encode.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-772) · [LMX adapter: document.lm2:13063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13063)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_03cbea4c681446d9"></a>
## `QCBOREncode_AddText`

Добавьте текстовую string UTF-8  к закодированному выводу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодировки, в который нужно добавить текст. |
| `Text` | `UsefulBufC` | [in] pointer и длина добавляемого текста.  Передаваемый текст должен быть не закодирован UTF-8  в соответствии с [RFC 3629] (https://www.rfc-editor.org/rfc/rfc3629.html). . Завершение NULL отсутствует. Текст добавляется как основной type CBOR 3.  При вызове с `nBytesLen`, равным 0, будет добавлена ​​пустая строка. Когда `nBytesLen` — 0, `pBytes` , может быть `NULL.`  Обратите внимание, что ограничение длины buffer до `uint32_t` является полностью преднамеренным, поскольку этот кодер не способен кодировать большую длину. Ограничение на 4 ГБ для текстовой строки не должно быть проблемой.  Текстовые строки в интернет-протоколах (в проводной сети) разделяются либо CRLF, либо просто LF. Официально во многих протоколах указан CRLF, но реализации часто работают с любым из них. type CBOR Текст 3 может быть любым окончанием строки или даже смесью того и другого.  Операционные системы обычно имеют соглашение о конце строки. Windows использует CRLF. Linux и MacOS используют LF. Некоторые приложения на данном OS могут работать с любым из них, а некоторые — нет.  Большинство случаев использования и протоколов CBOR, использующих текст type 3, будут работать с любым окончанием строки. Однако некоторые варианты использования или протоколы могут не работать ни с тем, ни с другим, и в этом случае необходима трансляция в локальное соглашение о конце строки и/или из него, обычно это OS.  QCBOR не выполняет перевод конца строки для текста type 3 при кодировании и декодировании.  Обработка ошибок аналогична QCBOREncode_AddInt64(). |

```c
static void QCBOREncode_AddText ( QCBOREncodeContext * pCtx , UsefulBufC Text )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddText`](../document.lm2#L11279):**

```lm2
document.binary\qcbor\QCBOREncode_AddText(input_pCtx input_Text)
```

**Реализация в заголовке:** [qcbor_encode.h:2741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2741) · [LMX adapter: document.lm2:11260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11260)

Источник: [qcbor_encode.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-563) · [LMX adapter: document.lm2:11260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11260) · [qcbor_encode.h:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-602) · [LMX adapter: document.lm2:11260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11260)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_c0e5a0811fc63ad3"></a>
## `QCBOREncode_AddTextToMap`

Вместо этого используйте QCBOREncode_AddTextToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `Text` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddTextToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Text )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTextToMap`](../document.lm2#L11576):**

```lm2
document.binary\qcbor\QCBOREncode_AddTextToMap(input_pCtx input_szLabel input_Text)
```

**Реализация в заголовке:** [qcbor_encode.h:2756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2756) · [LMX adapter: document.lm2:11567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11567)

Источник: [qcbor_encode.h:2238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2238) · [LMX adapter: document.lm2:11567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11567) · [qcbor_encode.h:2240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2240) · [LMX adapter: document.lm2:11567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11567)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_e0d69865a7ced0e8"></a>
## `QCBOREncode_AddTextToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `Text` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddTextToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC Text )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTextToMapN`](../document.lm2#L12462):**

```lm2
document.binary\qcbor\QCBOREncode_AddTextToMapN(input_pCtx input_nLabel input_Text)
```

**Реализация в заголовке:** [qcbor_encode.h:2762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2762) · [LMX adapter: document.lm2:12454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12454)

Источник: [qcbor_encode.h:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-608) · [LMX adapter: document.lm2:12454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12454)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_4e8ea98c25ae7037"></a>
## `QCBOREncode_AddTextToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `Text` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddTextToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC Text )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddTextToMapSZ`](../document.lm2#L11583):**

```lm2
document.binary\qcbor\QCBOREncode_AddTextToMapSZ(input_pCtx input_szLabel input_Text)
```

**Реализация в заголовке:** [qcbor_encode.h:2747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2747) · [LMX adapter: document.lm2:11567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11567)

Источник: [qcbor_encode.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-605) · [LMX adapter: document.lm2:11567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11567)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_bfb5b767ddb4cd21"></a>
## `QCBOREncode_AddUInt64`

Добавьте unsigned 64-битное integer к закодированному выводу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, к которому нужно добавить integer. |
| `uNum` | `uint64_t` | [in] integer, которое нужно добавить.  integer будет закодировано и добавлено к выводу CBOR.  Единственная причина использовать эту function — это для целых чисел, больших, чем |

```c
static void QCBOREncode_AddUInt64 ( QCBOREncodeContext * pCtx , uint64_t uNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddUInt64`](../document.lm2#L13059):**

```lm2
document.binary\qcbor\QCBOREncode_AddUInt64(input_pCtx input_uNum)
```

<details>
<summary>Подробности из документации библиотеки</summary>

INT64_MAX и меньше, чем `UINT64_MAX.`. В противном случае QCBOREncode_AddInt64() будет работать нормально.

Обработка ошибок такая же, как и для QCBOREncode_AddInt64().

</details>

**Реализация в заголовке:** [qcbor_encode.h:2709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2709) · [LMX adapter: document.lm2:13051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13051)

Источник: [qcbor_encode.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-539) · [LMX adapter: document.lm2:13051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13051) · [qcbor_encode.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-554) · [LMX adapter: document.lm2:13051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13051)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_2a7477cfbf939be3"></a>
## `QCBOREncode_AddUInt64ToMap`

Вместо этого используйте QCBOREncode_AddUInt64ToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uNum` | `uint64_t` | Беззнаковое целое для кодирования как значение элемента карты CBOR. † |

```c
static void QCBOREncode_AddUInt64ToMap ( QCBOREncodeContext * pCtx , const char * szLabel , uint64_t uNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddUInt64ToMap`](../document.lm2#L11867):**

```lm2
document.binary\qcbor\QCBOREncode_AddUInt64ToMap(input_pCtx input_szLabel input_uNum)
```

**Реализация в заголовке:** [qcbor_encode.h:2725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2725) · [LMX adapter: document.lm2:11858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858)

Источник: [qcbor_encode.h:2234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2234) · [LMX adapter: document.lm2:11858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858) · [qcbor_encode.h:2236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2236) · [LMX adapter: document.lm2:11858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858) · [qcbor_encode.h:2234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2234) · [LMX adapter: document.lm2:11858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_c53bdad16b9fc2a7"></a>
## `QCBOREncode_AddUInt64ToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `uNum` | `uint64_t` | Беззнаковое целое для кодирования как значение элемента карты CBOR. † |

```c
static void QCBOREncode_AddUInt64ToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , uint64_t uNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddUInt64ToMapN`](../document.lm2#L12695):**

```lm2
document.binary\qcbor\QCBOREncode_AddUInt64ToMapN(input_pCtx input_nLabel input_uNum)
```

**Реализация в заголовке:** [qcbor_encode.h:2731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2731) · [LMX adapter: document.lm2:12687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12687)

Источник: [qcbor_encode.h:560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-560) · [LMX adapter: document.lm2:12687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12687)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_b096d533959ae064"></a>
## `QCBOREncode_AddUInt64ToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `uNum` | `uint64_t` | Беззнаковое целое для кодирования как значение элемента карты CBOR. † |

```c
static void QCBOREncode_AddUInt64ToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , uint64_t uNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddUInt64ToMapSZ`](../document.lm2#L11874):**

```lm2
document.binary\qcbor\QCBOREncode_AddUInt64ToMapSZ(input_pCtx input_szLabel input_uNum)
```

**Реализация в заголовке:** [qcbor_encode.h:2716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2716) · [LMX adapter: document.lm2:11858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858)

Источник: [qcbor_encode.h:557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-557) · [LMX adapter: document.lm2:11858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11858)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_6c9e7ce7c1aacb3c"></a>
## `QCBOREncode_AddURI`

Вместо этого используйте QCBOREncode_AddTURI().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `URI` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddURI ( QCBOREncodeContext * pCtx , UsefulBufC URI )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddURI`](../document.lm2#L11290):**

```lm2
document.binary\qcbor\QCBOREncode_AddURI(input_pCtx input_URI)
```

**Реализация в заголовке:** [qcbor_encode.h:3695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3695) · [LMX adapter: document.lm2:11283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11283)

Источник: [qcbor_encode.h:2410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2410) · [LMX adapter: document.lm2:11283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11283) · [qcbor_encode.h:2412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2412) · [LMX adapter: document.lm2:11283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11283)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_12547a8e4ecf438f"></a>
## `QCBOREncode_AddURIToMap`

Вместо этого используйте QCBOREncode_AddTURIToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `URI` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddURIToMap ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBufC URI )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddURIToMap`](../document.lm2#L11596):**

```lm2
document.binary\qcbor\QCBOREncode_AddURIToMap(input_pCtx input_szLabel input_URI)
```

**Реализация в заголовке:** [qcbor_encode.h:3701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3701) · [LMX adapter: document.lm2:11587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11587)

Источник: [qcbor_encode.h:2414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2414) · [LMX adapter: document.lm2:11587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11587) · [qcbor_encode.h:2416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2416) · [LMX adapter: document.lm2:11587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11587)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_dd9b9a85a45f2216"></a>
## `QCBOREncode_AddURIToMapN`

Вместо этого используйте QCBOREncode_AddTURIToMapN().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `URI` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_AddURIToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBufC URI )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddURIToMapN`](../document.lm2#L12475):**

```lm2
document.binary\qcbor\QCBOREncode_AddURIToMapN(input_pCtx input_nLabel input_URI)
```

**Реализация в заголовке:** [qcbor_encode.h:3709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3709) · [LMX adapter: document.lm2:12466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12466)

Источник: [qcbor_encode.h:2418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2418) · [LMX adapter: document.lm2:12466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12466) · [qcbor_encode.h:2420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2420) · [LMX adapter: document.lm2:12466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12466)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_8cb5ac618d0d2da8"></a>
## `QCBOREncode_AddUndef`

Добавьте "undef" к закодированному выводу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, в который нужно добавить "undef".  Добавляет значение undef как основной type CBOR 7.  Обратите внимание, что это значение не будет преобразовано в JSON.  "undef" . Оно не имеет какого-либо специального значения в CBOR, например, завершающего значения для string или пустого значения.  Обработка ошибок аналогична QCBOREncode_AddInt64(). |

```c
static void QCBOREncode_AddUndef ( QCBOREncodeContext * pCtx )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddUndef`](../document.lm2#L14096):**

```lm2
document.binary\qcbor\QCBOREncode_AddUndef(input_pCtx)
```

**Реализация в заголовке:** [qcbor_encode.h:4126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4126) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

Источник: [qcbor_encode.h:1582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1582) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1597) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_85a1eb30673ab3bf"></a>
## `QCBOREncode_AddUndefToMap`

Вместо этого используйте QCBOREncode_AddUndefToMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBOREncode_AddUndefToMap ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddUndefToMap`](../document.lm2#L11357):**

```lm2
document.binary\qcbor\QCBOREncode_AddUndefToMap(input_pCtx input_szLabel)
```

**Реализация в заголовке:** [qcbor_encode.h:4139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4139) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

Источник: [qcbor_encode.h:2506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2506) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337) · [qcbor_encode.h:2508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2508) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_ac918d3a4ad4e8a8"></a>
## `QCBOREncode_AddUndefToMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBOREncode_AddUndefToMapN ( QCBOREncodeContext * pCtx , int64_t nLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddUndefToMapN`](../document.lm2#L12285):**

```lm2
document.binary\qcbor\QCBOREncode_AddUndefToMapN(input_pCtx input_nLabel)
```

**Реализация в заголовке:** [qcbor_encode.h:4145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4145) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

Источник: [qcbor_encode.h:1603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1603) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_084b8200a1c96fcd"></a>
## `QCBOREncode_AddUndefToMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBOREncode_AddUndefToMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_AddUndefToMapSZ`](../document.lm2#L11363):**

```lm2
document.binary\qcbor\QCBOREncode_AddUndefToMapSZ(input_pCtx input_szLabel)
```

**Реализация в заголовке:** [qcbor_encode.h:4132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4132) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

Источник: [qcbor_encode.h:1600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1600) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_7c62738cdbecb7e2"></a>
## `QCBOREncode_BstrWrap`

Укажите начало закодированного CBOR, которое нужно обернуть в bstr.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования для открытия упакованного в bstr CBOR.  Все добавленные закодированные элементы между этим вызовом и вызовом QCBOREncode_CloseBstrWrap2() будут заключены в bstr. Они появятся в конечном выводе в виде байтовой string.  Эта string byte будет содержать закодированный CBOR. Это увеличивает уровень вложенности на единицу.  Типичный вариант использования — закодированный CBOR, который должен быть криптографически хеширован как часть [RFC 9052, COSE] (https://www.rfc-editor.org/rfc/rfc9052.html) implementation. string byte-оберток принимается в качестве входных данных хеш-function (именно поэтому она возвращается QCBOREncode_CloseBstrWrap2()).  Также легко восстановиться при декодировании стандартными декодерами CBOR.  Использование QCBOREncode_BstrWrap() и QCBOREncode_CloseBstrWrap2() позволяет избежать необходимости сначала кодировать элементы в одном buffer (например, payload COSE), а затем добавлять этот buffer как bstr к другой кодировке (например, byte, подлежащим подписанию COSE, `Sig_structure`), что потенциально сокращает memory вдвое. необходимо.  CBOR по своей природе должен быть декодирован поэлементно, по порядку с самого начала.  Заключив некоторый CBOR в байтовую string, декодирование этого завернутого CBOR можно пропустить. Это еще один вариант использования переноса, возможно, потому, что CBOR большой и глубоко вложенный. Возможно, API для обработки одного определенного сообщения CBOR, которое встраивается в другое, принимают входные данные только в виде байтовой string. Возможно, желание состоит в том, чтобы иметь возможность декодировать выходной слой даже в завернутом виде с ошибками. |

```c
static void QCBOREncode_BstrWrap ( QCBOREncodeContext * pCtx )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_BstrWrap`](../document.lm2#L14115):**

```lm2
document.binary\qcbor\QCBOREncode_BstrWrap(input_pCtx)
```

**Реализация в заголовке:** [qcbor_encode.h:4291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4291) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

Источник: [qcbor_encode.h:1845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1845) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1877) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_900b5474c33caa54"></a>
## `QCBOREncode_BstrWrapInMap`

Вместо этого используйте QCBOREncode_BstrWrapInMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBOREncode_BstrWrapInMap ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_BstrWrapInMap`](../document.lm2#L11370):**

```lm2
document.binary\qcbor\QCBOREncode_BstrWrapInMap(input_pCtx input_szLabel)
```

**Реализация в заголовке:** [qcbor_encode.h:4304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4304) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

Источник: [qcbor_encode.h:2534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2534) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337) · [qcbor_encode.h:2536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2536) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_f4d41619faf0b2ed"></a>
## `QCBOREncode_BstrWrapInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBOREncode_BstrWrapInMapN ( QCBOREncodeContext * pCtx , int64_t nLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_BstrWrapInMapN`](../document.lm2#L12291):**

```lm2
document.binary\qcbor\QCBOREncode_BstrWrapInMapN(input_pCtx input_nLabel)
```

**Реализация в заголовке:** [qcbor_encode.h:4310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4310) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

Источник: [qcbor_encode.h:1883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1883) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_256893b4f4da49a1"></a>
## `QCBOREncode_BstrWrapInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBOREncode_BstrWrapInMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_BstrWrapInMapSZ`](../document.lm2#L11376):**

```lm2
document.binary\qcbor\QCBOREncode_BstrWrapInMapSZ(input_pCtx input_szLabel)
```

**Реализация в заголовке:** [qcbor_encode.h:4297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4297) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

Источник: [qcbor_encode.h:1880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1880) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_1ac16fb0aea0aec7"></a>
## `QCBOREncode_CancelBstrWrap`

Отменить перенос string byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования.  Это отменяет QCBOREncode_BstrWrap(), делая кодировку так, как если бы она никогда не вызывалась.  предупреждение: это не работает на QCBOREncode_BstrWrapInMapSZ() или QCBOREncode_BstrWrapInMapN() и не обнаруживается ошибка при попытке их использования.  Это работает только в том случае, если в обернутую байтовую string ничего не было добавлено.  Если что-то было добавлено, это устанавливает ошибку |

```c
void QCBOREncode_CancelBstrWrap ( QCBOREncodeContext * pCtx )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_CancelBstrWrap`](../document.lm2#L14124):**

```lm2
document.binary\qcbor\QCBOREncode_CancelBstrWrap(input_pCtx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ERR_CANNOT_CANCEL.

Открытая function для отмены переноса bstr. См. qcbor/qcbor_encode.h.

</details>

**Реализация C:** [qcbor_encode.c:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-967)

Источник: [qcbor_encode.c:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-963) · [qcbor_encode.h:1928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1928) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1945) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_d33c3a9638e20e49"></a>
## `QCBOREncode_CloseArray`

Закройте открытый array.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, в котором закрывается array.  Закрывает array, открытый QCBOREncode_OpenArray(). Это снижает уровень вложенности на единицу. Все array (и карты) должны быть закрыты перед вызовом QCBOREncode_Finish().  Когда в результате этого вызова возникает ошибка, кодер записывает ошибку и переходит в состояние ошибки. Ошибка будет возвращена при вызове QCBOREncode_Finish().  Если это было вызвано больше раз, чем QCBOREncode_OpenArray(), то |

```c
static void QCBOREncode_CloseArray ( QCBOREncodeContext * pCtx )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_CloseArray`](../document.lm2#L14134):**

```lm2
document.binary\qcbor\QCBOREncode_CloseArray(input_pCtx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ERR_TOO_MANY_CLOSES будет возвращен при вызове QCBOREncode_Finish().

Если это вызывается и это не открытый в данный момент array, QCBOR_ERR_CLOSE_MISMATCH будет возвращен при вызове QCBOREncode_Finish().

</details>

**Реализация в заголовке:** [qcbor_encode.h:4180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4180) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

Источник: [qcbor_encode.h:1681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1681) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1703) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_7211e07611f448e8"></a>
## `QCBOREncode_CloseArrayIndefiniteLength`

Закройте открытый array неопределенной длины.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, в котором закрывается array.  Это то же самое, что и QCBOREncode_CloseArray(), но закрываемый открытый array должен иметь неопределенную длину. |

```c
static void QCBOREncode_CloseArrayIndefiniteLength ( QCBOREncodeContext * pCtx )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_CloseArrayIndefiniteLength`](../document.lm2#L14141):**

```lm2
document.binary\qcbor\QCBOREncode_CloseArrayIndefiniteLength(input_pCtx)
```

**Реализация в заголовке:** [qcbor_encode.h:4248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4248) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

Источник: [qcbor_encode.h:1795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1795) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1804) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_c615c401475ca0bd"></a>
## `QCBOREncode_CloseBstrWrap`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `pWrappedCBOR` | `@UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_CloseBstrWrap ( QCBOREncodeContext * pCtx , UsefulBufC * pWrappedCBOR )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_CloseBstrWrap`](../document.lm2#L13016):**

```lm2
document.binary\qcbor\QCBOREncode_CloseBstrWrap(input_pCtx input_pWrappedCBOR)
```

**Реализация в заголовке:** [qcbor_encode.h:4317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4317) · [LMX adapter: document.lm2:13010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13010)

Источник: [qcbor_encode.h:1925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1925) · [LMX adapter: document.lm2:13010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13010)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_0ae4a9b3b9e4e298"></a>
## `QCBOREncode_CloseBstrWrap2`

Закройте обертку bstr.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования для закрытия переноса bstr. |
| `bIncludeCBORHead` | `native_bool` | [in] Включает закодированный заголовок CBOR bstr, а также byte в `pWrappedCBOR.`. |
| `pWrappedCBOR` | `@UsefulBufC` | [out] `UsefulBufC`, содержащий упакованные byte.  Закрывает обертку bstr, открытую QCBOREncode_BstrWrap(). Это снижает уровень вложенности на единицу.  pointer и длина вложенного закодированного CBOR возвращается в @c. *pWrappedCBOR, если это не `NULL.`. Основная цель этого заключается в том, чтобы эти данные можно было хешировать (например, если SHA-256)  является частью [RFC 9052, COSE] (https://www.rfc-editor.org/rfc/rfc9052.html) implementation. **warning**), этот pointer и длину следует использовать сразу перед любыми другими вызовами `QCBOREncode_CloseXxx`() как они будут перемещать данные, и pointer и длина больше не будут соответствовать правильно закодированному CBOR.  Когда в результате этого вызова возникает ошибка, кодер записывает ошибку и переходит в состояние ошибки. Ошибка будет возвращена при вызове QCBOREncode_Finish().  Если это было вызвано больше раз, чем QCBOREncode_BstrWrap(), то `QCBOR_ERR_TOO_MANY_CLOSES` будет возвращен при вызове QCBOREncode_Finish().  Если это вызывается и это не открытая в данный момент обертка bstr, `QCBOR_ERR_CLOSE_MISMATCH` будет возвращен, когда Вызывается QCBOREncode_Finish().  QCBOREncode_CloseBstrWrap() — устаревшая версия этой function, эквивалентная вызову с помощью `bIncludeCBORHead` `true.`. |

```c
void QCBOREncode_CloseBstrWrap2 ( QCBOREncodeContext * pCtx , bool bIncludeCBORHead , UsefulBufC * pWrappedCBOR )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_CloseBstrWrap2`](../document.lm2#L12955):**

```lm2
document.binary\qcbor\QCBOREncode_CloseBstrWrap2(input_pCtx input_bIncludeCBORHead input_pWrappedCBOR)
```

**Реализация C:** [qcbor_encode.c:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-926)

Источник: [qcbor_encode.h:1886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1886) · [LMX adapter: document.lm2:12934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12934) · [qcbor_encode.h:1922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1922) · [LMX adapter: document.lm2:12934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12934)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_260e624667ba42cc"></a>
## `QCBOREncode_CloseBytes`

Закройте string byte, записанную непосредственно в закодированный вывод.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, в который добавляются byte. |
| `uAmount` | `size_t` | [out] Количество записанных byte, длина string byte.  Это закрывает вызов QCBOREncode_OpenBytes().  При этом заголовок CBOR вставляется в начало значения байтовой string, чтобы сделать ее правильно сформированной байтовой string.  Если вызова QCBOREncode_OpenBytes() не было, то устанавливается @ref QCBOR_ERR_TOO_MANY_CLOSES. |

```c
void QCBOREncode_CloseBytes ( QCBOREncodeContext * pCtx , size_t uAmount )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_CloseBytes`](../document.lm2#L13046):**

```lm2
document.binary\qcbor\QCBOREncode_CloseBytes(input_pCtx input_uAmount)
```

**Реализация C:** [qcbor_encode.c:1019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1019)

Источник: [qcbor_encode.h:936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-936) · [LMX adapter: document.lm2:13036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13036) · [qcbor_encode.h:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-951) · [LMX adapter: document.lm2:13036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13036)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_87056016a159aa6f"></a>
## `QCBOREncode_CloseMap`

Закройте открытую карту.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодировки, в котором закрывается карта.  Это закроет карту, открытую QCBOREncode_OpenMap(). Это снижает уровень вложенности на единицу.  Когда в результате этого вызова возникает ошибка, кодер записывает ошибку и переходит в состояние ошибки. Ошибка будет возвращена при вызове QCBOREncode_Finish().  Если это было вызвано больше раз, чем QCBOREncode_OpenMap(), то |

```c
static void QCBOREncode_CloseMap ( QCBOREncodeContext * pCtx )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_CloseMap`](../document.lm2#L14150):**

```lm2
document.binary\qcbor\QCBOREncode_CloseMap(input_pCtx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ERR_TOO_MANY_CLOSES будет возвращен при вызове QCBOREncode_Finish().

Если это вызывается и это не открытая в данный момент карта, QCBOR_ERR_CLOSE_MISMATCH будет возвращен при вызове QCBOREncode_Finish().

</details>

**Реализация в заголовке:** [qcbor_encode.h:4213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4213) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

Источник: [qcbor_encode.h:1749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1749) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1770) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_f75c89fbe4b39e21"></a>
## `QCBOREncode_CloseMapIndefiniteLength`

Закройте открытую карту неопределенной длины.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодировки, в котором закрывается карта.  Это то же самое, что и QCBOREncode_CloseMap(), но закрывающаяся открытая карта должна иметь неопределенную длину. |

```c
static void QCBOREncode_CloseMapIndefiniteLength ( QCBOREncodeContext * pCtx )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_CloseMapIndefiniteLength`](../document.lm2#L14157):**

```lm2
document.binary\qcbor\QCBOREncode_CloseMapIndefiniteLength(input_pCtx)
```

**Реализация в заголовке:** [qcbor_encode.h:4284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4284) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

Источник: [qcbor_encode.h:1831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1831) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1840) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_ef6f1f9a89cb86b4"></a>
## `QCBOREncode_EncodeHead`

Закодируйте заголовок элемента данных CBOR.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Buffer` | `UsefulBuf` | buffer для вывода закодированной головы; должно быть |
| `uMajorType` | `uint8_t` | Один из CBOR_MAJOR_TYPE_XX. |
| `uMinLen` | `uint8_t` | Минимальное количество byte для кодирования uNumber. Почти всегда это 0, чтобы использовать предпочтительную сериализацию. Если это 4, то даже значения 0xffff и меньше будут закодированы в byte 4. Это используется в первую очередь при кодировании float или double, помещенных в uNumber, поскольку для них должны быть закодированы ведущие нулевые byte. Он должен быть 8 или меньше. |
| `uNumber` | `uint64_t` | Числовой argument в заголовке CBOR. |

**Тип результата LMX:** `UsefulBufC`.

```c
UsefulBufC QCBOREncode_EncodeHead ( UsefulBuf Buffer , uint8_t uMajorType , uint8_t uMinLen , uint64_t uNumber )
```

**Результат:** pointer и длина закодированной головки или

**Форма вызова [`QCBOREncode_EncodeHead`](../document.lm2#L8978):**

```lm2
document.binary\qcbor\QCBOREncode_EncodeHead(input_Buffer input_uMajorType input_uMinLen input_uNumber)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Размер QCBOR_HEAD_BUFFER_SIZE byte.
NULLUsefulBufC, если output buffer слишком мал или `uMinLen` больше, чем 8.

Вызывающие абоненты не должны вызывать это для обычной кодировки CBOR. Обратите внимание, что он даже не принимает argument `QCBOREncodeContext`.

При этом кодируется основной type и часть argument элемента данных. argument представляет собой integer, которое обычно представляет собой либо значение, либо длину элемента данных.

Это отображается в общедоступном интерфейсе, чтобы обеспечить хеширование некоторых datatype CBOR, в частности bstr, по частям, поэтому полный CBOR не нужно кодировать в непрерывном buffer.

Например, если у вас есть двоичный объект 100,000 byte в buffer, который необходимо закодировать в формате bstr, а затем хэшировать. Вы можете выделить buffer 100,010 byte и закодировать его обычным способом. В качестве альтернативы вы можете закодировать заголовок в байтовом buffer 10 с помощью этой function, хешировать его, а затем хешировать byte 100,000 , используя тот же хэш-context.

Открытая function для кодирования головы CBOR. См. qcbor/qcbor_encode.h.

</details>

**Реализация C:** [qcbor_encode.c:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-269)

Источник: [qcbor_encode.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-265) · [qcbor_encode.h:2178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2178) · [LMX adapter: document.lm2:8963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8963) · [qcbor_encode.h:2215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2215) · [LMX adapter: document.lm2:8963](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8963)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_e6647c020fd84248"></a>
## `QCBOREncode_Finish`

Получите закодированный результат.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context для завершения кодирования. |
| `pEncodedCBOR` | `@UsefulBufC` | [out] structure, в которой возвращается pointer и длина закодированного CBOR. |

**Тип результата LMX:** `QCBORError`.

```c
QCBORError QCBOREncode_Finish ( QCBOREncodeContext * pCtx , UsefulBufC * pEncodedCBOR )
```

**Результат:** QCBOR_SUCCESS Возвращается кодированный CBOR.

QCBOR_ERR_TOO_MANY_CLOSES Ошибка вложения

QCBOR_ERR_CLOSE_MISMATCH Ошибка вложения

QCBOR_ERR_ARRAY_OR_MAP_STILL_OPEN Ошибка вложения

QCBOR_ERR_BUFFER_TOO_LARGE Размер закодированного output buffer

QCBOR_ERR_BUFFER_TOO_SMALL Размер закодированного output buffer

QCBOR_ERR_ARRAY_NESTING_TOO_DEEP Предел реализации

QCBOR_ERR_ARRAY_TOO_LONG Предел реализации

В случае успеха pointer и длина закодированного CBOR возвращаются в `*pEncodedCBOR.`. pointer — это тот же pointer, который был передан в QCBOREncode_Init(). Обратите внимание, что он не является константным при передаче в QCBOREncode_Init(), но является константным при возврате сюда.  Длина будет меньше или равна длине, переданной при вызове QCBOREncode_Init(), поскольку это длина фактического результата, а не размера buffer, в который он был записан.

Если `NULL` был передан для `Storage.ptr` при вызове QCBOREncode_Init(), здесь будет возвращен `NULL`, но длина будет такой же, как у CBOR, который должен был быть закодирован.

Ошибки кодирования в первую очередь проявляются здесь, поскольку большинство других function кодирования не возвращают ошибки. Они просто устанавливают состояние ошибки в context кодирования, после чего никакая function кодирования ничего не делает.

Здесь проявляются три type ошибок. Первый type — это ошибки вложения, когда количество вызовов `QCBOREncode_OpenXxx`() не соответствует количеству вызовов `QCBOREncode_CloseXxx`(). Решение — исправить вызывающий код.

Второй type ошибки связан с тем, что указанный buffer либо слишком мал, либо слишком велик. Решение состоит в том, чтобы предоставить buffer правильного размера.

Третий type связан с ограничениями в этой реализации.

**Форма вызова [`QCBOREncode_Finish`](../document.lm2#L13006):**

```lm2
document.binary\qcbor\QCBOREncode_Finish(input_pCtx input_pEncodedCBOR)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOR_ERR_ARRAY_NESTING_TOO_DEEP можно обойти, закодировав CBOR в две (или более) фазы и добавив CBOR из первой фазы во вторую с помощью `QCBOREncode_AddEncoded`().

Если возвращается ошибка, возможно, в buffer частично закодирован неправильный CBOR, и его не следует использовать. Кроме того, длина может быть неправильной, и ее не следует использовать.

Обратите внимание, что ошибка могла возникнуть в одном из многих вызовов QCBOREncode_AddXxx() задолго до вызова QCBOREncode_Finish(). Такая обработка ошибок уменьшает размер реализации CBOR, но усложняет отладку.

Это может быть вызвано несколько раз. Он всегда будет возвращать то же самое. Его также можно чередовать с вызовами QCBOREncode_FinishGetSize(). См. QCBOREncode_SubString(), чтобы узнать, как получить закодированный на данный момент CBOR.

QCBOREncode_GetErrorState() . Можно вызвать для получения текущего состояния ошибки, чтобы прервать кодирование на раннем этапе в качестве оптимизации, но его вызов никогда не требуется.

Открытая function для завершения и получения закодированного результата. См. qcbor/qcbor_encode.h.

</details>

**Реализация C:** [qcbor_encode.c:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1060)

Источник: [qcbor_encode.c:1056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1056) · [qcbor_encode.h:1976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1976) · [LMX adapter: document.lm2:12983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12983) · [qcbor_encode.h:2047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2047) · [LMX adapter: document.lm2:12983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12983)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_a540d99b5d4e2cfc"></a>
## `QCBOREncode_FinishGetSize`

Получите закодированный CBOR и статус ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context для завершения кодирования. |
| `uEncodedLen` | `@size_t` | [out] Длина закодированного или потенциально закодированного CBOR в byte. |

**Тип результата LMX:** `QCBORError`.

```c
QCBORError QCBOREncode_FinishGetSize ( QCBOREncodeContext * pCtx , size_t * uEncodedLen )
```

**Результат:** Те же ошибки, что и у QCBOREncode_Finish().

Эта function аналогична QCBOREncode_Finish(), но возвращает только размер закодированного вывода.

**Форма вызова [`QCBOREncode_FinishGetSize`](../document.lm2#L13031):**

```lm2
document.binary\qcbor\QCBOREncode_FinishGetSize(input_pCtx input_uEncodedLen)
```

<a id="worked-capi_a540d99b5d4e2cfc"></a>
**Пример на LMX · `QCBOREncode_FinishGetSize`**

Соберём входные данные для `QCBOREncode_FinishGetSize` в одном описании метода.

```lm2
ReadQCBOREncodeFinishGetSize:
    pCtx :@document.binary\qcbor\QCBOREncodeContext
    uEncodedLen :@size_t
    return: document.binary\qcbor\QCBORError
    run:
        return: document.binary\qcbor\QCBOREncode_FinishGetSize(pCtx uEncodedLen)
```

При вызове `run` получим значение типа `QCBORError`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function для получения размера закодированного результата. См. qcbor/qcbor_encode.h.

</details>

**Реализация C:** [qcbor_encode.c:1084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1084)

Источник: [qcbor_encode.c:1080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1080) · [qcbor_encode.h:2050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2050) · [LMX adapter: document.lm2:13021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13021) · [qcbor_encode.h:2063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2063) · [LMX adapter: document.lm2:13021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13021)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_70693b5c57065d9c"></a>
## `QCBOREncode_GetErrorState`

Получите состояние ошибки кодирования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования. |

**Тип результата LMX:** `QCBORError`.

```c
static QCBORError QCBOREncode_GetErrorState ( QCBOREncodeContext * pCtx )
```

**Результат:** Один из `QCBORError`. См. return value из QCBOREncode_Finish().

Обычно ошибки кодирования необходимо обрабатывать только в конце кодирования, когда вызывается QCBOREncode_Finish(). Это можно вызвать, чтобы получить результат ошибки до завершения, если возникнет необходимость остановить кодирование перед вызовом QCBOREncode_Finish().

**Форма вызова [`QCBOREncode_GetErrorState`](../document.lm2#L14030):**

```lm2
document.binary\qcbor\QCBOREncode_GetErrorState(input_pCtx)
```

**Реализация в заголовке:** [qcbor_encode.h:4364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4364) · [LMX adapter: document.lm2:14021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14021)

Источник: [qcbor_encode.h:2095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2095) · [LMX adapter: document.lm2:14021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14021) · [qcbor_encode.h:2109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2109) · [LMX adapter: document.lm2:14021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14021)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_408f897c03725f99"></a>
## `QCBOREncode_Init`

Инициализируйте кодировщик.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in,out] context кодировщика для инициализации. |
| `Storage` | `UsefulBuf` | [in] buffer, в который будет записан закодированный результат.  Вызовите это один раз в начале кодировки некоторого CBOR. Затем вызовите множество function, таких как QCBOREncode_AddInt64() и QCBOREncode_AddText(), чтобы добавить различные элементы данных. Наконец, вызовите QCBOREncode_Finish(), чтобы получить pointer и длину закодированного результата.  Основная цель этой function — предоставить pointer и длину output buffer, в который будет записан закодированный CBOR. Это делается с помощью structure `UsefulBuf`, которая представляет собой просто pointer и длину (это эквивалентно двум parameter: pointer и длина, но немного красивее).  output buffer может быть выделен любым способом (malloc, stack, статический). Это всего лишь некоторая memory, в которую записывает QCBOR. Длина должна быть длиной выделенного buffer. QCBOR никогда не будет записывать больше этой длины, но может записывать до этой длины. Если buffer слишком мал, кодирование перейдет в состояние ошибки и дальше ничего не запишет.  При размещении в stack можно использовать удобный макрос UsefulBuf_MAKE_STACK_UB(), но его использование не является обязательным.  Поскольку перераспределение или что-то в этом роде отсутствует, output buffer должен иметь правильный размер при передаче сюда. Это OK, но если он слишком велик, это расточительно. Один из способов выбрать размер — определить максимальный размер, который когда-либо понадобится, и жестко запрограммировать buffer этого размера.  Другой способ сделать это — попросить QCBOR вычислить это за вас. Для этого передайте `SizeCalculateUsefulBuf` вместо `Storage.`. Затем вызовите все function, чтобы добавить CBOR точно так же, как при реальном кодировании. Наконец, вызовите QCBOREncode_FinishGetSize().  Как только длина будет получена, выделите buffer этого размера и снова вызовите QCBOREncode_Init() с реальным buffer. Снова вызовите все function добавления и, наконец, QCBOREncode_Finish(), чтобы получить окончательный результат. При этом используется вдвое больше времени CPU, но обычно это не является проблемой.  См. QCBOREncode_Finish(), чтобы узнать, как возвращается pointer и длина закодированного CBOR.  Для практических целей QCBOR не может выводить закодированный CBOR размером больше, чем |

```c
void QCBOREncode_Init ( QCBOREncodeContext * pCtx , UsefulBuf Storage )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_Init`](../document.lm2#L11146):**

```lm2
document.binary\qcbor\QCBOREncode_Init(input_pCtx input_Storage)
```

<details>
<summary>Подробности из документации библиотеки</summary>

UINT32_MAX (4 ГБ) даже на 64-битных CPUs, поскольку внутренние offset, используемые для отслеживания начала array/карты, представляют собой bit 32 для уменьшения размера context кодирования.

`QCBOREncodeContext` можно использовать повторно снова и снова, если перед каждым использованием вызывается QCBOREncode_Init().

Открытая function для инициализации. См. qcbor/qcbor_encode.h.

</details>

**Реализация C:** [qcbor_encode.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-257)

Источник: [qcbor_encode.c:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-253) · [qcbor_encode.h:430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-430) · [LMX adapter: document.lm2:11121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11121) · [qcbor_encode.h:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-486) · [LMX adapter: document.lm2:11121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11121)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_c6a797e5dae0ace3"></a>
## `QCBOREncode_IsBufferNULL`

Укажите, является ли выходной buffer хранения NULL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования. |

**Тип результата LMX:** `int`.

```c
static int QCBOREncode_IsBufferNULL ( QCBOREncodeContext * pCtx )
```

**Результат:** 1, если output buffer — `NULL.`.

Как описано в QCBOREncode_Init(), `Storage.ptr` , для расчета выходного размера можно указать `NULL`. Это возвращает 1, если это правда, и 0, если нет.

**Форма вызова [`QCBOREncode_IsBufferNULL`](../document.lm2#L14054):**

```lm2
document.binary\qcbor\QCBOREncode_IsBufferNULL(input_pCtx)
```

**Реализация в заголовке:** [qcbor_encode.h:4350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4350) · [LMX adapter: document.lm2:14046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14046)

Источник: [qcbor_encode.h:2066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2066) · [LMX adapter: document.lm2:14046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14046) · [qcbor_encode.h:2077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2077) · [LMX adapter: document.lm2:14046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14046)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_b0e45de2f7f5a22f"></a>
## `QCBOREncode_OpenArray`

Указывает, что следующие добавленные элементы находятся в array.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодировки, в котором нужно открыть array.  array представляют собой базовый type агрегата или structure CBOR. Вызовите эту function, чтобы запустить или открыть array. Затем позвоните в различные |

```c
static void QCBOREncode_OpenArray ( QCBOREncodeContext * pCtx )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_OpenArray`](../document.lm2#L14164):**

```lm2
document.binary\qcbor\QCBOREncode_OpenArray(input_pCtx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

QCBOREncode_AddXxx() — для добавления элементов в array. Затем вызовите QCBOREncode_CloseArray(), когда все элементы будут добавлены. Элементы данных в array могут быть любого type или смешанного type.

Вложенность array и карт разрешена и поддерживается простым повторным вызовом QCBOREncode_OpenArray() перед вызовом QCBOREncode_CloseArray().  Хотя CBOR не имеет ограничений на вложенность, эта реализация позволяет сделать ее меньше и проще.  Предел — `QCBOR_MAX_ARRAY_NESTING`. Это максимальное количество раз, которое можно вызвать без вызова QCBOREncode_CloseArray(). QCBOREncode_Finish() , который вернет QCBOR_ERR_ARRAY_NESTING_TOO_DEEP при вызове, поскольку эта function просто устанавливает состояние ошибки и не возвращает никакого значения, когда это происходит.

Если вы попытаетесь добавить более `QCBOR_MAX_ITEMS_IN_ARRAY` элементов в один array или карту, `QCBOR_ERR_ARRAY_TOO_LONG` будет возвращен при вызове QCBOREncode_Finish().

Сам array должен иметь метку, если он добавляется на карту.
Обратите внимание, что элементы array не имеют меток (но элементы карты имеют).

Сам array можно пометить, вызвав QCBOREncode_AddTag() перед этим вызовом.

</details>

**Реализация в заголовке:** [qcbor_encode.h:4153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4153) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

Источник: [qcbor_encode.h:1638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1638) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1672) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)

<a id="scenario-more_data_qcbor_array"></a>
**Записать и прочитать массив CBOR через QCBOR**

CBOR — двоичный формат структурированных данных. Закодируем массив [7, -2] в буфер вызывающей стороны и передадим полученный диапазон декодеру.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/storage_extra_qcbor.lm2"

QcborArray:
    return: int
    run:
        bytes :[32]uint8_t
        storage :document.binary\qcbor\UsefulBuf
        storage\ptr := @bytes[0]
        storage\len := 32
        encoded :document.binary\qcbor\UsefulBufC
        encoder :document.binary\qcbor\QCBOREncodeContext
        decoder :document.binary\qcbor\QCBORDecodeContext
        int64_t:
            first := 0
            second := 0
        document.binary\QCBOREncode_Init(@encoder, storage)
        document.binary\QCBOREncode_OpenArray(@encoder)
        document.binary\QCBOREncode_AddInt64(@encoder, 7)
        document.binary\QCBOREncode_AddInt64(@encoder, -2)
        document.binary\QCBOREncode_CloseArray(@encoder)
        standard.assert(document.binary\QCBOREncode_Finish(@encoder, @encoded) = storage_extra_qcbor.QCBOR_SUCCESS())
        standard.assert(encoded\len = 3 && bytes[0] = 0x82 && bytes[1] = 7 && bytes[2] = 0x21)
        document.binary\QCBORDecode_Init(@decoder, encoded, storage_extra_qcbor.QCBOR_DECODE_MODE_NORMAL())
        document.binary\QCBORDecode_EnterArray(@decoder, 0)
        document.binary\QCBORDecode_GetInt64(@decoder, @first)
        document.binary\QCBORDecode_GetInt64(@decoder, @second)
        document.binary\QCBORDecode_ExitArray(@decoder)
        standard.assert(document.binary\QCBORDecode_Finish(@decoder) = storage_extra_qcbor.QCBOR_SUCCESS() && first = 7 && second = -2)
        standard.puts("QCBOR array: 7, -2; 3 bytes")
        return: 0
```

Каноническая запись занимает три байта: 82 07 21. Проверим оба числа и успешное завершение декодирования после закрытия массива.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_qcbor_array.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_qcbor_array.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_2e086e284890ef6d"></a>
## `QCBOREncode_OpenArrayInMap`

Вместо этого используйте QCBOREncode_OpenArrayInMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBOREncode_OpenArrayInMap ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_OpenArrayInMap`](../document.lm2#L11383):**

```lm2
document.binary\qcbor\QCBOREncode_OpenArrayInMap(input_pCtx input_szLabel)
```

**Реализация в заголовке:** [qcbor_encode.h:4166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4166) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

Источник: [qcbor_encode.h:2516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2516) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337) · [qcbor_encode.h:2518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2518) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_23e24a24707fa930"></a>
## `QCBOREncode_OpenArrayInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBOREncode_OpenArrayInMapN ( QCBOREncodeContext * pCtx , int64_t nLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_OpenArrayInMapN`](../document.lm2#L12297):**

```lm2
document.binary\qcbor\QCBOREncode_OpenArrayInMapN(input_pCtx input_nLabel)
```

**Реализация в заголовке:** [qcbor_encode.h:4173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4173) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

Источник: [qcbor_encode.h:1678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1678) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_228fb5fe1e89db6e"></a>
## `QCBOREncode_OpenArrayInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBOREncode_OpenArrayInMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_OpenArrayInMapSZ`](../document.lm2#L11389):**

```lm2
document.binary\qcbor\QCBOREncode_OpenArrayInMapSZ(input_pCtx input_szLabel)
```

**Реализация в заголовке:** [qcbor_encode.h:4159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4159) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

Источник: [qcbor_encode.h:1675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1675) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_0c95333196e102bb"></a>
## `QCBOREncode_OpenArrayIndefiniteLength`

Указывает, что следующие добавленные элементы находятся в array неопределенной длины.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодировки, в котором нужно открыть array.  Это то же самое, что и QCBOREncode_OpenArray(), за исключением того, что array имеет неопределенную длину.  Это необходимо закрыть с помощью QCBOREncode_CloseArrayIndefiniteLength(). |

```c
static void QCBOREncode_OpenArrayIndefiniteLength ( QCBOREncodeContext * pCtx )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_OpenArrayIndefiniteLength`](../document.lm2#L14172):**

```lm2
document.binary\qcbor\QCBOREncode_OpenArrayIndefiniteLength(input_pCtx)
```

**Реализация в заголовке:** [qcbor_encode.h:4219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4219) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

Источник: [qcbor_encode.h:1773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1773) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1784) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_15d20460473dbe26"></a>
## `QCBOREncode_OpenArrayIndefiniteLengthInMap`

Вместо этого используйте QCBOREncode_OpenArrayIndefiniteLengthInMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBOREncode_OpenArrayIndefiniteLengthInMap ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_OpenArrayIndefiniteLengthInMap`](../document.lm2#L11396):**

```lm2
document.binary\qcbor\QCBOREncode_OpenArrayIndefiniteLengthInMap(input_pCtx input_szLabel)
```

**Реализация в заголовке:** [qcbor_encode.h:4233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4233) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

Источник: [qcbor_encode.h:2524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2524) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337) · [qcbor_encode.h:2526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2526) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_608b0c7f1bef3437"></a>
## `QCBOREncode_OpenArrayIndefiniteLengthInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBOREncode_OpenArrayIndefiniteLengthInMapN ( QCBOREncodeContext * pCtx , int64_t nLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_OpenArrayIndefiniteLengthInMapN`](../document.lm2#L12303):**

```lm2
document.binary\qcbor\QCBOREncode_OpenArrayIndefiniteLengthInMapN(input_pCtx input_nLabel)
```

**Реализация в заголовке:** [qcbor_encode.h:4240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4240) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

Источник: [qcbor_encode.h:1791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1791) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_1f07b21e5bb87a3a"></a>
## `QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBOREncode_OpenArrayIndefiniteLengthInMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_OpenArrayIndefiniteLengthInMapSZ`](../document.lm2#L11402):**

```lm2
document.binary\qcbor\QCBOREncode_OpenArrayIndefiniteLengthInMapSZ(input_pCtx input_szLabel)
```

**Реализация в заголовке:** [qcbor_encode.h:4225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4225) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

Источник: [qcbor_encode.h:1787](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1787) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_0b32c8334303ff3f"></a>
## `QCBOREncode_OpenBytes`

Настройте запись значения байтовой string непосредственно в закодированный вывод.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования, в который добавляются byte. |
| `pPlace` | `@UsefulBuf` | [out] pointer и длина места для записи значения байтовой string.  QCBOREncode_AddBytes() — это обычный способ кодирования байтовой string. Это для особых случаев и для обхода некоторых мер безопасности pointer.  Целью этого является вывод byte, составляющих значение байтовой string, непосредственно в output buffer QCBOR, поэтому вам не нужно иметь их копию в memory. Это особенно полезно, если string byte велика, например, зашифрованная payload сообщения COSE_Encrypt. Алгоритм шифрования payload может выводить данные непосредственно в закодированный buffer CBOR, возможно, сделав его output buffer для какой-либо function (например, симметричное шифрование) или путем многократной записи.  pointer в `pPlace` — это место, с которого следует начать запись. Запись — это просто копирование byte в место, указанное pointer в `pPlace.`. Запись сверх длины в `pPlace` приведет к записи конца output buffer.  Если в output buffer нет места, будет возвращен `NULLUsefulBuf`, и нет необходимости вызывать QCBOREncode_CloseBytes().  string byte необходимо закрыть вызовом QCBOREncode_CloseBytes().  Внимание: это обходит некоторые обычные проверки, предусмотренные QCBOR, против записи конца закодированного output buffer. |

```c
void QCBOREncode_OpenBytes ( QCBOREncodeContext * pCtx , UsefulBuf * pPlace )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_OpenBytes`](../document.lm2#L12978):**

```lm2
document.binary\qcbor\QCBOREncode_OpenBytes(input_pCtx input_pPlace)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function для открытия байтовой string. См. qcbor/qcbor_encode.h.

</details>

**Реализация C:** [qcbor_encode.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-998)

Источник: [qcbor_encode.c:994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-994) · [qcbor_encode.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-891) · [LMX adapter: document.lm2:12960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12960) · [qcbor_encode.h:923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-923) · [LMX adapter: document.lm2:12960](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12960)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_d3d3fc87c4e65db8"></a>
## `QCBOREncode_OpenBytesInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |
| `pPlace` | `@UsefulBuf` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_OpenBytesInMapN ( QCBOREncodeContext * pCtx , int64_t nLabel , UsefulBuf * pPlace )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_OpenBytesInMapN`](../document.lm2#L12682):**

```lm2
document.binary\qcbor\QCBOREncode_OpenBytesInMapN(input_pCtx input_nLabel input_pPlace)
```

**Реализация в заголовке:** [qcbor_encode.h:3082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3082) · [LMX adapter: document.lm2:12674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12674)

Источник: [qcbor_encode.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-931) · [LMX adapter: document.lm2:12674](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12674)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_8a360af2297c9be3"></a>
## `QCBOREncode_OpenBytesInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |
| `pPlace` | `@UsefulBuf` | Представление буфера: адрес данных и их длина. † |

```c
static void QCBOREncode_OpenBytesInMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel , UsefulBuf * pPlace )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_OpenBytesInMapSZ`](../document.lm2#L11853):**

```lm2
document.binary\qcbor\QCBOREncode_OpenBytesInMapSZ(input_pCtx input_szLabel input_pPlace)
```

**Реализация в заголовке:** [qcbor_encode.h:3073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-3073) · [LMX adapter: document.lm2:11845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11845)

Источник: [qcbor_encode.h:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-926) · [LMX adapter: document.lm2:11845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11845)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_51161fbcc30cd078"></a>
## `QCBOREncode_OpenMap`

Указывает, что следующие добавленные элементы находятся на карте.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодировки, в котором открывается карта.  См. QCBOREncode_OpenArray() для получения дополнительной информации, в частности, обработки ошибок.  Карты CBOR представляют собой агрегатный type, в котором каждый элемент карты состоит из метки и значения. Они похожи на object JSON.  Значением может быть любой type CBOR, включая другую карту.  Метка также может быть любого type CBOR, но на практике это обычно integer, поскольку это обеспечивает наиболее компактный вывод. Они также могут быть текстовыми string, которые обеспечивают читаемость и перевод в JSON.  Каждый вызов `QCBOREncode_AddXxx`() имеет одну версию, которая заканчивается на |

```c
static void QCBOREncode_OpenMap ( QCBOREncodeContext * pCtx )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_OpenMap`](../document.lm2#L14183):**

```lm2
document.binary\qcbor\QCBOREncode_OpenMap(input_pCtx)
```

<details>
<summary>Подробности из документации библиотеки</summary>

InMap для добавления элементов на карты со строковыми метками и тот, который заканчивается на `InMapN`, предназначен для добавления integer меток.

RFC 8949  использует термин "key" вместо "label".

Если вы хотите использовать метки карты, которые не являются ни integer метками, ни текстовыми string, просто вызовите function QCBOREncode_AddXxx() явно, чтобы добавить метку. Затем вызовите его еще раз, чтобы добавить значение.

См. [RFC 8949] (https://www.rfc-editor.org/rfc/rfc8949.html)
] для получения дополнительной информации о создании карт.

</details>

**Реализация в заголовке:** [qcbor_encode.h:4187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4187) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

Источник: [qcbor_encode.h:1708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1708) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1740) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_869021cfab6248c7"></a>
## `QCBOREncode_OpenMapInMap`

Вместо этого используйте QCBOREncode_OpenMapInMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBOREncode_OpenMapInMap ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_OpenMapInMap`](../document.lm2#L11409):**

```lm2
document.binary\qcbor\QCBOREncode_OpenMapInMap(input_pCtx input_szLabel)
```

**Реализация в заголовке:** [qcbor_encode.h:4200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4200) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

Источник: [qcbor_encode.h:2520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2520) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337) · [qcbor_encode.h:2522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2522) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_57fefece97acf1b9"></a>
## `QCBOREncode_OpenMapInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBOREncode_OpenMapInMapN ( QCBOREncodeContext * pCtx , int64_t nLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_OpenMapInMapN`](../document.lm2#L12309):**

```lm2
document.binary\qcbor\QCBOREncode_OpenMapInMapN(input_pCtx input_nLabel)
```

**Реализация в заголовке:** [qcbor_encode.h:4206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4206) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

Источник: [qcbor_encode.h:1746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1746) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_fca7b389d6e51444"></a>
## `QCBOREncode_OpenMapInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBOREncode_OpenMapInMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_OpenMapInMapSZ`](../document.lm2#L11415):**

```lm2
document.binary\qcbor\QCBOREncode_OpenMapInMapSZ(input_pCtx input_szLabel)
```

**Реализация в заголовке:** [qcbor_encode.h:4193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4193) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

Источник: [qcbor_encode.h:1743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1743) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_f5c16c4e87434922"></a>
## `QCBOREncode_OpenMapIndefiniteLength`

Указывает, что следующие добавленные элементы находятся на карте неопределенной длины.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодировки, в котором открывается карта.  Это то же самое, что и QCBOREncode_OpenMap(), за исключением того, что array имеет неопределенную длину.  Это необходимо закрыть с помощью QCBOREncode_CloseMapIndefiniteLength(). |

```c
static void QCBOREncode_OpenMapIndefiniteLength ( QCBOREncodeContext * pCtx )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_OpenMapIndefiniteLength`](../document.lm2#L14191):**

```lm2
document.binary\qcbor\QCBOREncode_OpenMapIndefiniteLength(input_pCtx)
```

<a id="worked-capi_f5c16c4e87434922"></a>
**Пример на LMX · `QCBOREncode_OpenMapIndefiniteLength`**

Вызовем `QCBOREncode_OpenMapIndefiniteLength` только при изменении настроек.

```lm2
if: settingsChanged
    document.binary\qcbor\QCBOREncode_OpenMapIndefiniteLength(pCtx)
    settingsChanged := 0
```

При следующем проходе вызов будет пропущен. После новой правки нужно снова установить флаг.

**Реализация в заголовке:** [qcbor_encode.h:4255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4255) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

Источник: [qcbor_encode.h:1807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1807) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080) · [qcbor_encode.h:1818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1818) · [LMX adapter: document.lm2:14080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14080)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_85f142e38ab6e7cc"></a>
## `QCBOREncode_OpenMapIndefiniteLengthInMap`

Вместо этого используйте QCBOREncode_OpenMapIndefiniteLengthInMapSZ().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBOREncode_OpenMapIndefiniteLengthInMap ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_OpenMapIndefiniteLengthInMap`](../document.lm2#L11422):**

```lm2
document.binary\qcbor\QCBOREncode_OpenMapIndefiniteLengthInMap(input_pCtx input_szLabel)
```

**Реализация в заголовке:** [qcbor_encode.h:4269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4269) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

Источник: [qcbor_encode.h:2529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2529) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337) · [qcbor_encode.h:2531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2531) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_6e90be68541a1f51"></a>
## `QCBOREncode_OpenMapIndefiniteLengthInMapN`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `nLabel` | `int64_t` | Целочисленная метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBOREncode_OpenMapIndefiniteLengthInMapN ( QCBOREncodeContext * pCtx , int64_t nLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_OpenMapIndefiniteLengthInMapN`](../document.lm2#L12315):**

```lm2
document.binary\qcbor\QCBOREncode_OpenMapIndefiniteLengthInMapN(input_pCtx input_nLabel)
```

**Реализация в заголовке:** [qcbor_encode.h:4276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4276) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

Источник: [qcbor_encode.h:1825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1825) · [LMX adapter: document.lm2:12273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12273)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_aaadf5865a951636"></a>
## `QCBOREncode_OpenMapIndefiniteLengthInMapSZ`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `szLabel` | `const: @char` | Текстовая метка, выбирающая элемент отображения CBOR. † |

```c
static void QCBOREncode_OpenMapIndefiniteLengthInMapSZ ( QCBOREncodeContext * pCtx , const char * szLabel )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_OpenMapIndefiniteLengthInMapSZ`](../document.lm2#L11428):**

```lm2
document.binary\qcbor\QCBOREncode_OpenMapIndefiniteLengthInMapSZ(input_pCtx input_szLabel)
```

**Реализация в заголовке:** [qcbor_encode.h:4261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4261) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

Источник: [qcbor_encode.h:1821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-1821) · [LMX adapter: document.lm2:11337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-11337)

[По теме: Как map и hash table находят value по key](../../../../html/read.html?doc=html/reading/maps-hashes.ru.md&lang=ru)


<a id="method-capi_af3d981c95ba879b"></a>
## `QCBOREncode_Private_AddBuffer`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `uMajorType` | `uint8_t` | Код старшего типа CBOR, выбирающий кодирование байтов, строки, массива или карты. † |
| `Bytes` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |

```c
void QCBOREncode_Private_AddBuffer ( QCBOREncodeContext * pCtx , uint8_t uMajorType , UsefulBufC Bytes )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_Private_AddBuffer`](../document.lm2#L13144):**

```lm2
document.binary\qcbor\QCBOREncode_Private_AddBuffer(input_pCtx input_uMajorType input_Bytes)
```

**Реализация C:** [qcbor_encode.c:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-622)

Источник: [qcbor_encode.h:2562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2562) · [LMX adapter: document.lm2:13135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13135) · [qcbor_encode.h:2564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2564) · [LMX adapter: document.lm2:13135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13135) · [qcbor_encode.h:2562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2562) · [LMX adapter: document.lm2:13135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13135)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_c5414ce7ed5ad81c"></a>
## `QCBOREncode_Private_AddExpMantissa`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `uTag` | `uint64_t` | Семантический тег CBOR, определяющий представление числа показателем степени и мантиссой. † |
| `BigNumMantissa` | `UsefulBufC` | Представление буфера: адрес данных и их длина. † |
| `bBigNumIsNegative` | `native_bool` | Признак отрицательного знака кодируемой мантиссы произвольной точности. † |
| `nMantissa` | `int64_t` | Мантисса десятичной дроби или числа big-float в CBOR. † |
| `nExponent` | `int64_t` | Показатель степени для кодирования вместе с мантиссой, трактуемый согласно выбранному числовому тегу CBOR. † |

```c
void QCBOREncode_Private_AddExpMantissa ( QCBOREncodeContext * pCtx , uint64_t uTag , UsefulBufC BigNumMantissa , bool bBigNumIsNegative , int64_t nMantissa , int64_t nExponent )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_Private_AddExpMantissa`](../document.lm2#L13097):**

```lm2
document.binary\qcbor\QCBOREncode_Private_AddExpMantissa(input_pCtx input_uTag input_BigNumMantissa input_bBigNumIsNegative input_nMantissa input_nExponent)
```

**Реализация C:** [qcbor_encode.c:710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-710)

Источник: [qcbor_encode.h:2603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2603) · [LMX adapter: document.lm2:13082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13082) · [qcbor_encode.h:2605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2605) · [LMX adapter: document.lm2:13082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13082) · [qcbor_encode.h:2603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2603) · [LMX adapter: document.lm2:13082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13082)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_a8b3ab26eaa1c3a4"></a>
## `QCBOREncode_Private_AddPreferredDouble`

Полуприватная function для добавления double с предпочтительной кодировкой. См. qcbor_encode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMe` | `@QCBOREncodeContext` | [in] context кодирования. |
| `dNum` | `const: double` | [in] Добавляемый double.  Это преобразует double в float или половинную точность, если это можно сделать без потери точности. См. QCBOREncode_AddDouble(). |

```c
void QCBOREncode_Private_AddPreferredDouble ( QCBOREncodeContext * pMe , const double dNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_Private_AddPreferredDouble`](../document.lm2#L12108):**

```lm2
document.binary\qcbor\QCBOREncode_Private_AddPreferredDouble(input_pMe input_dNum)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Полуприватный method добавления double с использованием предпочтительной кодировки.

</details>

**Реализация C:** [qcbor_encode.c:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-653)

Источник: [qcbor_encode.c:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-643) · [qcbor_encode.h:2569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2569) · [LMX adapter: document.lm2:12100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12100) · [qcbor_encode.h:2571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2571) · [LMX adapter: document.lm2:12100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12100)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_26edc01e051e9057"></a>
## `QCBOREncode_Private_AddPreferredFloat`

Полуприватная function для добавления float с предпочтительной кодировкой. См. qcbor_encode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMe` | `@QCBOREncodeContext` | [in] context кодирования. |
| `fNum` | `const: float` | [in] Добавляемый float.  Это преобразует float в половинную точность, если это можно сделать без потери точности. См. QCBOREncode_AddFloat(). |

```c
void QCBOREncode_Private_AddPreferredFloat ( QCBOREncodeContext * pMe , const float fNum )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_Private_AddPreferredFloat`](../document.lm2#L12121):**

```lm2
document.binary\qcbor\QCBOREncode_Private_AddPreferredFloat(input_pMe input_fNum)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Полуприватный method добавления float с использованием предпочтительной кодировки.

</details>

**Реализация C:** [qcbor_encode.c:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-670)

Источник: [qcbor_encode.c:660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-660) · [qcbor_encode.h:2574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2574) · [LMX adapter: document.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12113) · [qcbor_encode.h:2576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2576) · [LMX adapter: document.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12113)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_1f0027d9b27dfd0a"></a>
## `QCBOREncode_Private_AddType7`

Полуприватный method для добавления простых элементов и чисел с плавающей запятой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMe` | `@QCBOREncodeContext` | [in] context кодирования. |
| `uMinLen` | `const: uint8_t` | [in] Минимальный размер кодировки для uNum. Обычно 0. |
| `uArgument` | `const: uint64_t` | [in] Добавляемое значение.  Это используется для добавления простых type, таких как true и false, а также значений точек float, оба из которых относятся к type 7.  Вместо этого вызовите QCBOREncode_AddBool(), QCBOREncode_AddNULL(), QCBOREncode_AddUndef() QCBOREncode_AddDouble() .  Обработка ошибок аналогична QCBOREncode_AddInt64(). |

```c
static inline void QCBOREncode_Private_AddType7 ( QCBOREncodeContext * pMe , const uint8_t uMinLen , const uint64_t uArgument )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_Private_AddType7`](../document.lm2#L12182):**

```lm2
document.binary\qcbor\QCBOREncode_Private_AddType7(input_pMe input_uMinLen input_uArgument)
```

**Реализация в заголовке:** [qcbor_encode.h:2629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2629) · [LMX adapter: document.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12170)

Источник: [qcbor_encode.h:2613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2613) · [LMX adapter: document.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12170) · [qcbor_encode.h:2629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2629) · [LMX adapter: document.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12170)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_ba0daeeb620d8333"></a>
## `QCBOREncode_Private_AppendCBORHead`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pMe` | `@QCBOREncodeContext` | context кодировщика. |
| `uMajorType` | `const: uint8_t` | Основной type для вставки. |
| `uArgument` | `const: uint64_t` | argument (integer значение или длина). |
| `uMinLen` | `const: uint8_t` | Минимальное количество byte для кодирования argument CBOR.  Это форматирует CBOR "head"  и добавляет его к выводу.  В большинстве случаев это также увеличивает счетчик элементов array/карты. |

```c
void QCBOREncode_Private_AppendCBORHead ( QCBOREncodeContext * pMe , const uint8_t uMajorType , const uint64_t uArgument , const uint8_t uMinLen )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_Private_AppendCBORHead`](../document.lm2#L12199):**

```lm2
document.binary\qcbor\QCBOREncode_Private_AppendCBORHead(input_pMe input_uMajorType input_uArgument input_uMinLen)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Добавьте заголовок CBOR, основной type и argument.

</details>

**Реализация C:** [qcbor_encode.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-548)

Источник: [qcbor_encode.c:535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-535) · [qcbor_encode.h:2555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2555) · [LMX adapter: document.lm2:12187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12187) · [qcbor_encode.h:2556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2556) · [LMX adapter: document.lm2:12187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12187)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_6f3c03d3c34312da"></a>
## `QCBOREncode_Private_CloseMapOrArray`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `uMajorType` | `uint8_t` | Код старшего типа CBOR, выбирающий кодирование байтов, строки, массива или карты. † |

```c
void QCBOREncode_Private_CloseMapOrArray ( QCBOREncodeContext * pCtx , uint8_t uMajorType )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_Private_CloseMapOrArray`](../document.lm2#L13109):**

```lm2
document.binary\qcbor\QCBOREncode_Private_CloseMapOrArray(input_pCtx input_uMajorType)
```

**Реализация C:** [qcbor_encode.c:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-915)

Источник: [qcbor_encode.h:2591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2591) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13102) · [qcbor_encode.h:2593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2593) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13102) · [qcbor_encode.h:2591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2591) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13102)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_406f978d99005a8f"></a>
## `QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `uMajorType` | `uint8_t` | Код старшего типа CBOR, выбирающий кодирование байтов, строки, массива или карты. † |

```c
void QCBOREncode_Private_CloseMapOrArrayIndefiniteLength ( QCBOREncodeContext * pCtx , uint8_t uMajorType )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_Private_CloseMapOrArrayIndefiniteLength`](../document.lm2#L13116):**

```lm2
document.binary\qcbor\QCBOREncode_Private_CloseMapOrArrayIndefiniteLength(input_pCtx input_uMajorType)
```

**Реализация C:** [qcbor_encode.c:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1042)

Источник: [qcbor_encode.h:2597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2597) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13102) · [qcbor_encode.h:2599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2599) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13102) · [qcbor_encode.h:2597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2597) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13102)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_fd49c6f2eb2ab14c"></a>
## `QCBOREncode_Private_OpenMapOrArray`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `uMajorType` | `uint8_t` | Код старшего типа CBOR, выбирающий кодирование байтов, строки, массива или карты. † |

```c
void QCBOREncode_Private_OpenMapOrArray ( QCBOREncodeContext * pCtx , uint8_t uMajorType )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_Private_OpenMapOrArray`](../document.lm2#L13123):**

```lm2
document.binary\qcbor\QCBOREncode_Private_OpenMapOrArray(input_pCtx input_uMajorType)
```

**Реализация C:** [qcbor_encode.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-752)

Источник: [qcbor_encode.h:2579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2579) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13102) · [qcbor_encode.h:2581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2581) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13102) · [qcbor_encode.h:2579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2579) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13102)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_44627be16f57cc3d"></a>
## `QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`

Полуприватная function, используемая общедоступными встроенными function. См. qcbor_encode.c.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | Контекст кодера CBOR, учитывающий выходные данные и вложенные контейнеры. † |
| `uMajorType` | `uint8_t` | Код старшего типа CBOR, выбирающий кодирование байтов, строки, массива или карты. † |

```c
void QCBOREncode_Private_OpenMapOrArrayIndefiniteLength ( QCBOREncodeContext * pCtx , uint8_t uMajorType )
```

**Нативный результат:** `void`.

**Форма вызова [`QCBOREncode_Private_OpenMapOrArrayIndefiniteLength`](../document.lm2#L13130):**

```lm2
document.binary\qcbor\QCBOREncode_Private_OpenMapOrArrayIndefiniteLength(input_pCtx input_uMajorType)
```

**Реализация C:** [qcbor_encode.c:797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-797)

Источник: [qcbor_encode.h:2585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2585) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13102) · [qcbor_encode.h:2587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2587) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13102) · [qcbor_encode.h:2585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2585) · [LMX adapter: document.lm2:13102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13102)

[По теме: Как выбирать между array, linked list, queue и tree](../../../../html/read.html?doc=html/reading/arrays-lists.ru.md&lang=ru)


<a id="method-capi_0c14e08a600a8956"></a>
## `QCBOREncode_RetrieveOutputStorage`

Получите buffer хранения, переданный в QCBOREncode_Init().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования. |

**Тип результата LMX:** `UsefulBuf`.

```c
static UsefulBuf QCBOREncode_RetrieveOutputStorage ( QCBOREncodeContext * pCtx )
```

**Результат:** buffer хранения вывода передается в QCBOREncode_Init().

Это не дает никакой информации о том, сколько было закодировано или о состоянии ошибки. Он просто возвращает точный `UsefulOutBuf`, указанный в QCBOREncode_Init().

**Форма вызова [`QCBOREncode_RetrieveOutputStorage`](../document.lm2#L14042):**

```lm2
document.binary\qcbor\QCBOREncode_RetrieveOutputStorage(input_pCtx)
```

**Реализация в заголовке:** [qcbor_encode.h:4357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4357) · [LMX adapter: document.lm2:14034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14034)

Источник: [qcbor_encode.h:2080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2080) · [LMX adapter: document.lm2:14034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14034) · [qcbor_encode.h:2092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2092) · [LMX adapter: document.lm2:14034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14034)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_5b5ac1f25193aeb2"></a>
## `QCBOREncode_SubString`

Получите подстроку закодированного CBOR для криптографического хеша.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования. |
| `uStart` | `const: size_t` | [in] Начальное offset подстроки. |

**Тип результата LMX:** `UsefulBufC`.

```c
UsefulBufC QCBOREncode_SubString ( QCBOREncodeContext * pCtx , const size_t uStart )
```

**Результат:** pointer и длина подстроки.

**Форма вызова [`QCBOREncode_SubString`](../document.lm2#L12148):**

```lm2
document.binary\qcbor\QCBOREncode_SubString(input_pCtx input_uStart)
```

<details>
<summary>Подробности из документации библиотеки</summary>

uStart получается путем вызова QCBOREncode_Tell() перед кодированием первого элемента подстроки. Затем закодируйте некоторые элементы данных. Тогда позвони сюда. Возвращенная подстрока содержит закодированные элементы данных.

Подстрока может иметь глубоко вложенные array и карты, при условии, что все открытые после вызова QCBOREncode_Tell() закрываются до этого вызова.

Это вернет `NULLUsefulBufC`, если кодер находится в состоянии ошибки или если `uStart` находится за пределами закодированных на данный момент элементов данных.

Если `uStart` равен 0, будут возвращены все закодированные на данный момент CBOR.
В отличие от QCBOREncode_Finish(), это произойдет, даже если некоторые array и карты не закрыты.

См. важное предупреждение об использовании в QCBOREncode_Tell().

Открытая function для получения подстроки уже закодированной. См. qcbor/qcbor_encode.h.

</details>

**Реализация C:** [qcbor_encode.c:1102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1102)

Источник: [qcbor_encode.c:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_encode.c&lang=ru#line-1098) · [qcbor_encode.h:2148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2148) · [LMX adapter: document.lm2:12139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12139) · [qcbor_encode.h:2175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2175) · [LMX adapter: document.lm2:12139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-12139)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_2df2ef5f2c86a43a"></a>
## `QCBOREncode_Tell`

Возвращает текущий конец закодированных данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pCtx` | `@QCBOREncodeContext` | [in] context кодирования. |

**Тип результата LMX:** `size_t`.

```c
static size_t QCBOREncode_Tell ( QCBOREncodeContext * pCtx )
```

**Результат:** Байтовое offset конца закодированных данных.

Целью этого является обеспечение возможности криптографического хеширования части уже закодированных данных CBOR. Тогда, возможно, к закодированному выводу добавляется подпись поверх хешированного CBOR. В этом нет ничего особенного для хеширования или подписи, поэтому это можно использовать и для других целей.

Вызовите это, чтобы получить offset начала закодированных элементов CBOR, подлежащих хэшированию, затем вызов QCBOREncode_SubString().
QCBOREncode_Tell()  также может быть вызван дважды, сначала для получения
offset начала и второе для offset конца. Эти offset могут быть применены к выходному buffer хранения.

Это вернет успешно, даже если кодер находится в состоянии ошибки.

предупреждение: все array и карты определенной длины, открытые до первого вызова QCBOREncode_Tell(), не должны закрываться до тех пор, пока подстрока не будет получена и обработана. Аналогично, каждый array или карта определенной длины, открытый после первого вызова QCBOREncode_Tell(), должен быть закрыт до того, как будет получена подстрока.
и обработано.  То же самое относится и к открытым байтовым string. Эти ошибки не обнаруживаются. Это происходит потому, что QCBOR возвращается и вставляет длины array и карт определенной длины, когда они закрыты. Эта вставка сделает offset неправильными.

**Форма вызова [`QCBOREncode_Tell`](../document.lm2#L14076):**

```lm2
document.binary\qcbor\QCBOREncode_Tell(input_pCtx)
```

**Реализация в заголовке:** [qcbor_encode.h:4385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-4385) · [LMX adapter: document.lm2:14058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14058)

Источник: [qcbor_encode.h:2112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2112) · [LMX adapter: document.lm2:14058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14058) · [qcbor_encode.h:2145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_encode.h&lang=ru#line-2145) · [LMX adapter: document.lm2:14058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14058)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_184149f1790c3fd9"></a>
## `QCBOR_Int64ToInt16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `int64_t` | Знаковое 64-битное целое, диапазон которого проверяется перед преобразованием в целевой целочисленный тип. † |
| `dest` | `@int16_t` | Принимает целое после преобразования в более узкий или беззнаковый тип, если проверка диапазона успешна. † |

**Тип результата LMX:** `int`.

```c
static inline int QCBOR_Int64ToInt16 ( int64_t src , int16_t * dest )
```

**Нативный результат:** `int`.

**Форма вызова [`QCBOR_Int64ToInt16`](../document.lm2#L9005):**

```lm2
document.binary\qcbor\QCBOR_Int64ToInt16(input_src input_dest)
```

**Реализация в заголовке:** [qcbor_decode.h:1431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1431) · [LMX adapter: document.lm2:8997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8997)

Источник: [qcbor_decode.h:1431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1431) · [LMX adapter: document.lm2:8997](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8997)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_546e7d5689646c22"></a>
## `QCBOR_Int64ToInt32`

Безопасно преобразуйте int64_t в меньшие integer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `int64_t` | [in] Ан `int64_t.` |
| `dest` | `@int32_t` | [out] integer меньшего размера для преобразования. |

**Тип результата LMX:** `int`.

```c
static inline int QCBOR_Int64ToInt32 ( int64_t src , int32_t * dest )
```

**Результат:** 0 в случае успеха -1 в противном случае

При декодировании integer декодер CBOR вернет значение как int64_t, если только integer не находится в диапазоне `INT64_MAX` и

**Форма вызова [`QCBOR_Int64ToInt32`](../document.lm2#L9020):**

```lm2
document.binary\qcbor\QCBOR_Int64ToInt32(input_src input_dest)
```

<details>
<summary>Подробности из документации библиотеки</summary>

UINT64_MAX. То есть, если значение не настолько велико, что его можно представить только как `uint64_t`, это будет `int64_t.`

CBOR , который сам по себе не определяет размер отдельных целых чисел, которые он переносит. Единственное ограничение, которое он накладывает на основные integer type, заключается в том, что их длина составляет 8 byte или меньше. Затем подобные кодеры используют наименьшее количество byte 1, 2, 4  или 8 для представления integer на основе его значения. Таким образом, не существует понятия, что один элемент данных в CBOR представляет собой integer 1-byte, а другой - integer 4-byte.

Интерфейс этого кодера CBOR использует только integer 64. Некоторые протоколы CBOR или реализации протоколов CBOR могут не захотеть работать с чем-то меньшим, чем 64-битное integer.  Возможно, необходимо отправить array целых чисел 1,000 , и ни один из них не имеет значения, превышающего 50,000 , и представлен как `uint16_t.`.

Сторона отправки/кодирования проста. integer временно расширяются до bit 64 в качестве parameter, проходящего через QCBOREncode_AddInt64(), и кодируются наименьшим возможным способом для их значения, возможно, менее чем за `uint16_t.`.

На стороне декодирования integer будут возвращены по адресу `int64_t`, даже если они малы и представлены только byte 1 или 2 в закодированном CBOR. function здесь преобразуют integer в небольшое представление с проверкой переполнения.

(Декодер мог бы поддерживать различные integer type 8 и автоматически представлять integer с наименьшим type, но это сделало бы декодер более сложным, а код, вызывающий декодер, в большинстве случаев использования более сложным. В большинстве случаев использования на машинах с bit 64 перенос даже небольших целых чисел в виде битовых значений 64 не является проблемой).

</details>

**Реализация в заголовке:** [qcbor_decode.h:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1420) · [LMX adapter: document.lm2:9010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9010)

Источник: [qcbor_decode.h:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1376) · [LMX adapter: document.lm2:9010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9010) · [qcbor_decode.h:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1420) · [LMX adapter: document.lm2:9010](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9010)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_845ac6e0e0f25127"></a>
## `QCBOR_Int64ToInt8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `int64_t` | Знаковое 64-битное целое, диапазон которого проверяется перед преобразованием в целевой целочисленный тип. † |
| `dest` | `@int8_t` | Принимает целое после преобразования в более узкий или беззнаковый тип, если проверка диапазона успешна. † |

**Тип результата LMX:** `int`.

```c
static inline int QCBOR_Int64ToInt8 ( int64_t src , int8_t * dest )
```

**Нативный результат:** `int`.

**Форма вызова [`QCBOR_Int64ToInt8`](../document.lm2#L9033):**

```lm2
document.binary\qcbor\QCBOR_Int64ToInt8(input_src input_dest)
```

**Реализация в заголовке:** [qcbor_decode.h:1442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1442) · [LMX adapter: document.lm2:9025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9025)

Источник: [qcbor_decode.h:1442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1442) · [LMX adapter: document.lm2:9025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9025)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_234fe67188b9f63a"></a>
## `QCBOR_Int64ToUInt16`

https://github.com/laurencelundblade/QCBOR/pull/243 Для обратной совместимости

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `int64_t` | Знаковое 64-битное целое, диапазон которого проверяется перед преобразованием в целевой целочисленный тип. † |
| `dest` | `@uint16_t` | Принимает целое после преобразования в более узкий или беззнаковый тип, если проверка диапазона успешна. † |

**Тип результата LMX:** `int`.

```c
static inline int QCBOR_Int64ToUInt16 ( int64_t src , uint16_t * dest )
```

**Нативный результат:** `int`.

**Форма вызова [`QCBOR_Int64ToUInt16`](../document.lm2#L9047):**

```lm2
document.binary\qcbor\QCBOR_Int64ToUInt16(input_src input_dest)
```

**Реализация в заголовке:** [qcbor_decode.h:1470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1470) · [LMX adapter: document.lm2:9038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9038)

Источник: [qcbor_decode.h:1463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1463) · [LMX adapter: document.lm2:9038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9038) · [qcbor_decode.h:1470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1470) · [LMX adapter: document.lm2:9038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9038) · [qcbor_decode.h:1463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1463) · [LMX adapter: document.lm2:9038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9038)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_52eb45f95e93d967"></a>
## `QCBOR_Int64ToUInt32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `int64_t` | Знаковое 64-битное целое, диапазон которого проверяется перед преобразованием в целевой целочисленный тип. † |
| `dest` | `@uint32_t` | Принимает целое после преобразования в более узкий или беззнаковый тип, если проверка диапазона успешна. † |

**Тип результата LMX:** `int`.

```c
static inline int QCBOR_Int64ToUInt32 ( int64_t src , uint32_t * dest )
```

**Нативный результат:** `int`.

**Форма вызова [`QCBOR_Int64ToUInt32`](../document.lm2#L9060):**

```lm2
document.binary\qcbor\QCBOR_Int64ToUInt32(input_src input_dest)
```

**Реализация в заголовке:** [qcbor_decode.h:1453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1453) · [LMX adapter: document.lm2:9052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9052)

Источник: [qcbor_decode.h:1453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1453) · [LMX adapter: document.lm2:9052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9052)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_ba828d1b854b3473"></a>
## `QCBOR_Int64ToUInt64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `int64_t` | Знаковое 64-битное целое, диапазон которого проверяется перед преобразованием в целевой целочисленный тип. † |
| `dest` | `@uint64_t` | Принимает целое после преобразования в более узкий или беззнаковый тип, если проверка диапазона успешна. † |

**Тип результата LMX:** `int`.

```c
static inline int QCBOR_Int64ToUInt64 ( int64_t src , uint64_t * dest )
```

**Нативный результат:** `int`.

**Форма вызова [`QCBOR_Int64ToUInt64`](../document.lm2#L9073):**

```lm2
document.binary\qcbor\QCBOR_Int64ToUInt64(input_src input_dest)
```

**Реализация в заголовке:** [qcbor_decode.h:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1492) · [LMX adapter: document.lm2:9065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9065)

Источник: [qcbor_decode.h:1492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1492) · [LMX adapter: document.lm2:9065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9065)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_1fc93f5293e1d3a1"></a>
## `QCBOR_Int64ToUInt8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `int64_t` | Знаковое 64-битное целое, диапазон которого проверяется перед преобразованием в целевой целочисленный тип. † |
| `dest` | `@uint8_t` | Принимает целое после преобразования в более узкий или беззнаковый тип, если проверка диапазона успешна. † |

**Тип результата LMX:** `int`.

```c
static inline int QCBOR_Int64ToUInt8 ( int64_t src , uint8_t * dest )
```

**Нативный результат:** `int`.

**Форма вызова [`QCBOR_Int64ToUInt8`](../document.lm2#L9086):**

```lm2
document.binary\qcbor\QCBOR_Int64ToUInt8(input_src input_dest)
```

**Реализация в заголовке:** [qcbor_decode.h:1481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1481) · [LMX adapter: document.lm2:9078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9078)

Источник: [qcbor_decode.h:1481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_decode.h&lang=ru#line-1481) · [LMX adapter: document.lm2:9078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-9078)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_dfdf32dc9e30824c"></a>
## `UsefulBufC_Unconst`

Устаревшая function; вместо этого используйте UsefulBuf_Unconst()

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `UBC` | `const: UsefulBufC` | Представление буфера: адрес данных и их длина. † |

**Тип результата LMX:** `UsefulBuf`.

```c
static inline UsefulBuf UsefulBufC_Unconst ( const UsefulBufC UBC )
```

**Нативный результат:** `UsefulBuf`.

**Форма вызова [`UsefulBufC_Unconst`](../document.lm2#L8778):**

```lm2
document.binary\qcbor\UsefulBufC_Unconst(input_UBC)
```

**Реализация в заголовке:** [UsefulBuf.h:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-697) · [LMX adapter: document.lm2:8772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8772)

Источник: [UsefulBuf.h:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-696) · [LMX adapter: document.lm2:8772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8772) · [UsefulBuf.h:697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-697) · [LMX adapter: document.lm2:8772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8772)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_4b715c57f13a7bf5"></a>
## `UsefulBufUtil_CopyDoubleToUint64`

Скопируйте `double` в `uint64_t.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `double` | [in] Двойное значение для копирования. |

**Тип результата LMX:** `uint64_t`.

```c
static inline uint64_t UsefulBufUtil_CopyDoubleToUint64 ( double d )
```

**Результат:** `uint64_t` с bit double.

Удобная function, позволяющая избежать каламбура type, предупреждений compiler и тому подобного. Оптимизатор обычно сводит это к простому присваиванию.  Это твердый угол C.

**Форма вызова [`UsefulBufUtil_CopyDoubleToUint64`](../document.lm2#L8826):**

```lm2
document.binary\qcbor\UsefulBufUtil_CopyDoubleToUint64(input_d)
```

**Реализация в заголовке:** [UsefulBuf.h:1953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1953) · [LMX adapter: document.lm2:8818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8818)

Источник: [UsefulBuf.h:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-728) · [LMX adapter: document.lm2:8818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8818) · [UsefulBuf.h:739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-739) · [LMX adapter: document.lm2:8818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8818)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_e16f6e2fe5fb164a"></a>
## `UsefulBufUtil_CopyFloatToUint32`

Скопируйте `float` в `uint32_t.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `f` | `float` | [in] Плавающее значение для копирования. |

**Тип результата LMX:** `uint32_t`.

```c
static inline uint32_t UsefulBufUtil_CopyFloatToUint32 ( float f )
```

**Результат:** `uint32_t` с bit float.

Удобная function, позволяющая избежать каламбура type, предупреждений compiler и тому подобного. Оптимизатор обычно сводит это к простому присваиванию.  Это твердый угол C.

**Форма вызова [`UsefulBufUtil_CopyFloatToUint32`](../document.lm2#L8839):**

```lm2
document.binary\qcbor\UsefulBufUtil_CopyFloatToUint32(input_f)
```

**Реализация в заголовке:** [UsefulBuf.h:1946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1946) · [LMX adapter: document.lm2:8831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8831)

Источник: [UsefulBuf.h:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-714) · [LMX adapter: document.lm2:8831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8831) · [UsefulBuf.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-725) · [LMX adapter: document.lm2:8831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8831)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_ea9a170f317f4156"></a>
## `UsefulBufUtil_CopyUint32ToFloat`

Скопируйте `uint32_t` в `float.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `u32` | `uint32_t` | [in] integer значение для копирования. |

**Тип результата LMX:** `float`.

```c
static inline float UsefulBufUtil_CopyUint32ToFloat ( uint32_t u32 )
```

**Результат:** Значение в формате `float.`.

Удобная function, позволяющая избежать каламбура type, предупреждений compiler и тому подобного. Оптимизатор обычно сводит это к простому присваиванию.  Это твердый угол C.

**Форма вызова [`UsefulBufUtil_CopyUint32ToFloat`](../document.lm2#L14436):**

```lm2
document.binary\qcbor\UsefulBufUtil_CopyUint32ToFloat(input_u32)
```

**Реализация в заголовке:** [UsefulBuf.h:1967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1967) · [LMX adapter: document.lm2:14428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14428)

Источник: [UsefulBuf.h:742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-742) · [LMX adapter: document.lm2:14428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14428) · [UsefulBuf.h:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-753) · [LMX adapter: document.lm2:14428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14428)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_bd6d3460d6c03efb"></a>
## `UsefulBufUtil_CopyUint64ToDouble`

Скопируйте `uint64_t` в `double.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `u64` | `uint64_t` | [in] integer значение для копирования. |

**Тип результата LMX:** `double`.

```c
static inline double UsefulBufUtil_CopyUint64ToDouble ( uint64_t u64 )
```

**Результат:** Значение в формате `double.`.

Удобная function, позволяющая избежать каламбура type, предупреждений compiler и тому подобного. Оптимизатор обычно сводит это к простому присваиванию.  Это твердый угол C.

**Форма вызова [`UsefulBufUtil_CopyUint64ToDouble`](../document.lm2#L14449):**

```lm2
document.binary\qcbor\UsefulBufUtil_CopyUint64ToDouble(input_u64)
```

**Реализация в заголовке:** [UsefulBuf.h:1960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1960) · [LMX adapter: document.lm2:14441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14441)

Источник: [UsefulBuf.h:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-756) · [LMX adapter: document.lm2:14441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14441) · [UsefulBuf.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-767) · [LMX adapter: document.lm2:14441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14441)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_c2ae643063f79042"></a>
## `UsefulBuf_Compare`

Сравните один `UsefulBufC` с другим.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `UB1` | `const: UsefulBufC` | [in] Первый buffer для сравнения. |
| `UB2` | `const: UsefulBufC` | [in] Второй buffer для сравнения. |

**Тип результата LMX:** `int`.

```c
int UsefulBuf_Compare ( const UsefulBufC UB1 , const UsefulBufC UB2 )
```

**Результат:** 0, положительное или отрицательное значение.

Возвращает отрицательное значение, если `UB1` меньше, чем `UB2.` `UB1` , меньше, чем `UB2`, если он короче или первый byte, который не совпадает, меньше.

Возвращает 0, если входные данные одинаковы.

Возвращает положительное значение, если `UB2` меньше `UB1.`.

Значение имеет только то, что результат будет положительным, отрицательным или 0. (Это не возвращает разницу между первым несовпадающим byte, например `memcmp`() ).

**Форма вызова [`UsefulBuf_Compare`](../document.lm2#L8768):**

```lm2
document.binary\qcbor\UsefulBuf_Compare(input_UB1 input_UB2)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function — см. UsefulBuf.h.

</details>

**Реализация C:** [UsefulBuf.c:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-95)

Источник: [UsefulBuf.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-92) · [UsefulBuf.h:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-606) · [LMX adapter: document.lm2:8756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8756) · [UsefulBuf.h:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-626) · [LMX adapter: document.lm2:8756](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8756)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_9bccb28bb47a3268"></a>
## `UsefulBuf_Const`

Преобразуйте неконстантный `UsefulBuf` в константный `UsefulBufC`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `UB` | `const: UsefulBuf` | [in] `UsefulBuf` для преобразования. |

**Тип результата LMX:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulBuf_Const ( const UsefulBuf UB )
```

**Результат:** Структура `UsefulBufC`.

**Форма вызова [`UsefulBuf_Const`](../document.lm2#L8801):**

```lm2
document.binary\qcbor\UsefulBuf_Const(input_UB)
```

**Реализация в заголовке:** [UsefulBuf.h:1818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1818) · [LMX adapter: document.lm2:8794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8794)

Источник: [UsefulBuf.h:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-405) · [LMX adapter: document.lm2:8794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8794) · [UsefulBuf.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-412) · [LMX adapter: document.lm2:8794](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8794)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_c8e093749f219639"></a>
## `UsefulBuf_Copy`

Скопируйте один `UsefulBuf` в другой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Dest` | `UsefulBuf` | [in] buffer назначения, в который выполняется копирование. |
| `Src` | `const: UsefulBufC` | [out] Источник для копирования. |

**Тип результата LMX:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulBuf_Copy ( UsefulBuf Dest , const UsefulBufC Src )
```

**Результат:** Заполняется `UsefulBufC` в случае успеха, `NULLUsefulBufC` в случае неудачи.

Это не удается, если `Src.len` больше, чем `Dest.len.`.

Обратите внимание, что, как и в случае с `memcpy`(), pointer не проверяются, и это приведет к сбою, а не возврату `NULLUsefulBufC`, если они @c NULL или недействительны.

Результаты не определены, если `Dest` и `Src` перекрываются.

**Форма вызова [`UsefulBuf_Copy`](../document.lm2#L8906):**

```lm2
document.binary\qcbor\UsefulBuf_Copy(input_Dest input_Src)
```

**Реализация в заголовке:** [UsefulBuf.h:1851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1851) · [LMX adapter: document.lm2:8895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8895)

Источник: [UsefulBuf.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-526) · [LMX adapter: document.lm2:8895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8895) · [UsefulBuf.h:543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-543) · [LMX adapter: document.lm2:8895](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8895)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_3352a2a4d7e95321"></a>
## `UsefulBuf_CopyOffset`

Скопируйте один `UsefulBuf` в другой со offset.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Dest` | `UsefulBuf` | [in] buffer назначения для копирования. |
| `uOffset` | `size_t` | [in] Байтовое offset в `Dest`, по которому выполняется копирование. |
| `Src` | `const: UsefulBufC` | [in] byte для копирования. |

**Тип результата LMX:** `UsefulBufC`.

```c
UsefulBufC UsefulBuf_CopyOffset ( UsefulBuf Dest , size_t uOffset , const UsefulBufC Src )
```

**Результат:** pointer и длина копии или `NULLUsefulBufC`.

Это не удается и возвращает `NULLUsefulBufC`, если размер `offset` превышает размер `Dest.`.

Это не удается и возвращает `NULLUsefulBufC`, если длина `Src` плюс `uOffset` больше длины `Dest.`.

Результаты не определены, если `Dest` и `Src` перекрываются.

Предполагается, что в `Dest` есть действительные данные до @c uOffset. Возвращенный `UsefulBufC` начинается с начала @c Dest и переходит к `Src.len` @c + `uOffset.`.

**Форма вызова [`UsefulBuf_CopyOffset`](../document.lm2#L8944):**

```lm2
document.binary\qcbor\UsefulBuf_CopyOffset(input_Dest input_uOffset input_Src)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function — см. UsefulBuf.h.

</details>

**Реализация C:** [UsefulBuf.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-76)

Источник: [UsefulBuf.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-73) · [UsefulBuf.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-502) · [LMX adapter: document.lm2:8929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8929) · [UsefulBuf.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-523) · [LMX adapter: document.lm2:8929](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8929)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_1f9d7b8469ffcbd8"></a>
## `UsefulBuf_CopyPtr`

Скопируйте pointer в `UsefulBuf`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `Dest` | `UsefulBuf` | [in,out] buffer назначения, в который выполняется копирование. |
| `ptr` | `const: @` | [in] Источник для копирования. |
| `uLen` | `size_t` | [in] Длина источника; сумма для копирования. |

**Тип результата LMX:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulBuf_CopyPtr ( UsefulBuf Dest , const void * ptr , size_t uLen )
```

**Результат:** Заполняется `UsefulBufC` в случае успеха, `NULLUsefulBufC` в случае неудачи.

Это не удается и возвращает `NULLUsefulBufC`, если `uLen` больше, чем `pDest`->len.

Обратите внимание, что, как и в случае с `memcpy`(), pointer не проверяются, и это приведет к сбою, а не возврату 1, если они `NULL` или недействительны.

**Форма вызова [`UsefulBuf_CopyPtr`](../document.lm2#L8924):**

```lm2
document.binary\qcbor\UsefulBuf_CopyPtr(input_Dest input_ptr input_uLen)
```

**Реализация в заголовке:** [UsefulBuf.h:1869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1869) · [LMX adapter: document.lm2:8911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8911)

Источник: [UsefulBuf.h:558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-558) · [LMX adapter: document.lm2:8911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8911) · [UsefulBuf.h:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-574) · [LMX adapter: document.lm2:8911](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8911)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_23e430ef57d7f276"></a>
## `UsefulBuf_FindBytes`

Найдите один `UsefulBufC` в другом.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `BytesToSearch` | `UsefulBufC` | [in] buffer для поиска. |
| `BytesToFind` | `UsefulBufC` | [in] buffer с byte, которые необходимо найти. |

**Тип результата LMX:** `size_t`.

```c
size_t UsefulBuf_FindBytes ( UsefulBufC BytesToSearch , UsefulBufC BytesToFind )
```

**Результат:** Позиция найденных byte или `SIZE_MAX`, если не найден.

**Форма вызова [`UsefulBuf_FindBytes`](../document.lm2#L8697):**

```lm2
document.binary\qcbor\UsefulBuf_FindBytes(input_BytesToSearch input_BytesToFind)
```

<a id="worked-capi_23e430ef57d7f276"></a>
**Пример на LMX · `UsefulBuf_FindBytes`**

Сверим ответ `UsefulBuf_FindBytes` с контрольным значением `expected` того же типа.

```lm2
observed :size_t document.binary\qcbor\UsefulBuf_FindBytes(BytesToSearch BytesToFind)
matches :int (observed = expected)
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function — см. UsefulBuf.h.

</details>

**Реализация C:** [UsefulBuf.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-137)

Источник: [UsefulBuf.c:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-134) · [UsefulBuf.h:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-650) · [LMX adapter: document.lm2:8689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8689) · [UsefulBuf.h:658](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-658) · [LMX adapter: document.lm2:8689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8689)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_b643648dbec04c9d"></a>
## `UsefulBuf_FromSZ`

Преобразуйте string, завершающуюся NULL, в `UsefulBufC`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `szString` | `const: @char` | [in] string для преобразования. |

**Тип результата LMX:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulBuf_FromSZ ( const char * szString )
```

**Результат:** Структура `UsefulBufC`.

**Форма вызова [`UsefulBuf_FromSZ`](../document.lm2#L8813):**

```lm2
document.binary\qcbor\UsefulBuf_FromSZ(input_szString)
```

<details>
<summary>Подробности из документации библиотеки</summary>

UsefulBufC.ptr указывает на string, поэтому необходимо сохранить ее lifetime.

Завершающий символ \0 (NULL)  не включается в длину.

</details>

**Реализация в заголовке:** [UsefulBuf.h:1842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1842) · [LMX adapter: document.lm2:8806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8806)

Источник: [UsefulBuf.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-487) · [LMX adapter: document.lm2:8806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8806) · [UsefulBuf.h:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-499) · [LMX adapter: document.lm2:8806](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8806)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_92847b32252a79db"></a>
## `UsefulBuf_Head`

Возвращает усечение `UsefulBufC`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `UB` | `UsefulBufC` | [in] buffer, из которого нужно получить голову. |
| `uAmount` | `size_t` | [in] Количество byte в заголовке. |

**Тип результата LMX:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulBuf_Head ( UsefulBufC UB , size_t uAmount )
```

**Результат:** `UsefulBufC`, который является главой UB.

**Форма вызова [`UsefulBuf_Head`](../document.lm2#L8867):**

```lm2
document.binary\qcbor\UsefulBuf_Head(input_UB input_uAmount)
```

**Реализация в заголовке:** [UsefulBuf.h:1878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1878) · [LMX adapter: document.lm2:8858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8858)

Источник: [UsefulBuf.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-579) · [LMX adapter: document.lm2:8858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8858) · [UsefulBuf.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-587) · [LMX adapter: document.lm2:8858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8858)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_240580e68d9c26ab"></a>
## `UsefulBuf_IsEmpty`

Проверьте, пуст ли `UsefulBuf` или нет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `UB` | `UsefulBuf` | [in] `UsefulBuf` для проверки. |

**Тип результата LMX:** `int`.

```c
static inline int UsefulBuf_IsEmpty ( UsefulBuf UB )
```

**Результат:** 1, если он пуст, 0, если нет.

"empty" `UsefulBuf`  — это тот, который имеет значение и может считаться установленным, но это значение имеет нулевую длину.  Он пуст, когда `len` равен нулю. Неважно, что такое `ptr`.

Во многих случаях не требуется четко отличать `NULL` @ref UsefulBuf от пустого, и они могут иметь `ptr` `NULL`  и

**Форма вызова [`UsefulBuf_IsEmpty`](../document.lm2#L8737):**

```lm2
document.binary\qcbor\UsefulBuf_IsEmpty(input_UB)
```

<details>
<summary>Подробности из документации библиотеки</summary>

лен 0.  Однако если при использовании `UsefulBuf` необходимо провести различие, тогда `ptr` не должен быть `NULL`, когда @ref UsefulBuf считается пустым, но не `NULL.`.

</details>

**Реализация в заголовке:** [UsefulBuf.h:1794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1794) · [LMX adapter: document.lm2:8727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8727)

Источник: [UsefulBuf.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-355) · [LMX adapter: document.lm2:8727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8727) · [UsefulBuf.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-372) · [LMX adapter: document.lm2:8727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8727)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_e14c215edcdfe043"></a>
## `UsefulBuf_IsEmptyC`

Проверьте, пуст ли `UsefulBufC` или нет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `UB` | `UsefulBufC` | [in] `UsefulBufC` для проверки. |

**Тип результата LMX:** `int`.

```c
static inline int UsefulBuf_IsEmptyC ( UsefulBufC UB )
```

**Результат:** 1, если он пуст, 0, если нет.

**Форма вызова [`UsefulBuf_IsEmptyC`](../document.lm2#L8708):**

```lm2
document.binary\qcbor\UsefulBuf_IsEmptyC(input_UB)
```

**Реализация в заголовке:** [UsefulBuf.h:1800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1800) · [LMX adapter: document.lm2:8701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8701)

Источник: [UsefulBuf.h:375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-375) · [LMX adapter: document.lm2:8701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8701) · [UsefulBuf.h:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-382) · [LMX adapter: document.lm2:8701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8701)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_ff1bab28f9e7be11"></a>
## `UsefulBuf_IsNULL`

Проверьте, является ли `UsefulBuf` `NULLUsefulBuf` или нет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `UB` | `UsefulBuf` | [in] UsefulBuf для проверки. |

**Тип результата LMX:** `int`.

```c
static inline int UsefulBuf_IsNULL ( UsefulBuf UB )
```

**Результат:** 1, если это `NULLUsefulBuf`, 0 , если нет.

**Форма вызова [`UsefulBuf_IsNULL`](../document.lm2#L8744):**

```lm2
document.binary\qcbor\UsefulBuf_IsNULL(input_UB)
```

**Реализация в заголовке:** [UsefulBuf.h:1782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1782) · [LMX adapter: document.lm2:8727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8727)

Источник: [UsefulBuf.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-335) · [LMX adapter: document.lm2:8727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8727) · [UsefulBuf.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-342) · [LMX adapter: document.lm2:8727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8727)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_c1c0284a609bdf33"></a>
## `UsefulBuf_IsNULLC`

Проверьте, является ли `UsefulBufC` `NULLUsefulBufC` или нет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `UB` | `UsefulBufC` | [in] `UsefulBufC` для проверки. |

**Тип результата LMX:** `int`.

```c
static inline int UsefulBuf_IsNULLC ( UsefulBufC UB )
```

**Результат:** 1, если это `NULLUsefulBufC`, 0 , если нет.

**Форма вызова [`UsefulBuf_IsNULLC`](../document.lm2#L8715):**

```lm2
document.binary\qcbor\UsefulBuf_IsNULLC(input_UB)
```

**Реализация в заголовке:** [UsefulBuf.h:1788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1788) · [LMX adapter: document.lm2:8701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8701)

Источник: [UsefulBuf.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-345) · [LMX adapter: document.lm2:8701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8701) · [UsefulBuf.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-352) · [LMX adapter: document.lm2:8701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8701)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_d8e717f5f0a78fda"></a>
## `UsefulBuf_IsNULLOrEmpty`

Проверьте, является ли `UsefulBuf` `NULLUsefulBuf` или пустым.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `UB` | `UsefulBuf` | [in] `UsefulBuf` для проверки. |

**Тип результата LMX:** `int`.

```c
static inline int UsefulBuf_IsNULLOrEmpty ( UsefulBuf UB )
```

**Результат:** 1, если он `NULLUsefulBuf` или пустой, 0, если нет.

**Форма вызова [`UsefulBuf_IsNULLOrEmpty`](../document.lm2#L8751):**

```lm2
document.binary\qcbor\UsefulBuf_IsNULLOrEmpty(input_UB)
```

**Реализация в заголовке:** [UsefulBuf.h:1806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1806) · [LMX adapter: document.lm2:8727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8727)

Источник: [UsefulBuf.h:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-385) · [LMX adapter: document.lm2:8727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8727) · [UsefulBuf.h:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-392) · [LMX adapter: document.lm2:8727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8727)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_4958fcbcba68b184"></a>
## `UsefulBuf_IsNULLOrEmptyC`

Проверьте, является ли `UsefulBufC` `NULLUsefulBufC` или пустым.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `UB` | `UsefulBufC` | [in] `UsefulBufC` для проверки. |

**Тип результата LMX:** `int`.

```c
static inline int UsefulBuf_IsNULLOrEmptyC ( UsefulBufC UB )
```

**Результат:** 1, если он `NULLUsefulBufC` или пустой, 0, если нет.

**Форма вызова [`UsefulBuf_IsNULLOrEmptyC`](../document.lm2#L8722):**

```lm2
document.binary\qcbor\UsefulBuf_IsNULLOrEmptyC(input_UB)
```

**Реализация в заголовке:** [UsefulBuf.h:1812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1812) · [LMX adapter: document.lm2:8701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8701)

Источник: [UsefulBuf.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-395) · [LMX adapter: document.lm2:8701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8701) · [UsefulBuf.h:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-402) · [LMX adapter: document.lm2:8701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8701)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_740c9239e8013182"></a>
## `UsefulBuf_IsValue`

Найдите первый byte, который не является конкретным значением byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `UB` | `const: UsefulBufC` | [in] buffer назначения для сравнения byte. |
| `uValue` | `uint8_t` | [in] Значение byte для сравнения. |

**Тип результата LMX:** `size_t`.

```c
size_t UsefulBuf_IsValue ( const UsefulBufC UB , uint8_t uValue )
```

**Результат:** offset первого byte, отличное от `uValue` или

**Форма вызова [`UsefulBuf_IsValue`](../document.lm2#L8992):**

```lm2
document.binary\qcbor\UsefulBuf_IsValue(input_UB input_uValue)
```

<details>
<summary>Подробности из документации библиотеки</summary>

SIZE_MAX, если все byte равны `uValue.`.

Обратите внимание, что в отличие от большинства function сравнения, 0 не указывает на успешное сравнение, поэтому проверка на совпадение выглядит следующим образом:

UsefulBuf_IsValue(...) == SIZE_MAX

Если `UB` имеет значение NULL или пусто, совпадений нет и возвращается 0.

Открытая function — см. UsefulBuf.h.

</details>

**Реализация C:** [UsefulBuf.c:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-113)

Источник: [UsefulBuf.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-110) · [UsefulBuf.h:629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-629) · [LMX adapter: document.lm2:8983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8983) · [UsefulBuf.h:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-647) · [LMX adapter: document.lm2:8983](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8983)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_76db48a509829d46"></a>
## `UsefulBuf_OffsetToPointer`

Преобразуйте offset в pointer с проверкой границ.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `UB` | `UsefulBufC` | [in] UsefulBuf. |
| `uOffset` | `size_t` | [in] offset в `pUInBuf.` |

**Тип результата LMX:** `const: @`.

```c
static inline const void * UsefulBuf_OffsetToPointer ( UsefulBufC UB , size_t uOffset )
```

**Результат:** `NULL`, если `uOffset` выходит за пределы диапазона, в противном случае pointer на buffer.

**Форма вызова [`UsefulBuf_OffsetToPointer`](../document.lm2#L8890):**

```lm2
document.binary\qcbor\UsefulBuf_OffsetToPointer(input_UB input_uOffset)
```

**Реализация в заголовке:** [UsefulBuf.h:1933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1933) · [LMX adapter: document.lm2:8881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8881)

Источник: [UsefulBuf.h:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-672) · [LMX adapter: document.lm2:8881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8881) · [UsefulBuf.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-680) · [LMX adapter: document.lm2:8881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8881)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_725fdb1a84fd8a09"></a>
## `UsefulBuf_PointerToOffset`

Преобразуйте pointer в offset с проверкой границ.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `UB` | `UsefulBufC` | [in] UsefulBuf. |
| `p` | `const: @` | [in] pointer для преобразования в offset. |

**Тип результата LMX:** `size_t`.

```c
static inline size_t UsefulBuf_PointerToOffset ( UsefulBufC UB , const void * p )
```

**Результат:** SIZE_MAX, если `p` выходит за пределы диапазона, в противном случае offset byte.

**Форма вызова [`UsefulBuf_PointerToOffset`](../document.lm2#L8853):**

```lm2
document.binary\qcbor\UsefulBuf_PointerToOffset(input_UB input_p)
```

**Реализация в заголовке:** [UsefulBuf.h:1910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1910) · [LMX adapter: document.lm2:8844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8844)

Источник: [UsefulBuf.h:661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-661) · [LMX adapter: document.lm2:8844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8844) · [UsefulBuf.h:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-669) · [LMX adapter: document.lm2:8844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8844)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_4e760c14a9b7c179"></a>
## `UsefulBuf_Set`

Установите для всех byte в `UsefulBuf` значение, например 0.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pDest` | `UsefulBuf` | [in] buffer назначения, в который выполняется копирование. |
| `value` | `uint8_t` | [in] Значение для установки byte.  Обратите внимание, что, как и в случае с `memset`(), pointer в `pDest` не проверяется, и это приведет к сбою, если `NULL` или недействителен. |

**Тип результата LMX:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulBuf_Set ( UsefulBuf pDest , uint8_t value )
```

**Нативный результат:** `UsefulBufC`.

**Форма вызова [`UsefulBuf_Set`](../document.lm2#L8958):**

```lm2
document.binary\qcbor\UsefulBuf_Set(input_pDest input_value)
```

**Реализация в заголовке:** [UsefulBuf.h:1857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1857) · [LMX adapter: document.lm2:8949](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8949)

Источник: [UsefulBuf.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-546) · [LMX adapter: document.lm2:8949](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8949) · [UsefulBuf.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-555) · [LMX adapter: document.lm2:8949](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8949)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_bd2e1d39eaa3fdf9"></a>
## `UsefulBuf_Tail`

Возвращает byte с конца `UsefulBufC`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `UB` | `UsefulBufC` | [in] buffer, из которого нужно получить хвост. |
| `uAmount` | `size_t` | [in] offset от начала, где должен начинаться хвост. |

**Тип результата LMX:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulBuf_Tail ( UsefulBufC UB , size_t uAmount )
```

**Результат:** `UsefulBufC`, который является хвостом `UB` или `NULLUsefulBufC`, если `uAmount` больше, чем длина `UsefulBufC`.

Если `UB.ptr` — это `NULL`, но `UB.len` не равен нулю, то результатом будет `UsefulBufC` с `NULL` `ptr`  и `len` с длиной хвоста.

**Форма вызова [`UsefulBuf_Tail`](../document.lm2#L8877):**

```lm2
document.binary\qcbor\UsefulBuf_Tail(input_UB input_uAmount)
```

**Реализация в заголовке:** [UsefulBuf.h:1892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1892) · [LMX adapter: document.lm2:8858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8858)

Источник: [UsefulBuf.h:590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-590) · [LMX adapter: document.lm2:8858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8858) · [UsefulBuf.h:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-603) · [LMX adapter: document.lm2:8858](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8858)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_69cbcf69bbae1829"></a>
## `UsefulBuf_Unconst`

Преобразуйте константный `UsefulBufC` в неконстантный `UsefulBuf`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `UBC` | `const: UsefulBufC` | [in] `UsefulBuf` для преобразования. |

**Тип результата LMX:** `UsefulBuf`.

```c
static inline UsefulBuf UsefulBuf_Unconst ( const UsefulBufC UBC )
```

**Результат:** Неконстантная структура `UsefulBuf`.

Использование этого не является необходимым для предполагаемого режима использования @ref UsefulBufC и `UsefulBuf`.  В этом режиме `UsefulBuf` создается для описания buffer, в который не было помещено никаких данных. Затем в него помещаются данные.  Затем создается `UsefulBufC` для описания части с данными в ней. Это происходит от неконстантного к константному, поэтому эта function не нужна.

Если предупреждение -Wcast-qual включено, эту function можно использовать, чтобы избежать этого предупреждения.

**Форма вызова [`UsefulBuf_Unconst`](../document.lm2#L8789):**

```lm2
document.binary\qcbor\UsefulBuf_Unconst(input_UBC)
```

**Реализация в заголовке:** [UsefulBuf.h:1827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1827) · [LMX adapter: document.lm2:8772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8772)

Источник: [UsefulBuf.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-415) · [LMX adapter: document.lm2:8772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8772) · [UsefulBuf.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-432) · [LMX adapter: document.lm2:8772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8772)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_8aa3c2ed845bd439"></a>
## `UsefulInputBuf_BytesAvailable`

Проверьте, есть ли неизрасходованные byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] pointer на `UsefulInputBuf`. |
| `uLen` | `size_t` | [in] Количество byte, для которых необходимо проверить доступность. |

**Тип результата LMX:** `int`.

```c
static int UsefulInputBuf_BytesAvailable ( UsefulInputBuf * pUInBuf , size_t uLen )
```

**Результат:** 1, если после курсора доступны byte `uLen`, и 0, если нет.

**Форма вызова [`UsefulInputBuf_BytesAvailable`](../document.lm2#L13448):**

```lm2
document.binary\qcbor\UsefulInputBuf_BytesAvailable(input_pUInBuf input_uLen)
```

**Реализация в заголовке:** [UsefulBuf.h:2345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2345) · [LMX adapter: document.lm2:13439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13439)

Источник: [UsefulBuf.h:1527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1527) · [LMX adapter: document.lm2:13439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13439) · [UsefulBuf.h:1535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1535) · [LMX adapter: document.lm2:13439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13439)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_1ff3f3cbafe681ee"></a>
## `UsefulInputBuf_BytesUnconsumed`

Возвращает количество byte от курсора до конца buffer (неизрасходованные byte).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] pointer на `UsefulInputBuf`. |

**Тип результата LMX:** `size_t`.

```c
static size_t UsefulInputBuf_BytesUnconsumed ( UsefulInputBuf * pUInBuf )
```

**Результат:** Количество неизрасходованных byte или 0 в случае ошибки.

Возвращает 0, если курсор недействителен или поврежден

**Форма вызова [`UsefulInputBuf_BytesUnconsumed`](../document.lm2#L14257):**

```lm2
document.binary\qcbor\UsefulInputBuf_BytesUnconsumed(input_pUInBuf)
```

<a id="worked-capi_1ff3f3cbafe681ee"></a>
**Пример на LMX · `UsefulInputBuf_BytesUnconsumed`**

Сравним результат `UsefulInputBuf_BytesUnconsumed` с порогом 16, включая саму границу.

```lm2
measured :size_t document.binary\qcbor\UsefulInputBuf_BytesUnconsumed(pUInBuf)
atLeast16 :int (measured >= 16)
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

<details>
<summary>Подробности из документации библиотеки</summary>

Обнаружена structure UsefulInputBuf.

</details>

**Реализация в заголовке:** [UsefulBuf.h:2319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2319) · [LMX adapter: document.lm2:14250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14250)

Источник: [UsefulBuf.h:1513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1513) · [LMX adapter: document.lm2:14250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14250) · [UsefulBuf.h:1524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1524) · [LMX adapter: document.lm2:14250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14250)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_1c6121a2b0dd5203"></a>
## `UsefulInputBuf_GetBufferLength`

Получает длину input buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] pointer на `UsefulInputBuf`. |

**Тип результата LMX:** `size_t`.

```c
static inline size_t UsefulInputBuf_GetBufferLength ( UsefulInputBuf * pUInBuf )
```

**Результат:** Длина input buffer.

Возвращает длину input buffer, установленную с помощью UsefulInputBuf_Init() или UsefulInputBuf_SetBufferLength().

**Форма вызова [`UsefulInputBuf_GetBufferLength`](../document.lm2#L14265):**

```lm2
document.binary\qcbor\UsefulInputBuf_GetBufferLength(input_pUInBuf)
```

<a id="worked-capi_1c6121a2b0dd5203"></a>
**Пример на LMX · `UsefulInputBuf_GetBufferLength`**

Сравним результат `UsefulInputBuf_GetBufferLength` с порогом 16, включая саму границу.

```lm2
measured :size_t document.binary\qcbor\UsefulInputBuf_GetBufferLength(pUInBuf)
atLeast16 :int (measured >= 16)
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация в заголовке:** [UsefulBuf.h:2303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2303) · [LMX adapter: document.lm2:14250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14250)

Источник: [UsefulBuf.h:1729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1729) · [LMX adapter: document.lm2:14250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14250) · [UsefulBuf.h:1739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1739) · [LMX adapter: document.lm2:14250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14250)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_b5256344326e9b1d"></a>
## `UsefulInputBuf_GetByte`

Получить byte из input buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] pointer на `UsefulInputBuf`. |

**Тип результата LMX:** `uint8_t`.

```c
static inline uint8_t UsefulInputBuf_GetByte ( UsefulInputBuf * pUInBuf )
```

**Результат:** byte.

Это потребляет byte 1 из input buffer, возвращает его и перемещает курсор позиции на 1.

Если в buffer нет byte 1, для byte будет возвращен 0 и будет введено состояние ошибки. Чтобы узнать, было ли возвращенное значение 0 ошибочным или реальным значением, необходимо проверить состояние ошибки.  Если возможно, отложите это до тех пор, пока все значения не будут получены, чтобы код был меньше и проще, но если это невозможно, можно вызвать UsefulInputBuf_GetError(). Кроме того, в состоянии ошибки UsefulInputBuf_GetBytes() возвращает `NULL` *или `ptr` из UsefulInputBuf_GetUsefulBuf() равен `NULL.`.

**Форма вызова [`UsefulInputBuf_GetByte`](../document.lm2#L14324):**

```lm2
document.binary\qcbor\UsefulInputBuf_GetByte(input_pUInBuf)
```

**Реализация в заголовке:** [UsefulBuf.h:2377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2377) · [LMX adapter: document.lm2:14312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14312)

Источник: [UsefulBuf.h:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1598) · [LMX adapter: document.lm2:14312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14312) · [UsefulBuf.h:1617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1617) · [LMX adapter: document.lm2:14312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14312)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_2af1126e5036cbb9"></a>
## `UsefulInputBuf_GetBytes`

Получить pointer на byte из input buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] pointer на `UsefulInputBuf`. |
| `uNum` | `size_t` | [in] Количество byte, которое нужно получить. |

**Тип результата LMX:** `const: @`.

```c
const void * UsefulInputBuf_GetBytes ( UsefulInputBuf * pUInBuf , size_t uNum )
```

**Результат:** pointer на byte.

Это потребляет `uNum` byte из input buffer. Это возвращает pointer на начало byte `uNum`.

Если во input buffer нет byte `uNum`, будет возвращен `NULL` и произойдет вход в состояние ошибки.

Это переместит курсор позиции на `uNum` byte.

**Форма вызова [`UsefulInputBuf_GetBytes`](../document.lm2#L13494):**

```lm2
document.binary\qcbor\UsefulInputBuf_GetBytes(input_pUInBuf input_uNum)
```

<a id="worked-capi_2af1126e5036cbb9"></a>
**Пример на LMX · `UsefulInputBuf_GetBytes`**

Сохраним адрес, возвращённый `UsefulInputBuf_GetBytes`, и проверим его перед обращением к данным.

```lm2
const: address :@ document.binary\qcbor\UsefulInputBuf_GetBytes(pUInBuf uNum)
hasAddress :int (address != 0)
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function — см. UsefulBuf.h.

Ядро UsefulInputBuf — потреблять byte, не выходя за пределы buffer.

Рецензенты кода: этот FUNCTION делает POINTER MATH

</details>

**Реализация C:** [UsefulBuf.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-455)

Источник: [UsefulBuf.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-448) · [UsefulBuf.h:1560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1560) · [LMX adapter: document.lm2:13483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13483) · [UsefulBuf.h:1576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1576) · [LMX adapter: document.lm2:13483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13483)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_504386a0c9c591cd"></a>
## `UsefulInputBuf_GetDouble`

Получите double из input buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] pointer на `UsefulInputBuf`. |

**Тип результата LMX:** `double`.

```c
static double UsefulInputBuf_GetDouble ( UsefulInputBuf * pUInBuf )
```

**Результат:** double.

См. UsefulInputBuf_GetByte(). Это работает так же, за исключением того, что возвращает double и потребляется восемь byte.

Входные byte интерпретируются в сетевом порядке (с обратным порядком byte).

**Форма вызова [`UsefulInputBuf_GetDouble`](../document.lm2#L14216):**

```lm2
document.binary\qcbor\UsefulInputBuf_GetDouble(input_pUInBuf)
```

**Реализация в заголовке:** [UsefulBuf.h:2535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2535) · [LMX adapter: document.lm2:14208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14208)

Источник: [UsefulBuf.h:1681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1681) · [LMX adapter: document.lm2:14208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14208) · [UsefulBuf.h:1693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1693) · [LMX adapter: document.lm2:14208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14208)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_2d0dbd661db758ed"></a>
## `UsefulInputBuf_GetError`

Получите статус ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] pointer на `UsefulInputBuf`. |

**Тип результата LMX:** `int`.

```c
static int UsefulInputBuf_GetError ( UsefulInputBuf * pUInBuf )
```

**Результат:** 0, если не в состоянии ошибки, 1, если в состоянии ошибки.

Возвращает, находится ли `UsefulInputBuf` в состоянии ошибки или нет.

Состояние ошибки вводится по одной из следующих причин:
- Попытка получить данные за пределами buffer.
- Попытка перейти к позиции за концом buffer.
- Попытка получить данные из неинициализированного или поврежденного instance `UsefulInputBuf`.

Попав в состояние ошибки, его можно очистить только вызовом UsefulInputBuf_Init().

Во многих случаях использования это можно вызвать только один раз после выполнения всех вызовов `UsefulInputBuf_GetXxxx`().  Это возможно, если перед проверкой состояния ошибки не требуется ссылка на возвращаемые данные.

В некоторых случаях UsefulInputBuf_GetUsefulBuf() или UsefulInputBuf_GetBytes() могут заменить это, поскольку они возвращают

**Форма вызова [`UsefulInputBuf_GetError`](../document.lm2#L14246):**

```lm2
document.binary\qcbor\UsefulInputBuf_GetError(input_pUInBuf)
```

<details>
<summary>Подробности из документации библиотеки</summary>

NULL, если было введено состояние ошибки. (Остальные не могут оставаться в стороне, поскольку не возвращают явно выраженное значение ошибки.)

</details>

**Реализация в заголовке:** [UsefulBuf.h:2544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2544) · [LMX adapter: document.lm2:14232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14232)

Источник: [UsefulBuf.h:1697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1697) · [LMX adapter: document.lm2:14232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14232) · [UsefulBuf.h:1726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1726) · [LMX adapter: document.lm2:14232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14232)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_1317c3095427c1ab"></a>
## `UsefulInputBuf_GetFloat`

Получите float из input buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] pointer на `UsefulInputBuf`. |

**Тип результата LMX:** `float`.

```c
static float UsefulInputBuf_GetFloat ( UsefulInputBuf * pUInBuf )
```

**Результат:** float.

См. UsefulInputBuf_GetByte(). Это работает так же, за исключением того, что возвращается float и используются четыре byte.

Входные byte интерпретируются в сетевом порядке (с обратным порядком byte).

**Форма вызова [`UsefulInputBuf_GetFloat`](../document.lm2#L14228):**

```lm2
document.binary\qcbor\UsefulInputBuf_GetFloat(input_pUInBuf)
```

**Реализация в заголовке:** [UsefulBuf.h:2527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2527) · [LMX adapter: document.lm2:14220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14220)

Источник: [UsefulBuf.h:1666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1666) · [LMX adapter: document.lm2:14220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14220) · [UsefulBuf.h:1678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1678) · [LMX adapter: document.lm2:14220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14220)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_eb0e3dc508d72e21"></a>
## `UsefulInputBuf_GetUint16`

Получите `uint16_t` из input buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] pointer на `UsefulInputBuf`. |

**Тип результата LMX:** `uint16_t`.

```c
static inline uint16_t UsefulInputBuf_GetUint16 ( UsefulInputBuf * pUInBuf )
```

**Результат:** `uint16_t.`

См. UsefulInputBuf_GetByte(). Это работает так же, за исключением того, что возвращается `uint16_t` и используются два byte.

Входные byte интерпретируются в сетевом порядке (с обратным порядком byte).

**Форма вызова [`UsefulInputBuf_GetUint16`](../document.lm2#L14284):**

```lm2
document.binary\qcbor\UsefulInputBuf_GetUint16(input_pUInBuf)
```

**Реализация в заголовке:** [UsefulBuf.h:2389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2389) · [LMX adapter: document.lm2:14276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14276)

Источник: [UsefulBuf.h:1620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1620) · [LMX adapter: document.lm2:14276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14276) · [UsefulBuf.h:1632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1632) · [LMX adapter: document.lm2:14276](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14276)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_d9ba3a0ce6356a5c"></a>
## `UsefulInputBuf_GetUint32`

Получите `uint32_t` из input buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] pointer на `UsefulInputBuf`. |

**Тип результата LMX:** `uint32_t`.

```c
static uint32_t UsefulInputBuf_GetUint32 ( UsefulInputBuf * pUInBuf )
```

**Результат:** `uint32_t.`

См. UsefulInputBuf_GetByte(). Это работает так же, за исключением того, что возвращается `uint32_t` и используются четыре byte.

Входные byte интерпретируются в сетевом порядке (с обратным порядком byte).

**Форма вызова [`UsefulInputBuf_GetUint32`](../document.lm2#L14296):**

```lm2
document.binary\qcbor\UsefulInputBuf_GetUint32(input_pUInBuf)
```

**Реализация в заголовке:** [UsefulBuf.h:2427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2427) · [LMX adapter: document.lm2:14288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14288)

Источник: [UsefulBuf.h:1635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1635) · [LMX adapter: document.lm2:14288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14288) · [UsefulBuf.h:1647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1647) · [LMX adapter: document.lm2:14288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14288)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_2df488b78cacc601"></a>
## `UsefulInputBuf_GetUint64`

Получите `uint64_t` из input buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] pointer на `UsefulInputBuf`. |

**Тип результата LMX:** `uint64_t`.

```c
static uint64_t UsefulInputBuf_GetUint64 ( UsefulInputBuf * pUInBuf )
```

**Результат:** uint64_t.

См. UsefulInputBuf_GetByte(). Это работает так же, за исключением того, что возвращает `uint64_t` и потребляется восемь byte.

Входные byte интерпретируются в сетевом порядке (с обратным порядком byte).

**Форма вызова [`UsefulInputBuf_GetUint64`](../document.lm2#L14308):**

```lm2
document.binary\qcbor\UsefulInputBuf_GetUint64(input_pUInBuf)
```

**Реализация в заголовке:** [UsefulBuf.h:2460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2460) · [LMX adapter: document.lm2:14300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14300)

Источник: [UsefulBuf.h:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1650) · [LMX adapter: document.lm2:14300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14300) · [UsefulBuf.h:1662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1662) · [LMX adapter: document.lm2:14300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14300)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_6e946bb768439007"></a>
## `UsefulInputBuf_GetUsefulBuf`

Получите `UsefulBuf` из input buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] pointer на `UsefulInputBuf`. |
| `uNum` | `size_t` | [in] Количество byte, которое нужно получить. |

**Тип результата LMX:** `UsefulBufC`.

```c
static inline UsefulBufC UsefulInputBuf_GetUsefulBuf ( UsefulInputBuf * pUInBuf , size_t uNum )
```

**Результат:** `UsefulBufC` с указанием PTR и длины потребляемых byte.

При этом используются byte `uNum` из input buffer и возвращается pointer и длина для них в виде `UsefulBufC`. Возвращаемая длина всегда будет равна `uNum.`. Курсор положения перемещается вперед на

**Форма вызова [`UsefulInputBuf_GetUsefulBuf`](../document.lm2#L13479):**

```lm2
document.binary\qcbor\UsefulInputBuf_GetUsefulBuf(input_pUInBuf input_uNum)
```

<details>
<summary>Подробности из документации библиотеки</summary>

uNum byte.

Если во input buffer нет byte `uNum`, будет возвращен @ref NULLUsefulBufC и будет введено состояние ошибки.

</details>

**Реализация в заголовке:** [UsefulBuf.h:2363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2363) · [LMX adapter: document.lm2:13468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13468)

Источник: [UsefulBuf.h:1579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1579) · [LMX adapter: document.lm2:13468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13468) · [UsefulBuf.h:1595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1595) · [LMX adapter: document.lm2:13468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13468)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_090b7ece90da8e86"></a>
## `UsefulInputBuf_Init`

Перед использованием инициализируйте structure `UsefulInputBuf`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] pointer на `UsefulInputBuf`. |
| `UB` | `UsefulBufC` | [in] Данные для анализа. |

```c
static inline void UsefulInputBuf_Init ( UsefulInputBuf * pUInBuf , UsefulBufC UB )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulInputBuf_Init`](../document.lm2#L13420):**

```lm2
document.binary\qcbor\UsefulInputBuf_Init(input_pUInBuf input_UB)
```

**Реализация в заголовке:** [UsefulBuf.h:2289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2289) · [LMX adapter: document.lm2:13413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13413)

Источник: [UsefulBuf.h:1477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1477) · [LMX adapter: document.lm2:13413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13413) · [UsefulBuf.h:1483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1483) · [LMX adapter: document.lm2:13413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13413)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_295e955ec2ea11c5"></a>
## `UsefulInputBuf_OffsetToPointer`

Преобразуйте offset в pointer с проверкой границ.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] pointer на `UsefulInputBuf`. |
| `uOffset` | `size_t` | [in] offset в `pUInBuf.` |

**Тип результата LMX:** `const: @`.

```c
static const void * UsefulInputBuf_OffsetToPointer ( UsefulInputBuf * pUInBuf , size_t uOffset )
```

**Результат:** `NULL`, если `uOffset` выходит за пределы диапазона, в противном случае pointer на buffer.

**Форма вызова [`UsefulInputBuf_OffsetToPointer`](../document.lm2#L13507):**

```lm2
document.binary\qcbor\UsefulInputBuf_OffsetToPointer(input_pUInBuf input_uOffset)
```

**Реализация в заголовке:** [UsefulBuf.h:2357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2357) · [LMX adapter: document.lm2:13498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13498)

Источник: [UsefulBuf.h:1549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1549) · [LMX adapter: document.lm2:13498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13498) · [UsefulBuf.h:1557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1557) · [LMX adapter: document.lm2:13498](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13498)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_f66f3cde0c13c06d"></a>
## `UsefulInputBuf_PointerToOffset`

Преобразуйте pointer в offset с проверкой границ.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] pointer на `UsefulInputBuf`. |
| `p` | `const: @` | [in] pointer для преобразования в offset. |

**Тип результата LMX:** `size_t`.

```c
static size_t UsefulInputBuf_PointerToOffset ( UsefulInputBuf * pUInBuf , const void * p )
```

**Результат:** SIZE_MAX, если `p` выходит за пределы диапазона, в противном случае offset byte.

**Форма вызова [`UsefulInputBuf_PointerToOffset`](../document.lm2#L13434):**

```lm2
document.binary\qcbor\UsefulInputBuf_PointerToOffset(input_pUInBuf input_p)
```

**Реализация в заголовке:** [UsefulBuf.h:2351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2351) · [LMX adapter: document.lm2:13425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13425)

Источник: [UsefulBuf.h:1538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1538) · [LMX adapter: document.lm2:13425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13425) · [UsefulBuf.h:1546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1546) · [LMX adapter: document.lm2:13425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13425)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_eaf8b62e34182793"></a>
## `UsefulInputBuf_RetrieveUndecodedInput`

Получите некодированный input buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] pointer на `UsefulInputBuf`. |

**Тип результата LMX:** `UsefulBufC`.

```c
static UsefulBufC UsefulInputBuf_RetrieveUndecodedInput ( UsefulInputBuf * pUInBuf )
```

**Результат:** Входные данные, переданные в функцию UsefulInputBuf_Init().

Простой удобный method, если будет полезно вернуть исходный ввод.

**Форма вызова [`UsefulInputBuf_RetrieveUndecodedInput`](../document.lm2#L14204):**

```lm2
document.binary\qcbor\UsefulInputBuf_RetrieveUndecodedInput(input_pUInBuf)
```

**Реализация в заголовке:** [UsefulBuf.h:2555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2555) · [LMX adapter: document.lm2:14196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14196)

Источник: [UsefulBuf.h:1767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1767) · [LMX adapter: document.lm2:14196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14196) · [UsefulBuf.h:1776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1776) · [LMX adapter: document.lm2:14196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14196)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_7c0917e9544d7865"></a>
## `UsefulInputBuf_Seek`

Устанавливает текущую позицию во input buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] pointer на `UsefulInputBuf`. |
| `uPos` | `size_t` | [in] Позиция для установки.  Если позиция выходит за пределы input buffer, происходит вход в состояние ошибки.  Поиск допустимой позиции в buffer не приведет к сбросу состояния ошибки. Только повторная инициализация позволит это сделать. |

```c
static void UsefulInputBuf_Seek ( UsefulInputBuf * pUInBuf , size_t uPos )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulInputBuf_Seek`](../document.lm2#L13520):**

```lm2
document.binary\qcbor\UsefulInputBuf_Seek(input_pUInBuf input_uPos)
```

**Реализация в заголовке:** [UsefulBuf.h:2309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2309) · [LMX adapter: document.lm2:13511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13511)

Источник: [UsefulBuf.h:1498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1498) · [LMX adapter: document.lm2:13511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13511) · [UsefulBuf.h:1510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1510) · [LMX adapter: document.lm2:13511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13511)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_95c7ba6872b8f74d"></a>
## `UsefulInputBuf_SetBufferLength`

Изменяет длину input buffer (используйте с осторожностью).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] pointer на `UsefulInputBuf`. |
| `uNewLen` | `size_t` | [in] Новая длина input buffer.  Это изменяет внутреннюю запомненную длину input buffer, установленную при вызове UsefulInputBuf_Init().  Новая длина, указанная здесь, всегда должна быть равна или меньше длины, указанной при вызове UsefulInputBuf_Init(). Увеличение размера позволяет `UsefulInputBuf` использовать input buffer.  Типичное использование — установить длину короче, чем при инициализации, чтобы ограничить синтаксический анализ. Если до этого была вызвана UsefulInputBuf_GetBufferLength(), то исходную длину можно восстановить другим вызовом this.  Это следует использовать с осторожностью. Это единственный |

```c
static void UsefulInputBuf_SetBufferLength ( UsefulInputBuf * pUInBuf , size_t uNewLen )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulInputBuf_SetBufferLength`](../document.lm2#L13464):**

```lm2
document.binary\qcbor\UsefulInputBuf_SetBufferLength(input_pUInBuf input_uNewLen)
```

<details>
<summary>Подробности из документации библиотеки</summary>

UsefulInputBuf method, который может нарушить безопасность анализа input buffer.

</details>

**Реализация в заголовке:** [UsefulBuf.h:2550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2550) · [LMX adapter: document.lm2:13452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13452)

Источник: [UsefulBuf.h:1742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1742) · [LMX adapter: document.lm2:13452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13452) · [UsefulBuf.h:1764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1764) · [LMX adapter: document.lm2:13452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13452)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_417b88f3c419c22d"></a>
## `UsefulInputBuf_Tell`

Возвращает текущую позицию во input buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUInBuf` | `@UsefulInputBuf` | [in] pointer на `UsefulInputBuf`. |

**Тип результата LMX:** `size_t`.

```c
static size_t UsefulInputBuf_Tell ( UsefulInputBuf * pUInBuf )
```

**Результат:** integer положение курсора.

Позиция, из которой будут возвращены следующие byte.

**Форма вызова [`UsefulInputBuf_Tell`](../document.lm2#L14272):**

```lm2
document.binary\qcbor\UsefulInputBuf_Tell(input_pUInBuf)
```

**Реализация в заголовке:** [UsefulBuf.h:2297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2297) · [LMX adapter: document.lm2:14250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14250)

Источник: [UsefulBuf.h:1486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1486) · [LMX adapter: document.lm2:14250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14250) · [UsefulBuf.h:1495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1495) · [LMX adapter: document.lm2:14250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14250)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_158568affc2b0550"></a>
## `UsefulOutBuf_Advance`

Продвинуть вывод суммы, предполагая, что она была записана вызывающим абонентом.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |
| `uAmount` | `size_t` | [in] Сумма аванса.  Это перемещает позицию в output buffer на `uAmount.`. Предполагается, что вызывающая сторона записала `uAmount` в pointer, полученный с помощью UsefulOutBuf_GetOutPlace().  Внимание: это обходит безопасность buffer, обеспечиваемую UsefulOutBuf! |

```c
void UsefulOutBuf_Advance ( UsefulOutBuf * pUOutBuf , size_t uAmount )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulOutBuf_Advance`](../document.lm2#L13721):**

```lm2
document.binary\qcbor\UsefulOutBuf_Advance(input_pUOutBuf input_uAmount)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function для увеличения длины данных. См. qcbor/UsefulBuf.h.

</details>

**Реализация C:** [UsefulBuf.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-329)

Источник: [UsefulBuf.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-326) · [UsefulBuf.h:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1343) · [LMX adapter: document.lm2:13712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13712) · [UsefulBuf.h:1358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1358) · [LMX adapter: document.lm2:13712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13712)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_3547bba9b6f8d936"></a>
## `UsefulOutBuf_AppendByte`

Добавить byte к `UsefulOutBuf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |
| `byte` | `uint8_t` | [in] byte для добавления.  Подробности смотрите в UsefulOutBuf_InsertByte(). То же самое происходит с точкой вставки в конце допустимых данных. |

```c
static inline void UsefulOutBuf_AppendByte ( UsefulOutBuf * pUOutBuf , uint8_t byte )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulOutBuf_AppendByte`](../document.lm2#L13838):**

```lm2
document.binary\qcbor\UsefulOutBuf_AppendByte(input_pUOutBuf input_byte)
```

**Реализация в заголовке:** [UsefulBuf.h:2199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2199) · [LMX adapter: document.lm2:13830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13830)

Источник: [UsefulBuf.h:1161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1161) · [LMX adapter: document.lm2:13830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13830) · [UsefulBuf.h:1170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1170) · [LMX adapter: document.lm2:13830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13830)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_628d1844a1850c99"></a>
## `UsefulOutBuf_AppendData`

Добавьте byte в `UsefulOutBuf`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |
| `pBytes` | `const: @` | [in] pointer на добавляемые byte. |
| `uLen` | `size_t` | [in] Длина добавляемого `pBytes`.  Подробности смотрите в UsefulOutBuf_InsertData(). То же самое происходит с точкой вставки в конце допустимых данных. |

```c
static inline void UsefulOutBuf_AppendData ( UsefulOutBuf * pUOutBuf , const void * pBytes , size_t uLen )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulOutBuf_AppendData`](../document.lm2#L13633):**

```lm2
document.binary\qcbor\UsefulOutBuf_AppendData(input_pUOutBuf input_pBytes input_uLen)
```

**Реализация в заголовке:** [UsefulBuf.h:2179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2179) · [LMX adapter: document.lm2:13623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13623)

Источник: [UsefulBuf.h:1136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1136) · [LMX adapter: document.lm2:13623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13623) · [UsefulBuf.h:1146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1146) · [LMX adapter: document.lm2:13623](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13623)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_43b50ed29bf0b49d"></a>
## `UsefulOutBuf_AppendDouble`

Добавьте `double` к `UsefulOutBuf`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |
| `d` | `double` | [in] `double` добавить.  Подробности смотрите в UsefulOutBuf_InsertDouble(). То же самое происходит с точкой вставки в конце допустимых данных.  double будет добавлен в сетевом byte order (с обратным byte order). |

```c
static inline void UsefulOutBuf_AppendDouble ( UsefulOutBuf * pUOutBuf , double d )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulOutBuf_AppendDouble`](../document.lm2#L13662):**

```lm2
document.binary\qcbor\UsefulOutBuf_AppendDouble(input_pUOutBuf input_d)
```

**Реализация в заголовке:** [UsefulBuf.h:2234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2234) · [LMX adapter: document.lm2:13654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13654)

Источник: [UsefulBuf.h:1235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1235) · [LMX adapter: document.lm2:13654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13654) · [UsefulBuf.h:1246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1246) · [LMX adapter: document.lm2:13654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13654)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_92ff907c5b7ee3e9"></a>
## `UsefulOutBuf_AppendFloat`

Добавьте `float` к `UsefulOutBuf`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |
| `f` | `float` | [in] `float` добавить.  Подробности смотрите в UsefulOutBuf_InsertFloat(). То же самое происходит с точкой вставки в конце допустимых данных.  float будет добавлен в сетевом byte order (с обратным byte order). |

```c
static inline void UsefulOutBuf_AppendFloat ( UsefulOutBuf * pUOutBuf , float f )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulOutBuf_AppendFloat`](../document.lm2#L13691):**

```lm2
document.binary\qcbor\UsefulOutBuf_AppendFloat(input_pUOutBuf input_f)
```

**Реализация в заголовке:** [UsefulBuf.h:2227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2227) · [LMX adapter: document.lm2:13683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13683)

Источник: [UsefulBuf.h:1220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1220) · [LMX adapter: document.lm2:13683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13683) · [UsefulBuf.h:1231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1231) · [LMX adapter: document.lm2:13683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13683)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_135389ac075ec40d"></a>
## `UsefulOutBuf_AppendString`

Добавьте string, завершающуюся NULL, к `UsefulOutBuf`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |
| `szString` | `const: @char` | [in] NULL- завершающая string для добавления. |

```c
static inline void UsefulOutBuf_AppendString ( UsefulOutBuf * pUOutBuf , const char * szString )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulOutBuf_AppendString`](../document.lm2#L13588):**

```lm2
document.binary\qcbor\UsefulOutBuf_AppendString(input_pUOutBuf input_szString)
```

**Реализация в заголовке:** [UsefulBuf.h:2188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2188) · [LMX adapter: document.lm2:13581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13581)

Источник: [UsefulBuf.h:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1151) · [LMX adapter: document.lm2:13581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13581) · [UsefulBuf.h:1157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1157) · [LMX adapter: document.lm2:13581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13581)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_020a5200f25c469d"></a>
## `UsefulOutBuf_AppendUint16`

Добавьте integer к `UsefulOutBuf`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |
| `uInteger16` | `uint16_t` | [in] integer для добавления.  Подробности смотрите в UsefulOutBuf_InsertUint16(). То же самое происходит с точкой вставки в конце допустимых данных.  integer будет добавлено в сетевом byte order (с обратным byte order). |

```c
static inline void UsefulOutBuf_AppendUint16 ( UsefulOutBuf * pUOutBuf , uint16_t uInteger16 )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulOutBuf_AppendUint16`](../document.lm2#L13749):**

```lm2
document.binary\qcbor\UsefulOutBuf_AppendUint16(input_pUOutBuf input_uInteger16)
```

**Реализация в заголовке:** [UsefulBuf.h:2206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2206) · [LMX adapter: document.lm2:13740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13740)

Источник: [UsefulBuf.h:1174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1174) · [LMX adapter: document.lm2:13740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13740) · [UsefulBuf.h:1185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1185) · [LMX adapter: document.lm2:13740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13740)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_a5e96707dee58d99"></a>
## `UsefulOutBuf_AppendUint32`

Добавьте integer к `UsefulOutBuf`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |
| `uInteger32` | `uint32_t` | [in] integer для добавления.  Подробности смотрите в UsefulOutBuf_InsertUint32(). То же самое происходит с точкой вставки в конце допустимых данных.  integer будет добавлено в сетевом byte order (с обратным byte order). |

```c
static inline void UsefulOutBuf_AppendUint32 ( UsefulOutBuf * pUOutBuf , uint32_t uInteger32 )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulOutBuf_AppendUint32`](../document.lm2#L13779):**

```lm2
document.binary\qcbor\UsefulOutBuf_AppendUint32(input_pUOutBuf input_uInteger32)
```

**Реализация в заголовке:** [UsefulBuf.h:2212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2212) · [LMX adapter: document.lm2:13770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13770)

Источник: [UsefulBuf.h:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1189) · [LMX adapter: document.lm2:13770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13770) · [UsefulBuf.h:1200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1200) · [LMX adapter: document.lm2:13770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13770)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_43f3c6950eea39d3"></a>
## `UsefulOutBuf_AppendUint64`

Добавьте integer к `UsefulOutBuf`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |
| `uInteger64` | `uint64_t` | [in] integer для добавления.  Подробности смотрите в UsefulOutBuf_InsertUint64(). То же самое происходит с точкой вставки в конце допустимых данных.  integer будет добавлено в сетевом byte order (с обратным byte order). |

```c
static inline void UsefulOutBuf_AppendUint64 ( UsefulOutBuf * pUOutBuf , uint64_t uInteger64 )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulOutBuf_AppendUint64`](../document.lm2#L13809):**

```lm2
document.binary\qcbor\UsefulOutBuf_AppendUint64(input_pUOutBuf input_uInteger64)
```

**Реализация в заголовке:** [UsefulBuf.h:2219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2219) · [LMX adapter: document.lm2:13800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13800)

Источник: [UsefulBuf.h:1204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1204) · [LMX adapter: document.lm2:13800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13800) · [UsefulBuf.h:1215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1215) · [LMX adapter: document.lm2:13800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13800)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_878181554c338cce"></a>
## `UsefulOutBuf_AppendUsefulBuf`

Добавьте `UsefulBuf` в `UsefulOutBuf`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |
| `NewData` | `UsefulBufC` | [in] `UsefulBuf` с добавляемыми byte.  Подробности смотрите в UsefulOutBuf_InsertUsefulBuf(). То же самое происходит с точкой вставки в конце допустимых данных. |

```c
static inline void UsefulOutBuf_AppendUsefulBuf ( UsefulOutBuf * pUOutBuf , UsefulBufC NewData )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulOutBuf_AppendUsefulBuf`](../document.lm2#L13562):**

```lm2
document.binary\qcbor\UsefulOutBuf_AppendUsefulBuf(input_pUOutBuf input_NewData)
```

**Реализация в заголовке:** [UsefulBuf.h:2171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2171) · [LMX adapter: document.lm2:13554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13554)

Источник: [UsefulBuf.h:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1123) · [LMX adapter: document.lm2:13554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13554) · [UsefulBuf.h:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1132) · [LMX adapter: document.lm2:13554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13554)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_d9044b9d41ffac7d"></a>
## `UsefulOutBuf_AtStart`

Возвращает, были ли добавлены какие-либо данные в `UsefulOutBuf`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |

**Тип результата LMX:** `int`.

```c
static inline int UsefulOutBuf_AtStart ( UsefulOutBuf * pUOutBuf )
```

**Результат:** 1, если выходное положение находится в начале, 0, если нет.

**Форма вызова [`UsefulOutBuf_AtStart`](../document.lm2#L14372):**

```lm2
document.binary\qcbor\UsefulOutBuf_AtStart(input_pUOutBuf)
```

**Реализация в заголовке:** [UsefulBuf.h:1991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1991) · [LMX adapter: document.lm2:14365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14365)

Источник: [UsefulBuf.h:942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-942) · [LMX adapter: document.lm2:14365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14365) · [UsefulBuf.h:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-949) · [LMX adapter: document.lm2:14365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14365)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_d9d6ac398d215cb9"></a>
## `UsefulOutBuf_CopyOut`

Копирует действительные данные в предоставленный buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |
| `Dest` | `UsefulBuf` | [out] buffer назначения, в который выполняется копирование. |

**Тип результата LMX:** `UsefulBufC`.

```c
UsefulBufC UsefulOutBuf_CopyOut ( UsefulOutBuf * pUOutBuf , UsefulBuf Dest )
```

**Результат:** pointer и длина скопированных данных или `NULLUsefulBufC`, если они не помещаются в buffer `Dest` или было введено состояние ошибки.

Это то же самое, что и UsefulOutBuf_OutUBuf(), за исключением того, что данные копируются в `Dest.`.

**Форма вызова [`UsefulOutBuf_CopyOut`](../document.lm2#L13535):**

```lm2
document.binary\qcbor\UsefulOutBuf_CopyOut(input_pUOutBuf input_Dest)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function — см. UsefulBuf.h.

Скопируйте данные, накопленные в output buffer.

</details>

**Реализация C:** [UsefulBuf.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-407)

Источник: [UsefulBuf.c:402](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-402) · [UsefulBuf.h:1379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1379) · [LMX adapter: document.lm2:13525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13525) · [UsefulBuf.h:1392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1392) · [LMX adapter: document.lm2:13525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13525)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_3013db0c49bfb591"></a>
## `UsefulOutBuf_GetEndPosition`

Возвращает позицию конца данных в `UsefulOutBuf`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |

**Тип результата LMX:** `size_t`.

```c
static inline size_t UsefulOutBuf_GetEndPosition ( UsefulOutBuf * pUOutBuf )
```

**Результат:** положение конца данных.

На только что инициализированном `UsefulOutBuf` без добавления данных это вернет 0. После добавления byte 10 он вернет 10 и так далее.

Как правило, в большинстве случаев использования @ref UsefulOutBuf нет необходимости вызывать этот метод.

**Форма вызова [`UsefulOutBuf_GetEndPosition`](../document.lm2#L14404):**

```lm2
document.binary\qcbor\UsefulOutBuf_GetEndPosition(input_pUOutBuf)
```

**Реализация в заголовке:** [UsefulBuf.h:1985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1985) · [LMX adapter: document.lm2:14395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14395)

Источник: [UsefulBuf.h:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-925) · [LMX adapter: document.lm2:14395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14395) · [UsefulBuf.h:939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-939) · [LMX adapter: document.lm2:14395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14395)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_3e8da9021385465d"></a>
## `UsefulOutBuf_GetError`

Возвращает текущий статус ошибки.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |

**Тип результата LMX:** `int`.

```c
static inline int UsefulOutBuf_GetError ( UsefulOutBuf * pUOutBuf )
```

**Результат:** 0, если все ошибки OK, 1 on.

Это возвращает статус ошибки с момента вызова UsefulOutBuf_Reset() или UsefulOutBuf_Init().  Как только `UsefulOutBuf` перейдет в состояние ошибки, оно останется до тех пор, пока не будет вызвана одна из этих function.

Возможные состояния ошибки:
- byte, которые нужно вставить, не поместятся
- точка вставки находится за пределами buffer или прошлые допустимые данные
- текущая позиция находится за пределами buffer (вероятно, повреждена или не инициализирована)
- обнаружить повреждение/неинициализацию по неверному магическому номеру

**Форма вызова [`UsefulOutBuf_GetError`](../document.lm2#L14383):**

```lm2
document.binary\qcbor\UsefulOutBuf_GetError(input_pUOutBuf)
```

**Реализация в заголовке:** [UsefulBuf.h:2242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2242) · [LMX adapter: document.lm2:14365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14365)

Источник: [UsefulBuf.h:1251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1251) · [LMX adapter: document.lm2:14365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14365) · [UsefulBuf.h:1269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1269) · [LMX adapter: document.lm2:14365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14365)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_10d674f84e16eeaa"></a>
## `UsefulOutBuf_GetOutPlace`

Возвращает pointer и длину output buffer, который еще не используется.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |

**Тип результата LMX:** `UsefulBuf`.

```c
static inline UsefulBuf UsefulOutBuf_GetOutPlace ( UsefulOutBuf * pUOutBuf )
```

**Результат:** pointer и длина output buffer не используются.

Это escape-последовательность, позволяющая вызывающей стороне писать непосредственно в output buffer без каких-либо проверок. Это не меняет output buffer или состояние. Он просто возвращает pointer и длину оставшихся byte.

Это полезно, чтобы избежать добавления всех byte в непрерывный buffer. Его использование позволяет сэкономить memory. Хорошим примером является реализация шифрования COSE, где выходные данные симметричного шифра могут поступать непосредственно в output buffer, а не в промежуточный buffer.

См. UsefulOutBuf_Advance(), который используется, чтобы сообщить UsefulOutBuf, сколько было записано.

Внимание: это обходит безопасность buffer, обеспечиваемую UsefulOutBuf!

**Форма вызова [`UsefulOutBuf_GetOutPlace`](../document.lm2#L14342):**

```lm2
document.binary\qcbor\UsefulOutBuf_GetOutPlace(input_pUOutBuf)
```

**Реализация в заголовке:** [UsefulBuf.h:2266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2266) · [LMX adapter: document.lm2:14329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14329)

Источник: [UsefulBuf.h:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1314) · [LMX adapter: document.lm2:14329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14329) · [UsefulBuf.h:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1340) · [LMX adapter: document.lm2:14329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14329)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_06369861423ea7f4"></a>
## `UsefulOutBuf_Init`

Инициализируйте и предоставьте фактический output buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [out] `UsefulOutBuf` для инициализации. |
| `Storage` | `UsefulBuf` | [in] buffer для вывода.  Это инициализирует `UsefulOutBuf` с storage, устанавливает текущую позицию в начало buffer и очищает состояние ошибки.  См. `SizeCalculateUsefulBuf` для получения инструкций о том, как инициализировать `UsefulOutBuf` для расчета размера, который будет выводиться без фактического вывода.  Это необходимо вызвать до использования `UsefulOutBuf`. |

```c
void UsefulOutBuf_Init ( UsefulOutBuf * pUOutBuf , UsefulBuf Storage )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulOutBuf_Init`](../document.lm2#L13549):**

```lm2
document.binary\qcbor\UsefulOutBuf_Init(input_pUOutBuf input_Storage)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function — см. UsefulBuf.h.

Рецензенты кода: этот FUNCTION делает POINTER MATH

</details>

**Реализация C:** [UsefulBuf.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-162)

Источник: [UsefulBuf.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-157) · [UsefulBuf.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-879) · [LMX adapter: document.lm2:13539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13539) · [UsefulBuf.h:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-895) · [LMX adapter: document.lm2:13539](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13539)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_f169a66743292d86"></a>
## `UsefulOutBuf_InsertByte`

Вставьте byte в `UsefulOutBuf`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на UsefulOutBuf. |
| `byte` | `uint8_t` | [in] byte для вставки. |
| `uPos` | `size_t` | [in] index в output buffer, в который необходимо вставить.  Подробности смотрите в UsefulOutBuf_InsertUsefulBuf(). Это то же самое, с той разницей, что необходимо вставить один byte. |

```c
static inline void UsefulOutBuf_InsertByte ( UsefulOutBuf * pUOutBuf , uint8_t byte , size_t uPos )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulOutBuf_InsertByte`](../document.lm2#L13853):**

```lm2
document.binary\qcbor\UsefulOutBuf_InsertByte(input_pUOutBuf input_byte input_uPos)
```

**Реализация в заголовке:** [UsefulBuf.h:2019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2019) · [LMX adapter: document.lm2:13843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13843)

Источник: [UsefulBuf.h:1021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1021) · [LMX adapter: document.lm2:13843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13843) · [UsefulBuf.h:1031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1031) · [LMX adapter: document.lm2:13843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13843)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_aac6a6d14cfea7cc"></a>
## `UsefulOutBuf_InsertData`

Вставьте buffer данных в `UsefulOutBuf`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |
| `pBytes` | `const: @` | [in] pointer на byte для вставки. |
| `uLen` | `size_t` | [in] Длина вставляемых byte |
| `uPos` | `size_t` | [in] index в output buffer, в который нужно вставить  Подробности смотрите в UsefulOutBuf_InsertUsefulBuf(). Это то же самое, с той разницей, что передается pointer и длина, а не |

```c
static inline void UsefulOutBuf_InsertData ( UsefulOutBuf * pUOutBuf , const void * pBytes , size_t uLen , size_t uPos )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulOutBuf_InsertData`](../document.lm2#L13649):**

```lm2
document.binary\qcbor\UsefulOutBuf_InsertData(input_pUOutBuf input_pBytes input_uLen input_uPos)
```

<details>
<summary>Подробности из документации библиотеки</summary>

UsefulBufC.

</details>

**Реализация в заголовке:** [UsefulBuf.h:1997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1997) · [LMX adapter: document.lm2:13638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13638)

Источник: [UsefulBuf.h:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-991) · [LMX adapter: document.lm2:13638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13638) · [UsefulBuf.h:1003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1003) · [LMX adapter: document.lm2:13638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13638)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_a9bb2aaad58365c0"></a>
## `UsefulOutBuf_InsertDouble`

Вставьте `double` в `UsefulOutBuf`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |
| `d` | `double` | [in] `double`  , чтобы вставить. |
| `uPos` | `size_t` | [in] index в output buffer, в который необходимо вставить.  Подробности смотрите в UsefulOutBuf_InsertUsefulBuf(). Это то же самое, с той лишь разницей, что необходимо вставить `double`.  `double` будет вставлен в сетевом byte order (с обратным byte order). |

```c
static inline void UsefulOutBuf_InsertDouble ( UsefulOutBuf * pUOutBuf , double d , size_t uPos )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulOutBuf_InsertDouble`](../document.lm2#L13678):**

```lm2
document.binary\qcbor\UsefulOutBuf_InsertDouble(input_pUOutBuf input_d input_uPos)
```

**Реализация в заголовке:** [UsefulBuf.h:2162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2162) · [LMX adapter: document.lm2:13667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13667)

Источник: [UsefulBuf.h:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1105) · [LMX adapter: document.lm2:13667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13667) · [UsefulBuf.h:1117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1117) · [LMX adapter: document.lm2:13667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13667)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_6c88abef91a03ab9"></a>
## `UsefulOutBuf_InsertFloat`

Вставьте `float` в `UsefulOutBuf`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |
| `f` | `float` | [in] `float` , чтобы вставить. |
| `uPos` | `size_t` | [in] index в output buffer, в который необходимо вставить.  Подробности смотрите в UsefulOutBuf_InsertUsefulBuf(). Это то же самое, с той разницей, что необходимо вставить `float`.  `float` будет вставлен в сетевом byte order (с обратным byte order). |

```c
static inline void UsefulOutBuf_InsertFloat ( UsefulOutBuf * pUOutBuf , float f , size_t uPos )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulOutBuf_InsertFloat`](../document.lm2#L13707):**

```lm2
document.binary\qcbor\UsefulOutBuf_InsertFloat(input_pUOutBuf input_f input_uPos)
```

**Реализация в заголовке:** [UsefulBuf.h:2154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2154) · [LMX adapter: document.lm2:13696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13696)

Источник: [UsefulBuf.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1088) · [LMX adapter: document.lm2:13696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13696) · [UsefulBuf.h:1100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1100) · [LMX adapter: document.lm2:13696](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13696)

[По теме: Как floating-point, decimal и fixed-point ограничивают точность](../../../../html/read.html?doc=html/reading/floating-point.ru.md&lang=ru)


<a id="method-capi_2aaf62a764bd359c"></a>
## `UsefulOutBuf_InsertString`

Вставьте string, завершающуюся NULL, в UsefulOutBuf.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |
| `szString` | `const: @char` | [in] NULL- Завершающая string для вставки. |
| `uPos` | `size_t` | [in] index в output buffer, в который необходимо вставить. |

```c
static inline void UsefulOutBuf_InsertString ( UsefulOutBuf * pUOutBuf , const char * szString , size_t uPos )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulOutBuf_InsertString`](../document.lm2#L13602):**

```lm2
document.binary\qcbor\UsefulOutBuf_InsertString(input_pUOutBuf input_szString input_uPos)
```

**Реализация в заголовке:** [UsefulBuf.h:2007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2007) · [LMX adapter: document.lm2:13593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13593)

Источник: [UsefulBuf.h:1009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1009) · [LMX adapter: document.lm2:13593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13593) · [UsefulBuf.h:1016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1016) · [LMX adapter: document.lm2:13593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13593)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_623b83dc39a1f833"></a>
## `UsefulOutBuf_InsertUint16`

Вставьте битовое integer 16 в `UsefulOutBuf`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |
| `uInteger16` | `uint16_t` | [in] integer для вставки. |
| `uPos` | `size_t` | [in] index в output buffer, в который необходимо вставить.  Подробности смотрите в UsefulOutBuf_InsertUsefulBuf(). Это то же самое, с той разницей, что необходимо вставить двухбайтовое integer.  integer будет вставлено в сетевом byte order (с обратным byte order). |

```c
static inline void UsefulOutBuf_InsertUint16 ( UsefulOutBuf * pUOutBuf , uint16_t uInteger16 , size_t uPos )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulOutBuf_InsertUint16`](../document.lm2#L13765):**

```lm2
document.binary\qcbor\UsefulOutBuf_InsertUint16(input_pUOutBuf input_uInteger16 input_uPos)
```

**Реализация в заголовке:** [UsefulBuf.h:2027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2027) · [LMX adapter: document.lm2:13754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13754)

Источник: [UsefulBuf.h:1036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1036) · [LMX adapter: document.lm2:13754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13754) · [UsefulBuf.h:1048](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1048) · [LMX adapter: document.lm2:13754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13754)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_b33894a3c4c3c0b3"></a>
## `UsefulOutBuf_InsertUint32`

Вставьте битовое integer 32 в `UsefulOutBuf`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |
| `uInteger32` | `uint32_t` | [in] integer для вставки. |
| `uPos` | `size_t` | [in] index в output buffer, в который необходимо вставить.  Подробности смотрите в UsefulOutBuf_InsertUsefulBuf(). Это то же самое, с той разницей, что необходимо вставить четырехбайтовое integer.  integer будет вставлено в сетевом byte order (с обратным byte order). |

```c
static inline void UsefulOutBuf_InsertUint32 ( UsefulOutBuf * pUOutBuf , uint32_t uInteger32 , size_t uPos )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulOutBuf_InsertUint32`](../document.lm2#L13795):**

```lm2
document.binary\qcbor\UsefulOutBuf_InsertUint32(input_pUOutBuf input_uInteger32 input_uPos)
```

**Реализация в заголовке:** [UsefulBuf.h:2059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2059) · [LMX adapter: document.lm2:13784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13784)

Источник: [UsefulBuf.h:1053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1053) · [LMX adapter: document.lm2:13784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13784) · [UsefulBuf.h:1065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1065) · [LMX adapter: document.lm2:13784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13784)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_931f2cbf7894f92a"></a>
## `UsefulOutBuf_InsertUint64`

Вставьте битовое integer 64 в `UsefulOutBuf`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |
| `uInteger64` | `uint64_t` | [in] integer для вставки. |
| `uPos` | `size_t` | [in] index в output buffer, в который необходимо вставить.  Подробности смотрите в UsefulOutBuf_InsertUsefulBuf(). Это то же самое, с той разницей, что необходимо вставить восьмибайтовое integer.  integer будет вставлено в сетевом byte order (с обратным byte order). |

```c
static inline void UsefulOutBuf_InsertUint64 ( UsefulOutBuf * pUOutBuf , uint64_t uInteger64 , size_t uPos )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulOutBuf_InsertUint64`](../document.lm2#L13825):**

```lm2
document.binary\qcbor\UsefulOutBuf_InsertUint64(input_pUOutBuf input_uInteger64 input_uPos)
```

**Реализация в заголовке:** [UsefulBuf.h:2093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2093) · [LMX adapter: document.lm2:13814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13814)

Источник: [UsefulBuf.h:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1070) · [LMX adapter: document.lm2:13814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13814) · [UsefulBuf.h:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1082) · [LMX adapter: document.lm2:13814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13814)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_a6ae11544afc013f"></a>
## `UsefulOutBuf_InsertUsefulBuf`

Вставляет byte в `UsefulOutBuf`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |
| `NewData` | `UsefulBufC` | [in] byte для вставки. |
| `uPos` | `size_t` | [in] index в output buffer, в который необходимо вставить. |

```c
void UsefulOutBuf_InsertUsefulBuf ( UsefulOutBuf * pUOutBuf , UsefulBufC NewData , size_t uPos )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulOutBuf_InsertUsefulBuf`](../document.lm2#L13576):**

```lm2
document.binary\qcbor\UsefulOutBuf_InsertUsefulBuf(input_pUOutBuf input_NewData input_uPos)
```

<details>
<summary>Подробности из документации библиотеки</summary>

NewData — это pointer и длина byte, добавляемых в output buffer. В output buffer должно быть место для всех `NewData`, иначе произойдет ошибка.

Точка вставки должна находиться между 0 и текущими действительными данными. В противном случае произойдет ошибка. Добавление данных в output buffer достигается путем вставки в конец допустимых данных. Это можно получить, вызвав UsefulOutBuf_GetEndPosition().

При выполнении вставки byte между точкой вставки
и конец данных, ранее добавленных в output buffer, сдвигаются вправо, чтобы освободить место для новых данных.

Перекрывающиеся buffer OK. `NewData`  могут указывать на данные в output buffer.

NewData.len может быть 0, и в этом случае ничего не будет вставлено.

В случае возникновения ошибки состояние ошибки устанавливается в @ref UsefulOutBuf. Никакая ошибка не возвращается.  Все последующие попытки добавить данные ничего не дадут.

Предполагаемое использование заключается в том, что все добавления выполняются без проверки на наличие ошибок. Ошибка будет учтена, когда UsefulOutBuf_OutUBuf() вернет `NullUsefulBufC.`
UsefulOutBuf_GetError() , также можно вызвать для проверки наличия ошибки.

Открытая function — см. UsefulBuf.h.

Ядро UsefulOutBuf — помещает в buffer несколько byte, не списывая его конец.

Рецензенты кода: эта FUNCTION выполняет POINTER MATH

Эта function вставляет исходный buffer NewData в целевой buffer me->UB.ptr.

Пункт назначения представлен как:
me->UB.ptr -- начало buffer
me->UB.len -- размер buffer UB.ptr me->data_len -- длина значений данных в UB

Источник - данные:
NewData.ptr — начало исходного buffer NewData.len — длина исходного buffer

Точка вставки:
uInsertionPos.

Шаги:

0. Проверка на наличие повреждений в UsefulOutBuf

1. Выясните, подойдут ли новые данные или нет.

2. Находится ли позиция вставки в диапазоне допустимых данных?

3. Если точка вставки не в конце, переместите данные справа от
точка вставки справа

4. Поместите новые данные в позицию вставки.

</details>

**Реализация C:** [UsefulBuf.c:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-224)

Источник: [UsefulBuf.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-187) · [UsefulBuf.h:952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-952) · [LMX adapter: document.lm2:13567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13567) · [UsefulBuf.h:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-986) · [LMX adapter: document.lm2:13567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13567)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_18ecc524cbac5131"></a>
## `UsefulOutBuf_IsBufferNULL`

Возвращает 1, если buffer, переданный в UsefulOutBuf_Init(), был `NULL.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf` |

**Тип результата LMX:** `int`.

```c
static inline int UsefulOutBuf_IsBufferNULL ( UsefulOutBuf * pUOutBuf )
```

**Результат:** 1, если buffer, переданный UsefulOutBuf_Init(), был `NULL.`

Передача output buffer `NULL` функции UsefulOutBuf_Init() используется при простом вычислении длины закодированных данных.

**Форма вызова [`UsefulOutBuf_IsBufferNULL`](../document.lm2#L14391):**

```lm2
document.binary\qcbor\UsefulOutBuf_IsBufferNULL(input_pUOutBuf)
```

**Реализация в заголовке:** [UsefulBuf.h:2260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2260) · [LMX adapter: document.lm2:14365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14365)

Источник: [UsefulBuf.h:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1301) · [LMX adapter: document.lm2:14365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14365) · [UsefulBuf.h:1311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1311) · [LMX adapter: document.lm2:14365](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14365)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_810db30a2202313c"></a>
## `UsefulOutBuf_OutUBuf`

Возвращает результирующие действительные данные в UsefulOutBuf.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |

**Тип результата LMX:** `UsefulBufC`.

```c
UsefulBufC UsefulOutBuf_OutUBuf ( UsefulOutBuf * pUOutBuf )
```

**Результат:** Действительные данные в `UsefulOutBuf` или

**Форма вызова [`UsefulOutBuf_OutUBuf`](../document.lm2#L14361):**

```lm2
document.binary\qcbor\UsefulOutBuf_OutUBuf(input_pUOutBuf)
```

<details>
<summary>Подробности из документации библиотеки</summary>

NULLUsefulBufC, если при добавлении данных произошла ошибка.

storage возвращаемых данных является parameter `Storage`, передаваемый в UsefulOutBuf_Init(). См. также UsefulOutBuf_CopyOut().

Это можно вызывать в любое время и много раз, чтобы получить промежуточные результаты. Он не меняет данные и не сбрасывает текущую позицию, поэтому можно добавить дополнительные данные.

Открытая function — см. UsefulBuf.h.

</details>

**Реализация C:** [UsefulBuf.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-387)

Источник: [UsefulBuf.c:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-384) · [UsefulBuf.h:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1361) · [LMX adapter: document.lm2:14354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14354) · [UsefulBuf.h:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1376) · [LMX adapter: document.lm2:14354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14354)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_cd1f87281ac2aeb8"></a>
## `UsefulOutBuf_Reset`

Сбросьте `UsefulOutBuf` для повторного использования.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`  Это устанавливает нулевой объем данных в output buffer и очищает состояние ошибки.  output buffer остается того же размера и размера, что и при вызове UsefulOutBuf_Init().  Это не обнуляет данные, а просто сбрасывает до 0 byte действительных данных. |

```c
static inline void UsefulOutBuf_Reset ( UsefulOutBuf * pUOutBuf )
```

**Нативный результат:** `void`.

**Форма вызова [`UsefulOutBuf_Reset`](../document.lm2#L14423):**

```lm2
document.binary\qcbor\UsefulOutBuf_Reset(input_pUOutBuf)
```

**Реализация в заголовке:** [UsefulBuf.h:1978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1978) · [LMX adapter: document.lm2:14416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14416)

Источник: [UsefulBuf.h:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-909) · [LMX adapter: document.lm2:14416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14416) · [UsefulBuf.h:922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-922) · [LMX adapter: document.lm2:14416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14416)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_7a331a9f0c70b06c"></a>
## `UsefulOutBuf_RetrieveOutputStorage`

Получите buffer хранения, переданный в UsefulOutBuf_Init().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] context кодирования. |

**Тип результата LMX:** `UsefulBuf`.

```c
static UsefulBuf UsefulOutBuf_RetrieveOutputStorage ( UsefulOutBuf * pUOutBuf )
```

**Результат:** buffer хранения вывода передается в UsefulOutBuf_Init().

Это не дает никакой информации о том, сколько было закодировано или о состоянии ошибки. Он просто возвращает точный `UsefulOutBuf`, указанный в UsefulOutBuf_Init().

**Форма вызова [`UsefulOutBuf_RetrieveOutputStorage`](../document.lm2#L14350):**

```lm2
document.binary\qcbor\UsefulOutBuf_RetrieveOutputStorage(input_pUOutBuf)
```

**Реализация в заголовке:** [UsefulBuf.h:2281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2281) · [LMX adapter: document.lm2:14329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14329)

Источник: [UsefulBuf.h:1411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1411) · [LMX adapter: document.lm2:14329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14329) · [UsefulBuf.h:1422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1422) · [LMX adapter: document.lm2:14329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14329)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_6c47d7af4008f724"></a>
## `UsefulOutBuf_RoomLeft`

Возвращает количество неиспользованных byte, использованных в output buffer.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |

**Тип результата LMX:** `size_t`.

```c
static inline size_t UsefulOutBuf_RoomLeft ( UsefulOutBuf * pUOutBuf )
```

**Результат:** Количество неиспользуемых byte или ноль.

Из-за стратегии обработки ошибок и проверок в UsefulOutBuf_InsertUsefulBuf() обычно в этом нет необходимости.

**Форма вызова [`UsefulOutBuf_RoomLeft`](../document.lm2#L14412):**

```lm2
document.binary\qcbor\UsefulOutBuf_RoomLeft(input_pUOutBuf)
```

**Реализация в заголовке:** [UsefulBuf.h:2248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2248) · [LMX adapter: document.lm2:14395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14395)

Источник: [UsefulBuf.h:1272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1272) · [LMX adapter: document.lm2:14395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14395) · [UsefulBuf.h:1283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1283) · [LMX adapter: document.lm2:14395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-14395)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_51f10a6b22e2793d"></a>
## `UsefulOutBuf_SubString`

Возвращает подстроку выходных данных.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf`. |
| `uStart` | `const: size_t` | [in] offset начала подстроки. |
| `uLen` | `const: size_t` | [in] Длина подстроки.  Это то же самое, что UsefulOutBuf_OutUBuf(), но возвращает подстроку. `NULLUsefulBufC` возвращается, если запрошенная подстрока выходит за пределы выходных byte или находится в состоянии ошибки. |

**Тип результата LMX:** `UsefulBufC`.

```c
UsefulBufC UsefulOutBuf_SubString ( UsefulOutBuf * pUOutBuf , const size_t uStart , const size_t uLen )
```

**Нативный результат:** `UsefulBufC`.

**Форма вызова [`UsefulOutBuf_SubString`](../document.lm2#L13618):**

```lm2
document.binary\qcbor\UsefulOutBuf_SubString(input_pUOutBuf input_uStart input_uLen)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Открытая function — см. UsefulBuf.h.

Рецензенты кода: этот FUNCTION делает POINTER MATH

</details>

**Реализация C:** [UsefulBuf.c:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-422)

Источник: [UsefulBuf.c:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2FUsefulBuf.c&lang=ru#line-417) · [UsefulBuf.h:1395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1395) · [LMX adapter: document.lm2:13607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13607) · [UsefulBuf.h:1406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1406) · [LMX adapter: document.lm2:13607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13607)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)


<a id="method-capi_03a3139762255a69"></a>
## `UsefulOutBuf_WillItFit`

Возвращает 1, если некоторое количество byte помещается в `UsefulOutBuf`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pUOutBuf` | `@UsefulOutBuf` | [in] pointer на `UsefulOutBuf` |
| `uLen` | `size_t` | [in] Количество byte, которые необходимо проверить. |

**Тип результата LMX:** `int`.

```c
static inline int UsefulOutBuf_WillItFit ( UsefulOutBuf * pUOutBuf , size_t uLen )
```

**Результат:** 1, если byte `uLen` подходят, 0 — если нет.

Из-за стратегии обработки ошибок и проверок в UsefulOutBuf_InsertUsefulBuf() обычно в этом нет необходимости.

**Форма вызова [`UsefulOutBuf_WillItFit`](../document.lm2#L13735):**

```lm2
document.binary\qcbor\UsefulOutBuf_WillItFit(input_pUOutBuf input_uLen)
```

**Реализация в заголовке:** [UsefulBuf.h:2254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-2254) · [LMX adapter: document.lm2:13725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13725)

Источник: [UsefulBuf.h:1286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1286) · [LMX adapter: document.lm2:13725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13725) · [UsefulBuf.h:1298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2FUsefulBuf.h&lang=ru#line-1298) · [LMX adapter: document.lm2:13725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-13725)

[По теме: Как serialization упаковывает записи в binary messages](../../../../html/read.html?doc=html/reading/binary-messages.ru.md&lang=ru)


<a id="method-capi_613a46034d7a217c"></a>
## `qcbor_err_to_str`

Получить string, описывающую error code.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `uErr` | `QCBORError` | [in] error code. |

**Тип результата LMX:** `const: @char`.

```c
const char * qcbor_err_to_str ( QCBORError uErr )
```

**Результат:** string с описанием ошибки, завершающаяся NULL, или «Неопознанная ошибка», если ошибка неизвестна.

Это не является thread-safe, поскольку для форматирования используется статический buffer, но это всего лишь диагностика, а единственным последствием является неправильное описание.

**Форма вызова [`qcbor_err_to_str`](../document.lm2#L8660):**

```lm2
document.binary\qcbor\qcbor_err_to_str(input_uErr)
```

**Реализация C:** [qcbor_err_to_str.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Fsrc%2Fqcbor_err_to_str.c&lang=ru#line-22)

Источник: [qcbor_common.h:570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_common.h&lang=ru#line-570) · [LMX adapter: document.lm2:8651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8651) · [qcbor_common.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fqcbor%2Finc%2Fqcbor%2Fqcbor_common.h&lang=ru#line-583) · [LMX adapter: document.lm2:8651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-8651)

[По теме: Чем bytes, code points и graphemes отличаются в Unicode](../../../../html/read.html?doc=html/reading/unicode-text.ru.md&lang=ru)
