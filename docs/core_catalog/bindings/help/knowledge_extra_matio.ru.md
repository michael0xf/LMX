# knowledge_extra:matio — справка по методам

Закреплённая версия исходников: `1.6.0`. Лицензия: BSD-2-Clause AND CC0-1.0 AND LicenseRef-snprintf-permissive.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_4b7870784a51d670"></a>
## `Mat_CalcSingleSubscript`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rank` | `int` | Ранг переменной |
| `dims` | `const int *` | Размеры переменной |
| `subs` | `const int *` | array индексов измерений |

```c
EXTERN int Mat_CalcSingleSubscript ( int rank , const int * dims , const int * subs )
```

Другие function

Вычислить один index из набора значений index

Вычисляет один линейный index (относительно 0) с учетом относительного index 1 для каждого измерения.  В расчетах используется формула, приведенная ниже, где index — это линейный index, s — array длиной RANK, где каждый элемент — это index соответствующего измерения, D — array, элементы которого являются размерами переменной.
[ index = \sum\limits_{k=0}^{RANK-1} [(s_k - 1) \prod\limits_{l=0}^{k} D_l ] ]

**Результат:** Одиночный (линейный) индекс

**Форма вызова:**

```lm2
document\matrix\matio\Mat_CalcSingleSubscript(rank := input_rank; dims := input_dims; subs := input_subs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:2163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2163) · [matio.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L342) · [matio.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L343)


<a id="method-capi_1bb3065c6ee5943c"></a>
## `Mat_CalcSingleSubscript2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rank` | `int` | Ранг переменной |
| `dims` | `const size_t *` | Размеры переменной |
| `subs` | `const size_t *` | array индексов измерений |
| `index` | `size_t *` | [out] Одиночный (линейный) индекс |

```c
EXTERN int Mat_CalcSingleSubscript2 ( int rank , const size_t * dims , const size_t * subs , size_t * index )
```

Вычислить один индекс из набора значений индекса

Вычисляет один линейный index (относительно 0) с учетом относительного index 1 для каждого измерения.  В расчетах используется формула, приведенная ниже, где index — это линейный index, s — array длиной RANK, где каждый элемент — это index соответствующего измерения, D — array, элементы которого являются размерами переменной.
[ index = \sum\limits_{k=0}^{RANK-1} [(s_k - 1) \prod\limits_{l=0}^{k} D_l ] ]

**Результат:** 0 об успехе

**Форма вызова:**

```lm2
document\matrix\matio\Mat_CalcSingleSubscript2(rank := input_rank; dims := input_dims; subs := input_subs; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:2211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2211) · [matio.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L344)


<a id="method-capi_8495062b4e612b53"></a>
## `Mat_CalcSubscripts`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rank` | `int` | Ранг переменной |
| `dims` | `const int *` | Размеры переменной |
| `index` | `int` | Линейный index |

```c
EXTERN int * Mat_CalcSubscripts ( int rank , const int * dims , int index )
```

Вычислить набор значений индекса из одного (линейного) индекса

Вычисляет index относительно 1 для каждого измерения с учетом линейного index относительно 0.  index вычисляются следующим образом: s — array index измерений, D — array измерений, а index — линейный index.
[ s_k = \lfloor\frac{1}{L} \prod\limits_{l = 0}^{k} D_l\rfloor + 1 ] [ L = index - \sum\limits_{l = k}^{RANK - 1} s_k \prod\limits_{m = 0}^{k} D_m ]

**Результат:** array индексов измерений

**Форма вызова:**

```lm2
document\matrix\matio\Mat_CalcSubscripts(rank := input_rank; dims := input_dims; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:2253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2253) · [matio.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L346)


<a id="method-capi_08e99f1257bce819"></a>
## `Mat_CalcSubscripts2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `rank` | `int` | Ранг переменной |
| `dims` | `const size_t *` | Размеры переменной |
| `index` | `size_t` | Линейный index |

```c
EXTERN size_t * Mat_CalcSubscripts2 ( int rank , const size_t * dims , size_t index )
```

Вычислить набор значений индекса из одного (линейного) индекса

Вычисляет index относительно 1 для каждого измерения с учетом линейного index относительно 0.  index вычисляются следующим образом: s — array index измерений, D — array измерений, а index — линейный index.
[ s_k = \lfloor\frac{1}{L} \prod\limits_{l = 0}^{k} D_l\rfloor + 1 ] [ L = index - \sum\limits_{l = k}^{RANK - 1} s_k \prod\limits_{m = 0}^{k} D_m ]

**Результат:** array индексов измерений

**Форма вызова:**

```lm2
document\matrix\matio\Mat_CalcSubscripts2(rank := input_rank; dims := input_dims; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:2295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2295) · [matio.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L347)


<a id="method-capi_970060d7a2afaa63"></a>
## `Mat_Close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mat` | `mat_t *` | pointer на файл MAT. |

```c
EXTERN int Mat_Close ( mat_t * mat )
```

Закрывает открытый файл Matlab MAT.

Закрывает данный файл Matlab MAT и освобождает всю memory вместе с ним.

**Результат:** 0 об успехе

**Форма вызова:**

```lm2
document\matrix\matio\Mat_Close(mat := input_mat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L919) · [matio.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L276)


<a id="method-capi_892d5a89fbe4c2b6"></a>
## `Mat_CreateVer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `matname` | `const char *` | Имя создаваемого файла MAT. |
| `hdr_str` | `const char *` | Необязательная string заголовка NULL для использования по умолчанию. |
| `mat_file_ver` | `enum mat_ft` | Версия файла MAT для создания |

```c
EXTERN mat_t * Mat_CreateVer ( const char * matname , const char * hdr_str , enum mat_ft mat_file_ver )
```

Создайте новый файл Matlab MAT.

Создает новый файл Matlab MAT.

Пытается создать новый файл Matlab MAT с заданным именем и необязательной string заголовка.  Если string заголовка не указана, используется string по умолчанию, содержащая программное обеспечение, версию и дату.  Если задана string заголовка, в файл записываются не более первых символов 116.
Данная string заголовка не обязательно должна состоять из полных символов 116, но должна заканчиваться NULL.

**Результат:** pointer на файл MAT или NULL, если это не удалось.  Это не простой FILE* и его не следует использовать как таковой.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_CreateVer(matname := input_matname; hdr_str := input_hdr_str; mat_file_ver := input_mat_file_ver)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L667) · [matio.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L273) · [matio.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L275)


<a id="method-capi_764572380f522dcf"></a>
## `Mat_Critical`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `format` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
EXTERN void Mat_Critical ( const char * format , ... ) MATIO_FORMATATTR_PRINTF1
```

**Native result:** `EXTERN void`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [matio.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L257)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_92577a2fdaafba24"></a>
## `Mat_DebugMessage`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `level` | `int` | Параметр исходного C-объявления. |
| `format` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
EXTERN int Mat_DebugMessage ( int level , const char * format , ... ) MATIO_FORMATATTR_PRINTF2
```

**Native result:** `EXTERN int`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [matio.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L266)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_726c9349a840d28c"></a>
## `Mat_Error`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `format` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
EXTERN MATIO_NORETURN void Mat_Error ( const char * format , ... ) MATIO_NORETURNATTR MATIO_FORMATATTR_PRINTF1
```

**Native result:** `EXTERN MATIO_NORETURN void`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [matio.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L258)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7aace6b0c4141e69"></a>
## `Mat_GetDir`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mat` | `mat_t *` | pointer на файл MAT. |
| `n` | `size_t *` | [out] Количество переменных в данном файле MAT. |

```c
EXTERN char * const * Mat_GetDir ( mat_t * mat , size_t * n )
```

Получает список переменных файла MAT.

Получает список переменных файла MAT.

**Результат:** array имен переменных

**Форма вызова:**

```lm2
document\matrix\matio\Mat_GetDir(mat := input_mat; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:1037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1037) · [matio.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L282)


<a id="method-capi_628668d4fc2e7f43"></a>
## `Mat_GetFileAccessMode`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mat` | `const mat_t *` | pointer на файл MAT. |

```c
EXTERN enum mat_acc Mat_GetFileAccessMode ( const mat_t * mat )
```

Получает режим доступа к файлу данного файла MAT.

Получает режим доступа к файлу данного файла MAT.

**Результат:** Режим доступа к файлу MAT

**Форма вызова:**

```lm2
document\matrix\matio\Mat_GetFileAccessMode(mat := input_mat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L973) · [matio.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L278)


<a id="method-capi_c40510c58bb2f1c4"></a>
## `Mat_GetFilename`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mat` | `const mat_t *` | pointer на файл MAT. |

```c
EXTERN const char * Mat_GetFilename ( const mat_t * mat )
```

Получает имя для данного файла MAT.

Получает имя для данного файла MAT.

**Результат:** MAT имя файла

**Форма вызова:**

```lm2
document\matrix\matio\Mat_GetFilename(mat := input_mat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L989) · [matio.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L279)


<a id="method-capi_5e27162d17a3dbe7"></a>
## `Mat_GetHeader`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mat` | `const mat_t *` | pointer на файл MAT. |

```c
EXTERN const char * Mat_GetHeader ( const mat_t * mat )
```

Получает заголовок для данного файла MAT.

Получает заголовок для данного файла MAT.

**Результат:** Заголовок MAT

**Форма вызова:**

```lm2
document\matrix\matio\Mat_GetHeader(mat := input_mat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1005) · [matio.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L280)


<a id="method-capi_6e2028f0726b0831"></a>
## `Mat_GetLibraryVersion`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `major` | `int *` | pointer для хранения основного номера версии библиотеки. |
| `minor` | `int *` | pointer для хранения дополнительного номера версии библиотеки. |
| `release` | `int *` | pointer для хранения номера версии библиотеки. |

```c
EXTERN void Mat_GetLibraryVersion ( int * major , int * minor , int * release )
```

Библиотечная function

Получить версию библиотеки

Получает номер версии библиотеки

**Native result:** `EXTERN void`.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_GetLibraryVersion(major := input_major; minor := input_minor; release := input_release)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L649) · [matio.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L251) · [matio.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L252)


<a id="method-capi_dac68f6e93d5db8a"></a>
## `Mat_GetVersion`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mat` | `const mat_t *` | pointer на файл MAT. |

```c
EXTERN enum mat_ft Mat_GetVersion ( const mat_t * mat )
```

Получает версию данного файла MAT.

Получает версию данного файла MAT.

**Результат:** Версия файла MAT

**Форма вызова:**

```lm2
document\matrix\matio\Mat_GetVersion(mat := input_mat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:1021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1021) · [matio.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L281)


<a id="method-capi_14a09d69a1866858"></a>
## `Mat_Help`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `helpstr` | `const char * [ ]` | array string с NULL в качестве последнего элемента |

```c
EXTERN MATIO_NORETURN void Mat_Help ( const char * helpstr [ ] )
```

Выводит вспомогательную строку на стандартный вывод и завершает работу со статусом EXIT_SUCCESS (обычно 0).

Выводит array string на стандартный вывод и завершает работу со статусом EXIT_SUCCESS.  array string должен иметь NULL в качестве последнего элемента.

**Native result:** `EXTERN MATIO_NORETURN void`.

**Пример из документации:**

```c
char *helpstr[] = {"My Help string line1","My help string line 2",NULL};
Mat_Help(helpstr);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_Help(helpstr := input_helpstr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [io.c:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L408) · [matio.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L260)


<a id="method-capi_145845907154d34d"></a>
## `Mat_LogClose`

### Аргументы

Без аргументов.

```c
EXTERN int Mat_LogClose ( void )
```

Закрывает систему журналирования

**Native result:** `EXTERN int`.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_LogClose()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [io.c:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L428) · [matio.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L262)


<a id="method-capi_d8c13f6aae912530"></a>
## `Mat_LogInit`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `prog_name` | `const char *` | Имя программы, инициализирующей function журналирования |

```c
EXTERN int Mat_LogInit ( const char * prog_name )
```

Инициализирует систему журналирования

**Результат:** 0 об успехе

**Форма вызова:**

```lm2
document\matrix\matio\Mat_LogInit(prog_name := input_prog_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [io.c:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L443) · [matio.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L261)


<a id="method-capi_ccef6c225b427574"></a>
## `Mat_LogInitFunc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `prog_name` | `const char *` | Имя программы, инициализирующей function журналирования |
| `log_func` | `void ( * ) ( int log_level , const char * message )` | pointer на function для ведения журнала |

```c
EXTERN int Mat_LogInitFunc ( const char * prog_name , void ( * log_func ) ( int log_level , const char * message ) )
```

Инициализирует систему журналирования

**Результат:** 0 об успехе

**Форма вызова:**

```lm2
document\matrix\matio\Mat_LogInitFunc(prog_name := input_prog_name; log_func := input_log_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [io.c:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L463) · [matio.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L263)


<a id="method-capi_34106572540ce0cb"></a>
## `Mat_Message`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `format` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
EXTERN int Mat_Message ( const char * format , ... ) MATIO_FORMATATTR_PRINTF1
```

**Native result:** `EXTERN int`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [matio.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L265)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a87a9710926dc74f"></a>
## `Mat_Open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `matname` | `const char *` | Имя файла MAT, который нужно открыть. |
| `mode` | `int` | Режим доступа к файлам (MAT_ACC_RDONLY,MAT_ACC_RDWR,etc). |

```c
EXTERN mat_t * Mat_Open ( const char * matname , int mode )
```

Открывает существующий файл Matlab MAT.

Пытается открыть файл Matlab MAT с заданным именем.

**Результат:** pointer на файл MAT или NULL, если это не удалось.  Это не простой FILE* и его не следует использовать как таковой.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_Open(matname := input_matname; mode := input_mode)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L709) · [matio.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L277)


<a id="method-capi_e4a0fd5db1f648b0"></a>
## `Mat_Rewind`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mat` | `mat_t *` | pointer на файл MAT. |

```c
EXTERN int Mat_Rewind ( mat_t * mat )
```

Перематывает файл Matlab MAT к первой переменной.

Перематывает файл Matlab MAT к первой переменной.

**Результат:** 0 об успехе

**Форма вызова:**

```lm2
document\matrix\matio\Mat_Rewind(mat := input_mat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1120) · [matio.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L283)


<a id="method-capi_455163f1ae540e99"></a>
## `Mat_SetDebug`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `d` | `int` | устанавливает уровень отладки журналирования |

```c
EXTERN int Mat_SetDebug ( int d )
```

Установить parameter отладки

Устанавливает уровень отладки.  Это значение используется программой для определения того, какую информацию следует вывести на экран.

**Native result:** `EXTERN int`.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_SetDebug(d := input_d)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [io.c:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L285) · [matio.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L256)


<a id="method-capi_a48212b0db5c35bb"></a>
## `Mat_SetVerbose`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `verb` | `int` | устанавливает уровень детализации журналирования |
| `s` | `int` | устанавливает уровень молчания при регистрации |

```c
EXTERN int Mat_SetVerbose ( int verb , int s )
```

io.c

Устанавливает подробные parameter

Устанавливает уровень подробностей и уровень молчания.  Эти значения используются программами для определения того, какую информацию следует вывести на экран.

**Native result:** `EXTERN int`.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_SetVerbose(verb := input_verb; s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [io.c:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L268) · [matio.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L254) · [matio.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L255)


<a id="method-capi_3ded817195ca9354"></a>
## `Mat_SizeOf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `data_type` | `enum matio_types` | Перечисление datatype |

```c
EXTERN size_t Mat_SizeOf ( enum matio_types data_type )
```

Вычислить размер datatype MAT

**Результат:** размер datatype в byte

**Форма вызова:**

```lm2
document\matrix\matio\Mat_SizeOf(data_type := input_data_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [io.c:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/io.c#L500) · [matio.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L269)


<a id="method-capi_27196d4aa267f7d1"></a>
## `Mat_SizeOfClass`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `class_type` | `int` | type class Matlab (MAT_C_*) |

```c
EXTERN size_t Mat_SizeOfClass ( int class_type )
```

Возвращает размер class Matlab.

Возвращает размер (в byte) class Matlab class_type.

**Результат:** Размер class

**Форма вызова:**

```lm2
document\matrix\matio\Mat_SizeOfClass(class_type := input_class_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:1148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1148) · [matio.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L270)


<a id="method-capi_62bdea1956fd1b3b"></a>
## `Mat_VarAddStructField`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `matvar` | `matvar_t *` | pointer на переменную Structure MAT |
| `fieldname` | `const char *` | Имя добавляемого field |

```c
EXTERN int Mat_VarAddStructField ( matvar_t * matvar , const char * fieldname )
```

Добавляет field в structure

Добавляет данное field в structure. field должны представлять собой array pointer matvar_t того же размера, что и structure (т. е. field 1 на каждый элемент structure).

**Результат:** 0 об успехе

устарело: вместо этого используйте Mat_VarAddStructField2.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarAddStructField(matvar := input_matvar; fieldname := input_fieldname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [matvar_struct.c:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L119) · [matio.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L304)


<a id="method-capi_23f1404b2baccebe"></a>
## `Mat_VarCalloc`

### Аргументы

Без аргументов.

```c
EXTERN matvar_t * Mat_VarCalloc ( void )
```

MAT переменные function

Выделяет memory для нового matvar_t и инициализирует все field.

**Native result:** `EXTERN matvar_t *`.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarCalloc()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [mat.c:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1196) · [matio.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L285) · [matio.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L286)


<a id="method-capi_0bc89ff60791ba18"></a>
## `Mat_VarCreate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `name` | `const char *` | Имя создаваемой переменной |
| `class_type` | `enum matio_classes` | type class переменной в Matlab (один из class mx) |
| `data_type` | `enum matio_types` | datatype переменной (один из type MAT_T_) |
| `rank` | `int` | Ранг переменной |
| `dims` | `const size_t *` | array размерностей переменной ранга размера |
| `data` | `const void *` | pointer на данные |
| `opt` | `int` | 0, или поразрядно, или из следующих вариантов: - MAT_F_DONT_COPY_DATA, чтобы просто использовать pointer на данные, а не копировать сами данные. Обратите внимание, что pointer не должен освобождаться, пока вы не закончите работу с переменной mat.  function Mat_VarFree не освобождает данные, созданные с помощью MAT_F_DONT_COPY_DATA, поэтому освободите их самостоятельно. - MAT_F_COMPLEX, чтобы указать, что данные являются сложными.  Переменная данных должна быть pointer на type mat_complex_split_t. - MAT_F_GLOBAL, чтобы назначить переменную как глобальную переменную. - MAT_F_LOGICAL, чтобы указать, что это логическая переменная. |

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

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarCreate(name := input_name; class_type := input_class_type; data_type := input_data_type; rank := input_rank; dims := input_dims; data := input_data; opt := input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:1251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1251) · [matio.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L287)


<a id="method-capi_c3526c350f5e7f2a"></a>
## `Mat_VarCreateStruct`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `name` | `const char *` | Имя создаваемой структурной переменной |
| `rank` | `int` | Ранг переменной |
| `dims` | `const size_t *` | array размерностей переменной ранга размера |
| `fields` | `const char * const *` | array имен полей `nfields` |
| `nfields` | `unsigned` | Количество field в structure |

```c
EXTERN MATIO_DEPRECATED matvar_t * Mat_VarCreateStruct ( const char * name , int rank , const size_t * dims , const char * const * fields , unsigned nfields )
```

Создает переменную structure MATLAB с заданным именем и field.

**Результат:** pointer на переменную новой structure MATLAB в случае успеха, NULL в случае ошибки.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarCreateStruct(name := input_name; rank := input_rank; dims := input_dims; fields := input_fields; nfields := input_nfields)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [matvar_struct.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L80) · [matio.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L290)


<a id="method-capi_73592af256724ed5"></a>
## `Mat_VarCreateStruct2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `name` | `const char *` | Имя создаваемой структурной переменной |
| `rank` | `int` | Ранг переменной |
| `dims` | `const size_t *` | array размерностей переменной ранга размера |
| `fields` | `const char * const *` | NULL-заканчивающийся array имен полей |

```c
EXTERN matvar_t * Mat_VarCreateStruct2 ( const char * name , int rank , const size_t * dims , const char * const * fields )
```

Создает переменную structure MATLAB с заданным именем и field.

**Результат:** pointer на переменную новой structure MATLAB в случае успеха, NULL в случае ошибки.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarCreateStruct2(name := input_name; rank := input_rank; dims := input_dims; fields := input_fields)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [matvar_struct.c:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L97) · [matio.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L293)


<a id="method-capi_237f5b0c5033445d"></a>
## `Mat_VarDelete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mat` | `mat_t *` | pointer на файловую structure mat_t |
| `name` | `const char *` | Имя переменной, которую нужно удалить |

```c
EXTERN int Mat_VarDelete ( mat_t * mat , const char * name )
```

Удаляет переменную из файла

**Результат:** 0 об успехе

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarDelete(mat := input_mat; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:1589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1589) · [matio.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L295)


<a id="method-capi_7208cb418400d258"></a>
## `Mat_VarDuplicate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `in` | `const matvar_t *` | pointer на structure matvar_t, которую нужно продублировать |
| `opt` | `int` | 0 выполняет неглубокий дубликат и присваивает только pointer данных дублированному array.  1 выполнит глубокое дублирование и фактически дублирует содержимое данных.  Предупреждение. Если вы выполните поверхностное копирование и освободите обе structure, данные будут освобождены дважды, а memory будет повреждена.  Это может быть исправлено в более поздней версии. |

```c
EXTERN matvar_t * Mat_VarDuplicate ( const matvar_t * in , int opt )
```

Дублирует structure matvar_t.

Предоставляет чистую function для дублирования structure matvar_t.

**Результат:** pointer на дублированную structure matvar_t.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarDuplicate(in := input_in; opt := input_opt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:1736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1736) · [matio.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L296)


<a id="method-capi_d28005bff9ff7151"></a>
## `Mat_VarFree`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `matvar` | `matvar_t *` | pointer на structure matvar_t |

```c
EXTERN void Mat_VarFree ( matvar_t * matvar )
```

Освобождает всю выделенную memory, связанную со structure.

Освобождает memory, используемую переменной MAT.  Освобождает данные, связанные с переменной MAT, если она не NULL и MAT_F_DONT_COPY_DATA не использовалась.

**Native result:** `EXTERN void`.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarFree(matvar := input_matvar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:1976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L1976) · [matio.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L297)


<a id="method-capi_791506cf277c7a8a"></a>
## `Mat_VarGetCell`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `matvar` | `const matvar_t *` | pointer на переменную MAT Cell Array |
| `index` | `int` | линейный index возвращаемой ячейки |

```c
EXTERN matvar_t * Mat_VarGetCell ( const matvar_t * matvar , int index )
```

Возвращает pointer на array ячеек по определенному index.

Возвращает pointer на field array ячеек по заданному относительному index 1.
Файл MAT должен быть файлом Matlab версии 5.

**Результат:** pointer на field array ячеек в случае успеха, NULL в случае ошибки.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarGetCell(matvar := input_matvar; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [matvar_cell.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L13) · [matio.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L298)


<a id="method-capi_239ec5a73ac5ce57"></a>
## `Mat_VarGetCells`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `matvar` | `const matvar_t *` | Переменная Matlab Cell Array |
| `start` | `const int *` | вектор ранга длины с начальными координатами относительно 0 для каждого измерения. |
| `stride` | `const int *` | вектор ранга длины с stride для каждого измерения. |
| `edge` | `const int *` | вектор ранга длины с количеством элементов для чтения в каждом измерении. |

```c
EXTERN matvar_t * * Mat_VarGetCells ( const matvar_t * matvar , const int * start , const int * stride , const int * edge )
```

Индексирует array ячеек

Находит ячейки array ячеек по началу, stride и краю для каждой.
измерение.  Ячейки помещаются в array pointer.  Ячейки освобождаться не должны, но array pointer должен быть освобожден.  Если необходимы копии, используйте Mat_VarDuplicate для каждой ячейки.

Обратите внимание, что эта function ограничена array structure ранга меньше 10.

**Результат:** array pointer на ячейки

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarGetCells(matvar := input_matvar; start := input_start; stride := input_stride; edge := input_edge)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [matvar_cell.c:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L42) · [matio.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L299)


<a id="method-capi_cd8ffccbfb291340"></a>
## `Mat_VarGetCellsLinear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `matvar` | `const matvar_t *` | Переменная Matlab Cell Array |
| `start` | `int` | стартовый index |
| `stride` | `int` | шагать |
| `edge` | `int` | Количество ячеек, которое нужно получить |

```c
EXTERN matvar_t * * Mat_VarGetCellsLinear ( const matvar_t * matvar , int start , int stride , int edge )
```

Индексирует array ячеек

Находит ячейки array ячеек по линейному индексу начала, stride и края.
Ячейки помещаются в array pointer.  Сами ячейки не должны освобождаться, поскольку они являются частью исходного array ячеек, но array pointer должен быть освобожден.  Если необходимы копии, используйте Mat_VarDuplicate для каждой ячейки.
Версия файла MAT должна быть 5.

**Результат:** array pointer на ячейки

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarGetCellsLinear(matvar := input_matvar; start := input_start; stride := input_stride; edge := input_edge)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [matvar_cell.c:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L132) · [matio.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L301)


<a id="method-capi_04da0cb78b52aa8b"></a>
## `Mat_VarGetClassName`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `matvar` | `const matvar_t *` | pointer на structure matvar_t |

```c
EXTERN const char * Mat_VarGetClassName ( const matvar_t * matvar )
```

Возвращает имя class MCOS для непрозрачной/объектной переменной.

**Результат:** string имени class или NULL, если это не переменная MCOS.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarGetClassName(matvar := input_matvar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:2642](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2642) · [matio.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L317)


<a id="method-capi_9c415487db8ccc25"></a>
## `Mat_VarGetNumberOfFields`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `matvar` | `const matvar_t *` | structure переменной Matlab |

```c
EXTERN unsigned Mat_VarGetNumberOfFields ( const matvar_t * matvar )
```

Возвращает количество field в структурной переменной

Возвращает количество field в заданной structure.

**Результат:** Количество field

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarGetNumberOfFields(matvar := input_matvar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [matvar_struct.c:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L184) · [matio.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L303)


<a id="method-capi_566426dd470ad09a"></a>
## `Mat_VarGetSize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `matvar` | `const matvar_t *` | переменная Matlab |

```c
EXTERN size_t Mat_VarGetSize ( const matvar_t * matvar )
```

Вычисляет размер переменной Matlab в byte

**Результат:** размер переменной в byte или 0 в случае ошибки

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarGetSize(matvar := input_matvar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:2339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2339) · [matio.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L302)


<a id="method-capi_7a91f8e86d57b5b4"></a>
## `Mat_VarGetStructField`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `matvar` | `const matvar_t *` | pointer на переменную Structure MAT |
| `name_or_index` | `void *` | Имя field или index field, относительный к 1. Если index используется, он должен быть адресом integer переменной, значением которой является номер index. |
| `opt` | `int` | MAT_BY_NAME, если name_or_index — это имя, или MAT_BY_INDEX, если index был передан. |
| `index` | `int` | линейный index structure для нахождения field |

```c
EXTERN matvar_t * Mat_VarGetStructField ( const matvar_t * matvar , void * name_or_index , int opt , int index )
```

Находит field structure

Возвращает pointer на field structure по заданному относительному index 0.

**Результат:** pointer на field structure в случае успеха, NULL в случае ошибки.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarGetStructField(matvar := input_matvar; name_or_index := input_name_or_index; opt := input_opt; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [matvar_struct.c:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L311) · [matio.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L310)


<a id="method-capi_1d71c3566bddee65"></a>
## `Mat_VarGetStructFieldByIndex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `matvar` | `const matvar_t *` | pointer на переменную Structure MAT |
| `field_index` | `size_t` | 0 — относительный index field. |
| `index` | `size_t` | линейный index array structure |

```c
EXTERN matvar_t * Mat_VarGetStructFieldByIndex ( const matvar_t * matvar , size_t field_index , size_t index )
```

Находит field structure по index field

Возвращает pointer на field structure по заданному относительному index 0.

**Результат:** pointer на field structure в случае успеха, NULL в случае ошибки.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarGetStructFieldByIndex(matvar := input_matvar; field_index := input_field_index; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [matvar_struct.c:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L225) · [matio.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L306)


<a id="method-capi_f2d2e7cebbf0bc28"></a>
## `Mat_VarGetStructFieldByName`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `matvar` | `const matvar_t *` | pointer на переменную Structure MAT |
| `field_name` | `const char *` | Имя field structure |
| `index` | `size_t` | линейный index array structure |

```c
EXTERN matvar_t * Mat_VarGetStructFieldByName ( const matvar_t * matvar , const char * field_name , size_t index )
```

Находит field structure по имени field

Возвращает pointer на field structure по заданному относительному index 0.

**Результат:** pointer на field structure в случае успеха, NULL в случае ошибки.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarGetStructFieldByName(matvar := input_matvar; field_name := input_field_name; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [matvar_struct.c:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L265) · [matio.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L308)


<a id="method-capi_3f3a7e3d35995321"></a>
## `Mat_VarGetStructFieldnames`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `matvar` | `const matvar_t *` | structure переменной Matlab |

```c
EXTERN char * const * Mat_VarGetStructFieldnames ( const matvar_t * matvar )
```

Возвращает имена полей структурной переменной

Возвращает имена полей для данной structure. Возвращенные pointer являются внутренними по отношению к structure и не должны быть освобождены.

**Результат:** array имен полей

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarGetStructFieldnames(matvar := input_matvar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [matvar_struct.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L205) · [matio.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L305)


<a id="method-capi_33d85b3493421b06"></a>
## `Mat_VarGetStructs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `matvar` | `const matvar_t *` | structure переменной Matlab |
| `start` | `const int *` | вектор ранга длины с начальными координатами относительно 0 для каждого измерения. |
| `stride` | `const int *` | вектор ранга длины с stride для каждого измерения. |
| `edge` | `const int *` | вектор ранга длины с количеством элементов для чтения в каждом измерении. |
| `copy_fields` | `int` | 1, чтобы скопировать field, 0, чтобы просто установить на них pointer. |

```c
EXTERN matvar_t * Mat_VarGetStructs ( const matvar_t * matvar , const int * start , const int * stride , const int * edge , int copy_fields )
```

Индексирует structure

Находит structure array structure по началу, stride и краю для каждого измерения.  structure помещаются в новый array structure.  Если copy_fields не равен нулю, индексированные structure копируются и должны быть освобождены, но если copy_fields равен нулю, индексированные structure представляют собой мелкие дубликаты оригинала с сохраненной memory и должны быть освобождены.

Обратите внимание, что эта function ограничена array structure с рангом ниже 10.

**Результат:** Новый array structure с field, индексированными от `matvar.`.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarGetStructs(matvar := input_matvar; start := input_start; stride := input_stride; edge := input_edge; copy_fields := input_copy_fields)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [matvar_struct.c:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L352) · [matio.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L312)


<a id="method-capi_177def12c9bebcc3"></a>
## `Mat_VarGetStructsLinear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `matvar` | `const matvar_t *` | structure переменной Matlab |
| `start` | `int` | стартовый index (0-относительно) |
| `stride` | `int` | stride (1 считывает последовательные элементы) |
| `edge` | `int` | Количество элементов для чтения |
| `copy_fields` | `int` | 1, чтобы скопировать field, 0, чтобы просто установить на них pointer. |

```c
EXTERN matvar_t * Mat_VarGetStructsLinear ( const matvar_t * matvar , int start , int stride , int edge , int copy_fields )
```

Индексирует structure

Находит structure array structure по одному (линейному) началу, stride и краю.  structure помещаются в новый array structure.  Если copy_fields не равен нулю, индексированные structure копируются и должны быть освобождены, но если copy_fields равен нулю, индексированные structure представляют собой мелкие дубликаты оригинала с сохраненной memory и должны быть освобождены.
Версия файла MAT должна быть 5.

**Результат:** Новая structure с field, проиндексированными из matvar.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarGetStructsLinear(matvar := input_matvar; start := input_start; stride := input_stride; edge := input_edge; copy_fields := input_copy_fields)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [matvar_struct.c:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L482) · [matio.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L314)


<a id="method-capi_e2d36f969794f612"></a>
## `Mat_VarPrint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `matvar` | `const matvar_t *` | pointer на structure matvar_t |
| `printdata` | `int` | установите значение 1, если данные переменных должны быть напечатаны, иначе 0 |

```c
EXTERN void Mat_VarPrint ( const matvar_t * matvar , int printdata )
```

Печатает переменную информацию

Выводит в стандартный формат значения structure `matvar_t`.

**Native result:** `EXTERN void`.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarPrint(matvar := input_matvar; printdata := input_printdata)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:2473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2473) · [matio.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L316)


<a id="method-capi_bf36a80a4343004e"></a>
## `Mat_VarRead`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mat` | `mat_t *` | pointer на файл MAT. |
| `name` | `const char *` | Имя переменной для чтения |

```c
EXTERN matvar_t * Mat_VarRead ( mat_t * mat , const char * name )
```

Считывает переменную с заданным именем из файла MAT.

Считывает следующую переменную в файле Matlab MAT.

**Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarRead(mat := input_mat; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:2931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2931) · [matio.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L318)


<a id="method-capi_31f6e2ce10ae92fc"></a>
## `Mat_VarReadData`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mat` | `mat_t *` | MAT файл для чтения данных. |
| `matvar` | `matvar_t *` | MAT информация о переменной |
| `data` | `void *` | pointer для хранения данных (должен быть предварительно выделен) |
| `start` | `const int *` | array стартовых index |
| `stride` | `const int *` | stride данных |
| `edge` | `const int *` | array, определяющий число для чтения в каждом направлении |

```c
EXTERN int Mat_VarReadData ( mat_t * mat , matvar_t * matvar , void * data , const int * start , const int * stride , const int * edge )
```

Считывает переменные данные MAT из файла.

Считывает данные из переменной MAT.  Переменная должна быть прочитана Mat_VarReadInfo.

**Результат:** 0 об успехе

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarReadData(mat := input_mat; matvar := input_matvar; data := input_data; start := input_start; stride := input_stride; edge := input_edge)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:2661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2661) · [matio.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L319)


<a id="method-capi_f90828da1c2361cb"></a>
## `Mat_VarReadDataAll`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mat` | `mat_t *` | pointer файловой structure Matlab MAT |
| `matvar` | `matvar_t *` | Переменная, данные которой необходимо прочитать |

```c
EXTERN int Mat_VarReadDataAll ( mat_t * mat , matvar_t * matvar )
```

Считывает все данные для переменной Matlab.

Выделяет memory и считывает данные для данной переменной Matlab.

**Результат:** ненулевое значение в случае ошибки

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarReadDataAll(mat := input_mat; matvar := input_matvar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:2718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2718) · [matio.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L321)


<a id="method-capi_9873043966bb4106"></a>
## `Mat_VarReadDataLinear`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mat` | `mat_t *` | MAT файл для чтения данных. |
| `matvar` | `matvar_t *` | MAT информация о переменной |
| `data` | `void *` | pointer для хранения данных (должен быть предварительно выделен) |
| `start` | `int` | стартовый index |
| `stride` | `int` | stride данных |
| `edge` | `int` | количество элементов для чтения |

```c
EXTERN int Mat_VarReadDataLinear ( mat_t * mat , matvar_t * matvar , void * data , int start , int stride , int edge )
```

Считывает подмножество переменной MAT, используя индексацию 1-D.

Считывает данные из переменной MAT, используя линейный (1-D) режим индексации. Переменная должна быть прочитана Mat_VarReadInfo.

**Результат:** 0 об успехе

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarReadDataLinear(mat := input_mat; matvar := input_matvar; data := input_data; start := input_start; stride := input_stride; edge := input_edge)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:2739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2739) · [matio.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L322)


<a id="method-capi_b00ed6a7aa741087"></a>
## `Mat_VarReadInfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mat` | `mat_t *` | pointer на файл MAT. |
| `name` | `const char *` | Имя переменной для чтения |

```c
EXTERN matvar_t * Mat_VarReadInfo ( mat_t * mat , const char * name )
```

Считывает информацию о переменной с заданным именем из файла MAT.

Считывает информацию именованной переменной (или следующей переменной, если имя NULL) (class, комплекс flag/глобальный/логический, ранг, размеры и имя) из файла Matlab MAT.

**Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarReadInfo(mat := input_mat; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:2863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2863) · [matio.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L324)


<a id="method-capi_220bffe162dc5319"></a>
## `Mat_VarReadNext`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mat` | `mat_t *` | pointer на файл MAT. |

```c
EXTERN matvar_t * Mat_VarReadNext ( mat_t * mat )
```

Считывает следующую переменную в файле MAT.

Считывает следующую переменную в файле Matlab MAT.

**Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarReadNext(mat := input_mat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:2980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2980) · [matio.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L325)


<a id="method-capi_a07a016d3b1b45d7"></a>
## `Mat_VarReadNextInfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mat` | `mat_t *` | pointer на файл MAT. |

```c
EXTERN matvar_t * Mat_VarReadNextInfo ( mat_t * mat )
```

Считывает информацию о следующей переменной в файле MAT.

Считывает информацию о следующей переменной (class, комплексные/глобальные/логические flag, ранг, размеры, имя и т. д.) из файла Matlab MAT. После чтения файл MAT располагается после текущей переменной.

**Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarReadNextInfo(mat := input_mat)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:2795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2795) · [matio.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L327)


<a id="method-capi_ffb737e24610a0ad"></a>
## `Mat_VarReadNextInfoPredicate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mat` | `mat_t *` | pointer на файл MAT. |
| `pred` | `mat_iter_pred_t` | callback пользователя |
| `user_data` | `const void *` | Пользовательские данные, которые будут переданы в callback |

```c
EXTERN matvar_t * Mat_VarReadNextInfoPredicate ( mat_t * mat , mat_iter_pred_t pred , const void * user_data )
```

Считывает информацию следующей переменной в отфильтрованном файле MAT.

Считывает информацию о следующей переменной (class, комплексные/глобальные/логические flag, ранг, размеры, имя и т. д.) из файла Matlab MAT. Вызывает callback пользователя, чтобы проверить, где переменная должна быть полностью прочитана или пропущена.
Если пропущено, пытается прочитать следующее до принятия или EOF.
После чтения файл MAT располагается после текущей переменной.

**Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarReadNextInfoPredicate(mat := input_mat; pred := input_pred; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:2811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2811) · [matio.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L328)


<a id="method-capi_66feeedd1079788b"></a>
## `Mat_VarReadNextPredicate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mat` | `mat_t *` | pointer на файл MAT. |
| `pred` | `mat_iter_pred_t` | Параметр исходного C-объявления. |
| `user_data` | `const void *` | Параметр исходного C-объявления. |

```c
EXTERN matvar_t * Mat_VarReadNextPredicate ( mat_t * mat , mat_iter_pred_t pred , const void * user_data )
```

Считывает следующую переменную в отфильтрованном файле MAT.

Считывает следующую переменную в файле Matlab MAT. Вызывает callback пользователя, чтобы проверить, где переменная должна быть полностью прочитана или пропущена.
Если пропущено, пытается прочитать следующее до принятия или EOF.

**Результат:** pointer на structure `matvar_t`, содержащую информацию о переменной MAT.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarReadNextPredicate(mat := input_mat; pred := input_pred; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:2994](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L2994) · [matio.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L326)


<a id="method-capi_0af762344c187dc4"></a>
## `Mat_VarSetCell`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `matvar` | `matvar_t *` | pointer на переменную array ячеек |
| `index` | `int` | 0 — относительный линейный index устанавливаемой ячейки. |
| `cell` | `matvar_t *` | pointer на ячейку для установки |

```c
EXTERN matvar_t * Mat_VarSetCell ( matvar_t * matvar , int index , matvar_t * cell )
```

Устанавливает элемент array ячеек по определенному index

Устанавливает элемент array ячеек по заданному относительному index 0 в `cell.`.

**Результат:** pointer на предыдущий элемент ячейки или NULL, если предыдущего элемента ячейки не было или произошла ошибка.

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarSetCell(matvar := input_matvar; index := input_index; cell := input_cell)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [matvar_cell.c:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_cell.c#L170) · [matio.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L330)


<a id="method-capi_2316a516b93fd30b"></a>
## `Mat_VarSetStructFieldByIndex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `matvar` | `matvar_t *` | pointer на переменную structure MAT |
| `field_index` | `size_t` | 0 — относительный index field. |
| `index` | `size_t` | линейный index array structure |
| `field` | `matvar_t *` | Новая переменная field |

```c
EXTERN matvar_t * Mat_VarSetStructFieldByIndex ( matvar_t * matvar , size_t field_index , size_t index , matvar_t * field )
```

Устанавливает field structure в заданную переменную

Устанавливает field structure, заданное index относительного field 0 field_index для данного index относительной structure 0 `index`, в field.

**Результат:** pointer на предыдущее field (NULL, если предыдущего field нет)

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarSetStructFieldByIndex(matvar := input_matvar; field_index := input_field_index; index := input_index; field := input_field)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [matvar_struct.c:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L556) · [matio.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L331)


<a id="method-capi_910c71733fbca6f6"></a>
## `Mat_VarSetStructFieldByName`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `matvar` | `matvar_t *` | pointer на переменную Structure MAT |
| `field_name` | `const char *` | Имя field structure |
| `index` | `size_t` | линейный index array structure |
| `field` | `matvar_t *` | Новая переменная field |

```c
EXTERN matvar_t * Mat_VarSetStructFieldByName ( matvar_t * matvar , const char * field_name , size_t index , matvar_t * field )
```

Устанавливает field structure в заданную переменную

Устанавливает указанное имя field structure в заданном field 0 относительно `index`.

**Результат:** pointer на предыдущее field (NULL, если предыдущего field нет)

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarSetStructFieldByName(matvar := input_matvar; field_name := input_field_name; index := input_index; field := input_field)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [matvar_struct.c:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matvar_struct.c#L597) · [matio.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L333)


<a id="method-capi_a687c0f2eaeb2bc7"></a>
## `Mat_VarWrite`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mat` | `mat_t *` | MAT файл для записи. |
| `matvar` | `matvar_t *` | MAT переменная информация для записи |
| `compress` | `enum matio_compression` | Сжимать или нет данные (действительно только для файлов и переменных версий 5 и 7.3 MAT  и переменных с числовыми данными) |

```c
EXTERN int Mat_VarWrite ( mat_t * mat , matvar_t * matvar , enum matio_compression compress )
```

Записывает заданную переменную MAT в файл MAT.

Записывает информацию переменной MAT, хранящуюся в matvar, в данный файл MAT.
Переменная будет записана в конец файла.

**Результат:** 0 об успехе

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarWrite(mat := input_mat; matvar := input_matvar; compress := input_compress)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:3088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3088) · [matio.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L335)


<a id="method-capi_f8f3ed7c2c0ac8c4"></a>
## `Mat_VarWriteAppend`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mat` | `mat_t *` | MAT файл для записи. |
| `matvar` | `matvar_t *` | MAT переменная информация для записи |
| `compress` | `enum matio_compression` | Сжимать или нет данные (действительно только для файлов и переменных версии 7.3 MAT  с числовыми данными) |
| `dim` | `int` | измерение для добавления данных (действительно только для файлов версии 7.3 MAT  и переменных с числовыми данными) |

```c
EXTERN int Mat_VarWriteAppend ( mat_t * mat , matvar_t * matvar , enum matio_compression compress , int dim )
```

Записывает/добавляет данную переменную MAT в файл версии 7.3 MAT .

Записывает числовые данные переменной MAT, хранящиеся в matvar, в заданный файл MAT. Переменная будет записана в конец файла, если она еще не существует или добавлена ​​к существующей переменной.

**Результат:** 0 об успехе

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarWriteAppend(mat := input_mat; matvar := input_matvar; compress := input_compress; dim := input_dim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:3183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3183) · [matio.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L336)


<a id="method-capi_dc8135c294f75046"></a>
## `Mat_VarWriteData`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mat` | `const mat_t *` | MAT файл для записи. |
| `matvar` | `matvar_t *` | MAT переменная информация для записи |
| `data` | `void *` | pointer на данные для записи |
| `start` | `const int *` | array стартовых index |
| `stride` | `const int *` | stride данных |
| `edge` | `const int *` | array, определяющий число для чтения в каждом направлении |

```c
EXTERN int Mat_VarWriteData ( const mat_t * mat , matvar_t * matvar , void * data , const int * start , const int * stride , const int * edge )
```

Записывает данные в переменную MAT.

Записывает данные в переменную MAT.  Переменная должна быть предварительно записана с помощью Mat_VarWriteInfo.

**Результат:** 1

устарел:
см.: Mat_VarWrite/Mat_VarWriteAppend

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarWriteData(mat := input_mat; matvar := input_matvar; data := input_data; start := input_start; stride := input_stride; edge := input_edge)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:3062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3062) · [matio.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L339)


<a id="method-capi_8fe1b55b76e3e58b"></a>
## `Mat_VarWriteInfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mat` | `const mat_t *` | MAT файл для записи. |
| `matvar` | `matvar_t *` | MAT переменная информация для записи |

```c
EXTERN int Mat_VarWriteInfo ( const mat_t * mat , matvar_t * matvar )
```

Записывает заданную переменную MAT в файл MAT.

Записывает информацию переменной MAT, хранящуюся в matvar, в данный файл MAT.
Переменная будет записана в конец файла.

**Результат:** 1

устарел:
см.: Mat_VarWrite/Mat_VarWriteAppend

**Форма вызова:**

```lm2
document\matrix\matio\Mat_VarWriteInfo(mat := input_mat; matvar := input_matvar)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mat.c:3041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/mat.c#L3041) · [matio.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L338)


<a id="method-capi_48e5e6df4d812756"></a>
## `Mat_VerbMessage`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `level` | `int` | Параметр исходного C-объявления. |
| `format` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
EXTERN int Mat_VerbMessage ( int level , const char * format , ... ) MATIO_FORMATATTR_PRINTF2
```

**Native result:** `EXTERN int`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [matio.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L267)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_73704d8df1bc3a3e"></a>
## `Mat_Warning`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `format` | `const char *` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
EXTERN void Mat_Warning ( const char * format , ... ) MATIO_FORMATATTR_PRINTF1
```

**Native result:** `EXTERN void`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [matio.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/matio/src/matio.h#L268)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
