# knowledge_extra:libxls — справка по методам

Закреплённая версия исходников: `1.6.4`. Лицензия: BSD-2-Clause.

<a id="example"></a>
## Пример на LMX · `xls_getColor`

Прочитаем цвет ячейки XLS по индексу 8. Если индекс неизвестен, допустим запасное значение 0.

```lm2
PaletteColour:
    return: document\sheet\libxls\DWORD
    run:
        const: document\sheet\libxls\WORD: index := 8
        document\sheet\libxls\WORD: fallback := 0
        return: document\sheet\libxls\xls_getColor(index fallback)
```

В стандартной палитре индекс 8 даёт чёрный, то есть нулевые значения красной, зелёной и синей составляющих.

[`xls_getColor`](#method-capi_ae34785fdcd44863)

## Практические примеры

- [Прочитать ячейки старого XLS](#scenario-more_data_xls_cells)

## Примеры вызовов

[`xls_getVersion`](#worked-capi_30011475b41714eb)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_f91225f3e3679465"></a>
## `codepage_decode`

Преобразуйте string BIFF5 или сжатую string BIFF8 в кодировку, необходимую для книги. Возвращает string, завершающуюся NUL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Закодированные байты исходной строки для преобразования в запрошенную выходную кодировку. † |
| `len` | `size_t` | Число доступных исходных байтов, включая заголовок строки, если его читает get_string. † |
| `pWB` | `@xlsWorkBook` | Состояние книги с версией BIFF, кодировками текста, общими строками, листами и таблицами форматирования. † |

**Тип результата LMX:** `@char`.

```c
char * codepage_decode ( const char * s , size_t len , xlsWorkBook * pWB )
```

**Нативный результат:** `char *`.

**Форма вызова [`codepage_decode`](../document.lm2#L105219):**

```lm2
document\sheet\libxls\codepage_decode(input_s input_len input_pWB)
```

**Реализация C:** [xlstool.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-327)

Источник: [xlstool.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-325) · [xlstool.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-42) · [Адаптер LMX: document.lm2:105207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105207)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_4d6e3214891075f1"></a>
## `get_string`

Чтение и декодирование string

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Запись строки BIFF, начинающаяся с закодированных полей длины и формата. † |
| `len` | `size_t` | Число доступных исходных байтов, включая заголовок строки, если его читает get_string. † |
| `is2` | `BYTE` | Ненулевое значение выбирает двухбайтовое поле длины строки, ноль — однобайтовое. † |
| `pWB` | `@xlsWorkBook` | Состояние книги с версией BIFF, кодировками текста, общими строками, листами и таблицами форматирования. † |

**Тип результата LMX:** `@char`.

```c
char * get_string ( const char * s , size_t len , BYTE is2 , xlsWorkBook * pWB )
```

**Нативный результат:** `char *`.

**Форма вызова [`get_string`](../document.lm2#L105202):**

```lm2
document\sheet\libxls\get_string(input_s input_len input_is2 input_pWB)
```

**Реализация C:** [xlstool.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-392)

Источник: [xlstool.c:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-391) · [xlstool.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-45) · [Адаптер LMX: document.lm2:105189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105189)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_01b131cd2962fa7a"></a>
## `transcode_utf16_to_utf8`

Преобразование string Юникода в UTF-8

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Закодированные байты исходной строки для преобразования в запрошенную выходную кодировку. † |
| `len` | `size_t` | Число доступных исходных байтов, включая заголовок строки, если его читает get_string. † |

**Тип результата LMX:** `@char`.

```c
char * transcode_utf16_to_utf8 ( const char * s , size_t len )
```

**Нативный результат:** `char *`.

**Форма вызова [`transcode_utf16_to_utf8`](../document.lm2#L105184):**

```lm2
document\sheet\libxls\transcode_utf16_to_utf8(input_s input_len)
```

**Реализация C:** [xlstool.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-353)

Источник: [xlstool.c:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-352) · [xlstool.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-44) · [Адаптер LMX: document.lm2:105176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105176)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_be2c6a85a71d6ef9"></a>
## `unicode_decode`

Преобразование string Юникода в кодировку, необходимую для книги.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const: @char` | Закодированные байты исходной строки для преобразования в запрошенную выходную кодировку. † |
| `len` | `size_t` | Число доступных исходных байтов, включая заголовок строки, если его читает get_string. † |
| `pWB` | `@xlsWorkBook` | Состояние книги с версией BIFF, кодировками текста, общими строками, листами и таблицами форматирования. † |

**Тип результата LMX:** `@char`.

```c
char * unicode_decode ( const char * s , size_t len , xlsWorkBook * pWB )
```

**Нативный результат:** `char *`.

**Форма вызова [`unicode_decode`](../document.lm2#L105228):**

```lm2
document\sheet\libxls\unicode_decode(input_s input_len input_pWB)
```

**Реализация C:** [xlstool.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-361)

Источник: [xlstool.c:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-360) · [xlstool.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-43) · [Адаптер LMX: document.lm2:105207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105207)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_7c4fafdf5f185b00"></a>
## `verbose`

Отображение string в режиме отладки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
void verbose ( char * str )
```

**Нативный результат:** `void`.

**Форма вызова [`verbose`](../document.lm2#L105336):**

```lm2
document\sheet\libxls\verbose(input_str)
```

**Реализация C:** [xlstool.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-141)

Источник: [xlstool.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-140) · [xlstool.h:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-40) · [Адаптер LMX: document.lm2:105331](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105331)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_98e5bc973eafaddd"></a>
## `xls`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `debug` | `int` | Уровень подробности диагностического вывода библиотеки. † |

**Тип результата LMX:** `int`.

```c
int xls ( int debug )
```

**Нативный результат:** `int`.

**Форма вызова [`xls`](../document.lm2#L105144):**

```lm2
document\sheet\libxls\xls(input_debug)
```

**Реализация C:** [xls.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-121)

Источник: [xls.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-69) · [Адаптер LMX: document.lm2:105139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105139)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_1f58092a9bb2c740"></a>
## `xls_cell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWS` | `@xlsWorkSheet` | Состояние листа с записями строк, столбцов и ячеек, связанными с книгой. † |
| `cellRow` | `WORD` | Индекс строки листа, начиная с нуля. † |
| `cellCol` | `WORD` | Индекс столбца листа, начиная с нуля. † |

**Тип результата LMX:** `@xlsCell`.

```c
xlsCell * xls_cell ( xlsWorkSheet * pWS , WORD cellRow , WORD cellCol )
```

**Нативный результат:** `xlsCell *`.

**Форма вызова [`xls_cell`](../document.lm2#L105299):**

```lm2
document\sheet\libxls\xls_cell(input_pWS input_cellRow input_cellCol)
```

**Реализация C:** [xls.c:1616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1616)

Источник: [xls.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-94) · [Адаптер LMX: document.lm2:105290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105290)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_d67d553341954d94"></a>
## `xls_close_WB`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWB` | `@xlsWorkBook` | Состояние книги с версией BIFF, кодировками текста, общими строками, листами и таблицами форматирования. † |

```c
void xls_close_WB ( xlsWorkBook * pWB )
```

**Нативный результат:** `void`.

**Форма вызова [`xls_close_WB`](../document.lm2#L105423):**

```lm2
document\sheet\libxls\xls_close_WB(input_pWB)
```

**Реализация C:** [xls.c:1629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1629)

Источник: [xls.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-80) · [Адаптер LMX: document.lm2:105418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105418)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_1821ddb66162cc4a"></a>
## `xls_close_WS`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWS` | `@xlsWorkSheet` | Состояние листа с записями строк, столбцов и ячеек, связанными с книгой. † |

```c
void xls_close_WS ( xlsWorkSheet * pWS )
```

**Нативный результат:** `void`.

**Форма вызова [`xls_close_WS`](../document.lm2#L105448):**

```lm2
document\sheet\libxls\xls_close_WS(input_pWS)
```

**Реализация C:** [xls.c:1708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1708)

Источник: [xls.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-87) · [Адаптер LMX: document.lm2:105444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105444)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_bea9aa3ea4ae67f0"></a>
## `xls_close_summaryInfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pSI` | `@xlsSummaryInfo` | Загруженные сводные свойства документа, включая автора, заголовок и связанные метаданные, для освобождения. † |

```c
void xls_close_summaryInfo ( xlsSummaryInfo * pSI )
```

**Нативный результат:** `void`.

**Форма вызова [`xls_close_summaryInfo`](../document.lm2#L105391):**

```lm2
document\sheet\libxls\xls_close_summaryInfo(input_pSI)
```

**Реализация C:** [xls.c:1775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1775)

Источник: [xls.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-90) · [Адаптер LMX: document.lm2:105386](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105386)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_d84bf9d1ce5965e3"></a>
## `xls_getCSS`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWB` | `@xlsWorkBook` | Состояние книги с версией BIFF, кодировками текста, общими строками, листами и таблицами форматирования. † |

**Тип результата LMX:** `@char`.

```c
char * xls_getCSS ( xlsWorkBook * pWB )
```

**Нативный результат:** `char *`.

**Форма вызова [`xls_getCSS`](../document.lm2#L105402):**

```lm2
document\sheet\libxls\xls_getCSS(input_pWB)
```

**Реализация C:** [xlstool.c:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-737)

Источник: [xlstool.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-56) · [Адаптер LMX: document.lm2:105396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105396)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_ae34785fdcd44863"></a>
## `xls_getColor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `color` | `const: WORD` | Индекс цвета палитры книги для определения цвета. † |
| `def` | `WORD` | Индекс палитры по умолчанию, используемый при выходе запрошенного индекса за обычную палитру. † |

**Тип результата LMX:** `DWORD`.

```c
DWORD xls_getColor ( const WORD color , WORD def )
```

**Нативный результат:** `DWORD`.

**Форма вызова [`xls_getColor`](../document.lm2#L105156):**

```lm2
document\sheet\libxls\xls_getColor(input_color input_def)
```

**Реализация C:** [xlstool.c:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-465)

Источник: [xlstool.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-46) · [Адаптер LMX: document.lm2:105149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105149)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_2cacd2a0f64e557d"></a>
## `xls_getError`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `code` | `xls_error_t` | Код ошибки библиотеки, для которого запрашивается читаемое пояснение. † |

**Тип результата LMX:** `const: @char`.

```c
const char * xls_getError ( xls_error_t code )
```

**Нативный результат:** `const char *`.

**Форма вызова [`xls_getError`](../document.lm2#L105577):**

```lm2
document\sheet\libxls\xls_getError(input_code)
```

**Реализация C:** [xls.c:1738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1738)

Источник: [xls.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-67) · [Адаптер LMX: document.lm2:105572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105572)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_30011475b41714eb"></a>
## `xls_getVersion`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const: @char`.

```c
const char * xls_getVersion ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`xls_getVersion`](../document.lm2#L105308):**

```lm2
document\sheet\libxls\xls_getVersion()
```

<a id="worked-capi_30011475b41714eb"></a>
**Пример на LMX · `xls_getVersion`**

Сохраним адрес, возвращённый `xls_getVersion`, и проверим его перед обращением к данным.

```lm2
const: @char: address := document\sheet\libxls\xls_getVersion()
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

**Реализация C:** [xls.c:1733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1733)

Источник: [xls.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-66) · [Адаптер LMX: document.lm2:105303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105303)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_ebc55cf8cb3dc39b"></a>
## `xls_getWorkSheet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWB` | `@xlsWorkBook` | Состояние книги с версией BIFF, кодировками текста, общими строками, листами и таблицами форматирования. † |
| `num` | `int` | Индекс открываемого листа в книге, начиная с нуля. † |

**Тип результата LMX:** `@xlsWorkSheet`.

```c
xlsWorkSheet * xls_getWorkSheet ( xlsWorkBook * pWB , int num )
```

**Нативный результат:** `xlsWorkSheet *`.

**Форма вызова [`xls_getWorkSheet`](../document.lm2#L105257):**

```lm2
document\sheet\libxls\xls_getWorkSheet(input_pWB input_num)
```

**Реализация C:** [xls.c:1445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1445)

Источник: [xls.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-86) · [Адаптер LMX: document.lm2:105249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105249)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_6cfd47a35de98340"></a>
## `xls_getfcell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWB` | `@xlsWorkBook` | Состояние книги с версией BIFF, кодировками текста, общими строками, листами и таблицами форматирования. † |
| `cell` | `@struct_st_cell_data` | Разобранная запись ячейки с видом ячейки, числовым значением и индексом форматирования. † |
| `label` | `@BYTE` | Закодированное содержимое метки BIFF либо индекс общей строки для записей строковых ячеек. † |

**Тип результата LMX:** `@char`.

```c
char * xls_getfcell ( xlsWorkBook * pWB , struct st_cell_data * cell , BYTE * label )
```

**Нативный результат:** `char *`.

**Форма вызова [`xls_getfcell`](../document.lm2#L105272):**

```lm2
document\sheet\libxls\xls_getfcell(input_pWB input_cell input_label)
```

**Реализация C:** [xlstool.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-650)

Источник: [xlstool.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-55) · [Адаптер LMX: document.lm2:105262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105262)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_522df0bb30c79432"></a>
## `xls_open`

Исторический API

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `const: @char` | Путь двоичной книги XLS для открытия. † |
| `charset` | `const: @char` | Запрошенная выходная кодировка декодированных строк книги, обычно UTF-8. † |

**Тип результата LMX:** `@xlsWorkBook`.

```c
xlsWorkBook * xls_open ( const char * file , const char * charset )
```

**Нативный результат:** `xlsWorkBook *`.

**Форма вызова [`xls_open`](../document.lm2#L105134):**

```lm2
document\sheet\libxls\xls_open(input_file input_charset)
```

**Реализация C:** [xls.c:1574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1574)

Источник: [xls.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-82) · [Адаптер LMX: document.lm2:105126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105126) · [xls.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-83) · [Адаптер LMX: document.lm2:105126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105126)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_fd9de24b3fa4b246"></a>
## `xls_open_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const: @uchar` | Байты двоичной книги XLS в памяти для открытия. † |
| `data_len` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `charset` | `const: @char` | Запрошенная выходная кодировка декодированных строк книги, обычно UTF-8. † |
| `outError` | `@xls_error_t` | Необязательное место записи кода ошибки открытия книги. † |

**Тип результата LMX:** `@xlsWorkBook`.

```c
xlsWorkBook * xls_open_buffer ( const unsigned char * data , size_t data_len , const char * charset , xls_error_t * outError )
```

**Нативный результат:** `xlsWorkBook *`.

**Форма вызова [`xls_open_buffer`](../document.lm2#L105244):**

```lm2
document\sheet\libxls\xls_open_buffer(input_data input_data_len input_charset input_outError)
```

**Реализация C:** [xls.c:1592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1592)

Источник: [xls.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-78) · [Адаптер LMX: document.lm2:105233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105233)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)

<a id="scenario-more_data_xls_cells"></a>
**Прочитать ячейки старого XLS**

Откроем небольшой встроенный XLS из сохранённого тестового набора библиотеки и разберём первый лист. Номера строки и столбца в xls_cell начинаются с нуля.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/knowledge_extra_libxls.lm2"
include: "fixtures/more_data_xls_cells.lm3"

XlsCells:
    return: int
    run:
        document\sheet\libxls\xls_error_t: error := XlsNative\LIBXLS_OK()
        @document\sheet\libxls\xlsWorkBook: book := document\sheet\xls_open_buffer(@XlsCellsFixture\bytes[0], 35840, "UTF-8", @error)
        Standard\assert(book != 0 && error = XlsNative\LIBXLS_OK() && book\sheets\count > 0)
        @document\sheet\libxls\xlsWorkSheet: worksheet := document\sheet\xls_getWorkSheet(book, 0)
        Standard\assert(worksheet != 0 && document\sheet\xls_parseWorkSheet(worksheet) = XlsNative\LIBXLS_OK())
        @document\sheet\libxls\xlsCell: first := document\sheet\xls_cell(worksheet, 0, 0)
        @document\sheet\libxls\xlsCell: eighth := document\sheet\xls_cell(worksheet, 0, 7)
        Standard\assert(first != 0 && first\str != 0 && Standard\strcmp(first\str, "a") = 0)
        Standard\assert(eighth != 0 && eighth\str != 0 && Standard\strcmp(eighth\str, "h") = 0)
        document\sheet\xls_close_WS(worksheet)
        document\sheet\xls_close_WB(book)
        Standard\puts("XLS cells: A1=a, H1=h")
        return: 0
```

Проверим значения a в A1 и h в H1. Указатели ячеек принадлежат листу: сначала завершим их чтение, затем закроем лист и книгу.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_xls_cells.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_xls_cells.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_c3173d4f986fb965"></a>
## `xls_open_file`

Предпочитаемая кодировка API — преобразуйте 16-битные string в электронной таблице в эту битовую кодировку 8 (UTF-8 по умолчанию).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `const: @char` | Путь двоичной книги XLS для открытия. † |
| `charset` | `const: @char` | 8-битный encoding для преобразования 16-битных strings spreadsheet; по умолчанию UTF-8. |
| `outError` | `@xls_error_t` | Необязательное место записи кода ошибки открытия книги. † |

**Тип результата LMX:** `@xlsWorkBook`.

```c
xlsWorkBook * xls_open_file ( const char * file , const char * charset , xls_error_t * outError )
```

**Нативный результат:** `xlsWorkBook *`.

**Форма вызова [`xls_open_file`](../document.lm2#L105171):**

```lm2
document\sheet\libxls\xls_open_file(input_file input_charset input_outError)
```

**Реализация C:** [xls.c:1579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1579)

Источник: [xls.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-75) · [Адаптер LMX: document.lm2:105161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105161) · [xls.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-77) · [Адаптер LMX: document.lm2:105161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105161) · [xls.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-76) · [Адаптер LMX: document.lm2:105161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105161)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_cb8934b986ec8584"></a>
## `xls_parseWorkBook`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWB` | `@xlsWorkBook` | Состояние книги с версией BIFF, кодировками текста, общими строками, листами и таблицами форматирования. † |

**Тип результата LMX:** `xls_error_t`.

```c
xls_error_t xls_parseWorkBook ( xlsWorkBook * pWB )
```

**Нативный результат:** `xls_error_t`.

**Форма вызова [`xls_parseWorkBook`](../document.lm2#L105439):**

```lm2
document\sheet\libxls\xls_parseWorkBook(input_pWB)
```

**Реализация C:** [xls.c:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-863)

Источник: [xls.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-72) · [Адаптер LMX: document.lm2:105433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105433)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_3dc46c6009dda7cf"></a>
## `xls_parseWorkSheet`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWS` | `@xlsWorkSheet` | Состояние листа с записями строк, столбцов и ячеек, связанными с книгой. † |

**Тип результата LMX:** `xls_error_t`.

```c
xls_error_t xls_parseWorkSheet ( xlsWorkSheet * pWS )
```

**Нативный результат:** `xls_error_t`.

**Форма вызова [`xls_parseWorkSheet`](../document.lm2#L105457):**

```lm2
document\sheet\libxls\xls_parseWorkSheet(input_pWS)
```

**Реализация C:** [xls.c:1268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1268)

Источник: [xls.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-73) · [Адаптер LMX: document.lm2:105452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105452)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_57b635c37b2d674b"></a>
## `xls_row`

function полезности

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWS` | `@xlsWorkSheet` | Состояние листа с записями строк, столбцов и ячеек, связанными с книгой. † |
| `cellRow` | `WORD` | Индекс строки листа, начиная с нуля. † |

**Тип результата LMX:** `@xlsRow`.

```c
xlsRow * xls_row ( xlsWorkSheet * pWS , WORD cellRow )
```

**Нативный результат:** `xlsRow *`.

**Форма вызова [`xls_row`](../document.lm2#L105285):**

```lm2
document\sheet\libxls\xls_row(input_pWS input_cellRow)
```

**Реализация C:** [xls.c:1605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1605)

Источник: [xls.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-92) · [Адаптер LMX: document.lm2:105277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105277) · [xls.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-93) · [Адаптер LMX: document.lm2:105277](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105277)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_4a03f59f5356a653"></a>
## `xls_set_formula_hander`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `handler` | `xls_formula_handler` | Обработчик приложения, получающий записи формул при разборе листа. † |

```c
void xls_set_formula_hander ( xls_formula_handler handler )
```

**Нативный результат:** `void`.

**Форма вызова [`xls_set_formula_hander`](../document.lm2#L105596):**

```lm2
document\sheet\libxls\xls_set_formula_hander(input_handler)
```

**Реализация C:** [xls.c:1912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1912)

Источник: [xls.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-70) · [Адаптер LMX: document.lm2:105592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105592)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_8a0df3afbdacee4a"></a>
## `xls_showBOF`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `bof` | `@BOF` | Заголовок записи BIFF, идентификатор и размер содержимого которого выводятся. † |

```c
void xls_showBOF ( BOF * bof )
```

**Нативный результат:** `void`.

**Форма вызова [`xls_showBOF`](../document.lm2#L105317):**

```lm2
document\sheet\libxls\xls_showBOF(input_bof)
```

**Реализация C:** [xlstool.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-513)

Источник: [xlstool.h:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-57) · [Адаптер LMX: document.lm2:105313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105313)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_b918a3a435f86934"></a>
## `xls_showBookInfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWB` | `@xlsWorkBook` | Состояние книги с версией BIFF, кодировками текста, общими строками, листами и таблицами форматирования. † |

```c
void xls_showBookInfo ( xlsWorkBook * pWB )
```

**Нативный результат:** `void`.

**Форма вызова [`xls_showBookInfo`](../document.lm2#L105429):**

```lm2
document\sheet\libxls\xls_showBookInfo(input_pWB)
```

**Реализация C:** [xlstool.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-482)

Источник: [xlstool.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-48) · [Адаптер LMX: document.lm2:105418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105418)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_c7c4829f272a522e"></a>
## `xls_showCell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `cell` | `@struct_st_cell_data` | Разобранная запись ячейки, координаты, значение и сведения о формате которой выводятся. † |

```c
void xls_showCell ( struct st_cell_data * cell )
```

**Нативный результат:** `void`.

**Форма вызова [`xls_showCell`](../document.lm2#L105345):**

```lm2
document\sheet\libxls\xls_showCell(input_cell)
```

**Реализация C:** [xlstool.c:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-581)

Источник: [xlstool.h:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-51) · [Адаптер LMX: document.lm2:105341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105341)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_51680f100faddefa"></a>
## `xls_showColinfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `col` | `@struct_st_colinfo_data` | Запись формата столбцов, диапазон, ширина и сведения о форматировании которой выводятся. † |

```c
void xls_showColinfo ( struct st_colinfo_data * col )
```

**Нативный результат:** `void`.

**Форма вызова [`xls_showColinfo`](../document.lm2#L105354):**

```lm2
document\sheet\libxls\xls_showColinfo(input_col)
```

**Реализация C:** [xlstool.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-563)

Источник: [xlstool.h:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-50) · [Адаптер LMX: document.lm2:105350](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105350)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_350c63804c7d8663"></a>
## `xls_showFont`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `font` | `@struct_st_font_data` | Запись шрифта книги, имя и атрибуты начертания которой выводятся. † |

```c
void xls_showFont ( struct st_font_data * font )
```

**Нативный результат:** `void`.

**Форма вызова [`xls_showFont`](../document.lm2#L105363):**

```lm2
document\sheet\libxls\xls_showFont(input_font)
```

**Реализация C:** [xlstool.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-599)

Источник: [xlstool.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-52) · [Адаптер LMX: document.lm2:105359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105359)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_61d28ee1b1af92fa"></a>
## `xls_showFormat`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `format` | `@struct_st_format_data` | Запись числового формата, идентификатор и строка формата которой выводятся. † |

```c
void xls_showFormat ( struct st_format_data * format )
```

**Нативный результат:** `void`.

**Форма вызова [`xls_showFormat`](../document.lm2#L105372):**

```lm2
document\sheet\libxls\xls_showFormat(input_format)
```

**Реализация C:** [xlstool.c:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-627)

Источник: [xlstool.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-54) · [Адаптер LMX: document.lm2:105368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105368)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_b1c61a26b91b3cbd"></a>
## `xls_showROW`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `row` | `@struct_st_row_data` | Запись строки листа, границы и атрибуты которой выводятся. † |

```c
void xls_showROW ( struct st_row_data * row )
```

**Нативный результат:** `void`.

**Форма вызова [`xls_showROW`](../document.lm2#L105381):**

```lm2
document\sheet\libxls\xls_showROW(input_row)
```

**Реализация C:** [xlstool.c:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-551)

Источник: [xlstool.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-49) · [Адаптер LMX: document.lm2:105377](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105377)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_dedeebe76c3fb80a"></a>
## `xls_showXF`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `xf` | `@XF8` | Запись расширенного формата BIFF с атрибутами шрифта, числового формата и стиля ячейки для вывода. † |

```c
void xls_showXF ( XF8 * xf )
```

**Нативный результат:** `void`.

**Форма вызова [`xls_showXF`](../document.lm2#L105326):**

```lm2
document\sheet\libxls\xls_showXF(input_xf)
```

**Реализация C:** [xlstool.c:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-633)

Источник: [xlstool.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Flibxls%2Fxlstool.h&lang=ru#line-53) · [Адаптер LMX: document.lm2:105322](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105322)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_530214781561285b"></a>
## `xls_summaryInfo`

http://poi.apache.org/hpsf/internals.html или Google "DocumentSummaryInformation and UserDefined Property Sets" и найдите хиты MSDN.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWB` | `@xlsWorkBook` | Состояние книги с версией BIFF, кодировками текста, общими строками, листами и таблицами форматирования. † |

**Тип результата LMX:** `@xlsSummaryInfo`.

```c
xlsSummaryInfo * xls_summaryInfo ( xlsWorkBook * pWB )
```

**Нативный результат:** `xlsSummaryInfo *`.

**Форма вызова [`xls_summaryInfo`](../document.lm2#L105414):**

```lm2
document\sheet\libxls\xls_summaryInfo(input_pWB)
```

**Реализация C:** [xls.c:1762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1762)

Источник: [xls.c:1757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1757) · [xls.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Finclude%2Fxls.h&lang=ru#line-89) · [Адаптер LMX: document.lm2:105406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-105406)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)
