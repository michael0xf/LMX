# knowledge_extra:libxls — справка по методам

Закреплённая версия исходников: `1.6.4`. Лицензия: BSD-2-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_f91225f3e3679465"></a>
## `codepage_decode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const char *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |
| `pWB` | `xlsWorkBook *` | Параметр исходного C-объявления. |

```c
char * codepage_decode ( const char * s , size_t len , xlsWorkBook * pWB )
```

Преобразуйте string BIFF5 или сжатую string BIFF8 в кодировку, необходимую для книги. Возвращает string, завершающуюся NUL.

**Native result:** `char *`.

**Форма вызова:**

```lm2
document\sheet\libxls\codepage_decode(s := input_s; len := input_len; pWB := input_pWB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xlstool.c:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L325) · [xlstool.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L42)


<a id="method-capi_4d6e3214891075f1"></a>
## `get_string`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const char *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |
| `is2` | `BYTE` | Параметр исходного C-объявления. |
| `pWB` | `xlsWorkBook *` | Параметр исходного C-объявления. |

```c
char * get_string ( const char * s , size_t len , BYTE is2 , xlsWorkBook * pWB )
```

Чтение и декодирование string

**Native result:** `char *`.

**Форма вызова:**

```lm2
document\sheet\libxls\get_string(s := input_s; len := input_len; is2 := input_is2; pWB := input_pWB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xlstool.c:391](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L391) · [xlstool.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L45)


<a id="method-capi_01b131cd2962fa7a"></a>
## `transcode_utf16_to_utf8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const char *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
char * transcode_utf16_to_utf8 ( const char * s , size_t len )
```

Преобразование string Юникода в UTF-8

**Native result:** `char *`.

**Форма вызова:**

```lm2
document\sheet\libxls\transcode_utf16_to_utf8(s := input_s; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xlstool.c:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L352) · [xlstool.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L44)


<a id="method-capi_be2c6a85a71d6ef9"></a>
## `unicode_decode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `const char *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |
| `pWB` | `xlsWorkBook *` | Параметр исходного C-объявления. |

```c
char * unicode_decode ( const char * s , size_t len , xlsWorkBook * pWB )
```

Преобразование string Юникода в кодировку, необходимую для книги.

**Native result:** `char *`.

**Форма вызова:**

```lm2
document\sheet\libxls\unicode_decode(s := input_s; len := input_len; pWB := input_pWB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xlstool.c:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L360) · [xlstool.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L43)


<a id="method-capi_7c4fafdf5f185b00"></a>
## `verbose`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str` | `char *` | Параметр исходного C-объявления. |

```c
void verbose ( char * str )
```

Отображение string в режиме отладки

**Native result:** `void`.

**Форма вызова:**

```lm2
document\sheet\libxls\verbose(str := input_str)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xlstool.c:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xlstool.c#L140) · [xlstool.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L40)


<a id="method-capi_98e5bc973eafaddd"></a>
## `xls`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `debug` | `int` | Параметр исходного C-объявления. |

```c
int xls ( int debug )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls(debug := input_debug)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xls.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L69)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1f58092a9bb2c740"></a>
## `xls_cell`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pWS` | `xlsWorkSheet *` | Параметр исходного C-объявления. |
| `cellRow` | `WORD` | Параметр исходного C-объявления. |
| `cellCol` | `WORD` | Параметр исходного C-объявления. |

```c
xlsCell * xls_cell ( xlsWorkSheet * pWS , WORD cellRow , WORD cellCol )
```

**Native result:** `xlsCell *`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_cell(pWS := input_pWS; cellRow := input_cellRow; cellCol := input_cellCol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xls.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L94)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d67d553341954d94"></a>
## `xls_close_WB`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pWB` | `xlsWorkBook *` | Параметр исходного C-объявления. |

```c
void xls_close_WB ( xlsWorkBook * pWB )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_close_WB(pWB := input_pWB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xls.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1821ddb66162cc4a"></a>
## `xls_close_WS`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pWS` | `xlsWorkSheet *` | Параметр исходного C-объявления. |

```c
void xls_close_WS ( xlsWorkSheet * pWS )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_close_WS(pWS := input_pWS)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xls.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L87)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bea9aa3ea4ae67f0"></a>
## `xls_close_summaryInfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pSI` | `xlsSummaryInfo *` | Параметр исходного C-объявления. |

```c
void xls_close_summaryInfo ( xlsSummaryInfo * pSI )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_close_summaryInfo(pSI := input_pSI)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xls.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L90)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d84bf9d1ce5965e3"></a>
## `xls_getCSS`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pWB` | `xlsWorkBook *` | Параметр исходного C-объявления. |

```c
char * xls_getCSS ( xlsWorkBook * pWB )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_getCSS(pWB := input_pWB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xlstool.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ae34785fdcd44863"></a>
## `xls_getColor`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `color` | `const WORD` | Параметр исходного C-объявления. |
| `def` | `WORD` | Параметр исходного C-объявления. |

```c
DWORD xls_getColor ( const WORD color , WORD def )
```

**Native result:** `DWORD`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_getColor(color := input_color; def := input_def)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xlstool.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L46)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2cacd2a0f64e557d"></a>
## `xls_getError`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `code` | `xls_error_t` | Параметр исходного C-объявления. |

```c
const char * xls_getError ( xls_error_t code )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_getError(code := input_code)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xls.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L67)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_30011475b41714eb"></a>
## `xls_getVersion`

### Аргументы

Без аргументов.

```c
const char * xls_getVersion ( void )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_getVersion()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [xls.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ebc55cf8cb3dc39b"></a>
## `xls_getWorkSheet`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pWB` | `xlsWorkBook *` | Параметр исходного C-объявления. |
| `num` | `int` | Параметр исходного C-объявления. |

```c
xlsWorkSheet * xls_getWorkSheet ( xlsWorkBook * pWB , int num )
```

**Native result:** `xlsWorkSheet *`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_getWorkSheet(pWB := input_pWB; num := input_num)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xls.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6cfd47a35de98340"></a>
## `xls_getfcell`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pWB` | `xlsWorkBook *` | Параметр исходного C-объявления. |
| `cell` | `struct st_cell_data *` | Параметр исходного C-объявления. |
| `label` | `BYTE *` | Параметр исходного C-объявления. |

```c
char * xls_getfcell ( xlsWorkBook * pWB , struct st_cell_data * cell , BYTE * label )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_getfcell(pWB := input_pWB; cell := input_cell; label := input_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xlstool.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L55)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_522df0bb30c79432"></a>
## `xls_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `const char *` | Параметр исходного C-объявления. |
| `charset` | `const char *` | Параметр исходного C-объявления. |

```c
xlsWorkBook * xls_open ( const char * file , const char * charset )
```

Исторический API

**Native result:** `xlsWorkBook *`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_open(file := input_file; charset := input_charset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xls.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L82) · [xls.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L83)


<a id="method-capi_fd9de24b3fa4b246"></a>
## `xls_open_buffer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data` | `const unsigned char *` | Параметр исходного C-объявления. |
| `data_len` | `size_t` | Параметр исходного C-объявления. |
| `charset` | `const char *` | Параметр исходного C-объявления. |
| `outError` | `xls_error_t *` | Параметр исходного C-объявления. |

```c
xlsWorkBook * xls_open_buffer ( const unsigned char * data , size_t data_len , const char * charset , xls_error_t * outError )
```

**Native result:** `xlsWorkBook *`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_open_buffer(data := input_data; data_len := input_data_len; charset := input_charset; outError := input_outError)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xls.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c3173d4f986fb965"></a>
## `xls_open_file`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `file` | `const char *` | Параметр исходного C-объявления. |
| `charset` | `const char *` | Параметр исходного C-объявления. |
| `outError` | `xls_error_t *` | Параметр исходного C-объявления. |

```c
xlsWorkBook * xls_open_file ( const char * file , const char * charset , xls_error_t * outError )
```

Предпочитаемая кодировка API — преобразуйте 16-битные string в электронной таблице в эту битовую кодировку 8 (UTF-8 по умолчанию).

**Native result:** `xlsWorkBook *`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_open_file(file := input_file; charset := input_charset; outError := input_outError)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xls.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L75) · [xls.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L77)


<a id="method-capi_cb8934b986ec8584"></a>
## `xls_parseWorkBook`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pWB` | `xlsWorkBook *` | Параметр исходного C-объявления. |

```c
xls_error_t xls_parseWorkBook ( xlsWorkBook * pWB )
```

**Native result:** `xls_error_t`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_parseWorkBook(pWB := input_pWB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xls.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3dc46c6009dda7cf"></a>
## `xls_parseWorkSheet`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pWS` | `xlsWorkSheet *` | Параметр исходного C-объявления. |

```c
xls_error_t xls_parseWorkSheet ( xlsWorkSheet * pWS )
```

**Native result:** `xls_error_t`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_parseWorkSheet(pWS := input_pWS)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xls.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_57b635c37b2d674b"></a>
## `xls_row`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pWS` | `xlsWorkSheet *` | Параметр исходного C-объявления. |
| `cellRow` | `WORD` | Параметр исходного C-объявления. |

```c
xlsRow * xls_row ( xlsWorkSheet * pWS , WORD cellRow )
```

function полезности

**Native result:** `xlsRow *`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_row(pWS := input_pWS; cellRow := input_cellRow)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xls.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L92) · [xls.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L93)


<a id="method-capi_4a03f59f5356a653"></a>
## `xls_set_formula_hander`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handler` | `xls_formula_handler` | Параметр исходного C-объявления. |

```c
void xls_set_formula_hander ( xls_formula_handler handler )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_set_formula_hander(handler := input_handler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xls.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8a0df3afbdacee4a"></a>
## `xls_showBOF`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `bof` | `BOF *` | Параметр исходного C-объявления. |

```c
void xls_showBOF ( BOF * bof )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_showBOF(bof := input_bof)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xlstool.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b918a3a435f86934"></a>
## `xls_showBookInfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pWB` | `xlsWorkBook *` | Параметр исходного C-объявления. |

```c
void xls_showBookInfo ( xlsWorkBook * pWB )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_showBookInfo(pWB := input_pWB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xlstool.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L48)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c7c4829f272a522e"></a>
## `xls_showCell`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cell` | `struct st_cell_data *` | Параметр исходного C-объявления. |

```c
void xls_showCell ( struct st_cell_data * cell )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_showCell(cell := input_cell)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xlstool.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L51)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_51680f100faddefa"></a>
## `xls_showColinfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `col` | `struct st_colinfo_data *` | Параметр исходного C-объявления. |

```c
void xls_showColinfo ( struct st_colinfo_data * col )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_showColinfo(col := input_col)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xlstool.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L50)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_350c63804c7d8663"></a>
## `xls_showFont`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `font` | `struct st_font_data *` | Параметр исходного C-объявления. |

```c
void xls_showFont ( struct st_font_data * font )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_showFont(font := input_font)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xlstool.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L52)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_61d28ee1b1af92fa"></a>
## `xls_showFormat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `format` | `struct st_format_data *` | Параметр исходного C-объявления. |

```c
void xls_showFormat ( struct st_format_data * format )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_showFormat(format := input_format)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xlstool.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L54)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b1c61a26b91b3cbd"></a>
## `xls_showROW`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `row` | `struct st_row_data *` | Параметр исходного C-объявления. |

```c
void xls_showROW ( struct st_row_data * row )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_showROW(row := input_row)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xlstool.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L49)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dedeebe76c3fb80a"></a>
## `xls_showXF`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `xf` | `XF8 *` | Параметр исходного C-объявления. |

```c
void xls_showXF ( XF8 * xf )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_showXF(xf := input_xf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xlstool.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/libxls/xlstool.h#L53)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_530214781561285b"></a>
## `xls_summaryInfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pWB` | `xlsWorkBook *` | Параметр исходного C-объявления. |

```c
xlsSummaryInfo * xls_summaryInfo ( xlsWorkBook * pWB )
```

http://poi.apache.org/hpsf/internals.html или Google "DocumentSummaryInformation and UserDefined Property Sets" и найдите хиты MSDN.

**Native result:** `xlsSummaryInfo *`.

**Форма вызова:**

```lm2
document\sheet\libxls\xls_summaryInfo(pWB := input_pWB)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [xls.c:1757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/src/xls.c#L1757) · [xls.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libxls/include/xls.h#L89)
