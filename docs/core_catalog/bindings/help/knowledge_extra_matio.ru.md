# knowledge_extra:matio — справка по методам

Закреплённая версия исходников: `1.6.0`. Лицензия: BSD-2-Clause AND CC0-1.0 AND LicenseRef-snprintf-permissive.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_4b7870784a51d670"></a>
## `Mat_CalcSingleSubscript`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rank` | `int` | Ранг переменной |
| `dims` | `const_int_ptr` | Размеры переменной |
| `subs` | `const_int_ptr` | array индексов измерений |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_CalcSingleSubscript ( int rank , const int * dims , const int * subs )
```

Другие function

Вычислить один index из набора значений index

Вычисляет один линейный index (относительно 0) с учетом относительного index 1 для каждого измерения.  В расчетах используется формула, приведенная ниже, где index — это линейный index, s — array длиной RANK, где каждый элемент — это index соответствующего измерения, D — array, элементы которого являются размерами переменной.
[ index = \sum\limits_{k=0}^{RANK-1} [(s_k - 1) \prod\limits_{l=0}^{k} D_l ] ]

**Результат:** Одиночный (линейный) индекс

**Форма вызова [`Mat_CalcSingleSubscript`](../document.lm2#L69359):**

```lm2
document\matrix\matio\Mat_CalcSingleSubscript(input_rank input_dims input_subs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:2180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2180)

Источник: [mat.c:2163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2163) · [matio.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L342) · [matio.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L343)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_1bb3065c6ee5943c"></a>
## `Mat_CalcSingleSubscript2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rank` | `int` | Ранг переменной |
| `dims` | `const_size_t_ptr` | Размеры переменной |
| `subs` | `const_size_t_ptr` | array индексов измерений |
| `index` | `@size_t` | [out] Одиночный (линейный) индекс |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_CalcSingleSubscript2 ( int rank , const size_t * dims , const size_t * subs , size_t * index )
```

Вычислить один индекс из набора значений индекса

Вычисляет один линейный index (относительно 0) с учетом относительного index 1 для каждого измерения.  В расчетах используется формула, приведенная ниже, где index — это линейный index, s — array длиной RANK, где каждый элемент — это index соответствующего измерения, D — array, элементы которого являются размерами переменной.
[ index = \sum\limits_{k=0}^{RANK-1} [(s_k - 1) \prod\limits_{l=0}^{k} D_l ] ]

**Результат:** 0 об успехе

**Форма вызова [`Mat_CalcSingleSubscript2`](../document.lm2#L69393):**

```lm2
document\matrix\matio\Mat_CalcSingleSubscript2(input_rank input_dims input_subs input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:2229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2229)

Источник: [mat.c:2211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2211) · [matio.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L344)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_8495062b4e612b53"></a>
## `Mat_CalcSubscripts`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rank` | `int` | Ранг переменной |
| `dims` | `const_int_ptr` | Размеры переменной |
| `index` | `int` | Линейный index |

**Тип результата LMX:** `@EXTERN_int`.

```c
EXTERN int * Mat_CalcSubscripts ( int rank , const int * dims , int index )
```

Вычислить набор значений индекса из одного (линейного) индекса

Вычисляет index относительно 1 для каждого измерения с учетом линейного index относительно 0.  index вычисляются следующим образом: s — array index измерений, D — array измерений, а index — линейный index.
[ s_k = \lfloor\frac{1}{L} \prod\limits_{l = 0}^{k} D_l\rfloor + 1 ] [ L = index - \sum\limits_{l = k}^{RANK - 1} s_k \prod\limits_{m = 0}^{k} D_m ]

**Результат:** array индексов измерений

**Форма вызова [`Mat_CalcSubscripts`](../document.lm2#L69375):**

```lm2
document\matrix\matio\Mat_CalcSubscripts(input_rank input_dims input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:2272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2272)

Источник: [mat.c:2253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2253) · [matio.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L346)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_08e99f1257bce819"></a>
## `Mat_CalcSubscripts2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rank` | `int` | Ранг переменной |
| `dims` | `const_size_t_ptr` | Размеры переменной |
| `index` | `size_t` | Линейный index |

**Тип результата LMX:** `@EXTERN_size_t`.

```c
EXTERN size_t * Mat_CalcSubscripts2 ( int rank , const size_t * dims , size_t index )
```

Вычислить набор значений индекса из одного (линейного) индекса

Вычисляет index относительно 1 для каждого измерения с учетом линейного index относительно 0.  index вычисляются следующим образом: s — array index измерений, D — array измерений, а index — линейный index.
[ s_k = \lfloor\frac{1}{L} \prod\limits_{l = 0}^{k} D_l\rfloor + 1 ] [ L = index - \sum\limits_{l = k}^{RANK - 1} s_k \prod\limits_{m = 0}^{k} D_m ]

**Результат:** array индексов измерений

**Форма вызова [`Mat_CalcSubscripts2`](../document.lm2#L69409):**

```lm2
document\matrix\matio\Mat_CalcSubscripts2(input_rank input_dims input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:2314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2314)

Источник: [mat.c:2295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2295) · [matio.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L347)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_970060d7a2afaa63"></a>
## `Mat_Close`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | pointer на файл MAT. |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_Close ( mat_t * mat )
```

Закрывает открытый файл Matlab MAT.

Закрывает данный файл Matlab MAT и освобождает всю memory вместе с ним.

**Результат:** 0 об успехе

**Форма вызова [`Mat_Close`](../document.lm2#L69980):**

```lm2
document\matrix\matio\Mat_Close(input_mat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-927)

Источник: [mat.c:919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L919) · [matio.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L276)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_892d5a89fbe4c2b6"></a>
## `Mat_CreateVer`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matname` | `const_char_ptr` | Имя создаваемого файла MAT. |
| `hdr_str` | `const_char_ptr` | Необязательная string заголовка NULL для использования по умолчанию. |
| `mat_file_ver` | `enum_mat_ft` | Версия файла MAT для создания |

**Тип результата LMX:** `@EXTERN_mat_t`.

```c
EXTERN mat_t * Mat_CreateVer ( const char * matname , const char * hdr_str , enum mat_ft mat_file_ver )
```

Создайте новый файл Matlab MAT.

Создает новый файл Matlab MAT.

Пытается создать новый файл Matlab MAT с заданным именем и необязательной string заголовка.  Если string заголовка не указана, используется string по умолчанию, содержащая программное обеспечение, версию и дату.  Если задана string заголовка, в файл записываются не более первых символов 116.
Данная string заголовка не обязательно должна состоять из полных символов 116, но должна заканчиваться NULL.

**Результат:** pointer на файл MAT или NULL, если это не удалось.  Это не простой FILE* и его не следует использовать как таковой.

**Форма вызова [`Mat_CreateVer`](../document.lm2#L69261):**

```lm2
document\matrix\matio\Mat_CreateVer(input_matname input_hdr_str input_mat_file_ver)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-683)

Источник: [mat.c:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L667) · [matio.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L273) · [matio.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L275)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_764572380f522dcf"></a>
## `Mat_Critical`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `format` | `const_char_ptr` | Format string в формате printf. |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `EXTERN_void`.

```c
EXTERN void Mat_Critical ( const char * format , ... ) MATIO_FORMATATTR_PRINTF1
```

**Нативный результат:** `EXTERN void`.

**Форма вызова `Mat_Critical`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [io.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-381)

Источник: [matio.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L257) · [io.c:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L377)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_92577a2fdaafba24"></a>
## `Mat_DebugMessage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `level` | `int` | Debug level. |
| `format` | `const_char_ptr` | Формат message. |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_DebugMessage ( int level , const char * format , ... ) MATIO_FORMATATTR_PRINTF2
```

**Нативный результат:** `EXTERN int`.

**Форма вызова `Mat_DebugMessage`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [io.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-332)

Источник: [matio.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L266) · [io.c:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L329) · [io.c:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L328)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_726c9349a840d28c"></a>
## `Mat_Error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `format` | `const_char_ptr` | Format string в формате printf. |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `EXTERN_MATIO_NORETURN_void`.

```c
EXTERN MATIO_NORETURN void Mat_Error ( const char * format , ... ) MATIO_NORETURNATTR MATIO_FORMATATTR_PRINTF1
```

**Нативный результат:** `EXTERN MATIO_NORETURN void`.

**Форма вызова `Mat_Error`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [io.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-398)

Источник: [matio.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L258) · [io.c:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L394)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_7aace6b0c4141e69"></a>
## `Mat_GetDir`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | pointer на файл MAT. |
| `n` | `@size_t` | [out] Количество переменных в данном файле MAT. |

**Тип результата LMX:** `@EXTERN_char_ptr_const`.

```c
EXTERN char * const * Mat_GetDir ( mat_t * mat , size_t * n )
```

Получает список переменных файла MAT.

Получает список переменных файла MAT.

**Результат:** array имен переменных

**Форма вызова [`Mat_GetDir`](../document.lm2#L69782):**

```lm2
document\matrix\matio\Mat_GetDir(input_mat input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:1046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1046)

Источник: [mat.c:1037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1037) · [matio.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L282)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_628668d4fc2e7f43"></a>
## `Mat_GetFileAccessMode`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@const_mat_t` | pointer на файл MAT. |

**Тип результата LMX:** `EXTERN_enum_mat_acc`.

```c
EXTERN enum mat_acc Mat_GetFileAccessMode ( const mat_t * mat )
```

Получает режим доступа к файлу данного файла MAT.

Получает режим доступа к файлу данного файла MAT.

**Результат:** Режим доступа к файлу MAT

**Форма вызова [`Mat_GetFileAccessMode`](../document.lm2#L69879):**

```lm2
document\matrix\matio\Mat_GetFileAccessMode(input_mat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-981)

Источник: [mat.c:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L973) · [matio.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L278)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_c40510c58bb2f1c4"></a>
## `Mat_GetFilename`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@const_mat_t` | pointer на файл MAT. |

**Тип результата LMX:** `@EXTERN_const_char`.

```c
EXTERN const char * Mat_GetFilename ( const mat_t * mat )
```

Получает имя для данного файла MAT.

Получает имя для данного файла MAT.

**Результат:** MAT имя файла

**Форма вызова [`Mat_GetFilename`](../document.lm2#L69901):**

```lm2
document\matrix\matio\Mat_GetFilename(input_mat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-997)

Источник: [mat.c:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L989) · [matio.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L279)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_5e27162d17a3dbe7"></a>
## `Mat_GetHeader`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@const_mat_t` | pointer на файл MAT. |

**Тип результата LMX:** `@EXTERN_const_char`.

```c
EXTERN const char * Mat_GetHeader ( const mat_t * mat )
```

Получает заголовок для данного файла MAT.

Получает заголовок для данного файла MAT.

**Результат:** Заголовок MAT

**Форма вызова [`Mat_GetHeader`](../document.lm2#L69908):**

```lm2
document\matrix\matio\Mat_GetHeader(input_mat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1013)

Источник: [mat.c:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1005) · [matio.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L280)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_6e2028f0726b0831"></a>
## `Mat_GetLibraryVersion`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `major` | `@int` | pointer для хранения основного номера версии библиотеки. |
| `minor` | `@int` | pointer для хранения дополнительного номера версии библиотеки. |
| `release` | `@int` | pointer для хранения номера версии библиотеки. |

**Тип результата LMX:** `EXTERN_void`.

```c
EXTERN void Mat_GetLibraryVersion ( int * major , int * minor , int * release )
```

Библиотечная function

Получить версию библиотеки

Получает номер версии библиотеки

**Нативный результат:** `EXTERN void`.

**Форма вызова [`Mat_GetLibraryVersion`](../document.lm2#L69968):**

```lm2
document\matrix\matio\Mat_GetLibraryVersion(input_major input_minor input_release)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-657)

Источник: [mat.c:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L649) · [matio.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L251) · [matio.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L252)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_dac68f6e93d5db8a"></a>
## `Mat_GetVersion`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@const_mat_t` | pointer на файл MAT. |

**Тип результата LMX:** `EXTERN_enum_mat_ft`.

```c
EXTERN enum mat_ft Mat_GetVersion ( const mat_t * mat )
```

Получает версию данного файла MAT.

Получает версию данного файла MAT.

**Результат:** Версия файла MAT

**Форма вызова [`Mat_GetVersion`](../document.lm2#L69890):**

```lm2
document\matrix\matio\Mat_GetVersion(input_mat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:1029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1029)

Источник: [mat.c:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1021) · [matio.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L281)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_14a09d69a1866858"></a>
## `Mat_Help`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `helpstr` | `const_char_ptr_array_parameter` | array string с NULL в качестве последнего элемента |

**Тип результата LMX:** `EXTERN_MATIO_NORETURN_void`.

```c
EXTERN MATIO_NORETURN void Mat_Help ( const char * helpstr [ ] )
```

Выводит вспомогательную строку на стандартный вывод и завершает работу со статусом EXIT_SUCCESS (обычно 0).

Выводит array string на стандартный вывод и завершает работу со статусом EXIT_SUCCESS.  array string должен иметь NULL в качестве последнего элемента.

**Нативный результат:** `EXTERN MATIO_NORETURN void`.

**Пример из документации:**

```c
char *helpstr[] = {"My Help string line1","My help string line 2",NULL};
Mat_Help(helpstr);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`Mat_Help`](../document.lm2#L69094):**

```lm2
document\matrix\matio\Mat_Help(input_helpstr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [io.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-420)

Источник: [io.c:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L408) · [matio.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L260)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_145845907154d34d"></a>
## `Mat_LogClose`

### Аргументы

Без аргументов.

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_LogClose ( void )
```

Закрывает систему журналирования

**Нативный результат:** `EXTERN int`.

**Форма вызова [`Mat_LogClose`](../document.lm2#L69858):**

```lm2
document\matrix\matio\Mat_LogClose()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [io.c:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-434)

Источник: [io.c:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L428) · [matio.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L262)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_d8c13f6aae912530"></a>
## `Mat_LogInit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `prog_name` | `const_char_ptr` | Имя программы, инициализирующей function журналирования |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_LogInit ( const char * prog_name )
```

Инициализирует систему журналирования

**Результат:** 0 об успехе

**Форма вызова [`Mat_LogInit`](../document.lm2#L69083):**

```lm2
document\matrix\matio\Mat_LogInit(input_prog_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [io.c:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-450)

Источник: [io.c:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L443) · [matio.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L261)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_ccef6c225b427574"></a>
## `Mat_LogInitFunc`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `prog_name` | `const_char_ptr` | Имя программы, инициализирующей function журналирования |
| `log_func` | `Mat_LogInitFunc_log_func_callback` | pointer на function для ведения журнала |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_LogInitFunc ( const char * prog_name , void ( * log_func ) ( int log_level , const char * message ) )
```

Инициализирует систему журналирования

**Результат:** 0 об успехе

**Форма вызова [`Mat_LogInitFunc`](../document.lm2#L69244):**

```lm2
document\matrix\matio\Mat_LogInitFunc(input_prog_name input_log_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [io.c:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-471)

Источник: [io.c:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L463) · [matio.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L263)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_34106572540ce0cb"></a>
## `Mat_Message`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `format` | `const_char_ptr` | Формат message. |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_Message ( const char * format , ... ) MATIO_FORMATATTR_PRINTF1
```

**Нативный результат:** `EXTERN int`.

**Форма вызова `Mat_Message`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [io.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-307)

Источник: [matio.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L265) · [io.c:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L304)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_a87a9710926dc74f"></a>
## `Mat_Open`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matname` | `const_char_ptr` | Имя файла MAT, который нужно открыть. |
| `mode` | `int` | Режим доступа к файлам (MAT_ACC_RDONLY,MAT_ACC_RDWR,etc). |

**Тип результата LMX:** `@EXTERN_mat_t`.

```c
EXTERN mat_t * Mat_Open ( const char * matname , int mode )
```

Открывает существующий файл Matlab MAT.

Пытается открыть файл Matlab MAT с заданным именем.

**Результат:** pointer на файл MAT или NULL, если это не удалось.  Это не простой FILE* и его не следует использовать как таковой.

**Форма вызова [`Mat_Open`](../document.lm2#L69305):**

```lm2
document\matrix\matio\Mat_Open(input_matname input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-719)

Источник: [mat.c:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L709) · [matio.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L277)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_e4a0fd5db1f648b0"></a>
## `Mat_Rewind`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | pointer на файл MAT. |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_Rewind ( mat_t * mat )
```

Перематывает файл Matlab MAT к первой переменной.

Перематывает файл Matlab MAT к первой переменной.

**Результат:** 0 об успехе

**Форма вызова [`Mat_Rewind`](../document.lm2#L69987):**

```lm2
document\matrix\matio\Mat_Rewind(input_mat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:1128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1128)

Источник: [mat.c:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1120) · [matio.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L283)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_455163f1ae540e99"></a>
## `Mat_SetDebug`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `int` | устанавливает уровень отладки журналирования |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_SetDebug ( int d )
```

Установить parameter отладки

Устанавливает уровень отладки.  Это значение используется программой для определения того, какую информацию следует вывести на экран.

**Нативный результат:** `EXTERN int`.

**Форма вызова [`Mat_SetDebug`](../document.lm2#L69188):**

```lm2
document\matrix\matio\Mat_SetDebug(input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [io.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-293)

Источник: [io.c:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L285) · [matio.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L256)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_a48212b0db5c35bb"></a>
## `Mat_SetVerbose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `verb` | `int` | устанавливает уровень детализации журналирования |
| `s` | `int` | устанавливает уровень молчания при регистрации |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_SetVerbose ( int verb , int s )
```

io.c

Устанавливает подробные parameter

Устанавливает уровень подробностей и уровень молчания.  Эти значения используются программами для определения того, какую информацию следует вывести на экран.

**Нативный результат:** `EXTERN int`.

**Форма вызова [`Mat_SetVerbose`](../document.lm2#L69200):**

```lm2
document\matrix\matio\Mat_SetVerbose(input_verb input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [io.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-277)

Источник: [io.c:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L268) · [matio.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L254) · [matio.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L255)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_3ded817195ca9354"></a>
## `Mat_SizeOf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data_type` | `enum_matio_types` | Перечисление datatype |

**Тип результата LMX:** `EXTERN_size_t`.

```c
EXTERN size_t Mat_SizeOf ( enum matio_types data_type )
```

Вычислить размер datatype MAT

**Результат:** размер datatype в byte

**Форма вызова [`Mat_SizeOf`](../document.lm2#L69166):**

```lm2
document\matrix\matio\Mat_SizeOf(input_data_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [io.c:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-507)

Источник: [io.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L500) · [matio.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L269)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_27196d4aa267f7d1"></a>
## `Mat_SizeOfClass`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `class_type` | `int` | type class Matlab (MAT_C_*) |

**Тип результата LMX:** `EXTERN_size_t`.

```c
EXTERN size_t Mat_SizeOfClass ( int class_type )
```

Возвращает размер class Matlab.

Возвращает размер (в byte) class Matlab class_type.

**Результат:** Размер class

**Форма вызова [`Mat_SizeOfClass`](../document.lm2#L69178):**

```lm2
document\matrix\matio\Mat_SizeOfClass(input_class_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:1156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1156)

Источник: [mat.c:1148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1148) · [matio.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L270)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_62bdea1956fd1b3b"></a>
## `Mat_VarAddStructField`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `@matvar_t` | pointer на переменную Structure MAT |
| `fieldname` | `const_char_ptr` | Имя добавляемого field |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_VarAddStructField ( matvar_t * matvar , const char * fieldname )
```

Добавляет field в structure

Добавляет данное field в structure. field должны представлять собой array pointer matvar_t того же размера, что и structure (т. е. field 1 на каждый элемент structure).

**Результат:** 0 об успехе

устарело: вместо этого используйте Mat_VarAddStructField2.

**Форма вызова [`Mat_VarAddStructField`](../document.lm2#L69796):**

```lm2
document\matrix\matio\Mat_VarAddStructField(input_matvar input_fieldname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [matvar_struct.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-131)

Источник: [matvar_struct.c:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L119) · [matio.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L304)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_23f1404b2baccebe"></a>
## `Mat_VarCalloc`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarCalloc ( void )
```

MAT переменные function

Выделяет memory для нового matvar_t и инициализирует все field.

**Нативный результат:** `EXTERN matvar_t *`.

**Форма вызова [`Mat_VarCalloc`](../document.lm2#L69867):**

```lm2
document\matrix\matio\Mat_VarCalloc()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [mat.c:1202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1202)

Источник: [mat.c:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1196) · [matio.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L285) · [matio.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L286)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_0bc89ff60791ba18"></a>
## `Mat_VarCreate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const_char_ptr` | Имя создаваемой переменной |
| `class_type` | `enum_matio_classes` | type class переменной в Matlab (один из class mx) |
| `data_type` | `enum_matio_types` | datatype переменной (один из type MAT_T_) |
| `rank` | `int` | Ранг переменной |
| `dims` | `const_size_t_ptr` | array размерностей переменной ранга размера |
| `data` | `const_void_ptr` | pointer на данные |
| `opt` | `int` | 0, или поразрядно, или из следующих вариантов: - MAT_F_DONT_COPY_DATA, чтобы просто использовать pointer на данные, а не копировать сами данные. Обратите внимание, что pointer не должен освобождаться, пока вы не закончите работу с переменной mat.  function Mat_VarFree не освобождает данные, созданные с помощью MAT_F_DONT_COPY_DATA, поэтому освободите их самостоятельно. - MAT_F_COMPLEX, чтобы указать, что данные являются сложными.  Переменная данных должна быть pointer на type mat_complex_split_t. - MAT_F_GLOBAL, чтобы назначить переменную как глобальную переменную. - MAT_F_LOGICAL, чтобы указать, что это логическая переменная. |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarCreate ( const char * name , enum matio_classes class_type , enum matio_types data_type , int rank , const size_t * dims , const void * data , int opt )
```

Создает переменную MAT с заданным именем и (необязательно) данными.

Создает переменную MAT, которую можно записать в файл Matlab MAT с заданным именем, datatype, размерами и данными.  Ранг всегда должен быть 2 или выше.
т.е. скалярные значения будут иметь Rank=2 и dims[2] = {1,1}.  datatype — один из type MAT_T.  MAT добавляет MAT_T_STRUCT и MAT_T_CELL для создания structure и array ячеек соответственно.  Для MAT_T_STRUCT данные должны быть
NULL завершаемый array переменных matvar_t * (т.е. для structure 3x2 с field 10 должны быть переменные 61 matvar_t * , где последней является NULL).  Для array ячеек завершение NULL не требуется.  Таким образом, чтобы создать array ячеек размером 3x2, данными будет адрес array переменных 6
matvar_t * .

пример:
Чтобы создать structure размером 3x2 с field 3:

пример:
Чтобы создать array ячеек размером 3x2:

**Результат:** Переменная MAT, которую можно записать в файл или использовать иным образом.

**Пример из документации:**

```c
    int rank=2, dims[2] = {3,2}, nfields = 3;
    matvar_t **vars;

    vars = malloc((3*2*nfields+1)*sizeof(matvar_t *));
    vars[0]             = Mat_VarCreate(...);
       :
    vars[3*2*nfields-1] = Mat_VarCreate(...);
    vars[3*2*nfields]   = NULL;
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Пример из документации:**

```c
    int rank=2, dims[2] = {3,2};
    matvar_t **vars;

    vars = malloc(3*2*sizeof(matvar_t *));
    vars[0]             = Mat_VarCreate(...);
       :
    vars[5] = Mat_VarCreate(...);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`Mat_VarCreate`](../document.lm2#L69290):**

```lm2
document\matrix\matio\Mat_VarCreate(input_name input_class_type input_data_type input_rank input_dims input_data input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:1308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1308)

Источник: [mat.c:1251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1251) · [matio.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L287)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_c3526c350f5e7f2a"></a>
## `Mat_VarCreateStruct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const_char_ptr` | Имя создаваемой структурной переменной |
| `rank` | `int` | Ранг переменной |
| `dims` | `const_size_t_ptr` | array размерностей переменной ранга размера |
| `fields` | `const_char_ptr_const_ptr` | array имен полей `nfields` |
| `nfields` | `uint` | Количество field в structure |

**Тип результата LMX:** `@EXTERN_MATIO_DEPRECATED_matvar_t`.

```c
EXTERN MATIO_DEPRECATED matvar_t * Mat_VarCreateStruct ( const char * name , int rank , const size_t * dims , const char * const * fields , unsigned nfields )
```

Создает переменную structure MATLAB с заданным именем и field.

**Результат:** pointer на переменную новой structure MATLAB в случае успеха, NULL в случае ошибки.

**Форма вызова [`Mat_VarCreateStruct`](../document.lm2#L69343):**

```lm2
document\matrix\matio\Mat_VarCreateStruct(input_name input_rank input_dims input_fields input_nfields)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [matvar_struct.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-91)

Источник: [matvar_struct.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L80) · [matio.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L290)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_73592af256724ed5"></a>
## `Mat_VarCreateStruct2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const_char_ptr` | Имя создаваемой структурной переменной |
| `rank` | `int` | Ранг переменной |
| `dims` | `const_size_t_ptr` | array размерностей переменной ранга размера |
| `fields` | `const_char_ptr_const_ptr` | NULL-заканчивающийся array имен полей |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarCreateStruct2 ( const char * name , int rank , const size_t * dims , const char * const * fields )
```

Создает переменную structure MATLAB с заданным именем и field.

**Результат:** pointer на переменную новой structure MATLAB в случае успеха, NULL в случае ошибки.

**Форма вызова [`Mat_VarCreateStruct2`](../document.lm2#L69323):**

```lm2
document\matrix\matio\Mat_VarCreateStruct2(input_name input_rank input_dims input_fields)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [matvar_struct.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-107)

Источник: [matvar_struct.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L97) · [matio.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L293)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_237f5b0c5033445d"></a>
## `Mat_VarDelete`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | pointer на файловую structure mat_t |
| `name` | `const_char_ptr` | Имя переменной, которую нужно удалить |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_VarDelete ( mat_t * mat , const char * name )
```

Удаляет переменную из файла

**Результат:** 0 об успехе

**Форма вызова [`Mat_VarDelete`](../document.lm2#L69628):**

```lm2
document\matrix\matio\Mat_VarDelete(input_mat input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:1597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1597)

Источник: [mat.c:1589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1589) · [matio.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L295)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_7208cb418400d258"></a>
## `Mat_VarDuplicate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `@const_matvar_t` | pointer на structure matvar_t, которую нужно продублировать |
| `opt` | `int` | 0 выполняет неглубокий дубликат и присваивает только pointer данных дублированному array.  1 выполнит глубокое дублирование и фактически дублирует содержимое данных.  Предупреждение. Если вы выполните поверхностное копирование и освободите обе structure, данные будут освобождены дважды, а memory будет повреждена.  Это может быть исправлено в более поздней версии. |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarDuplicate ( const matvar_t * in , int opt )
```

Дублирует structure matvar_t.

Предоставляет чистую function для дублирования structure matvar_t.

**Результат:** pointer на дублированную structure matvar_t.

**Форма вызова [`Mat_VarDuplicate`](../document.lm2#L69516):**

```lm2
document\matrix\matio\Mat_VarDuplicate(input_in input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:1749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1749)

Источник: [mat.c:1736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1736) · [matio.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L296)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_d28005bff9ff7151"></a>
## `Mat_VarFree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `@matvar_t` | pointer на structure matvar_t |

**Тип результата LMX:** `EXTERN_void`.

```c
EXTERN void Mat_VarFree ( matvar_t * matvar )
```

Освобождает всю выделенную memory, связанную со structure.

Освобождает memory, используемую переменной MAT.  Освобождает данные, связанные с переменной MAT, если она не NULL и MAT_F_DONT_COPY_DATA не использовалась.

**Нативный результат:** `EXTERN void`.

**Форма вызова [`Mat_VarFree`](../document.lm2#L70016):**

```lm2
document\matrix\matio\Mat_VarFree(input_matvar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:1984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1984)

Источник: [mat.c:1976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1976) · [matio.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L297)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_791506cf277c7a8a"></a>
## `Mat_VarGetCell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `@const_matvar_t` | pointer на переменную MAT Cell Array |
| `index` | `int` | линейный index возвращаемой ячейки |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetCell ( const matvar_t * matvar , int index )
```

Возвращает pointer на array ячеек по определенному index.

Возвращает pointer на field array ячеек по заданному относительному index 1.
Файл MAT должен быть файлом Matlab версии 5.

**Результат:** pointer на field array ячеек в случае успеха, NULL в случае ошибки.

**Форма вызова [`Mat_VarGetCell`](../document.lm2#L69529):**

```lm2
document\matrix\matio\Mat_VarGetCell(input_matvar input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [matvar_cell.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=ru#line-23)

Источник: [matvar_cell.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L13) · [matio.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L298)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_239ec5a73ac5ce57"></a>
## `Mat_VarGetCells`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `@const_matvar_t` | Переменная Matlab Cell Array |
| `start` | `const_int_ptr` | вектор ранга длины с начальными координатами относительно 0 для каждого измерения. |
| `stride` | `const_int_ptr` | вектор ранга длины с stride для каждого измерения. |
| `edge` | `const_int_ptr` | вектор ранга длины с количеством элементов для чтения в каждом измерении. |

**Тип результата LMX:** `@@EXTERN_matvar_t`.

```c
EXTERN matvar_t * * Mat_VarGetCells ( const matvar_t * matvar , const int * start , const int * stride , const int * edge )
```

Индексирует array ячеек

Находит ячейки array ячеек по началу, stride и краю для каждой.
измерение.  Ячейки помещаются в array pointer.  Ячейки освобождаться не должны, но array pointer должен быть освобожден.  Если необходимы копии, используйте Mat_VarDuplicate для каждой ячейки.

Обратите внимание, что эта function ограничена array structure ранга меньше 10.

**Результат:** array pointer на ячейки

**Форма вызова [`Mat_VarGetCells`](../document.lm2#L69479):**

```lm2
document\matrix\matio\Mat_VarGetCells(input_matvar input_start input_stride input_edge)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [matvar_cell.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=ru#line-62)

Источник: [matvar_cell.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L42) · [matio.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L299)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_cd8ffccbfb291340"></a>
## `Mat_VarGetCellsLinear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `@const_matvar_t` | Переменная Matlab Cell Array |
| `start` | `int` | стартовый index |
| `stride` | `int` | шагать |
| `edge` | `int` | Количество ячеек, которое нужно получить |

**Тип результата LMX:** `@@EXTERN_matvar_t`.

```c
EXTERN matvar_t * * Mat_VarGetCellsLinear ( const matvar_t * matvar , int start , int stride , int edge )
```

Индексирует array ячеек

Находит ячейки array ячеек по линейному индексу начала, stride и края.
Ячейки помещаются в array pointer.  Сами ячейки не должны освобождаться, поскольку они являются частью исходного array ячеек, но array pointer должен быть освобожден.  Если необходимы копии, используйте Mat_VarDuplicate для каждой ячейки.
Версия файла MAT должна быть 5.

**Результат:** array pointer на ячейки

**Форма вызова [`Mat_VarGetCellsLinear`](../document.lm2#L69559):**

```lm2
document\matrix\matio\Mat_VarGetCellsLinear(input_matvar input_start input_stride input_edge)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [matvar_cell.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=ru#line-147)

Источник: [matvar_cell.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L132) · [matio.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L301)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_04da0cb78b52aa8b"></a>
## `Mat_VarGetClassName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `@const_matvar_t` | pointer на structure matvar_t |

**Тип результата LMX:** `@EXTERN_const_char`.

```c
EXTERN const char * Mat_VarGetClassName ( const matvar_t * matvar )
```

Возвращает имя class MCOS для непрозрачной/объектной переменной.

**Результат:** string имени class или NULL, если это не переменная MCOS.

**Форма вызова [`Mat_VarGetClassName`](../document.lm2#L69953):**

```lm2
document\matrix\matio\Mat_VarGetClassName(input_matvar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:2649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2649)

Источник: [mat.c:2642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2642) · [matio.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L317)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_9c415487db8ccc25"></a>
## `Mat_VarGetNumberOfFields`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `@const_matvar_t` | structure переменной Matlab |

**Тип результата LMX:** `EXTERN_unsigned`.

```c
EXTERN unsigned Mat_VarGetNumberOfFields ( const matvar_t * matvar )
```

Возвращает количество field в структурной переменной

Возвращает количество field в заданной structure.

**Результат:** Количество field

**Форма вызова [`Mat_VarGetNumberOfFields`](../document.lm2#L69931):**

```lm2
document\matrix\matio\Mat_VarGetNumberOfFields(input_matvar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [matvar_struct.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-192)

Источник: [matvar_struct.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L184) · [matio.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L303)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_566426dd470ad09a"></a>
## `Mat_VarGetSize`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `@const_matvar_t` | переменная Matlab |

**Тип результата LMX:** `EXTERN_size_t`.

```c
EXTERN size_t Mat_VarGetSize ( const matvar_t * matvar )
```

Вычисляет размер переменной Matlab в byte

**Результат:** размер переменной в byte или 0 в случае ошибки

**Форма вызова [`Mat_VarGetSize`](../document.lm2#L69920):**

```lm2
document\matrix\matio\Mat_VarGetSize(input_matvar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:2346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2346)

Источник: [mat.c:2339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2339) · [matio.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L302)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_7a91f8e86d57b5b4"></a>
## `Mat_VarGetStructField`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `@const_matvar_t` | pointer на переменную Structure MAT |
| `name_or_index` | `@` | Имя field или index field, относительный к 1. Если index используется, он должен быть адресом integer переменной, значением которой является номер index. |
| `opt` | `int` | MAT_BY_NAME, если name_or_index — это имя, или MAT_BY_INDEX, если index был передан. |
| `index` | `int` | линейный index structure для нахождения field |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetStructField ( const matvar_t * matvar , void * name_or_index , int opt , int index )
```

Находит field structure

Возвращает pointer на field structure по заданному относительному index 0.

**Результат:** pointer на field structure в случае успеха, NULL в случае ошибки.

**Форма вызова [`Mat_VarGetStructField`](../document.lm2#L69598):**

```lm2
document\matrix\matio\Mat_VarGetStructField(input_matvar input_name_or_index input_opt input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [matvar_struct.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-325)

Источник: [matvar_struct.c:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L311) · [matio.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L310)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_1d71c3566bddee65"></a>
## `Mat_VarGetStructFieldByIndex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `@const_matvar_t` | pointer на переменную Structure MAT |
| `field_index` | `size_t` | 0 — относительный index field. |
| `index` | `size_t` | линейный index array structure |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetStructFieldByIndex ( const matvar_t * matvar , size_t field_index , size_t index )
```

Находит field structure по index field

Возвращает pointer на field structure по заданному относительному index 0.

**Результат:** pointer на field structure в случае успеха, NULL в случае ошибки.

**Форма вызова [`Mat_VarGetStructFieldByIndex`](../document.lm2#L69614):**

```lm2
document\matrix\matio\Mat_VarGetStructFieldByIndex(input_matvar input_field_index input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [matvar_struct.c:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-235)

Источник: [matvar_struct.c:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L225) · [matio.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L306)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_f2d2e7cebbf0bc28"></a>
## `Mat_VarGetStructFieldByName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `@const_matvar_t` | pointer на переменную Structure MAT |
| `field_name` | `const_char_ptr` | Имя field structure |
| `index` | `size_t` | линейный index array structure |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetStructFieldByName ( const matvar_t * matvar , const char * field_name , size_t index )
```

Находит field structure по имени field

Возвращает pointer на field structure по заданному относительному index 0.

**Результат:** pointer на field structure в случае успеха, NULL в случае ошибки.

**Форма вызова [`Mat_VarGetStructFieldByName`](../document.lm2#L69461):**

```lm2
document\matrix\matio\Mat_VarGetStructFieldByName(input_matvar input_field_name input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [matvar_struct.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-275)

Источник: [matvar_struct.c:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L265) · [matio.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L308)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_3f3a7e3d35995321"></a>
## `Mat_VarGetStructFieldnames`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `@const_matvar_t` | structure переменной Matlab |

**Тип результата LMX:** `@EXTERN_char_ptr_const`.

```c
EXTERN char * const * Mat_VarGetStructFieldnames ( const matvar_t * matvar )
```

Возвращает имена полей структурной переменной

Возвращает имена полей для данной structure. Возвращенные pointer являются внутренними по отношению к structure и не должны быть освобождены.

**Результат:** array имен полей

**Форма вызова [`Mat_VarGetStructFieldnames`](../document.lm2#L69942):**

```lm2
document\matrix\matio\Mat_VarGetStructFieldnames(input_matvar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [matvar_struct.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-214)

Источник: [matvar_struct.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L205) · [matio.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L305)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_33d85b3493421b06"></a>
## `Mat_VarGetStructs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `@const_matvar_t` | structure переменной Matlab |
| `start` | `const_int_ptr` | вектор ранга длины с начальными координатами относительно 0 для каждого измерения. |
| `stride` | `const_int_ptr` | вектор ранга длины с stride для каждого измерения. |
| `edge` | `const_int_ptr` | вектор ранга длины с количеством элементов для чтения в каждом измерении. |
| `copy_fields` | `int` | 1, чтобы скопировать field, 0, чтобы просто установить на них pointer. |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetStructs ( const matvar_t * matvar , const int * start , const int * stride , const int * edge , int copy_fields )
```

Индексирует structure

Находит structure array structure по началу, stride и краю для каждого измерения.  structure помещаются в новый array structure.  Если copy_fields не равен нулю, индексированные structure копируются и должны быть освобождены, но если copy_fields равен нулю, индексированные structure представляют собой мелкие дубликаты оригинала с сохраненной memory и должны быть освобождены.

Обратите внимание, что эта function ограничена array structure с рангом ниже 10.

**Результат:** Новый array structure с field, индексированными от `matvar.`.

**Форма вызова [`Mat_VarGetStructs`](../document.lm2#L69499):**

```lm2
document\matrix\matio\Mat_VarGetStructs(input_matvar input_start input_stride input_edge input_copy_fields)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [matvar_struct.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-374)

Источник: [matvar_struct.c:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L352) · [matio.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L312)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_177def12c9bebcc3"></a>
## `Mat_VarGetStructsLinear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `@const_matvar_t` | structure переменной Matlab |
| `start` | `int` | стартовый index (0-относительно) |
| `stride` | `int` | stride (1 считывает последовательные элементы) |
| `edge` | `int` | Количество элементов для чтения |
| `copy_fields` | `int` | 1, чтобы скопировать field, 0, чтобы просто установить на них pointer. |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetStructsLinear ( const matvar_t * matvar , int start , int stride , int edge , int copy_fields )
```

Индексирует structure

Находит structure array structure по одному (линейному) началу, stride и краю.  structure помещаются в новый array structure.  Если copy_fields не равен нулю, индексированные structure копируются и должны быть освобождены, но если copy_fields равен нулю, индексированные structure представляют собой мелкие дубликаты оригинала с сохраненной memory и должны быть освобождены.
Версия файла MAT должна быть 5.

**Результат:** Новая structure с field, проиндексированными из matvar.

**Форма вызова [`Mat_VarGetStructsLinear`](../document.lm2#L69579):**

```lm2
document\matrix\matio\Mat_VarGetStructsLinear(input_matvar input_start input_stride input_edge input_copy_fields)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [matvar_struct.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-499)

Источник: [matvar_struct.c:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L482) · [matio.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L314)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_e2d36f969794f612"></a>
## `Mat_VarPrint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `@const_matvar_t` | pointer на structure matvar_t |
| `printdata` | `int` | установите значение 1, если данные переменных должны быть напечатаны, иначе 0 |

**Тип результата LMX:** `EXTERN_void`.

```c
EXTERN void Mat_VarPrint ( const matvar_t * matvar , int printdata )
```

Печатает переменную информацию

Выводит в стандартный формат значения structure `matvar_t`.

**Нативный результат:** `EXTERN void`.

**Форма вызова [`Mat_VarPrint`](../document.lm2#L69541):**

```lm2
document\matrix\matio\Mat_VarPrint(input_matvar input_printdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:2481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2481)

Источник: [mat.c:2473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2473) · [matio.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L316)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_bf36a80a4343004e"></a>
## `Mat_VarRead`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | pointer на файл MAT. |
| `name` | `const_char_ptr` | Имя переменной для чтения |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarRead ( mat_t * mat , const char * name )
```

Считывает переменную с заданным именем из файла MAT.

Считывает следующую переменную в файле Matlab MAT.

**Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

**Форма вызова [`Mat_VarRead`](../document.lm2#L69641):**

```lm2
document\matrix\matio\Mat_VarRead(input_mat input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:2941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2941)

Источник: [mat.c:2931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2931) · [matio.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L318)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_31f6e2ce10ae92fc"></a>
## `Mat_VarReadData`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | MAT файл для чтения данных. |
| `matvar` | `@matvar_t` | MAT информация о переменной |
| `data` | `@` | pointer для хранения данных (должен быть предварительно выделен) |
| `start` | `const_int_ptr` | array стартовых index |
| `stride` | `const_int_ptr` | stride данных |
| `edge` | `const_int_ptr` | array, определяющий число для чтения в каждом направлении |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_VarReadData ( mat_t * mat , matvar_t * matvar , void * data , const int * start , const int * stride , const int * edge )
```

Считывает переменные данные MAT из файла.

Считывает данные из переменной MAT.  Переменная должна быть прочитана Mat_VarReadInfo.

**Результат:** 0 об успехе

**Форма вызова [`Mat_VarReadData`](../document.lm2#L69746):**

```lm2
document\matrix\matio\Mat_VarReadData(input_mat input_matvar input_data input_start input_stride input_edge)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:2675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2675)

Источник: [mat.c:2661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2661) · [matio.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L319)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_f90828da1c2361cb"></a>
## `Mat_VarReadDataAll`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | pointer файловой structure Matlab MAT |
| `matvar` | `@matvar_t` | Переменная, данные которой необходимо прочитать |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_VarReadDataAll ( mat_t * mat , matvar_t * matvar )
```

Считывает все данные для переменной Matlab.

Выделяет memory и считывает данные для данной переменной Matlab.

**Результат:** ненулевое значение в случае ошибки

**Форма вызова [`Mat_VarReadDataAll`](../document.lm2#L69688):**

```lm2
document\matrix\matio\Mat_VarReadDataAll(input_mat input_matvar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:2727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2727)

Источник: [mat.c:2718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2718) · [matio.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L321)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_9873043966bb4106"></a>
## `Mat_VarReadDataLinear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | MAT файл для чтения данных. |
| `matvar` | `@matvar_t` | MAT информация о переменной |
| `data` | `@` | pointer для хранения данных (должен быть предварительно выделен) |
| `start` | `int` | стартовый index |
| `stride` | `int` | stride данных |
| `edge` | `int` | количество элементов для чтения |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_VarReadDataLinear ( mat_t * mat , matvar_t * matvar , void * data , int start , int stride , int edge )
```

Считывает подмножество переменной MAT, используя индексацию 1-D.

Считывает данные из переменной MAT, используя линейный (1-D) режим индексации. Переменная должна быть прочитана Mat_VarReadInfo.

**Результат:** 0 об успехе

**Форма вызова [`Mat_VarReadDataLinear`](../document.lm2#L69768):**

```lm2
document\matrix\matio\Mat_VarReadDataLinear(input_mat input_matvar input_data input_start input_stride input_edge)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:2753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2753)

Источник: [mat.c:2739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2739) · [matio.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L322)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_b00ed6a7aa741087"></a>
## `Mat_VarReadInfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | pointer на файл MAT. |
| `name` | `const_char_ptr` | Имя переменной для чтения |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarReadInfo ( mat_t * mat , const char * name )
```

Считывает информацию о переменной с заданным именем из файла MAT.

Считывает информацию именованной переменной (или следующей переменной, если имя NULL) (class, комплекс flag/глобальный/логический, ранг, размеры и имя) из файла Matlab MAT.

**Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

**Форма вызова [`Mat_VarReadInfo`](../document.lm2#L69649):**

```lm2
document\matrix\matio\Mat_VarReadInfo(input_mat input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:2875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2875)

Источник: [mat.c:2863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2863) · [matio.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L324)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_220bffe162dc5319"></a>
## `Mat_VarReadNext`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | pointer на файл MAT. |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarReadNext ( mat_t * mat )
```

Считывает следующую переменную в файле MAT.

Считывает следующую переменную в файле Matlab MAT.

**Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

**Форма вызова [`Mat_VarReadNext`](../document.lm2#L69998):**

```lm2
document\matrix\matio\Mat_VarReadNext(input_mat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:2989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2989)

Источник: [mat.c:2980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2980) · [matio.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L325)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_a07a016d3b1b45d7"></a>
## `Mat_VarReadNextInfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | pointer на файл MAT. |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarReadNextInfo ( mat_t * mat )
```

Считывает информацию о следующей переменной в файле MAT.

Считывает информацию о следующей переменной (class, комплексные/глобальные/логические flag, ранг, размеры, имя и т. д.) из файла Matlab MAT. После чтения файл MAT располагается после текущей переменной.

**Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

**Форма вызова [`Mat_VarReadNextInfo`](../document.lm2#L70005):**

```lm2
document\matrix\matio\Mat_VarReadNextInfo(input_mat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:2806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2806)

Источник: [mat.c:2795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2795) · [matio.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L327)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_ffb737e24610a0ad"></a>
## `Mat_VarReadNextInfoPredicate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | pointer на файл MAT. |
| `pred` | `mat_iter_pred_t` | callback пользователя |
| `user_data` | `const_void_ptr` | Пользовательские данные, которые будут переданы в callback |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarReadNextInfoPredicate ( mat_t * mat , mat_iter_pred_t pred , const void * user_data )
```

Считывает информацию следующей переменной в отфильтрованном файле MAT.

Считывает информацию о следующей переменной (class, комплексные/глобальные/логические flag, ранг, размеры, имя и т. д.) из файла Matlab MAT. Вызывает callback пользователя, чтобы проверить, где переменная должна быть полностью прочитана или пропущена.
Если пропущено, пытается прочитать следующее до принятия или EOF.
После чтения файл MAT располагается после текущей переменной.

**Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

**Форма вызова [`Mat_VarReadNextInfoPredicate`](../document.lm2#L69665):**

```lm2
document\matrix\matio\Mat_VarReadNextInfoPredicate(input_mat input_pred input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:2826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2826)

Источник: [mat.c:2811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2811) · [matio.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L328)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_66feeedd1079788b"></a>
## `Mat_VarReadNextPredicate`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | pointer на файл MAT. |
| `pred` | `mat_iter_pred_t` | Необязательный обработчик отбора переменных по имени и пользовательскому контексту; нулевой результат пропускает переменную, а нулевой указатель принимает все. † |
| `user_data` | `const_void_ptr` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarReadNextPredicate ( mat_t * mat , mat_iter_pred_t pred , const void * user_data )
```

Считывает следующую переменную в отфильтрованном файле MAT.

Считывает следующую переменную в файле Matlab MAT. Вызывает callback пользователя, чтобы проверить, где переменная должна быть полностью прочитана или пропущена.
Если пропущено, пытается прочитать следующее до принятия или EOF.

**Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

**Форма вызова [`Mat_VarReadNextPredicate`](../document.lm2#L69674):**

```lm2
document\matrix\matio\Mat_VarReadNextPredicate(input_mat input_pred input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:3006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-3006)

Источник: [mat.c:2994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2994) · [matio.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L326)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_0af762344c187dc4"></a>
## `Mat_VarSetCell`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `@matvar_t` | pointer на переменную array ячеек |
| `index` | `int` | 0 — относительный линейный index устанавливаемой ячейки. |
| `cell` | `@matvar_t` | pointer на ячейку для установки |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarSetCell ( matvar_t * matvar , int index , matvar_t * cell )
```

Устанавливает элемент array ячеек по определенному index

Устанавливает элемент array ячеек по заданному относительному index 0 в `cell.`.

**Результат:** pointer на предыдущий элемент ячейки или NULL, если предыдущего элемента ячейки не было или произошла ошибка.

**Форма вызова [`Mat_VarSetCell`](../document.lm2#L69830):**

```lm2
document\matrix\matio\Mat_VarSetCell(input_matvar input_index input_cell)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [matvar_cell.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=ru#line-181)

Источник: [matvar_cell.c:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L170) · [matio.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L330)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_2316a516b93fd30b"></a>
## `Mat_VarSetStructFieldByIndex`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `@matvar_t` | pointer на переменную structure MAT |
| `field_index` | `size_t` | 0 — относительный index field. |
| `index` | `size_t` | линейный index array structure |
| `field` | `@matvar_t` | Новая переменная field |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarSetStructFieldByIndex ( matvar_t * matvar , size_t field_index , size_t index , matvar_t * field )
```

Устанавливает field structure в заданную переменную

Устанавливает field structure, заданное index относительного field 0 field_index для данного index относительной structure 0 `index`, в field.

**Результат:** pointer на предыдущее field (NULL, если предыдущего field нет)

**Форма вызова [`Mat_VarSetStructFieldByIndex`](../document.lm2#L69848):**

```lm2
document\matrix\matio\Mat_VarSetStructFieldByIndex(input_matvar input_field_index input_index input_field)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [matvar_struct.c:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-569)

Источник: [matvar_struct.c:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L556) · [matio.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L331)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_910c71733fbca6f6"></a>
## `Mat_VarSetStructFieldByName`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `@matvar_t` | pointer на переменную Structure MAT |
| `field_name` | `const_char_ptr` | Имя field structure |
| `index` | `size_t` | линейный index array structure |
| `field` | `@matvar_t` | Новая переменная field |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarSetStructFieldByName ( matvar_t * matvar , const char * field_name , size_t index , matvar_t * field )
```

Устанавливает field structure в заданную переменную

Устанавливает указанное имя field structure в заданном field 0 относительно `index`.

**Результат:** pointer на предыдущее field (NULL, если предыдущего field нет)

**Форма вызова [`Mat_VarSetStructFieldByName`](../document.lm2#L69814):**

```lm2
document\matrix\matio\Mat_VarSetStructFieldByName(input_matvar input_field_name input_index input_field)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [matvar_struct.c:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-609)

Источник: [matvar_struct.c:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L597) · [matio.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L333)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_a687c0f2eaeb2bc7"></a>
## `Mat_VarWrite`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | MAT файл для записи. |
| `matvar` | `@matvar_t` | MAT переменная информация для записи |
| `compress` | `enum_matio_compression` | Сжимать или нет данные (действительно только для файлов и переменных версий 5 и 7.3 MAT  и переменных с числовыми данными) |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_VarWrite ( mat_t * mat , matvar_t * matvar , enum matio_compression compress )
```

Записывает заданную переменную MAT в файл MAT.

Записывает информацию переменной MAT, хранящуюся в matvar, в данный файл MAT.
Переменная будет записана в конец файла.

**Результат:** 0 об успехе

**Форма вызова [`Mat_VarWrite`](../document.lm2#L69705):**

```lm2
document\matrix\matio\Mat_VarWrite(input_mat input_matvar input_compress)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:3101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-3101)

Источник: [mat.c:3088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3088) · [matio.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L335)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_f8f3ed7c2c0ac8c4"></a>
## `Mat_VarWriteAppend`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | MAT файл для записи. |
| `matvar` | `@matvar_t` | MAT переменная информация для записи |
| `compress` | `enum_matio_compression` | Сжимать или нет данные (действительно только для файлов и переменных версии 7.3 MAT  с числовыми данными) |
| `dim` | `int` | измерение для добавления данных (действительно только для файлов версии 7.3 MAT  и переменных с числовыми данными) |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_VarWriteAppend ( mat_t * mat , matvar_t * matvar , enum matio_compression compress , int dim )
```

Записывает/добавляет данную переменную MAT в файл версии 7.3 MAT .

Записывает числовые данные переменной MAT, хранящиеся в matvar, в заданный файл MAT. Переменная будет записана в конец файла, если она еще не существует или добавлена ​​к существующей переменной.

**Результат:** 0 об успехе

**Форма вызова [`Mat_VarWriteAppend`](../document.lm2#L69724):**

```lm2
document\matrix\matio\Mat_VarWriteAppend(input_mat input_matvar input_compress input_dim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:3198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-3198)

Источник: [mat.c:3183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3183) · [matio.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L336)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_dc8135c294f75046"></a>
## `Mat_VarWriteData`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@const_mat_t` | MAT файл для записи. |
| `matvar` | `@matvar_t` | MAT переменная информация для записи |
| `data` | `@` | pointer на данные для записи |
| `start` | `const_int_ptr` | array стартовых index |
| `stride` | `const_int_ptr` | stride данных |
| `edge` | `const_int_ptr` | array, определяющий число для чтения в каждом направлении |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_VarWriteData ( const mat_t * mat , matvar_t * matvar , void * data , const int * start , const int * stride , const int * edge )
```

Записывает данные в переменную MAT.

Записывает данные в переменную MAT.  Переменная должна быть предварительно записана с помощью Mat_VarWriteInfo.

**Результат:** 1

устарел:
см.: Mat_VarWrite/Mat_VarWriteAppend

**Форма вызова [`Mat_VarWriteData`](../document.lm2#L69445):**

```lm2
document\matrix\matio\Mat_VarWriteData(input_mat input_matvar input_data input_start input_stride input_edge)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:3078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-3078)

Источник: [mat.c:3062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3062) · [matio.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L339)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_8fe1b55b76e3e58b"></a>
## `Mat_VarWriteInfo`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@const_mat_t` | MAT файл для записи. |
| `matvar` | `@matvar_t` | MAT переменная информация для записи |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_VarWriteInfo ( const mat_t * mat , matvar_t * matvar )
```

Записывает заданную переменную MAT в файл MAT.

Записывает информацию переменной MAT, хранящуюся в matvar, в данный файл MAT.
Переменная будет записана в конец файла.

**Результат:** 1

устарел:
см.: Mat_VarWrite/Mat_VarWriteAppend

**Форма вызова [`Mat_VarWriteInfo`](../document.lm2#L69423):**

```lm2
document\matrix\matio\Mat_VarWriteInfo(input_mat input_matvar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [mat.c:3053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-3053)

Источник: [mat.c:3041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3041) · [matio.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L338)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_48e5e6df4d812756"></a>
## `Mat_VerbMessage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `level` | `int` | Уровень подробности вывода. |
| `format` | `const_char_ptr` | Формат message. |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_VerbMessage ( int level , const char * format , ... ) MATIO_FORMATATTR_PRINTF2
```

**Нативный результат:** `EXTERN int`.

**Форма вызова `Mat_VerbMessage`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [io.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-357)

Источник: [matio.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L267) · [io.c:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L354) · [io.c:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L353)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_73704d8df1bc3a3e"></a>
## `Mat_Warning`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `format` | `const_char_ptr` | Format string в формате printf. |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `EXTERN_void`.

```c
EXTERN void Mat_Warning ( const char * format , ... ) MATIO_FORMATATTR_PRINTF1
```

**Нативный результат:** `EXTERN void`.

**Форма вызова `Mat_Warning`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [io.c:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-491)

Источник: [matio.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L268) · [io.c:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L487)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)
