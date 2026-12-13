# knowledge_extra:matio — справка по методам

Закреплённая версия исходников: `1.6.0`. Лицензия: BSD-2-Clause AND CC0-1.0 AND LicenseRef-snprintf-permissive.

<a id="example"></a>
## Пример на LMX · `Mat_CalcSingleSubscript`

У матрицы два ряда и три столбца. Передадим размеры `[2, 3]` и номер последней ячейки `[2, 3]`, считая ряды и столбцы с единицы.

```lm2
LastMatrixOffset:
    const: @int: dimensions
    const: @int: indices
    return: document\matrix\matio\EXTERN_int
    run:
        int: rank := 2
        return: document\matrix\matio\Mat_CalcSingleSubscript(rank dimensions indices)
```

Линейный отсчёт начинается с нуля. Для шестой ячейки смещение равно 5.

[`Mat_CalcSingleSubscript`](#method-capi_4b7870784a51d670)

## Практические примеры

- [Сохранить матрицу в MAT-файл](#scenario-more_data_matio_matrix)

## Примеры вызовов

[`Mat_SizeOf`](#worked-capi_3ded817195ca9354) · [`Mat_VarGetSize`](#worked-capi_566426dd470ad09a)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_4b7870784a51d670"></a>
## `Mat_CalcSingleSubscript`

Другие function

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rank` | `int` | Ранг переменной |
| `dims` | `const: @int` | Размеры переменной |
| `subs` | `const: @int` | array индексов измерений |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_CalcSingleSubscript ( int rank , const int * dims , const int * subs )
```

**Результат:** Одиночный (линейный) индекс

**Форма вызова [`Mat_CalcSingleSubscript`](../document.lm2#L69390):**

```lm2
document\matrix\matio\Mat_CalcSingleSubscript(input_rank input_dims input_subs)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вычислить один index из набора значений index

Вычисляет один линейный index (относительно 0) с учетом относительного index 1 для каждого измерения.  В расчетах используется формула, приведенная ниже, где index — это линейный index, s — array длиной RANK, где каждый элемент — это index соответствующего измерения, D — array, элементы которого являются размерами переменной.
[ index = \sum\limits_{k=0}^{RANK-1} [(s_k - 1) \prod\limits_{l=0}^{k} D_l ] ]

</details>

**Реализация C:** [mat.c:2180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2180)

Источник: [mat.c:2163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2163) · [matio.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-342) · [Адаптер LMX: document.lm2:69379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69379) · [matio.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-343) · [Адаптер LMX: document.lm2:69379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69379)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_1bb3065c6ee5943c"></a>
## `Mat_CalcSingleSubscript2`

Вычислить один индекс из набора значений индекса

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rank` | `int` | Ранг переменной |
| `dims` | `const: @size_t` | Размеры переменной |
| `subs` | `const: @size_t` | array индексов измерений |
| `index` | `@size_t` | [out] Одиночный (линейный) индекс |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_CalcSingleSubscript2 ( int rank , const size_t * dims , const size_t * subs , size_t * index )
```

**Результат:** 0 об успехе

**Форма вызова [`Mat_CalcSingleSubscript2`](../document.lm2#L69424):**

```lm2
document\matrix\matio\Mat_CalcSingleSubscript2(input_rank input_dims input_subs input_index)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вычисляет один линейный index (относительно 0) с учетом относительного index 1 для каждого измерения.  В расчетах используется формула, приведенная ниже, где index — это линейный index, s — array длиной RANK, где каждый элемент — это index соответствующего измерения, D — array, элементы которого являются размерами переменной.
[ index = \sum\limits_{k=0}^{RANK-1} [(s_k - 1) \prod\limits_{l=0}^{k} D_l ] ]

</details>

**Реализация C:** [mat.c:2229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2229)

Источник: [mat.c:2211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2211) · [matio.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-344) · [Адаптер LMX: document.lm2:69411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69411)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_8495062b4e612b53"></a>
## `Mat_CalcSubscripts`

Вычислить набор значений индекса из одного (линейного) индекса

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rank` | `int` | Ранг переменной |
| `dims` | `const: @int` | Размеры переменной |
| `index` | `int` | Линейный index |

**Тип результата LMX:** `@EXTERN_int`.

```c
EXTERN int * Mat_CalcSubscripts ( int rank , const int * dims , int index )
```

**Результат:** array индексов измерений

**Форма вызова [`Mat_CalcSubscripts`](../document.lm2#L69406):**

```lm2
document\matrix\matio\Mat_CalcSubscripts(input_rank input_dims input_index)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вычисляет index относительно 1 для каждого измерения с учетом линейного index относительно 0.  index вычисляются следующим образом: s — array index измерений, D — array измерений, а index — линейный index.
[ s_k = \lfloor\frac{1}{L} \prod\limits_{l = 0}^{k} D_l\rfloor + 1 ] [ L = index - \sum\limits_{l = k}^{RANK - 1} s_k \prod\limits_{m = 0}^{k} D_m ]

</details>

**Реализация C:** [mat.c:2272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2272)

Источник: [mat.c:2253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2253) · [matio.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-346) · [Адаптер LMX: document.lm2:69395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69395)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_08e99f1257bce819"></a>
## `Mat_CalcSubscripts2`

Вычислить набор значений индекса из одного (линейного) индекса

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `rank` | `int` | Ранг переменной |
| `dims` | `const: @size_t` | Размеры переменной |
| `index` | `size_t` | Линейный index |

**Тип результата LMX:** `@EXTERN_size_t`.

```c
EXTERN size_t * Mat_CalcSubscripts2 ( int rank , const size_t * dims , size_t index )
```

**Результат:** array индексов измерений

**Форма вызова [`Mat_CalcSubscripts2`](../document.lm2#L69440):**

```lm2
document\matrix\matio\Mat_CalcSubscripts2(input_rank input_dims input_index)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вычисляет index относительно 1 для каждого измерения с учетом линейного index относительно 0.  index вычисляются следующим образом: s — array index измерений, D — array измерений, а index — линейный index.
[ s_k = \lfloor\frac{1}{L} \prod\limits_{l = 0}^{k} D_l\rfloor + 1 ] [ L = index - \sum\limits_{l = k}^{RANK - 1} s_k \prod\limits_{m = 0}^{k} D_m ]

</details>

**Реализация C:** [mat.c:2314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2314)

Источник: [mat.c:2295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2295) · [matio.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-347) · [Адаптер LMX: document.lm2:69429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69429)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_970060d7a2afaa63"></a>
## `Mat_Close`

Закрывает открытый файл Matlab MAT.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | pointer на файл MAT. |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_Close ( mat_t * mat )
```

**Результат:** 0 об успехе

**Форма вызова [`Mat_Close`](../document.lm2#L70012):**

```lm2
document\matrix\matio\Mat_Close(input_mat)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Закрывает данный файл Matlab MAT и освобождает всю memory вместе с ним.

</details>

**Реализация C:** [mat.c:927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-927)

Источник: [mat.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-919) · [matio.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-276) · [Адаптер LMX: document.lm2:70005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70005)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_892d5a89fbe4c2b6"></a>
## `Mat_CreateVer`

Создайте новый файл Matlab MAT.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matname` | `const: @char` | Имя создаваемого файла MAT. |
| `hdr_str` | `const: @char` | Необязательная string заголовка NULL для использования по умолчанию. |
| `mat_file_ver` | `enum_mat_ft` | Версия файла MAT для создания |

**Тип результата LMX:** `@EXTERN_mat_t`.

```c
EXTERN mat_t * Mat_CreateVer ( const char * matname , const char * hdr_str , enum mat_ft mat_file_ver )
```

**Результат:** pointer на файл MAT или NULL, если это не удалось.  Это не простой FILE* и его не следует использовать как таковой.

**Форма вызова [`Mat_CreateVer`](../document.lm2#L69292):**

```lm2
document\matrix\matio\Mat_CreateVer(input_matname input_hdr_str input_mat_file_ver)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Создает новый файл Matlab MAT.

Пытается создать новый файл Matlab MAT с заданным именем и необязательной string заголовка.  Если string заголовка не указана, используется string по умолчанию, содержащая программное обеспечение, версию и дату.  Если задана string заголовка, в файл записываются не более первых символов 116.
Данная string заголовка не обязательно должна состоять из полных символов 116, но должна заканчиваться NULL.

</details>

**Реализация C:** [mat.c:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-683)

Источник: [mat.c:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-667) · [matio.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-273) · [Адаптер LMX: document.lm2:69280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69280) · [matio.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-275) · [Адаптер LMX: document.lm2:69280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69280)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_764572380f522dcf"></a>
## `Mat_Critical`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `format` | `const: @char` | Format string в формате printf. |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `EXTERN_void`.

```c
EXTERN void Mat_Critical ( const char * format , ... ) MATIO_FORMATATTR_PRINTF1
```

**Нативный результат:** `EXTERN void`.

**Форма вызова `Mat_Critical`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [io.c:381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-381)

Источник: [matio.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-257) · [Описание LMX: knowledge_extra_matio.lmx:52](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_matio.lmx&lang=ru#line-52) · [io.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-377)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_92577a2fdaafba24"></a>
## `Mat_DebugMessage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `level` | `int` | Debug level. |
| `format` | `const: @char` | Формат message. |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_DebugMessage ( int level , const char * format , ... ) MATIO_FORMATATTR_PRINTF2
```

**Нативный результат:** `EXTERN int`.

**Форма вызова `Mat_DebugMessage`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [io.c:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-332)

Источник: [matio.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-266) · [Описание LMX: knowledge_extra_matio.lmx:53](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_matio.lmx&lang=ru#line-53) · [io.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-329) · [io.c:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-328)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_726c9349a840d28c"></a>
## `Mat_Error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `format` | `const: @char` | Format string в формате printf. |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `EXTERN_MATIO_NORETURN_void`.

```c
EXTERN MATIO_NORETURN void Mat_Error ( const char * format , ... ) MATIO_NORETURNATTR MATIO_FORMATATTR_PRINTF1
```

**Нативный результат:** `EXTERN MATIO_NORETURN void`.

**Форма вызова `Mat_Error`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [io.c:398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-398)

Источник: [matio.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-258) · [Описание LMX: knowledge_extra_matio.lmx:54](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_matio.lmx&lang=ru#line-54) · [io.c:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-394)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_7aace6b0c4141e69"></a>
## `Mat_GetDir`

Получает список переменных файла MAT.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | pointer на файл MAT. |
| `n` | `@size_t` | [out] Количество переменных в данном файле MAT. |

**Тип результата LMX:** `@EXTERN_char_ptr_const`.

```c
EXTERN char * const * Mat_GetDir ( mat_t * mat , size_t * n )
```

**Результат:** array имен переменных

**Форма вызова [`Mat_GetDir`](../document.lm2#L69814):**

```lm2
document\matrix\matio\Mat_GetDir(input_mat input_n)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Получает список переменных файла MAT.

</details>

**Реализация C:** [mat.c:1046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1046)

Источник: [mat.c:1037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1037) · [matio.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-282) · [Адаптер LMX: document.lm2:69805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69805)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_628668d4fc2e7f43"></a>
## `Mat_GetFileAccessMode`

Получает режим доступа к файлу данного файла MAT.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `const: @mat_t` | pointer на файл MAT. |

**Тип результата LMX:** `EXTERN_enum_mat_acc`.

```c
EXTERN enum mat_acc Mat_GetFileAccessMode ( const mat_t * mat )
```

**Результат:** Режим доступа к файлу MAT

**Форма вызова [`Mat_GetFileAccessMode`](../document.lm2#L69911):**

```lm2
document\matrix\matio\Mat_GetFileAccessMode(input_mat)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Получает режим доступа к файлу данного файла MAT.

</details>

**Реализация C:** [mat.c:981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-981)

Источник: [mat.c:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-973) · [matio.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-278) · [Адаптер LMX: document.lm2:69904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69904)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_c40510c58bb2f1c4"></a>
## `Mat_GetFilename`

Получает имя для данного файла MAT.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `const: @mat_t` | pointer на файл MAT. |

**Тип результата LMX:** `@EXTERN_const_char`.

```c
EXTERN const char * Mat_GetFilename ( const mat_t * mat )
```

**Результат:** MAT имя файла

**Форма вызова [`Mat_GetFilename`](../document.lm2#L69933):**

```lm2
document\matrix\matio\Mat_GetFilename(input_mat)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Получает имя для данного файла MAT.

</details>

**Реализация C:** [mat.c:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-997)

Источник: [mat.c:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-989) · [matio.h:279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-279) · [Адаптер LMX: document.lm2:69926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69926)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_5e27162d17a3dbe7"></a>
## `Mat_GetHeader`

Получает заголовок для данного файла MAT.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `const: @mat_t` | pointer на файл MAT. |

**Тип результата LMX:** `@EXTERN_const_char`.

```c
EXTERN const char * Mat_GetHeader ( const mat_t * mat )
```

**Результат:** Заголовок MAT

**Форма вызова [`Mat_GetHeader`](../document.lm2#L69940):**

```lm2
document\matrix\matio\Mat_GetHeader(input_mat)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Получает заголовок для данного файла MAT.

</details>

**Реализация C:** [mat.c:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1013)

Источник: [mat.c:1005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1005) · [matio.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-280) · [Адаптер LMX: document.lm2:69926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69926)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_6e2028f0726b0831"></a>
## `Mat_GetLibraryVersion`

Библиотечная function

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

**Нативный результат:** `EXTERN void`.

**Форма вызова [`Mat_GetLibraryVersion`](../document.lm2#L70000):**

```lm2
document\matrix\matio\Mat_GetLibraryVersion(input_major input_minor input_release)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Получить версию библиотеки

Получает номер версии библиотеки

</details>

**Реализация C:** [mat.c:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-657)

Источник: [mat.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-649) · [matio.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-251) · [Адаптер LMX: document.lm2:69990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69990) · [matio.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-252) · [Адаптер LMX: document.lm2:69990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69990)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_dac68f6e93d5db8a"></a>
## `Mat_GetVersion`

Получает версию данного файла MAT.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `const: @mat_t` | pointer на файл MAT. |

**Тип результата LMX:** `EXTERN_enum_mat_ft`.

```c
EXTERN enum mat_ft Mat_GetVersion ( const mat_t * mat )
```

**Результат:** Версия файла MAT

**Форма вызова [`Mat_GetVersion`](../document.lm2#L69922):**

```lm2
document\matrix\matio\Mat_GetVersion(input_mat)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Получает версию данного файла MAT.

</details>

**Реализация C:** [mat.c:1029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1029)

Источник: [mat.c:1021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1021) · [matio.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-281) · [Адаптер LMX: document.lm2:69915](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69915)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_14a09d69a1866858"></a>
## `Mat_Help`

Выводит вспомогательную строку на стандартный вывод и завершает работу со статусом EXIT_SUCCESS (обычно 0).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `helpstr` | `const: @[]@char` | array string с NULL в качестве последнего элемента |

**Тип результата LMX:** `EXTERN_MATIO_NORETURN_void`.

```c
EXTERN MATIO_NORETURN void Mat_Help ( const char * helpstr [ ] )
```

**Нативный результат:** `EXTERN MATIO_NORETURN void`.

**Пример из документации:**

```c
char *helpstr[] = {"My Help string line1","My help string line 2",NULL};
Mat_Help(helpstr);
```

**Форма вызова [`Mat_Help`](../document.lm2#L69145):**

```lm2
document\matrix\matio\Mat_Help(input_helpstr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Выводит array string на стандартный вывод и завершает работу со статусом EXIT_SUCCESS.  array string должен иметь NULL в качестве последнего элемента.

</details>

**Реализация C:** [io.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-420)

Источник: [io.c:408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-408) · [matio.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-260) · [Адаптер LMX: document.lm2:69139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69139)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_145845907154d34d"></a>
## `Mat_LogClose`

Закрывает систему журналирования

### Аргументы

Без аргументов.

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_LogClose ( void )
```

**Нативный результат:** `EXTERN int`.

**Форма вызова [`Mat_LogClose`](../document.lm2#L69890):**

```lm2
document\matrix\matio\Mat_LogClose()
```

**Реализация C:** [io.c:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-434)

Источник: [io.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-428) · [matio.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-262) · [Адаптер LMX: document.lm2:69884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69884)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_d8c13f6aae912530"></a>
## `Mat_LogInit`

Инициализирует систему журналирования

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `prog_name` | `const: @char` | Имя программы, инициализирующей function журналирования |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_LogInit ( const char * prog_name )
```

**Результат:** 0 об успехе

**Форма вызова [`Mat_LogInit`](../document.lm2#L69134):**

```lm2
document\matrix\matio\Mat_LogInit(input_prog_name)
```

**Реализация C:** [io.c:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-450)

Источник: [io.c:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-443) · [matio.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-261) · [Адаптер LMX: document.lm2:69127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69127)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_ccef6c225b427574"></a>
## `Mat_LogInitFunc`

Инициализирует систему журналирования

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `prog_name` | `const: @char` | Имя программы, инициализирующей function журналирования |
| `log_func` | `Mat_LogInitFunc_log_func_callback` | pointer на function для ведения журнала |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_LogInitFunc ( const char * prog_name , void ( * log_func ) ( int log_level , const char * message ) )
```

**Результат:** 0 об успехе

**Форма вызова [`Mat_LogInitFunc`](../document.lm2#L69275):**

```lm2
document\matrix\matio\Mat_LogInitFunc(input_prog_name input_log_func)
```

**Реализация C:** [io.c:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-471)

Источник: [io.c:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-463) · [matio.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-263) · [Адаптер LMX: document.lm2:69266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69266)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_34106572540ce0cb"></a>
## `Mat_Message`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `format` | `const: @char` | Формат message. |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_Message ( const char * format , ... ) MATIO_FORMATATTR_PRINTF1
```

**Нативный результат:** `EXTERN int`.

**Форма вызова `Mat_Message`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [io.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-307)

Источник: [matio.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-265) · [Описание LMX: knowledge_extra_matio.lmx:65](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_matio.lmx&lang=ru#line-65) · [io.c:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-304)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_a87a9710926dc74f"></a>
## `Mat_Open`

Открывает существующий файл Matlab MAT.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matname` | `const: @char` | Имя файла MAT, который нужно открыть. |
| `mode` | `int` | Режим доступа к файлам (MAT_ACC_RDONLY,MAT_ACC_RDWR,etc). |

**Тип результата LMX:** `@EXTERN_mat_t`.

```c
EXTERN mat_t * Mat_Open ( const char * matname , int mode )
```

**Результат:** pointer на файл MAT или NULL, если это не удалось.  Это не простой FILE* и его не следует использовать как таковой.

**Форма вызова [`Mat_Open`](../document.lm2#L69336):**

```lm2
document\matrix\matio\Mat_Open(input_matname input_mode)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Пытается открыть файл Matlab MAT с заданным именем.

</details>

**Реализация C:** [mat.c:719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-719)

Источник: [mat.c:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-709) · [matio.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-277) · [Адаптер LMX: document.lm2:69326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69326)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_e4a0fd5db1f648b0"></a>
## `Mat_Rewind`

Перематывает файл Matlab MAT к первой переменной.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | pointer на файл MAT. |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_Rewind ( mat_t * mat )
```

**Результат:** 0 об успехе

**Форма вызова [`Mat_Rewind`](../document.lm2#L70019):**

```lm2
document\matrix\matio\Mat_Rewind(input_mat)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Перематывает файл Matlab MAT к первой переменной.

</details>

**Реализация C:** [mat.c:1128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1128)

Источник: [mat.c:1120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1120) · [matio.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-283) · [Адаптер LMX: document.lm2:70005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70005)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_455163f1ae540e99"></a>
## `Mat_SetDebug`

Установить parameter отладки

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `d` | `int` | устанавливает уровень отладки журналирования |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_SetDebug ( int d )
```

**Нативный результат:** `EXTERN int`.

**Форма вызова [`Mat_SetDebug`](../document.lm2#L69219):**

```lm2
document\matrix\matio\Mat_SetDebug(input_d)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Устанавливает уровень отладки.  Это значение используется программой для определения того, какую информацию следует вывести на экран.

</details>

**Реализация C:** [io.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-293)

Источник: [io.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-285) · [matio.h:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-256) · [Адаптер LMX: document.lm2:69213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69213)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_a48212b0db5c35bb"></a>
## `Mat_SetVerbose`

io.c

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `verb` | `int` | устанавливает уровень детализации журналирования |
| `s` | `int` | устанавливает уровень молчания при регистрации |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_SetVerbose ( int verb , int s )
```

**Нативный результат:** `EXTERN int`.

**Форма вызова [`Mat_SetVerbose`](../document.lm2#L69231):**

```lm2
document\matrix\matio\Mat_SetVerbose(input_verb input_s)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Устанавливает подробные parameter

Устанавливает уровень подробностей и уровень молчания.  Эти значения используются программами для определения того, какую информацию следует вывести на экран.

</details>

**Реализация C:** [io.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-277)

Источник: [io.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-268) · [matio.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-254) · [Адаптер LMX: document.lm2:69223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69223) · [matio.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-255) · [Адаптер LMX: document.lm2:69223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69223)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_3ded817195ca9354"></a>
## `Mat_SizeOf`

Вычислить размер datatype MAT

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data_type` | `enum_matio_types` | Перечисление datatype |

**Тип результата LMX:** `EXTERN_size_t`.

```c
EXTERN size_t Mat_SizeOf ( enum matio_types data_type )
```

**Результат:** размер datatype в byte

**Форма вызова [`Mat_SizeOf`](../document.lm2#L69197):**

```lm2
document\matrix\matio\Mat_SizeOf(input_data_type)
```

<a id="worked-capi_3ded817195ca9354"></a>
**Пример на LMX · `Mat_SizeOf`**

Соберём входные данные для `Mat_SizeOf` в одном описании метода.

```lm2
ReadMatSizeOf:
    document\matrix\matio\enum_matio_types: data_type
    return: document\matrix\matio\EXTERN_size_t
    run:
        return: document\matrix\matio\Mat_SizeOf(data_type)
```

При вызове `run` получим значение типа `EXTERN_size_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [io.c:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-507)

Источник: [io.c:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-500) · [matio.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-269) · [Адаптер LMX: document.lm2:69190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69190)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_27196d4aa267f7d1"></a>
## `Mat_SizeOfClass`

Возвращает размер class Matlab.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `class_type` | `int` | type class Matlab (MAT_C_*) |

**Тип результата LMX:** `EXTERN_size_t`.

```c
EXTERN size_t Mat_SizeOfClass ( int class_type )
```

**Результат:** Размер class

**Форма вызова [`Mat_SizeOfClass`](../document.lm2#L69209):**

```lm2
document\matrix\matio\Mat_SizeOfClass(input_class_type)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает размер (в byte) class Matlab class_type.

</details>

**Реализация C:** [mat.c:1156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1156)

Источник: [mat.c:1148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1148) · [matio.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-270) · [Адаптер LMX: document.lm2:69202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69202)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_62bdea1956fd1b3b"></a>
## `Mat_VarAddStructField`

Добавляет field в structure

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `@matvar_t` | pointer на переменную Structure MAT |
| `fieldname` | `const: @char` | Имя добавляемого field |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_VarAddStructField ( matvar_t * matvar , const char * fieldname )
```

**Результат:** 0 об успехе

**Форма вызова [`Mat_VarAddStructField`](../document.lm2#L69828):**

```lm2
document\matrix\matio\Mat_VarAddStructField(input_matvar input_fieldname)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Добавляет данное field в structure. field должны представлять собой array pointer matvar_t того же размера, что и structure (т. е. field 1 на каждый элемент structure).

устарело: вместо этого используйте Mat_VarAddStructField2.

</details>

**Реализация C:** [matvar_struct.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-131)

Источник: [matvar_struct.c:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-119) · [matio.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-304) · [Адаптер LMX: document.lm2:69819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69819)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_23f1404b2baccebe"></a>
## `Mat_VarCalloc`

MAT переменные function

### Аргументы

Без аргументов.

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarCalloc ( void )
```

**Нативный результат:** `EXTERN matvar_t *`.

**Форма вызова [`Mat_VarCalloc`](../document.lm2#L69899):**

```lm2
document\matrix\matio\Mat_VarCalloc()
```

<details>
<summary>Подробности из документации библиотеки</summary>

Выделяет memory для нового matvar_t и инициализирует все field.

</details>

**Реализация C:** [mat.c:1202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1202)

Источник: [mat.c:1196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1196) · [matio.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-285) · [Адаптер LMX: document.lm2:69893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69893) · [matio.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-286) · [Адаптер LMX: document.lm2:69893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69893)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_0bc89ff60791ba18"></a>
## `Mat_VarCreate`

Создает переменную MAT с заданным именем и (необязательно) данными.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const: @char` | Имя создаваемой переменной |
| `class_type` | `enum_matio_classes` | type class переменной в Matlab (один из class mx) |
| `data_type` | `enum_matio_types` | datatype переменной (один из type MAT_T_) |
| `rank` | `int` | Ранг переменной |
| `dims` | `const: @size_t` | array размерностей переменной ранга размера |
| `data` | `const: @` | pointer на данные |
| `opt` | `int` | 0, или поразрядно, или из следующих вариантов: - MAT_F_DONT_COPY_DATA, чтобы просто использовать pointer на данные, а не копировать сами данные. Обратите внимание, что pointer не должен освобождаться, пока вы не закончите работу с переменной mat.  function Mat_VarFree не освобождает данные, созданные с помощью MAT_F_DONT_COPY_DATA, поэтому освободите их самостоятельно. - MAT_F_COMPLEX, чтобы указать, что данные являются сложными.  Переменная данных должна быть pointer на type mat_complex_split_t. - MAT_F_GLOBAL, чтобы назначить переменную как глобальную переменную. - MAT_F_LOGICAL, чтобы указать, что это логическая переменная. |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarCreate ( const char * name , enum matio_classes class_type , enum matio_types data_type , int rank , const size_t * dims , const void * data , int opt )
```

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

**Пример из документации:**

```c
    int rank=2, dims[2] = {3,2};
    matvar_t **vars;

    vars = malloc(3*2*sizeof(matvar_t *));
    vars[0]             = Mat_VarCreate(...);
       :
    vars[5] = Mat_VarCreate(...);
```

**Форма вызова [`Mat_VarCreate`](../document.lm2#L69321):**

```lm2
document\matrix\matio\Mat_VarCreate(input_name input_class_type input_data_type input_rank input_dims input_data input_opt)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Создает переменную MAT, которую можно записать в файл Matlab MAT с заданным именем, datatype, размерами и данными.  Ранг всегда должен быть 2 или выше.
т.е. скалярные значения будут иметь Rank=2 и dims[2] = {1,1}.  datatype — один из type MAT_T.  MAT добавляет MAT_T_STRUCT и MAT_T_CELL для создания structure и array ячеек соответственно.  Для MAT_T_STRUCT данные должны быть
NULL завершаемый array переменных matvar_t * (т.е. для structure 3x2 с field 10 должны быть переменные 61 matvar_t * , где последней является NULL).  Для array ячеек завершение NULL не требуется.  Таким образом, чтобы создать array ячеек размером 3x2, данными будет адрес array переменных 6
matvar_t * .

пример:
Чтобы создать structure размером 3x2 с field 3:

пример:
Чтобы создать array ячеек размером 3x2:

</details>

**Реализация C:** [mat.c:1308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1308)

Источник: [mat.c:1251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1251) · [matio.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-287) · [Адаптер LMX: document.lm2:69297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69297)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_c3526c350f5e7f2a"></a>
## `Mat_VarCreateStruct`

Создает переменную structure MATLAB с заданным именем и field.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const: @char` | Имя создаваемой структурной переменной |
| `rank` | `int` | Ранг переменной |
| `dims` | `const: @size_t` | array размерностей переменной ранга размера |
| `fields` | `const_char_ptr_const_ptr` | array имен полей `nfields` |
| `nfields` | `uint` | Количество field в structure |

**Тип результата LMX:** `@EXTERN_MATIO_DEPRECATED_matvar_t`.

```c
EXTERN MATIO_DEPRECATED matvar_t * Mat_VarCreateStruct ( const char * name , int rank , const size_t * dims , const char * const * fields , unsigned nfields )
```

**Результат:** pointer на переменную новой structure MATLAB в случае успеха, NULL в случае ошибки.

**Форма вызова [`Mat_VarCreateStruct`](../document.lm2#L69374):**

```lm2
document\matrix\matio\Mat_VarCreateStruct(input_name input_rank input_dims input_fields input_nfields)
```

**Реализация C:** [matvar_struct.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-91)

Источник: [matvar_struct.c:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-80) · [matio.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-290) · [Адаптер LMX: document.lm2:69359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69359)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_73592af256724ed5"></a>
## `Mat_VarCreateStruct2`

Создает переменную structure MATLAB с заданным именем и field.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `name` | `const: @char` | Имя создаваемой структурной переменной |
| `rank` | `int` | Ранг переменной |
| `dims` | `const: @size_t` | array размерностей переменной ранга размера |
| `fields` | `const_char_ptr_const_ptr` | NULL-заканчивающийся array имен полей |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarCreateStruct2 ( const char * name , int rank , const size_t * dims , const char * const * fields )
```

**Результат:** pointer на переменную новой structure MATLAB в случае успеха, NULL в случае ошибки.

**Форма вызова [`Mat_VarCreateStruct2`](../document.lm2#L69354):**

```lm2
document\matrix\matio\Mat_VarCreateStruct2(input_name input_rank input_dims input_fields)
```

**Реализация C:** [matvar_struct.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-107)

Источник: [matvar_struct.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-97) · [matio.h:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-293) · [Адаптер LMX: document.lm2:69341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69341)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_237f5b0c5033445d"></a>
## `Mat_VarDelete`

Удаляет переменную из файла

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | pointer на файловую structure mat_t |
| `name` | `const: @char` | Имя переменной, которую нужно удалить |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_VarDelete ( mat_t * mat , const char * name )
```

**Результат:** 0 об успехе

**Форма вызова [`Mat_VarDelete`](../document.lm2#L69659):**

```lm2
document\matrix\matio\Mat_VarDelete(input_mat input_name)
```

**Реализация C:** [mat.c:1597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1597)

Источник: [mat.c:1589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1589) · [matio.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-295) · [Адаптер LMX: document.lm2:69650](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69650)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_7208cb418400d258"></a>
## `Mat_VarDuplicate`

Дублирует structure matvar_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `in` | `const: @matvar_t` | pointer на structure matvar_t, которую нужно продублировать |
| `opt` | `int` | 0 выполняет неглубокий дубликат и присваивает только pointer данных дублированному array.  1 выполнит глубокое дублирование и фактически дублирует содержимое данных.  Предупреждение. Если вы выполните поверхностное копирование и освободите обе structure, данные будут освобождены дважды, а memory будет повреждена.  Это может быть исправлено в более поздней версии. |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarDuplicate ( const matvar_t * in , int opt )
```

**Результат:** pointer на дублированную structure matvar_t.

**Форма вызова [`Mat_VarDuplicate`](../document.lm2#L69547):**

```lm2
document\matrix\matio\Mat_VarDuplicate(input_in input_opt)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Предоставляет чистую function для дублирования structure matvar_t.

</details>

**Реализация C:** [mat.c:1749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1749)

Источник: [mat.c:1736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1736) · [matio.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-296) · [Адаптер LMX: document.lm2:69535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69535)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_d28005bff9ff7151"></a>
## `Mat_VarFree`

Освобождает всю выделенную memory, связанную со structure.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `@matvar_t` | pointer на structure matvar_t |

**Тип результата LMX:** `EXTERN_void`.

```c
EXTERN void Mat_VarFree ( matvar_t * matvar )
```

**Нативный результат:** `EXTERN void`.

**Форма вызова [`Mat_VarFree`](../document.lm2#L70048):**

```lm2
document\matrix\matio\Mat_VarFree(input_matvar)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Освобождает memory, используемую переменной MAT.  Освобождает данные, связанные с переменной MAT, если она не NULL и MAT_F_DONT_COPY_DATA не использовалась.

</details>

**Реализация C:** [mat.c:1984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1984)

Источник: [mat.c:1976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-1976) · [matio.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-297) · [Адаптер LMX: document.lm2:70042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70042)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_791506cf277c7a8a"></a>
## `Mat_VarGetCell`

Возвращает pointer на array ячеек по определенному index.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `const: @matvar_t` | pointer на переменную MAT Cell Array |
| `index` | `int` | линейный index возвращаемой ячейки |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetCell ( const matvar_t * matvar , int index )
```

**Результат:** pointer на field array ячеек в случае успеха, NULL в случае ошибки.

**Форма вызова [`Mat_VarGetCell`](../document.lm2#L69560):**

```lm2
document\matrix\matio\Mat_VarGetCell(input_matvar input_index)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает pointer на field array ячеек по заданному относительному index 1.
Файл MAT должен быть файлом Matlab версии 5.

</details>

**Реализация C:** [matvar_cell.c:23](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=ru#line-23)

Источник: [matvar_cell.c:13](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=ru#line-13) · [matio.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-298) · [Адаптер LMX: document.lm2:69551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69551)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_239ec5a73ac5ce57"></a>
## `Mat_VarGetCells`

Индексирует array ячеек

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `const: @matvar_t` | Переменная Matlab Cell Array |
| `start` | `const: @int` | вектор ранга длины с начальными координатами относительно 0 для каждого измерения. |
| `stride` | `const: @int` | вектор ранга длины с stride для каждого измерения. |
| `edge` | `const: @int` | вектор ранга длины с количеством элементов для чтения в каждом измерении. |

**Тип результата LMX:** `@@EXTERN_matvar_t`.

```c
EXTERN matvar_t * * Mat_VarGetCells ( const matvar_t * matvar , const int * start , const int * stride , const int * edge )
```

**Результат:** array pointer на ячейки

**Форма вызова [`Mat_VarGetCells`](../document.lm2#L69510):**

```lm2
document\matrix\matio\Mat_VarGetCells(input_matvar input_start input_stride input_edge)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Находит ячейки array ячеек по началу, stride и краю для каждой.
измерение.  Ячейки помещаются в array pointer.  Ячейки освобождаться не должны, но array pointer должен быть освобожден.  Если необходимы копии, используйте Mat_VarDuplicate для каждой ячейки.

Обратите внимание, что эта function ограничена array structure ранга меньше 10.

</details>

**Реализация C:** [matvar_cell.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=ru#line-62)

Источник: [matvar_cell.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=ru#line-42) · [matio.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-299) · [Адаптер LMX: document.lm2:69497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69497)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_cd8ffccbfb291340"></a>
## `Mat_VarGetCellsLinear`

Индексирует array ячеек

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `const: @matvar_t` | Переменная Matlab Cell Array |
| `start` | `int` | стартовый index |
| `stride` | `int` | шагать |
| `edge` | `int` | Количество ячеек, которое нужно получить |

**Тип результата LMX:** `@@EXTERN_matvar_t`.

```c
EXTERN matvar_t * * Mat_VarGetCellsLinear ( const matvar_t * matvar , int start , int stride , int edge )
```

**Результат:** array pointer на ячейки

**Форма вызова [`Mat_VarGetCellsLinear`](../document.lm2#L69590):**

```lm2
document\matrix\matio\Mat_VarGetCellsLinear(input_matvar input_start input_stride input_edge)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Находит ячейки array ячеек по линейному индексу начала, stride и края.
Ячейки помещаются в array pointer.  Сами ячейки не должны освобождаться, поскольку они являются частью исходного array ячеек, но array pointer должен быть освобожден.  Если необходимы копии, используйте Mat_VarDuplicate для каждой ячейки.
Версия файла MAT должна быть 5.

</details>

**Реализация C:** [matvar_cell.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=ru#line-147)

Источник: [matvar_cell.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=ru#line-132) · [matio.h:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-301) · [Адаптер LMX: document.lm2:69577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69577)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_04da0cb78b52aa8b"></a>
## `Mat_VarGetClassName`

Возвращает имя class MCOS для непрозрачной/объектной переменной.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `const: @matvar_t` | pointer на structure matvar_t |

**Тип результата LMX:** `@EXTERN_const_char`.

```c
EXTERN const char * Mat_VarGetClassName ( const matvar_t * matvar )
```

**Результат:** string имени class или NULL, если это не переменная MCOS.

**Форма вызова [`Mat_VarGetClassName`](../document.lm2#L69985):**

```lm2
document\matrix\matio\Mat_VarGetClassName(input_matvar)
```

**Реализация C:** [mat.c:2649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2649)

Источник: [mat.c:2642](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2642) · [matio.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-317) · [Адаптер LMX: document.lm2:69978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69978)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_9c415487db8ccc25"></a>
## `Mat_VarGetNumberOfFields`

Возвращает количество field в структурной переменной

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `const: @matvar_t` | structure переменной Matlab |

**Тип результата LMX:** `EXTERN_unsigned`.

```c
EXTERN unsigned Mat_VarGetNumberOfFields ( const matvar_t * matvar )
```

**Результат:** Количество field

**Форма вызова [`Mat_VarGetNumberOfFields`](../document.lm2#L69963):**

```lm2
document\matrix\matio\Mat_VarGetNumberOfFields(input_matvar)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает количество field в заданной structure.

</details>

**Реализация C:** [matvar_struct.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-192)

Источник: [matvar_struct.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-184) · [matio.h:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-303) · [Адаптер LMX: document.lm2:69956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69956)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_566426dd470ad09a"></a>
## `Mat_VarGetSize`

Вычисляет размер переменной Matlab в byte

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `const: @matvar_t` | переменная Matlab |

**Тип результата LMX:** `EXTERN_size_t`.

```c
EXTERN size_t Mat_VarGetSize ( const matvar_t * matvar )
```

**Результат:** размер переменной в byte или 0 в случае ошибки

**Форма вызова [`Mat_VarGetSize`](../document.lm2#L69952):**

```lm2
document\matrix\matio\Mat_VarGetSize(input_matvar)
```

<a id="worked-capi_566426dd470ad09a"></a>
**Пример на LMX · `Mat_VarGetSize`**

Соберём входные данные для `Mat_VarGetSize` в одном описании метода.

```lm2
ReadMatVarGetSize:
    const: @document\matrix\matio\matvar_t: matvar
    return: document\matrix\matio\EXTERN_size_t
    run:
        return: document\matrix\matio\Mat_VarGetSize(matvar)
```

При вызове `run` получим значение типа `EXTERN_size_t`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [mat.c:2346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2346)

Источник: [mat.c:2339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2339) · [matio.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-302) · [Адаптер LMX: document.lm2:69945](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69945)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_7a91f8e86d57b5b4"></a>
## `Mat_VarGetStructField`

Находит field structure

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `const: @matvar_t` | pointer на переменную Structure MAT |
| `name_or_index` | `@` | Имя field или index field, относительный к 1. Если index используется, он должен быть адресом integer переменной, значением которой является номер index. |
| `opt` | `int` | MAT_BY_NAME, если name_or_index — это имя, или MAT_BY_INDEX, если index был передан. |
| `index` | `int` | линейный index structure для нахождения field |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetStructField ( const matvar_t * matvar , void * name_or_index , int opt , int index )
```

**Результат:** pointer на field structure в случае успеха, NULL в случае ошибки.

**Форма вызова [`Mat_VarGetStructField`](../document.lm2#L69629):**

```lm2
document\matrix\matio\Mat_VarGetStructField(input_matvar input_name_or_index input_opt input_index)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает pointer на field structure по заданному относительному index 0.

</details>

**Реализация C:** [matvar_struct.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-325)

Источник: [matvar_struct.c:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-311) · [matio.h:310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-310) · [Адаптер LMX: document.lm2:69615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69615)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_1d71c3566bddee65"></a>
## `Mat_VarGetStructFieldByIndex`

Находит field structure по index field

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `const: @matvar_t` | pointer на переменную Structure MAT |
| `field_index` | `size_t` | 0 — относительный index field. |
| `index` | `size_t` | линейный index array structure |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetStructFieldByIndex ( const matvar_t * matvar , size_t field_index , size_t index )
```

**Результат:** pointer на field structure в случае успеха, NULL в случае ошибки.

**Форма вызова [`Mat_VarGetStructFieldByIndex`](../document.lm2#L69645):**

```lm2
document\matrix\matio\Mat_VarGetStructFieldByIndex(input_matvar input_field_index input_index)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает pointer на field structure по заданному относительному index 0.

</details>

**Реализация C:** [matvar_struct.c:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-235)

Источник: [matvar_struct.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-225) · [matio.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-306) · [Адаптер LMX: document.lm2:69634](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69634)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_f2d2e7cebbf0bc28"></a>
## `Mat_VarGetStructFieldByName`

Находит field structure по имени field

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `const: @matvar_t` | pointer на переменную Structure MAT |
| `field_name` | `const: @char` | Имя field structure |
| `index` | `size_t` | линейный index array structure |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetStructFieldByName ( const matvar_t * matvar , const char * field_name , size_t index )
```

**Результат:** pointer на field structure в случае успеха, NULL в случае ошибки.

**Форма вызова [`Mat_VarGetStructFieldByName`](../document.lm2#L69492):**

```lm2
document\matrix\matio\Mat_VarGetStructFieldByName(input_matvar input_field_name input_index)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает pointer на field structure по заданному относительному index 0.

</details>

**Реализация C:** [matvar_struct.c:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-275)

Источник: [matvar_struct.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-265) · [matio.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-308) · [Адаптер LMX: document.lm2:69481](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69481)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_3f3a7e3d35995321"></a>
## `Mat_VarGetStructFieldnames`

Возвращает имена полей структурной переменной

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `const: @matvar_t` | structure переменной Matlab |

**Тип результата LMX:** `@EXTERN_char_ptr_const`.

```c
EXTERN char * const * Mat_VarGetStructFieldnames ( const matvar_t * matvar )
```

**Результат:** array имен полей

**Форма вызова [`Mat_VarGetStructFieldnames`](../document.lm2#L69974):**

```lm2
document\matrix\matio\Mat_VarGetStructFieldnames(input_matvar)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает имена полей для данной structure. Возвращенные pointer являются внутренними по отношению к structure и не должны быть освобождены.

</details>

**Реализация C:** [matvar_struct.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-214)

Источник: [matvar_struct.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-205) · [matio.h:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-305) · [Адаптер LMX: document.lm2:69967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69967)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_33d85b3493421b06"></a>
## `Mat_VarGetStructs`

Индексирует structure

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `const: @matvar_t` | structure переменной Matlab |
| `start` | `const: @int` | вектор ранга длины с начальными координатами относительно 0 для каждого измерения. |
| `stride` | `const: @int` | вектор ранга длины с stride для каждого измерения. |
| `edge` | `const: @int` | вектор ранга длины с количеством элементов для чтения в каждом измерении. |
| `copy_fields` | `int` | 1, чтобы скопировать field, 0, чтобы просто установить на них pointer. |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetStructs ( const matvar_t * matvar , const int * start , const int * stride , const int * edge , int copy_fields )
```

**Результат:** Новый array structure с field, индексированными от `matvar.`.

**Форма вызова [`Mat_VarGetStructs`](../document.lm2#L69530):**

```lm2
document\matrix\matio\Mat_VarGetStructs(input_matvar input_start input_stride input_edge input_copy_fields)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Находит structure array structure по началу, stride и краю для каждого измерения.  structure помещаются в новый array structure.  Если copy_fields не равен нулю, индексированные structure копируются и должны быть освобождены, но если copy_fields равен нулю, индексированные structure представляют собой мелкие дубликаты оригинала с сохраненной memory и должны быть освобождены.

Обратите внимание, что эта function ограничена array structure с рангом ниже 10.

</details>

**Реализация C:** [matvar_struct.c:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-374)

Источник: [matvar_struct.c:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-352) · [matio.h:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-312) · [Адаптер LMX: document.lm2:69515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69515)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_177def12c9bebcc3"></a>
## `Mat_VarGetStructsLinear`

Индексирует structure

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `const: @matvar_t` | structure переменной Matlab |
| `start` | `int` | стартовый index (0-относительно) |
| `stride` | `int` | stride (1 считывает последовательные элементы) |
| `edge` | `int` | Количество элементов для чтения |
| `copy_fields` | `int` | 1, чтобы скопировать field, 0, чтобы просто установить на них pointer. |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarGetStructsLinear ( const matvar_t * matvar , int start , int stride , int edge , int copy_fields )
```

**Результат:** Новая structure с field, проиндексированными из matvar.

**Форма вызова [`Mat_VarGetStructsLinear`](../document.lm2#L69610):**

```lm2
document\matrix\matio\Mat_VarGetStructsLinear(input_matvar input_start input_stride input_edge input_copy_fields)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Находит structure array structure по одному (линейному) началу, stride и краю.  structure помещаются в новый array structure.  Если copy_fields не равен нулю, индексированные structure копируются и должны быть освобождены, но если copy_fields равен нулю, индексированные structure представляют собой мелкие дубликаты оригинала с сохраненной memory и должны быть освобождены.
Версия файла MAT должна быть 5.

</details>

**Реализация C:** [matvar_struct.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-499)

Источник: [matvar_struct.c:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-482) · [matio.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-314) · [Адаптер LMX: document.lm2:69595](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69595)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_e2d36f969794f612"></a>
## `Mat_VarPrint`

Печатает переменную информацию

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `const: @matvar_t` | pointer на structure matvar_t |
| `printdata` | `int` | установите значение 1, если данные переменных должны быть напечатаны, иначе 0 |

**Тип результата LMX:** `EXTERN_void`.

```c
EXTERN void Mat_VarPrint ( const matvar_t * matvar , int printdata )
```

**Нативный результат:** `EXTERN void`.

**Форма вызова [`Mat_VarPrint`](../document.lm2#L69572):**

```lm2
document\matrix\matio\Mat_VarPrint(input_matvar input_printdata)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Выводит в стандартный формат значения structure `matvar_t`.

</details>

**Реализация C:** [mat.c:2481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2481)

Источник: [mat.c:2473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2473) · [matio.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-316) · [Адаптер LMX: document.lm2:69564](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69564)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_bf36a80a4343004e"></a>
## `Mat_VarRead`

Считывает переменную с заданным именем из файла MAT.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | pointer на файл MAT. |
| `name` | `const: @char` | Имя переменной для чтения |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarRead ( mat_t * mat , const char * name )
```

**Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

**Форма вызова [`Mat_VarRead`](../document.lm2#L69672):**

```lm2
document\matrix\matio\Mat_VarRead(input_mat input_name)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Считывает следующую переменную в файле Matlab MAT.

</details>

**Реализация C:** [mat.c:2941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2941)

Источник: [mat.c:2931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2931) · [matio.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-318) · [Адаптер LMX: document.lm2:69663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69663)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_31f6e2ce10ae92fc"></a>
## `Mat_VarReadData`

Считывает переменные данные MAT из файла.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | MAT файл для чтения данных. |
| `matvar` | `@matvar_t` | MAT информация о переменной |
| `data` | `@` | pointer для хранения данных (должен быть предварительно выделен) |
| `start` | `const: @int` | array стартовых index |
| `stride` | `const: @int` | stride данных |
| `edge` | `const: @int` | array, определяющий число для чтения в каждом направлении |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_VarReadData ( mat_t * mat , matvar_t * matvar , void * data , const int * start , const int * stride , const int * edge )
```

**Результат:** 0 об успехе

**Форма вызова [`Mat_VarReadData`](../document.lm2#L69778):**

```lm2
document\matrix\matio\Mat_VarReadData(input_mat input_matvar input_data input_start input_stride input_edge)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Считывает данные из переменной MAT.  Переменная должна быть прочитана Mat_VarReadInfo.

</details>

**Реализация C:** [mat.c:2675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2675)

Источник: [mat.c:2661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2661) · [matio.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-319) · [Адаптер LMX: document.lm2:69761](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69761)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_f90828da1c2361cb"></a>
## `Mat_VarReadDataAll`

Считывает все данные для переменной Matlab.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | pointer файловой structure Matlab MAT |
| `matvar` | `@matvar_t` | Переменная, данные которой необходимо прочитать |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_VarReadDataAll ( mat_t * mat , matvar_t * matvar )
```

**Результат:** ненулевое значение в случае ошибки

**Форма вызова [`Mat_VarReadDataAll`](../document.lm2#L69720):**

```lm2
document\matrix\matio\Mat_VarReadDataAll(input_mat input_matvar)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Выделяет memory и считывает данные для данной переменной Matlab.

</details>

**Реализация C:** [mat.c:2727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2727)

Источник: [mat.c:2718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2718) · [matio.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-321) · [Адаптер LMX: document.lm2:69711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69711)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_9873043966bb4106"></a>
## `Mat_VarReadDataLinear`

Считывает подмножество переменной MAT, используя индексацию 1-D.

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

**Результат:** 0 об успехе

**Форма вызова [`Mat_VarReadDataLinear`](../document.lm2#L69800):**

```lm2
document\matrix\matio\Mat_VarReadDataLinear(input_mat input_matvar input_data input_start input_stride input_edge)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Считывает данные из переменной MAT, используя линейный (1-D) режим индексации. Переменная должна быть прочитана Mat_VarReadInfo.

</details>

**Реализация C:** [mat.c:2753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2753)

Источник: [mat.c:2739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2739) · [matio.h:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-322) · [Адаптер LMX: document.lm2:69783](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69783)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_b00ed6a7aa741087"></a>
## `Mat_VarReadInfo`

Считывает информацию о переменной с заданным именем из файла MAT.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | pointer на файл MAT. |
| `name` | `const: @char` | Имя переменной для чтения |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarReadInfo ( mat_t * mat , const char * name )
```

**Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

**Форма вызова [`Mat_VarReadInfo`](../document.lm2#L69680):**

```lm2
document\matrix\matio\Mat_VarReadInfo(input_mat input_name)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Считывает информацию именованной переменной (или следующей переменной, если имя NULL) (class, комплекс flag/глобальный/логический, ранг, размеры и имя) из файла Matlab MAT.

</details>

**Реализация C:** [mat.c:2875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2875)

Источник: [mat.c:2863](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2863) · [matio.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-324) · [Адаптер LMX: document.lm2:69663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69663)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_220bffe162dc5319"></a>
## `Mat_VarReadNext`

Считывает следующую переменную в файле MAT.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | pointer на файл MAT. |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarReadNext ( mat_t * mat )
```

**Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

**Форма вызова [`Mat_VarReadNext`](../document.lm2#L70030):**

```lm2
document\matrix\matio\Mat_VarReadNext(input_mat)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Считывает следующую переменную в файле Matlab MAT.

</details>

**Реализация C:** [mat.c:2989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2989)

Источник: [mat.c:2980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2980) · [matio.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-325) · [Адаптер LMX: document.lm2:70023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70023)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_a07a016d3b1b45d7"></a>
## `Mat_VarReadNextInfo`

Считывает информацию о следующей переменной в файле MAT.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | pointer на файл MAT. |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarReadNextInfo ( mat_t * mat )
```

**Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

**Форма вызова [`Mat_VarReadNextInfo`](../document.lm2#L70037):**

```lm2
document\matrix\matio\Mat_VarReadNextInfo(input_mat)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Считывает информацию о следующей переменной (class, комплексные/глобальные/логические flag, ранг, размеры, имя и т. д.) из файла Matlab MAT. После чтения файл MAT располагается после текущей переменной.

</details>

**Реализация C:** [mat.c:2806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2806)

Источник: [mat.c:2795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2795) · [matio.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-327) · [Адаптер LMX: document.lm2:70023](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-70023)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_ffb737e24610a0ad"></a>
## `Mat_VarReadNextInfoPredicate`

Считывает информацию следующей переменной в отфильтрованном файле MAT.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | pointer на файл MAT. |
| `pred` | `mat_iter_pred_t` | callback пользователя |
| `user_data` | `const: @` | Пользовательские данные, которые будут переданы в callback |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarReadNextInfoPredicate ( mat_t * mat , mat_iter_pred_t pred , const void * user_data )
```

**Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

**Форма вызова [`Mat_VarReadNextInfoPredicate`](../document.lm2#L69696):**

```lm2
document\matrix\matio\Mat_VarReadNextInfoPredicate(input_mat input_pred input_user_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Считывает информацию о следующей переменной (class, комплексные/глобальные/логические flag, ранг, размеры, имя и т. д.) из файла Matlab MAT. Вызывает callback пользователя, чтобы проверить, где переменная должна быть полностью прочитана или пропущена.
Если пропущено, пытается прочитать следующее до принятия или EOF.
После чтения файл MAT располагается после текущей переменной.

</details>

**Реализация C:** [mat.c:2826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2826)

Источник: [mat.c:2811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2811) · [matio.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-328) · [Адаптер LMX: document.lm2:69685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69685)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_66feeedd1079788b"></a>
## `Mat_VarReadNextPredicate`

Считывает следующую переменную в отфильтрованном файле MAT.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `@mat_t` | pointer на файл MAT. |
| `pred` | `mat_iter_pred_t` | Необязательный обработчик отбора переменных по имени и пользовательскому контексту; нулевой результат пропускает переменную, а нулевой указатель принимает все. † |
| `user_data` | `const: @` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarReadNextPredicate ( mat_t * mat , mat_iter_pred_t pred , const void * user_data )
```

**Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

**Форма вызова [`Mat_VarReadNextPredicate`](../document.lm2#L69706):**

```lm2
document\matrix\matio\Mat_VarReadNextPredicate(input_mat input_pred input_user_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Считывает следующую переменную в файле Matlab MAT. Вызывает callback пользователя, чтобы проверить, где переменная должна быть полностью прочитана или пропущена.
Если пропущено, пытается прочитать следующее до принятия или EOF.

</details>

**Реализация C:** [mat.c:3006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-3006)

Источник: [mat.c:2994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-2994) · [matio.h:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-326) · [Адаптер LMX: document.lm2:69685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69685)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_0af762344c187dc4"></a>
## `Mat_VarSetCell`

Устанавливает элемент array ячеек по определенному index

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

**Результат:** pointer на предыдущий элемент ячейки или NULL, если предыдущего элемента ячейки не было или произошла ошибка.

**Форма вызова [`Mat_VarSetCell`](../document.lm2#L69862):**

```lm2
document\matrix\matio\Mat_VarSetCell(input_matvar input_index input_cell)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Устанавливает элемент array ячеек по заданному относительному index 0 в `cell.`.

</details>

**Реализация C:** [matvar_cell.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=ru#line-181)

Источник: [matvar_cell.c:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_cell.c&lang=ru#line-170) · [matio.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-330) · [Адаптер LMX: document.lm2:69851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69851)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_2316a516b93fd30b"></a>
## `Mat_VarSetStructFieldByIndex`

Устанавливает field structure в заданную переменную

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

**Результат:** pointer на предыдущее field (NULL, если предыдущего field нет)

**Форма вызова [`Mat_VarSetStructFieldByIndex`](../document.lm2#L69880):**

```lm2
document\matrix\matio\Mat_VarSetStructFieldByIndex(input_matvar input_field_index input_index input_field)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Устанавливает field structure, заданное index относительного field 0 field_index для данного index относительной structure 0 `index`, в field.

</details>

**Реализация C:** [matvar_struct.c:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-569)

Источник: [matvar_struct.c:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-556) · [matio.h:331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-331) · [Адаптер LMX: document.lm2:69867](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69867)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_910c71733fbca6f6"></a>
## `Mat_VarSetStructFieldByName`

Устанавливает field structure в заданную переменную

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `matvar` | `@matvar_t` | pointer на переменную Structure MAT |
| `field_name` | `const: @char` | Имя field structure |
| `index` | `size_t` | линейный index array structure |
| `field` | `@matvar_t` | Новая переменная field |

**Тип результата LMX:** `@EXTERN_matvar_t`.

```c
EXTERN matvar_t * Mat_VarSetStructFieldByName ( matvar_t * matvar , const char * field_name , size_t index , matvar_t * field )
```

**Результат:** pointer на предыдущее field (NULL, если предыдущего field нет)

**Форма вызова [`Mat_VarSetStructFieldByName`](../document.lm2#L69846):**

```lm2
document\matrix\matio\Mat_VarSetStructFieldByName(input_matvar input_field_name input_index input_field)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Устанавливает указанное имя field structure в заданном field 0 относительно `index`.

</details>

**Реализация C:** [matvar_struct.c:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-609)

Источник: [matvar_struct.c:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatvar_struct.c&lang=ru#line-597) · [matio.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-333) · [Адаптер LMX: document.lm2:69833](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69833)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_a687c0f2eaeb2bc7"></a>
## `Mat_VarWrite`

Записывает заданную переменную MAT в файл MAT.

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

**Результат:** 0 об успехе

**Форма вызова [`Mat_VarWrite`](../document.lm2#L69737):**

```lm2
document\matrix\matio\Mat_VarWrite(input_mat input_matvar input_compress)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Записывает информацию переменной MAT, хранящуюся в matvar, в данный файл MAT.
Переменная будет записана в конец файла.

</details>

**Реализация C:** [mat.c:3101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-3101)

Источник: [mat.c:3088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-3088) · [matio.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-335) · [Адаптер LMX: document.lm2:69725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69725)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)

<a id="scenario-more_data_matio_matrix"></a>
**Сохранить матрицу в MAT-файл**

Создадим MAT-файл с матрицей 2×2 из чисел double. Значения передаются в порядке столбцов, принятом в MAT: [1, 2] — первый столбец, [3, 4] — второй.

```lm3
include: "../bindings/document.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/knowledge_extra_matio.lm2"

MatioMatrix:
    return: int
    run:
        [2]size_t: dimensions := [2, 2]
        [4]double: values := [1, 2, 3, 4]
        @document\matrix\matio\mat_t: file := document\matrix\Mat_CreateVer("matrix.mat", "Example matrix", MatioNative\MAT_FT_MAT5())
        Standard\assert(file != 0)
        @document\matrix\matio\matvar_t: variable := document\matrix\Mat_VarCreate("samples", MatioNative\MAT_C_DOUBLE(), MatioNative\MAT_T_DOUBLE(), 2, @dimensions[0], @values[0], 0)
        Standard\assert(variable != 0 && document\matrix\Mat_VarWrite(file, variable, MatioNative\MAT_COMPRESSION_NONE()) = 0)
        document\matrix\Mat_VarFree(variable)
        Standard\assert(document\matrix\Mat_Close(file) = 0)
        file := document\matrix\Mat_Open("matrix.mat", MatioNative\MAT_ACC_RDONLY())
        Standard\assert(file != 0)
        variable := document\matrix\Mat_VarRead(file, "samples")
        Standard\assert(variable != 0 && variable\rank = 2 && variable\dims[0] = 2 && variable\dims[1] = 2)
        Standard\assert(variable\class_type = MatioNative\MAT_C_DOUBLE() && Standard\memcmp(variable\data, @values[0], 4 * sizeof(values[0])) = 0)
        document\matrix\Mat_VarFree(variable)
        Standard\assert(document\matrix\Mat_Close(file) = 0)
        Standard\assert(Standard\remove("matrix.mat") = 0)
        Standard\puts("MAT samples: 2 x 2 matrix restored")
        return: 0
```

После повторного открытия проверим имя переменной, тип, размеры и все четыре значения. Переменная владеет копией данных и освобождается отдельно от файла.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_matio_matrix.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_matio_matrix.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_f8f3ed7c2c0ac8c4"></a>
## `Mat_VarWriteAppend`

Записывает/добавляет данную переменную MAT в файл версии 7.3 MAT .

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

**Результат:** 0 об успехе

**Форма вызова [`Mat_VarWriteAppend`](../document.lm2#L69756):**

```lm2
document\matrix\matio\Mat_VarWriteAppend(input_mat input_matvar input_compress input_dim)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Записывает числовые данные переменной MAT, хранящиеся в matvar, в заданный файл MAT. Переменная будет записана в конец файла, если она еще не существует или добавлена ​​к существующей переменной.

</details>

**Реализация C:** [mat.c:3198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-3198)

Источник: [mat.c:3183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-3183) · [matio.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-336) · [Адаптер LMX: document.lm2:69742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69742)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_dc8135c294f75046"></a>
## `Mat_VarWriteData`

Записывает данные в переменную MAT.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `const: @mat_t` | MAT файл для записи. |
| `matvar` | `@matvar_t` | MAT переменная информация для записи |
| `data` | `@` | pointer на данные для записи |
| `start` | `const: @int` | array стартовых index |
| `stride` | `const: @int` | stride данных |
| `edge` | `const: @int` | array, определяющий число для чтения в каждом направлении |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_VarWriteData ( const mat_t * mat , matvar_t * matvar , void * data , const int * start , const int * stride , const int * edge )
```

**Результат:** 1

**Форма вызова [`Mat_VarWriteData`](../document.lm2#L69476):**

```lm2
document\matrix\matio\Mat_VarWriteData(input_mat input_matvar input_data input_start input_stride input_edge)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Записывает данные в переменную MAT.  Переменная должна быть предварительно записана с помощью Mat_VarWriteInfo.

устарел:
см.: Mat_VarWrite/Mat_VarWriteAppend

</details>

**Реализация C:** [mat.c:3078](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-3078)

Источник: [mat.c:3062](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-3062) · [matio.h:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-339) · [Адаптер LMX: document.lm2:69459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69459)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_8fe1b55b76e3e58b"></a>
## `Mat_VarWriteInfo`

Записывает заданную переменную MAT в файл MAT.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `mat` | `const: @mat_t` | MAT файл для записи. |
| `matvar` | `@matvar_t` | MAT переменная информация для записи |

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_VarWriteInfo ( const mat_t * mat , matvar_t * matvar )
```

**Результат:** 1

**Форма вызова [`Mat_VarWriteInfo`](../document.lm2#L69454):**

```lm2
document\matrix\matio\Mat_VarWriteInfo(input_mat input_matvar)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Записывает информацию переменной MAT, хранящуюся в matvar, в данный файл MAT.
Переменная будет записана в конец файла.

устарел:
см.: Mat_VarWrite/Mat_VarWriteAppend

</details>

**Реализация C:** [mat.c:3053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-3053)

Источник: [mat.c:3041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmat.c&lang=ru#line-3041) · [matio.h:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-338) · [Адаптер LMX: document.lm2:69445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=ru#line-69445)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_48e5e6df4d812756"></a>
## `Mat_VerbMessage`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `level` | `int` | Уровень подробности вывода. |
| `format` | `const: @char` | Формат message. |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `EXTERN_int`.

```c
EXTERN int Mat_VerbMessage ( int level , const char * format , ... ) MATIO_FORMATATTR_PRINTF2
```

**Нативный результат:** `EXTERN int`.

**Форма вызова `Mat_VerbMessage`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [io.c:357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-357)

Источник: [matio.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-267) · [Описание LMX: knowledge_extra_matio.lmx:109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_matio.lmx&lang=ru#line-109) · [io.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-354) · [io.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-353)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)


<a id="method-capi_73704d8df1bc3a3e"></a>
## `Mat_Warning`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `format` | `const: @char` | Format string в формате printf. |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `EXTERN_void`.

```c
EXTERN void Mat_Warning ( const char * format , ... ) MATIO_FORMATATTR_PRINTF1
```

**Нативный результат:** `EXTERN void`.

**Форма вызова `Mat_Warning`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [io.c:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-491)

Источник: [matio.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fmatio.h&lang=ru#line-268) · [Описание LMX: knowledge_extra_matio.lmx:110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fknowledge_extra_matio.lmx&lang=ru#line-110) · [io.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmatio%2Fsrc%2Fio.c&lang=ru#line-487)

**По теме:** [DevDocs: Файловый ввод-вывод C: по теме](https://devdocs.io/c/io) · [Википедия: MATLAB](https://ru.wikipedia.org/wiki/MATLAB) · [Репозиторий: matio](https://github.com/tbeu/matio)
