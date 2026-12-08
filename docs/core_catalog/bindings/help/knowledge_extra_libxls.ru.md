# knowledge_extra:libxls — справка по методам

Закреплённая версия исходников: `1.6.4`. Лицензия: BSD-2-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_f91225f3e3679465"></a>
## `codepage_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const_char_ptr` | Закодированные байты исходной строки для преобразования в запрошенную выходную кодировку. † |
| `len` | `size_t` | Число доступных исходных байтов, включая заголовок строки, если его читает get_string. † |
| `pWB` | `@xlsWorkBook` | Состояние книги с версией BIFF, кодировками текста, общими строками, листами и таблицами форматирования. † |

**Тип результата LMX:** `@char`.

```c
char * codepage_decode ( const char * s , size_t len , xlsWorkBook * pWB )
```

Преобразуйте string BIFF5 или сжатую string BIFF8 в кодировку, необходимую для книги. Возвращает string, завершающуюся NUL.

**Нативный результат:** `char *`.

**Форма вызова [`codepage_decode`](../document.lm2#L105262):**

```lm2
document\sheet\libxls\codepage_decode(input_s input_len input_pWB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlstool.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-327)

Источник: [xlstool.c:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L325) · [xlstool.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L42)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_4d6e3214891075f1"></a>
## `get_string`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const_char_ptr` | Запись строки BIFF, начинающаяся с закодированных полей длины и формата. † |
| `len` | `size_t` | Число доступных исходных байтов, включая заголовок строки, если его читает get_string. † |
| `is2` | `BYTE` | Ненулевое значение выбирает двухбайтовое поле длины строки, ноль — однобайтовое. † |
| `pWB` | `@xlsWorkBook` | Состояние книги с версией BIFF, кодировками текста, общими строками, листами и таблицами форматирования. † |

**Тип результата LMX:** `@char`.

```c
char * get_string ( const char * s , size_t len , BYTE is2 , xlsWorkBook * pWB )
```

Чтение и декодирование string

**Нативный результат:** `char *`.

**Форма вызова [`get_string`](../document.lm2#L105246):**

```lm2
document\sheet\libxls\get_string(input_s input_len input_is2 input_pWB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlstool.c:392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-392)

Источник: [xlstool.c:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L391) · [xlstool.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L45)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_01b131cd2962fa7a"></a>
## `transcode_utf16_to_utf8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const_char_ptr` | Закодированные байты исходной строки для преобразования в запрошенную выходную кодировку. † |
| `len` | `size_t` | Число доступных исходных байтов, включая заголовок строки, если его читает get_string. † |

**Тип результата LMX:** `@char`.

```c
char * transcode_utf16_to_utf8 ( const char * s , size_t len )
```

Преобразование string Юникода в UTF-8

**Нативный результат:** `char *`.

**Форма вызова [`transcode_utf16_to_utf8`](../document.lm2#L105229):**

```lm2
document\sheet\libxls\transcode_utf16_to_utf8(input_s input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlstool.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-353)

Источник: [xlstool.c:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L352) · [xlstool.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L44)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_be2c6a85a71d6ef9"></a>
## `unicode_decode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s` | `const_char_ptr` | Закодированные байты исходной строки для преобразования в запрошенную выходную кодировку. † |
| `len` | `size_t` | Число доступных исходных байтов, включая заголовок строки, если его читает get_string. † |
| `pWB` | `@xlsWorkBook` | Состояние книги с версией BIFF, кодировками текста, общими строками, листами и таблицами форматирования. † |

**Тип результата LMX:** `@char`.

```c
char * unicode_decode ( const char * s , size_t len , xlsWorkBook * pWB )
```

Преобразование string Юникода в кодировку, необходимую для книги.

**Нативный результат:** `char *`.

**Форма вызова [`unicode_decode`](../document.lm2#L105270):**

```lm2
document\sheet\libxls\unicode_decode(input_s input_len input_pWB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlstool.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-361)

Источник: [xlstool.c:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L360) · [xlstool.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L43)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_7c4fafdf5f185b00"></a>
## `verbose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `str` | `@char` | Символьные данные, обрабатываемые текстовой операцией. † |

```c
void verbose ( char * str )
```

Отображение string в режиме отладки

**Нативный результат:** `void`.

**Форма вызова [`verbose`](../document.lm2#L105376):**

```lm2
document\sheet\libxls\verbose(input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlstool.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-141)

Источник: [xlstool.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L140) · [xlstool.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L40)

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

**Форма вызова [`xls`](../document.lm2#L105189):**

```lm2
document\sheet\libxls\xls(input_debug)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xls.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-121)

Источник: [xls.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L69)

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

**Форма вызова [`xls_cell`](../document.lm2#L105339):**

```lm2
document\sheet\libxls\xls_cell(input_pWS input_cellRow input_cellCol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xls.c:1616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1616)

Источник: [xls.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L94)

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

**Форма вызова [`xls_close_WB`](../document.lm2#L105459):**

```lm2
document\sheet\libxls\xls_close_WB(input_pWB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xls.c:1629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1629)

Источник: [xls.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L80)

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

**Форма вызова [`xls_close_WS`](../document.lm2#L105482):**

```lm2
document\sheet\libxls\xls_close_WS(input_pWS)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xls.c:1708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1708)

Источник: [xls.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L87)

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

**Форма вызова [`xls_close_summaryInfo`](../document.lm2#L105430):**

```lm2
document\sheet\libxls\xls_close_summaryInfo(input_pSI)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xls.c:1775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1775)

Источник: [xls.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L90)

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

**Форма вызова [`xls_getCSS`](../document.lm2#L105440):**

```lm2
document\sheet\libxls\xls_getCSS(input_pWB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlstool.c:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-737)

Источник: [xlstool.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L56)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_ae34785fdcd44863"></a>
## `xls_getColor`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `color` | `const_WORD` | Индекс цвета палитры книги для определения цвета. † |
| `def` | `WORD` | Индекс палитры по умолчанию, используемый при выходе запрошенного индекса за обычную палитру. † |

**Тип результата LMX:** `DWORD`.

```c
DWORD xls_getColor ( const WORD color , WORD def )
```

**Нативный результат:** `DWORD`.

**Форма вызова [`xls_getColor`](../document.lm2#L105201):**

```lm2
document\sheet\libxls\xls_getColor(input_color input_def)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlstool.c:465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-465)

Источник: [xlstool.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L46)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_2cacd2a0f64e557d"></a>
## `xls_getError`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `code` | `xls_error_t` | Код ошибки библиотеки, для которого запрашивается читаемое пояснение. † |

**Тип результата LMX:** `const_char_ptr`.

```c
const char * xls_getError ( xls_error_t code )
```

**Нативный результат:** `const char *`.

**Форма вызова [`xls_getError`](../document.lm2#L105611):**

```lm2
document\sheet\libxls\xls_getError(input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xls.c:1738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1738)

Источник: [xls.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L67)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_30011475b41714eb"></a>
## `xls_getVersion`

### Аргументы

Без аргументов.

**Тип результата LMX:** `const_char_ptr`.

```c
const char * xls_getVersion ( void )
```

**Нативный результат:** `const char *`.

**Форма вызова [`xls_getVersion`](../document.lm2#L105348):**

```lm2
document\sheet\libxls\xls_getVersion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [xls.c:1733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1733)

Источник: [xls.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.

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

**Форма вызова [`xls_getWorkSheet`](../document.lm2#L105298):**

```lm2
document\sheet\libxls\xls_getWorkSheet(input_pWB input_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xls.c:1445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1445)

Источник: [xls.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L86)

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

**Форма вызова [`xls_getfcell`](../document.lm2#L105312):**

```lm2
document\sheet\libxls\xls_getfcell(input_pWB input_cell input_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlstool.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-650)

Источник: [xlstool.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L55)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_522df0bb30c79432"></a>
## `xls_open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `const_char_ptr` | Путь двоичной книги XLS для открытия. † |
| `charset` | `const_char_ptr` | Запрошенная выходная кодировка декодированных строк книги, обычно UTF-8. † |

**Тип результата LMX:** `@xlsWorkBook`.

```c
xlsWorkBook * xls_open ( const char * file , const char * charset )
```

Исторический API

**Нативный результат:** `xlsWorkBook *`.

**Форма вызова [`xls_open`](../document.lm2#L105179):**

```lm2
document\sheet\libxls\xls_open(input_file input_charset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xls.c:1574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1574)

Источник: [xls.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L82) · [xls.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L83)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_fd9de24b3fa4b246"></a>
## `xls_open_buffer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `const_uchar_ptr` | Байты двоичной книги XLS в памяти для открытия. † |
| `data_len` | `size_t` | Длина или размер данных, на которые ссылается `data`. † |
| `charset` | `const_char_ptr` | Запрошенная выходная кодировка декодированных строк книги, обычно UTF-8. † |
| `outError` | `@xls_error_t` | Необязательное место записи кода ошибки открытия книги. † |

**Тип результата LMX:** `@xlsWorkBook`.

```c
xlsWorkBook * xls_open_buffer ( const unsigned char * data , size_t data_len , const char * charset , xls_error_t * outError )
```

**Нативный результат:** `xlsWorkBook *`.

**Форма вызова [`xls_open_buffer`](../document.lm2#L105286):**

```lm2
document\sheet\libxls\xls_open_buffer(input_data input_data_len input_charset input_outError)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xls.c:1592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1592)

Источник: [xls.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L78)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_c3173d4f986fb965"></a>
## `xls_open_file`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `file` | `const_char_ptr` | Путь двоичной книги XLS для открытия. † |
| `charset` | `const_char_ptr` | 8-битный encoding для преобразования 16-битных strings spreadsheet; по умолчанию UTF-8. |
| `outError` | `@xls_error_t` | Необязательное место записи кода ошибки открытия книги. † |

**Тип результата LMX:** `@xlsWorkBook`.

```c
xlsWorkBook * xls_open_file ( const char * file , const char * charset , xls_error_t * outError )
```

Предпочитаемая кодировка API — преобразуйте 16-битные string в электронной таблице в эту битовую кодировку 8 (UTF-8 по умолчанию).

**Нативный результат:** `xlsWorkBook *`.

**Форма вызова [`xls_open_file`](../document.lm2#L105216):**

```lm2
document\sheet\libxls\xls_open_file(input_file input_charset input_outError)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xls.c:1579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1579)

Источник: [xls.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L75) · [xls.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L77) · [xls.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L76)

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

**Форма вызова [`xls_parseWorkBook`](../document.lm2#L105473):**

```lm2
document\sheet\libxls\xls_parseWorkBook(input_pWB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xls.c:863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-863)

Источник: [xls.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L72)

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

**Форма вызова [`xls_parseWorkSheet`](../document.lm2#L105491):**

```lm2
document\sheet\libxls\xls_parseWorkSheet(input_pWS)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xls.c:1268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1268)

Источник: [xls.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L73)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_57b635c37b2d674b"></a>
## `xls_row`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWS` | `@xlsWorkSheet` | Состояние листа с записями строк, столбцов и ячеек, связанными с книгой. † |
| `cellRow` | `WORD` | Индекс строки листа, начиная с нуля. † |

**Тип результата LMX:** `@xlsRow`.

```c
xlsRow * xls_row ( xlsWorkSheet * pWS , WORD cellRow )
```

function полезности

**Нативный результат:** `xlsRow *`.

**Форма вызова [`xls_row`](../document.lm2#L105325):**

```lm2
document\sheet\libxls\xls_row(input_pWS input_cellRow)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xls.c:1605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1605)

Источник: [xls.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L92) · [xls.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L93)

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

**Форма вызова [`xls_set_formula_hander`](../document.lm2#L105630):**

```lm2
document\sheet\libxls\xls_set_formula_hander(input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xls.c:1912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1912)

Источник: [xls.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L70)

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

**Форма вызова [`xls_showBOF`](../document.lm2#L105357):**

```lm2
document\sheet\libxls\xls_showBOF(input_bof)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlstool.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-513)

Источник: [xlstool.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L57)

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

**Форма вызова [`xls_showBookInfo`](../document.lm2#L105464):**

```lm2
document\sheet\libxls\xls_showBookInfo(input_pWB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlstool.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-482)

Источник: [xlstool.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L48)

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

**Форма вызова [`xls_showCell`](../document.lm2#L105385):**

```lm2
document\sheet\libxls\xls_showCell(input_cell)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlstool.c:581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-581)

Источник: [xlstool.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L51)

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

**Форма вызова [`xls_showColinfo`](../document.lm2#L105394):**

```lm2
document\sheet\libxls\xls_showColinfo(input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlstool.c:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-563)

Источник: [xlstool.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L50)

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

**Форма вызова [`xls_showFont`](../document.lm2#L105403):**

```lm2
document\sheet\libxls\xls_showFont(input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlstool.c:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-599)

Источник: [xlstool.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L52)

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

**Форма вызова [`xls_showFormat`](../document.lm2#L105412):**

```lm2
document\sheet\libxls\xls_showFormat(input_format)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlstool.c:627](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-627)

Источник: [xlstool.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L54)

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

**Форма вызова [`xls_showROW`](../document.lm2#L105421):**

```lm2
document\sheet\libxls\xls_showROW(input_row)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlstool.c:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-551)

Источник: [xlstool.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L49)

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

**Форма вызова [`xls_showXF`](../document.lm2#L105366):**

```lm2
document\sheet\libxls\xls_showXF(input_xf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xlstool.c:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxlstool.c&lang=ru#line-633)

Источник: [xlstool.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L53)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)


<a id="method-capi_530214781561285b"></a>
## `xls_summaryInfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `pWB` | `@xlsWorkBook` | Состояние книги с версией BIFF, кодировками текста, общими строками, листами и таблицами форматирования. † |

**Тип результата LMX:** `@xlsSummaryInfo`.

```c
xlsSummaryInfo * xls_summaryInfo ( xlsWorkBook * pWB )
```

http://poi.apache.org/hpsf/internals.html или Google "DocumentSummaryInformation and UserDefined Property Sets" и найдите хиты MSDN.

**Нативный результат:** `xlsSummaryInfo *`.

**Форма вызова [`xls_summaryInfo`](../document.lm2#L105451):**

```lm2
document\sheet\libxls\xls_summaryInfo(input_pWB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [xls.c:1762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibxls%2Fsrc%2Fxls.c&lang=ru#line-1762)

Источник: [xls.c:1757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xls.c#L1757) · [xls.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L89)

**По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Microsoft Excel](https://ru.wikipedia.org/wiki/Microsoft_Excel) · [Репозиторий: libxls](https://github.com/libxls/libxls)
