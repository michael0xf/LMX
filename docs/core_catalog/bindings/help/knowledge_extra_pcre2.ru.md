# knowledge_extra:pcre2 — справка по методам

Закреплённая версия исходников: `10.49`. Лицензия: BSD-3-Clause WITH PCRE2-exception; сохранённые уведомления исходников JIT — BSD-2-Clause.

<a id="example"></a>
## Пример на LMX · `pcre2_get_ovector_count_8`

В PCRE2 выделим место для трёх пар границ совпадений через `pcre2_match_data_create_8`. Одна пара нужна всему совпадению.

```lm2
CaptureCapacity:
    matchData :@text\regex\pcre2\pcre2_match_data_8
    return: uint32_t
    run:
        pairs :uint32_t text\regex\pcre2\pcre2_get_ovector_count_8(matchData)
        return: pairs - 1
```

Остаётся место для двух групп. После работы освободите данные через `pcre2_match_data_free_8`.

[`pcre2_get_ovector_count_8`](#method-capi_0000e6895c02782f)

## Практические примеры

- [Выделить группы регулярного выражения](#scenario-more_data_pcre2_capture)

## Примеры вызовов

[`pcre2_get_match_data_size_8`](#worked-capi_007a864eb88ddccb) · [`pcre2_get_ovector_count_16`](#worked-capi_1f2a32b07aed4bd4) · [`pcre2_jit_stack_free_8`](#worked-capi_870bfbc9073975bf) · [`pcre2_next_match_8`](#worked-capi_973b8559d04fec29)

[`pcre2_serialize_get_number_of_codes_8`](#worked-capi_5be393a8d5a237f2) · [`pcre2_set_heap_limit_8`](#worked-capi_569b3ecf5fe62978) · [`pcre2_set_match_limit_8`](#worked-capi_dafba33fdb91c090) · [`pcre2_set_max_pattern_length_8`](#worked-capi_fe4106436edcfb85)

[`pcre2_set_substitute_callout_8`](#worked-capi_b56faff9bfddc8d7) · [`pcre2_substring_number_from_name_8`](#worked-capi_5cae0161a2c56c27)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_23c1eb7aa47a22f9"></a>
## `pcre2_callout_enumerate_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_16` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `pcre2_callout_enumerate_16_arg2_callback` | Обработчик приложения для выбранной операции с регулярным выражением. † |
| `arg3` | `@` | Контекст приложения, связанный с соответствующим обработчиком PCRE2. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_callout_enumerate_16 ( const pcre2_code_16 * , int ( * ) ( pcre2_callout_enumerate_block_16 * , void * ) , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_callout_enumerate_16`](../text.lm2#L4306):**

```lm2
text\regex\pcre2\pcre2_callout_enumerate_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4296) · [pcre2_pattern_info.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4296)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_47ed3fdbd3bbfa02"></a>
## `pcre2_callout_enumerate_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_32` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `pcre2_callout_enumerate_32_arg2_callback` | Обработчик приложения для выбранной операции с регулярным выражением. † |
| `arg3` | `@` | Контекст приложения, связанный с соответствующим обработчиком PCRE2. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_callout_enumerate_32 ( const pcre2_code_32 * , int ( * ) ( pcre2_callout_enumerate_block_32 * , void * ) , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_callout_enumerate_32`](../text.lm2#L4461):**

```lm2
text\regex\pcre2\pcre2_callout_enumerate_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4451) · [pcre2_pattern_info.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4451](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4451)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_6a832d44ea04d905"></a>
## `pcre2_callout_enumerate_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_8` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `pcre2_callout_enumerate_8_arg2_callback` | Обработчик приложения для выбранной операции с регулярным выражением. † |
| `arg3` | `@` | Контекст приложения, связанный с соответствующим обработчиком PCRE2. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_callout_enumerate_8 ( const pcre2_code_8 * , int ( * ) ( pcre2_callout_enumerate_block_8 * , void * ) , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_callout_enumerate_8`](../text.lm2#L4616):**

```lm2
text\regex\pcre2\pcre2_callout_enumerate_8(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4606) · [pcre2_pattern_info.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4606](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4606)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_d5e51d8f79f48ad7"></a>
## `pcre2_code_copy_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_16` | Скомпилированный шаблон регулярного выражения. † |

**Тип результата LMX:** `@pcre2_code_16`.

```c
extern pcre2_code_16 * pcre2_code_copy_16 ( const pcre2_code_16 * )
```

**Нативный результат:** `pcre2_code_16 *`.

**Форма вызова [`pcre2_code_copy_16`](../text.lm2#L6026):**

```lm2
text\regex\pcre2\pcre2_code_copy_16(input_arg1)
```

**Реализация C:** [pcre2_compile.c:1132 (pcre2_code_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6021) · [pcre2_compile.c:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6021)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_b19e64325a37c4d5"></a>
## `pcre2_code_copy_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_32` | Скомпилированный шаблон регулярного выражения. † |

**Тип результата LMX:** `@pcre2_code_32`.

```c
extern pcre2_code_32 * pcre2_code_copy_32 ( const pcre2_code_32 * )
```

**Нативный результат:** `pcre2_code_32 *`.

**Форма вызова [`pcre2_code_copy_32`](../text.lm2#L6041):**

```lm2
text\regex\pcre2\pcre2_code_copy_32(input_arg1)
```

**Реализация C:** [pcre2_compile.c:1132 (pcre2_code_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6036) · [pcre2_compile.c:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6036)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_ab5e736f4b9173a3"></a>
## `pcre2_code_copy_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_8` | Скомпилированный шаблон регулярного выражения. † |

**Тип результата LMX:** `@pcre2_code_8`.

```c
extern pcre2_code_8 * pcre2_code_copy_8 ( const pcre2_code_8 * )
```

**Нативный результат:** `pcre2_code_8 *`.

**Форма вызова [`pcre2_code_copy_8`](../text.lm2#L6056):**

```lm2
text\regex\pcre2\pcre2_code_copy_8(input_arg1)
```

**Реализация C:** [pcre2_compile.c:1132 (pcre2_code_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6051) · [pcre2_compile.c:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6051)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_60d83b46a3ef0d47"></a>
## `pcre2_code_copy_with_tables_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_16` | Скомпилированный шаблон регулярного выражения. † |

**Тип результата LMX:** `@pcre2_code_16`.

```c
extern pcre2_code_16 * pcre2_code_copy_with_tables_16 ( const pcre2_code_16 * )
```

**Нативный результат:** `pcre2_code_16 *`.

**Форма вызова [`pcre2_code_copy_with_tables_16`](../text.lm2#L6031):**

```lm2
text\regex\pcre2\pcre2_code_copy_with_tables_16(input_arg1)
```

**Реализация C:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6021) · [pcre2_compile.c:1166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6021)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_49be99c31e3dd2fb"></a>
## `pcre2_code_copy_with_tables_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_32` | Скомпилированный шаблон регулярного выражения. † |

**Тип результата LMX:** `@pcre2_code_32`.

```c
extern pcre2_code_32 * pcre2_code_copy_with_tables_32 ( const pcre2_code_32 * )
```

**Нативный результат:** `pcre2_code_32 *`.

**Форма вызова [`pcre2_code_copy_with_tables_32`](../text.lm2#L6046):**

```lm2
text\regex\pcre2\pcre2_code_copy_with_tables_32(input_arg1)
```

**Реализация C:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6036) · [pcre2_compile.c:1166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6036)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_24c9b02afbcaaca9"></a>
## `pcre2_code_copy_with_tables_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_8` | Скомпилированный шаблон регулярного выражения. † |

**Тип результата LMX:** `@pcre2_code_8`.

```c
extern pcre2_code_8 * pcre2_code_copy_with_tables_8 ( const pcre2_code_8 * )
```

**Нативный результат:** `pcre2_code_8 *`.

**Форма вызова [`pcre2_code_copy_with_tables_8`](../text.lm2#L6061):**

```lm2
text\regex\pcre2\pcre2_code_copy_with_tables_8(input_arg1)
```

**Реализация C:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6051) · [pcre2_compile.c:1166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6051)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_46e8a35be165211a"></a>
## `pcre2_code_free_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_code_16` | Скомпилированный шаблон регулярного выражения. † |

```c
extern void pcre2_code_free_16 ( pcre2_code_16 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_code_free_16`](../text.lm2#L6070):**

```lm2
text\regex\pcre2\pcre2_code_free_16(input_arg1)
```

**Реализация C:** [pcre2_compile.c:1201 (pcre2_code_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6066) · [pcre2_compile.c:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6066](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6066)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_40b5e2ab1649f6df"></a>
## `pcre2_code_free_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_code_32` | Скомпилированный шаблон регулярного выражения. † |

```c
extern void pcre2_code_free_32 ( pcre2_code_32 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_code_free_32`](../text.lm2#L6079):**

```lm2
text\regex\pcre2\pcre2_code_free_32(input_arg1)
```

**Реализация C:** [pcre2_compile.c:1201 (pcre2_code_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6075) · [pcre2_compile.c:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6075](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6075)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_3964b79b85194e22"></a>
## `pcre2_code_free_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_code_8` | Скомпилированный шаблон регулярного выражения. † |

```c
extern void pcre2_code_free_8 ( pcre2_code_8 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_code_free_8`](../text.lm2#L6088):**

```lm2
text\regex\pcre2\pcre2_code_free_8(input_arg1)
```

**Реализация C:** [pcre2_compile.c:1201 (pcre2_code_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6084) · [pcre2_compile.c:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6084)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_fc5693ebe692ac93"></a>
## `pcre2_compile_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `PCRE2_SPTR16` | Шаблон регулярного выражения для компиляции или преобразования. † |
| `arg2` | `size_t` | Длина шаблона в кодовых единицах либо PCRE2_ZERO_TERMINATED для шаблона с завершающим нулём. † |
| `arg3` | `uint32_t` | Флаги настройки выбранной операции PCRE2. † |
| `arg4` | `@int` | Принимает код ошибки компиляции, если шаблон невозможно скомпилировать. † |
| `arg5` | `@size_t` | Принимает позицию ошибки как смещение в кодовых единицах шаблона. † |
| `arg6` | `@pcre2_compile_context_16` | Настройки компиляции шаблона регулярного выражения. † |

**Тип результата LMX:** `@pcre2_code_16`.

```c
extern pcre2_code_16 * pcre2_compile_16 ( PCRE2_SPTR16 , size_t , uint32_t , int * , size_t * , pcre2_compile_context_16 * )
```

**Нативный результат:** `pcre2_code_16 *`.

**Форма вызова [`pcre2_compile_16`](../text.lm2#L3969):**

```lm2
text\regex\pcre2\pcre2_compile_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**Реализация C:** [pcre2_compile.c:10308 (pcre2_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:3954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3954) · [pcre2_compile.c:10308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:3954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3954)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_ce1271ec749975fd"></a>
## `pcre2_compile_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `PCRE2_SPTR32` | Шаблон регулярного выражения для компиляции или преобразования. † |
| `arg2` | `size_t` | Длина шаблона в кодовых единицах либо PCRE2_ZERO_TERMINATED для шаблона с завершающим нулём. † |
| `arg3` | `uint32_t` | Флаги настройки выбранной операции PCRE2. † |
| `arg4` | `@int` | Принимает код ошибки компиляции, если шаблон невозможно скомпилировать. † |
| `arg5` | `@size_t` | Принимает позицию ошибки как смещение в кодовых единицах шаблона. † |
| `arg6` | `@pcre2_compile_context_32` | Настройки компиляции шаблона регулярного выражения. † |

**Тип результата LMX:** `@pcre2_code_32`.

```c
extern pcre2_code_32 * pcre2_compile_32 ( PCRE2_SPTR32 , size_t , uint32_t , int * , size_t * , pcre2_compile_context_32 * )
```

**Нативный результат:** `pcre2_code_32 *`.

**Форма вызова [`pcre2_compile_32`](../text.lm2#L4011):**

```lm2
text\regex\pcre2\pcre2_compile_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**Реализация C:** [pcre2_compile.c:10308 (pcre2_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:3996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3996) · [pcre2_compile.c:10308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:3996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3996)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_3b42b079f6eddae4"></a>
## `pcre2_compile_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `PCRE2_SPTR8` | Шаблон регулярного выражения для компиляции или преобразования. † |
| `arg2` | `size_t` | Длина шаблона в кодовых единицах либо PCRE2_ZERO_TERMINATED для шаблона с завершающим нулём. † |
| `arg3` | `uint32_t` | Флаги настройки выбранной операции PCRE2. † |
| `arg4` | `@int` | Принимает код ошибки компиляции, если шаблон невозможно скомпилировать. † |
| `arg5` | `@size_t` | Принимает позицию ошибки как смещение в кодовых единицах шаблона. † |
| `arg6` | `@pcre2_compile_context_8` | Настройки компиляции шаблона регулярного выражения. † |

**Тип результата LMX:** `@pcre2_code_8`.

```c
extern pcre2_code_8 * pcre2_compile_8 ( PCRE2_SPTR8 , size_t , uint32_t , int * , size_t * , pcre2_compile_context_8 * )
```

**Нативный результат:** `pcre2_code_8 *`.

**Форма вызова [`pcre2_compile_8`](../text.lm2#L4053):**

```lm2
text\regex\pcre2\pcre2_compile_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**Реализация C:** [pcre2_compile.c:10308 (pcre2_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4038) · [pcre2_compile.c:10308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4038)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)

<a id="scenario-more_data_pcre2_capture"></a>
**Выделить группы регулярного выражения**

Скомпилируем выражение для записи имя=число и сопоставим его со строкой item=42. Скобки создают группы, а вектор смещений указывает их границы в исходной строке.

```lm3
include: "../bindings/text.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/knowledge_extra_pcre2.lm2"

Pcre2Capture:
    return: int
    run:
        error :int
        offset :size_t
        pattern :@text\regex\pcre2\pcre2_code_8 text\regex\pcre2_compile_8((cast: (text\regex\pcre2\PCRE2_SPTR8) "^([a-z]+)=([0-9]+)$"), Pcre2Native\PCRE2_ZERO_TERMINATED(), 0, @error, @offset, 0)
        Standard\assert(pattern != 0)
        match :@text\regex\pcre2\pcre2_match_data_8 text\regex\pcre2_match_data_create_from_pattern_8(pattern, 0)
        Standard\assert(match != 0)
        Standard\assert(text\regex\pcre2_match_8(pattern, (cast: (text\regex\pcre2\PCRE2_SPTR8) "item=42"), 7, 0, 0, match, 0) = 3)
        bounds :@size_t text\regex\pcre2_get_ovector_pointer_8(match)
        Standard\assert(bounds[2] = 0 && bounds[3] = 4 && bounds[4] = 5 && bounds[5] = 7)
        Standard\assert(text\regex\pcre2_match_8(pattern, (cast: (text\regex\pcre2\PCRE2_SPTR8) "item=x"), 6, 0, 0, match, 0) = Pcre2Native\PCRE2_ERROR_NOMATCH())
        text\regex\pcre2_match_data_free_8(match)
        text\regex\pcre2_code_free_8(pattern)
        Standard\puts("capture groups: item, 42; invalid record rejected")
        return: 0
```

Получаем полное совпадение и две группы: item и 42. Проверим смещения и отказ для item=x, затем освободим данные поиска и скомпилированное выражение.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pcre2_capture.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_pcre2_capture.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_6ede87d66fae9b64"></a>
## `pcre2_compile_context_copy_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Настройки компиляции шаблона регулярного выражения. † |

**Тип результата LMX:** `@pcre2_compile_context_16`.

```c
extern pcre2_compile_context_16 * pcre2_compile_context_copy_16 ( pcre2_compile_context_16 * )
```

**Нативный результат:** `pcre2_compile_context_16 *`.

**Форма вызова [`pcre2_compile_context_copy_16`](../text.lm2#L6098):**

```lm2
text\regex\pcre2\pcre2_compile_context_copy_16(input_arg1)
```

**Реализация C:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6093) · [pcre2_context.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6093)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_68066e09cc1fb0a9"></a>
## `pcre2_compile_context_copy_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Настройки компиляции шаблона регулярного выражения. † |

**Тип результата LMX:** `@pcre2_compile_context_32`.

```c
extern pcre2_compile_context_32 * pcre2_compile_context_copy_32 ( pcre2_compile_context_32 * )
```

**Нативный результат:** `pcre2_compile_context_32 *`.

**Форма вызова [`pcre2_compile_context_copy_32`](../text.lm2#L6116):**

```lm2
text\regex\pcre2\pcre2_compile_context_copy_32(input_arg1)
```

**Реализация C:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6111) · [pcre2_context.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6111)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_f6da28bd15752f43"></a>
## `pcre2_compile_context_copy_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Настройки компиляции шаблона регулярного выражения. † |

**Тип результата LMX:** `@pcre2_compile_context_8`.

```c
extern pcre2_compile_context_8 * pcre2_compile_context_copy_8 ( pcre2_compile_context_8 * )
```

**Нативный результат:** `pcre2_compile_context_8 *`.

**Форма вызова [`pcre2_compile_context_copy_8`](../text.lm2#L6134):**

```lm2
text\regex\pcre2\pcre2_compile_context_copy_8(input_arg1)
```

**Реализация C:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6129) · [pcre2_context.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6129](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6129)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_1c183883f0c6e9ab"></a>
## `pcre2_compile_context_create_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_16` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `@pcre2_compile_context_16`.

```c
extern pcre2_compile_context_16 * pcre2_compile_context_create_16 ( pcre2_general_context_16 * )
```

**Нативный результат:** `pcre2_compile_context_16 *`.

**Форма вызова [`pcre2_compile_context_create_16`](../text.lm2#L6230):**

```lm2
text\regex\pcre2\pcre2_compile_context_create_16(input_arg1)
```

**Реализация C:** [pcre2_context.c:148 (pcre2_compile_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6225) · [pcre2_context.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6225)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_4a7b424a6c29ddcf"></a>
## `pcre2_compile_context_create_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_32` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `@pcre2_compile_context_32`.

```c
extern pcre2_compile_context_32 * pcre2_compile_context_create_32 ( pcre2_general_context_32 * )
```

**Нативный результат:** `pcre2_compile_context_32 *`.

**Форма вызова [`pcre2_compile_context_create_32`](../text.lm2#L6289):**

```lm2
text\regex\pcre2\pcre2_compile_context_create_32(input_arg1)
```

**Реализация C:** [pcre2_context.c:148 (pcre2_compile_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6284) · [pcre2_context.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6284)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_cd811deca7129799"></a>
## `pcre2_compile_context_create_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_8` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `@pcre2_compile_context_8`.

```c
extern pcre2_compile_context_8 * pcre2_compile_context_create_8 ( pcre2_general_context_8 * )
```

**Нативный результат:** `pcre2_compile_context_8 *`.

**Форма вызова [`pcre2_compile_context_create_8`](../text.lm2#L6348):**

```lm2
text\regex\pcre2\pcre2_compile_context_create_8(input_arg1)
```

**Реализация C:** [pcre2_context.c:148 (pcre2_compile_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6343) · [pcre2_context.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6343)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_f424479c390a09fd"></a>
## `pcre2_compile_context_free_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Настройки компиляции шаблона регулярного выражения. † |

```c
extern void pcre2_compile_context_free_16 ( pcre2_compile_context_16 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_compile_context_free_16`](../text.lm2#L6106):**

```lm2
text\regex\pcre2\pcre2_compile_context_free_16(input_arg1)
```

**Реализация C:** [pcre2_context.c:291 (pcre2_compile_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6102) · [pcre2_context.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6102)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_171c2d389011cb72"></a>
## `pcre2_compile_context_free_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Настройки компиляции шаблона регулярного выражения. † |

```c
extern void pcre2_compile_context_free_32 ( pcre2_compile_context_32 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_compile_context_free_32`](../text.lm2#L6124):**

```lm2
text\regex\pcre2\pcre2_compile_context_free_32(input_arg1)
```

**Реализация C:** [pcre2_context.c:291 (pcre2_compile_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6120) · [pcre2_context.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6120](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6120)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_4b712599bfae9ec0"></a>
## `pcre2_compile_context_free_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Настройки компиляции шаблона регулярного выражения. † |

```c
extern void pcre2_compile_context_free_8 ( pcre2_compile_context_8 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_compile_context_free_8`](../text.lm2#L6142):**

```lm2
text\regex\pcre2\pcre2_compile_context_free_8(input_arg1)
```

**Реализация C:** [pcre2_context.c:291 (pcre2_compile_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6138) · [pcre2_context.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6138)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_cf97f661c9b673d3"></a>
## `pcre2_config_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Выбор запрашиваемой настройки библиотеки либо свойства скомпилированного шаблона. † |
| `arg2` | `@` | Цель, тип содержимого которой должен соответствовать выбранному свойству. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_config_16 ( uint32_t , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_config_16`](../text.lm2#L5926):**

```lm2
text\regex\pcre2\pcre2_config_16(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [pcre2_config.c:71 (pcre2_config)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71) · [pcre2test.c:2952 (pcre2_config)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=ru#line-2952)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5919) · [pcre2_config.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5919)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_c4df4574e8800ee9"></a>
## `pcre2_config_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Выбор запрашиваемой настройки библиотеки либо свойства скомпилированного шаблона. † |
| `arg2` | `@` | Цель, тип содержимого которой должен соответствовать выбранному свойству. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_config_32 ( uint32_t , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_config_32`](../text.lm2#L5932):**

```lm2
text\regex\pcre2\pcre2_config_32(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [pcre2_config.c:71 (pcre2_config)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71) · [pcre2test.c:2952 (pcre2_config)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=ru#line-2952)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5919) · [pcre2_config.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5919)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_ab92873387d05efc"></a>
## `pcre2_config_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Выбор запрашиваемой настройки библиотеки либо свойства скомпилированного шаблона. † |
| `arg2` | `@` | Цель, тип содержимого которой должен соответствовать выбранному свойству. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_config_8 ( uint32_t , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_config_8`](../text.lm2#L5938):**

```lm2
text\regex\pcre2\pcre2_config_8(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [pcre2_config.c:71 (pcre2_config)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71) · [pcre2test.c:2952 (pcre2_config)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=ru#line-2952)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5919) · [pcre2_config.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5919)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_c8f4a4b0ecb9af2e"></a>
## `pcre2_convert_context_copy_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_convert_context_16` | Контекст преобразования шаблонов с обработчиками памяти, правилами экранирования glob и разделителем пути. † |

**Тип результата LMX:** `@pcre2_convert_context_16`.

```c
extern pcre2_convert_context_16 * pcre2_convert_context_copy_16 ( pcre2_convert_context_16 * )
```

**Нативный результат:** `pcre2_convert_context_16 *`.

**Форма вызова [`pcre2_convert_context_copy_16`](../text.lm2#L6153):**

```lm2
text\regex\pcre2\pcre2_convert_context_copy_16(input_arg1)
```

**Реализация C:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6147) · [pcre2_context.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6147)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_f301af3c0591d962"></a>
## `pcre2_convert_context_copy_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_convert_context_32` | Контекст преобразования шаблонов с обработчиками памяти, правилами экранирования glob и разделителем пути. † |

**Тип результата LMX:** `@pcre2_convert_context_32`.

```c
extern pcre2_convert_context_32 * pcre2_convert_context_copy_32 ( pcre2_convert_context_32 * )
```

**Нативный результат:** `pcre2_convert_context_32 *`.

**Форма вызова [`pcre2_convert_context_copy_32`](../text.lm2#L6173):**

```lm2
text\regex\pcre2\pcre2_convert_context_copy_32(input_arg1)
```

**Реализация C:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6167) · [pcre2_context.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6167)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_c21a470c62548377"></a>
## `pcre2_convert_context_copy_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_convert_context_8` | Контекст преобразования шаблонов с обработчиками памяти, правилами экранирования glob и разделителем пути. † |

**Тип результата LMX:** `@pcre2_convert_context_8`.

```c
extern pcre2_convert_context_8 * pcre2_convert_context_copy_8 ( pcre2_convert_context_8 * )
```

**Нативный результат:** `pcre2_convert_context_8 *`.

**Форма вызова [`pcre2_convert_context_copy_8`](../text.lm2#L6193):**

```lm2
text\regex\pcre2\pcre2_convert_context_copy_8(input_arg1)
```

**Реализация C:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6187) · [pcre2_context.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6187](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6187)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_4ccce1012d31fcfc"></a>
## `pcre2_convert_context_create_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_16` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `@pcre2_convert_context_16`.

```c
extern pcre2_convert_context_16 * pcre2_convert_context_create_16 ( pcre2_general_context_16 * )
```

**Нативный результат:** `pcre2_convert_context_16 *`.

**Форма вызова [`pcre2_convert_context_create_16`](../text.lm2#L6239):**

```lm2
text\regex\pcre2\pcre2_convert_context_create_16(input_arg1)
```

**Реализация C:** [pcre2_context.c:214 (pcre2_convert_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6234) · [pcre2_context.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6234)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_453d425367a13a1a"></a>
## `pcre2_convert_context_create_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_32` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `@pcre2_convert_context_32`.

```c
extern pcre2_convert_context_32 * pcre2_convert_context_create_32 ( pcre2_general_context_32 * )
```

**Нативный результат:** `pcre2_convert_context_32 *`.

**Форма вызова [`pcre2_convert_context_create_32`](../text.lm2#L6298):**

```lm2
text\regex\pcre2\pcre2_convert_context_create_32(input_arg1)
```

**Реализация C:** [pcre2_context.c:214 (pcre2_convert_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6293) · [pcre2_context.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6293](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6293)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_9a828a3da29ca1d5"></a>
## `pcre2_convert_context_create_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_8` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `@pcre2_convert_context_8`.

```c
extern pcre2_convert_context_8 * pcre2_convert_context_create_8 ( pcre2_general_context_8 * )
```

**Нативный результат:** `pcre2_convert_context_8 *`.

**Форма вызова [`pcre2_convert_context_create_8`](../text.lm2#L6357):**

```lm2
text\regex\pcre2\pcre2_convert_context_create_8(input_arg1)
```

**Реализация C:** [pcre2_context.c:214 (pcre2_convert_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6352) · [pcre2_context.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6352)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_3c5000505480370b"></a>
## `pcre2_convert_context_free_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_convert_context_16` | Контекст преобразования шаблонов с обработчиками памяти, правилами экранирования glob и разделителем пути. † |

```c
extern void pcre2_convert_context_free_16 ( pcre2_convert_context_16 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_convert_context_free_16`](../text.lm2#L6162):**

```lm2
text\regex\pcre2\pcre2_convert_context_free_16(input_arg1)
```

**Реализация C:** [pcre2_context.c:307 (pcre2_convert_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6157) · [pcre2_context.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6157)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_c94538699dc702c3"></a>
## `pcre2_convert_context_free_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_convert_context_32` | Контекст преобразования шаблонов с обработчиками памяти, правилами экранирования glob и разделителем пути. † |

```c
extern void pcre2_convert_context_free_32 ( pcre2_convert_context_32 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_convert_context_free_32`](../text.lm2#L6182):**

```lm2
text\regex\pcre2\pcre2_convert_context_free_32(input_arg1)
```

**Реализация C:** [pcre2_context.c:307 (pcre2_convert_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6177) · [pcre2_context.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6177)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_112c45e7cb14e47d"></a>
## `pcre2_convert_context_free_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_convert_context_8` | Контекст преобразования шаблонов с обработчиками памяти, правилами экранирования glob и разделителем пути. † |

```c
extern void pcre2_convert_context_free_8 ( pcre2_convert_context_8 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_convert_context_free_8`](../text.lm2#L6202):**

```lm2
text\regex\pcre2\pcre2_convert_context_free_8(input_arg1)
```

**Реализация C:** [pcre2_context.c:307 (pcre2_convert_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6197) · [pcre2_context.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6197)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_a43970af5c7b0ff4"></a>
## `pcre2_converted_pattern_free_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@PCRE2_UCHAR16` | Буфер преобразованного шаблона, выделенный PCRE2, для освобождения. † |

```c
extern void pcre2_converted_pattern_free_16 ( PCRE2_UCHAR16 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_converted_pattern_free_16`](../text.lm2#L5983):**

```lm2
text\regex\pcre2\pcre2_converted_pattern_free_16(input_arg1)
```

**Реализация C:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5979) · [pcre2_convert.c:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5979)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_e6da2839c8eddf66"></a>
## `pcre2_converted_pattern_free_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@PCRE2_UCHAR32` | Буфер преобразованного шаблона, выделенный PCRE2, для освобождения. † |

```c
extern void pcre2_converted_pattern_free_32 ( PCRE2_UCHAR32 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_converted_pattern_free_32`](../text.lm2#L5997):**

```lm2
text\regex\pcre2\pcre2_converted_pattern_free_32(input_arg1)
```

**Реализация C:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5993) · [pcre2_convert.c:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5993)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_1a6f2081b677227b"></a>
## `pcre2_converted_pattern_free_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@PCRE2_UCHAR8` | Буфер преобразованного шаблона, выделенный PCRE2, для освобождения. † |

```c
extern void pcre2_converted_pattern_free_8 ( PCRE2_UCHAR8 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_converted_pattern_free_8`](../text.lm2#L6011):**

```lm2
text\regex\pcre2\pcre2_converted_pattern_free_8(input_arg1)
```

**Реализация C:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6007) · [pcre2_convert.c:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6007)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_9053470de16475e8"></a>
## `pcre2_dfa_match_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_16` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `PCRE2_SPTR16` | Текст, в котором ищет совпадение регулярное выражение. † |
| `arg3` | `size_t` | Длина исследуемого текста в кодовых единицах либо поддерживаемое специальное значение для завершающего нуля. † |
| `arg4` | `size_t` | Смещение в кодовых единицах исследуемого текста, с которого начинается поиск совпадений. † |
| `arg5` | `uint32_t` | Флаги настройки выбранной операции PCRE2. † |
| `arg6` | `@pcre2_match_data_16` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg7` | `@pcre2_match_context_16` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg8` | `@int` | Предоставленный вызывающим кодом целочисленный рабочий массив для активных состояний поиска DFA. † |
| `arg9` | `size_t` | Число целочисленных элементов, доступных в рабочем массиве DFA. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_dfa_match_16 ( const pcre2_code_16 * , PCRE2_SPTR16 , size_t , size_t , uint32_t , pcre2_match_data_16 * , pcre2_match_context_16 * , int * , size_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_dfa_match_16`](../text.lm2#L4229):**

```lm2
text\regex\pcre2\pcre2_dfa_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
```

**Реализация C:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4209) · [pcre2_dfa_match.c:3370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4209](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4209)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_9ead8ddccc6541ea"></a>
## `pcre2_dfa_match_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_32` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `PCRE2_SPTR32` | Текст, в котором ищет совпадение регулярное выражение. † |
| `arg3` | `size_t` | Длина исследуемого текста в кодовых единицах либо поддерживаемое специальное значение для завершающего нуля. † |
| `arg4` | `size_t` | Смещение в кодовых единицах исследуемого текста, с которого начинается поиск совпадений. † |
| `arg5` | `uint32_t` | Флаги настройки выбранной операции PCRE2. † |
| `arg6` | `@pcre2_match_data_32` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg7` | `@pcre2_match_context_32` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg8` | `@int` | Предоставленный вызывающим кодом целочисленный рабочий массив для активных состояний поиска DFA. † |
| `arg9` | `size_t` | Число целочисленных элементов, доступных в рабочем массиве DFA. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_dfa_match_32 ( const pcre2_code_32 * , PCRE2_SPTR32 , size_t , size_t , uint32_t , pcre2_match_data_32 * , pcre2_match_context_32 * , int * , size_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_dfa_match_32`](../text.lm2#L4384):**

```lm2
text\regex\pcre2\pcre2_dfa_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
```

**Реализация C:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4364) · [pcre2_dfa_match.c:3370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4364](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4364)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_bdcda5bdfa8e25f2"></a>
## `pcre2_dfa_match_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_8` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `PCRE2_SPTR8` | Текст, в котором ищет совпадение регулярное выражение. † |
| `arg3` | `size_t` | Длина исследуемого текста в кодовых единицах либо поддерживаемое специальное значение для завершающего нуля. † |
| `arg4` | `size_t` | Смещение в кодовых единицах исследуемого текста, с которого начинается поиск совпадений. † |
| `arg5` | `uint32_t` | Флаги настройки выбранной операции PCRE2. † |
| `arg6` | `@pcre2_match_data_8` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg7` | `@pcre2_match_context_8` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg8` | `@int` | Предоставленный вызывающим кодом целочисленный рабочий массив для активных состояний поиска DFA. † |
| `arg9` | `size_t` | Число целочисленных элементов, доступных в рабочем массиве DFA. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_dfa_match_8 ( const pcre2_code_8 * , PCRE2_SPTR8 , size_t , size_t , uint32_t , pcre2_match_data_8 * , pcre2_match_context_8 * , int * , size_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_dfa_match_8`](../text.lm2#L4539):**

```lm2
text\regex\pcre2\pcre2_dfa_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
```

**Реализация C:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4519) · [pcre2_dfa_match.c:3370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4519)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_a60d7dfb60bb9ee4"></a>
## `pcre2_general_context_copy_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_16` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `@pcre2_general_context_16`.

```c
extern pcre2_general_context_16 * pcre2_general_context_copy_16 ( pcre2_general_context_16 * )
```

**Нативный результат:** `pcre2_general_context_16 *`.

**Форма вызова [`pcre2_general_context_copy_16`](../text.lm2#L6212):**

```lm2
text\regex\pcre2\pcre2_general_context_copy_16(input_arg1)
```

**Реализация C:** [pcre2_context.c:231 (pcre2_general_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6207) · [pcre2_context.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6207](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6207)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_cf13c67d8d8923b3"></a>
## `pcre2_general_context_copy_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_32` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `@pcre2_general_context_32`.

```c
extern pcre2_general_context_32 * pcre2_general_context_copy_32 ( pcre2_general_context_32 * )
```

**Нативный результат:** `pcre2_general_context_32 *`.

**Форма вызова [`pcre2_general_context_copy_32`](../text.lm2#L6271):**

```lm2
text\regex\pcre2\pcre2_general_context_copy_32(input_arg1)
```

**Реализация C:** [pcre2_context.c:231 (pcre2_general_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6266) · [pcre2_context.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6266)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_7341db1fe9601a44"></a>
## `pcre2_general_context_copy_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_8` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `@pcre2_general_context_8`.

```c
extern pcre2_general_context_8 * pcre2_general_context_copy_8 ( pcre2_general_context_8 * )
```

**Нативный результат:** `pcre2_general_context_8 *`.

**Форма вызова [`pcre2_general_context_copy_8`](../text.lm2#L6330):**

```lm2
text\regex\pcre2\pcre2_general_context_copy_8(input_arg1)
```

**Реализация C:** [pcre2_context.c:231 (pcre2_general_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6325) · [pcre2_context.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6325)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_48301d6027a1abf6"></a>
## `pcre2_general_context_create_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_create_16_arg1_callback` | Пользовательский обработчик выделения памяти объектов PCRE2. † |
| `arg2` | `pcre2_general_context_create_16_arg2_callback` | Пользовательский обработчик освобождения памяти объектов PCRE2. † |
| `arg3` | `@` | Контекст приложения, связанный с соответствующим обработчиком PCRE2. † |

**Тип результата LMX:** `@pcre2_general_context_16`.

```c
extern pcre2_general_context_16 * pcre2_general_context_create_16 ( void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )
```

**Нативный результат:** `pcre2_general_context_16 *`.

**Форма вызова [`pcre2_general_context_create_16`](../text.lm2#L4149):**

```lm2
text\regex\pcre2\pcre2_general_context_create_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:111 (pcre2_general_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4140) · [pcre2_context.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4140)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_a466018561340e4a"></a>
## `pcre2_general_context_create_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_create_32_arg1_callback` | Пользовательский обработчик выделения памяти объектов PCRE2. † |
| `arg2` | `pcre2_general_context_create_32_arg2_callback` | Пользовательский обработчик освобождения памяти объектов PCRE2. † |
| `arg3` | `@` | Контекст приложения, связанный с соответствующим обработчиком PCRE2. † |

**Тип результата LMX:** `@pcre2_general_context_32`.

```c
extern pcre2_general_context_32 * pcre2_general_context_create_32 ( void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )
```

**Нативный результат:** `pcre2_general_context_32 *`.

**Форма вызова [`pcre2_general_context_create_32`](../text.lm2#L4163):**

```lm2
text\regex\pcre2\pcre2_general_context_create_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:111 (pcre2_general_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4154) · [pcre2_context.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4154)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_226c8e13d8ae6367"></a>
## `pcre2_general_context_create_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_create_8_arg1_callback` | Пользовательский обработчик выделения памяти объектов PCRE2. † |
| `arg2` | `pcre2_general_context_create_8_arg2_callback` | Пользовательский обработчик освобождения памяти объектов PCRE2. † |
| `arg3` | `@` | Контекст приложения, связанный с соответствующим обработчиком PCRE2. † |

**Тип результата LMX:** `@pcre2_general_context_8`.

```c
extern pcre2_general_context_8 * pcre2_general_context_create_8 ( void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )
```

**Нативный результат:** `pcre2_general_context_8 *`.

**Форма вызова [`pcre2_general_context_create_8`](../text.lm2#L4177):**

```lm2
text\regex\pcre2\pcre2_general_context_create_8(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:111 (pcre2_general_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4168) · [pcre2_context.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4168)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_da5ab2033dccfc94"></a>
## `pcre2_general_context_free_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_16` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

```c
extern void pcre2_general_context_free_16 ( pcre2_general_context_16 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_general_context_free_16`](../text.lm2#L6256):**

```lm2
text\regex\pcre2\pcre2_general_context_free_16(input_arg1)
```

**Реализация C:** [pcre2_context.c:283 (pcre2_general_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6252) · [pcre2_context.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6252)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_9d0e75e6688a9ecf"></a>
## `pcre2_general_context_free_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_32` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

```c
extern void pcre2_general_context_free_32 ( pcre2_general_context_32 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_general_context_free_32`](../text.lm2#L6315):**

```lm2
text\regex\pcre2\pcre2_general_context_free_32(input_arg1)
```

**Реализация C:** [pcre2_context.c:283 (pcre2_general_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6311) · [pcre2_context.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6311)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_e0b30ebb3a44a305"></a>
## `pcre2_general_context_free_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_8` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

```c
extern void pcre2_general_context_free_8 ( pcre2_general_context_8 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_general_context_free_8`](../text.lm2#L6374):**

```lm2
text\regex\pcre2\pcre2_general_context_free_8(input_arg1)
```

**Реализация C:** [pcre2_context.c:283 (pcre2_general_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6370) · [pcre2_context.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6370)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_dba1330896f79227"></a>
## `pcre2_get_error_message_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Код ошибки PCRE2 для преобразования в поясняющий текст. † |
| `arg2` | `@PCRE2_UCHAR16` | Буфер для сообщения об ошибке с выбранной шириной кодовой единицы. † |
| `arg3` | `size_t` | Вместимость буфера сообщения об ошибке в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_get_error_message_16 ( int , PCRE2_UCHAR16 * , size_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_get_error_message_16`](../text.lm2#L4089):**

```lm2
text\regex\pcre2\pcre2_get_error_message_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_error.c:333 (pcre2_get_error_message)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4080) · [pcre2_error.c:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4080)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_acae1add0e6be54e"></a>
## `pcre2_get_error_message_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Код ошибки PCRE2 для преобразования в поясняющий текст. † |
| `arg2` | `@PCRE2_UCHAR32` | Буфер для сообщения об ошибке с выбранной шириной кодовой единицы. † |
| `arg3` | `size_t` | Вместимость буфера сообщения об ошибке в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_get_error_message_32 ( int , PCRE2_UCHAR32 * , size_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_get_error_message_32`](../text.lm2#L4103):**

```lm2
text\regex\pcre2\pcre2_get_error_message_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_error.c:333 (pcre2_get_error_message)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4094](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4094) · [pcre2_error.c:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4094](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4094)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_7dcd9c4c451e897f"></a>
## `pcre2_get_error_message_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Код ошибки PCRE2 для преобразования в поясняющий текст. † |
| `arg2` | `@PCRE2_UCHAR8` | Буфер для сообщения об ошибке с выбранной шириной кодовой единицы. † |
| `arg3` | `size_t` | Вместимость буфера сообщения об ошибке в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_get_error_message_8 ( int , PCRE2_UCHAR8 * , size_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_get_error_message_8`](../text.lm2#L4117):**

```lm2
text\regex\pcre2\pcre2_get_error_message_8(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_error.c:333 (pcre2_get_error_message)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4108) · [pcre2_error.c:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4108)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_d72c2899c9cd7dd4"></a>
## `pcre2_get_mark_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |

**Тип результата LMX:** `PCRE2_SPTR16`.

```c
extern PCRE2_SPTR16 pcre2_get_mark_16 ( pcre2_match_data_16 * )
```

**Нативный результат:** `PCRE2_SPTR16`.

**Форма вызова [`pcre2_get_mark_16`](../text.lm2#L6470):**

```lm2
text\regex\pcre2\pcre2_get_mark_16(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:118 (pcre2_get_mark)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6465) · [pcre2_match_data.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6465)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_ca853e51a115403c"></a>
## `pcre2_get_mark_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |

**Тип результата LMX:** `PCRE2_SPTR32`.

```c
extern PCRE2_SPTR32 pcre2_get_mark_32 ( pcre2_match_data_32 * )
```

**Нативный результат:** `PCRE2_SPTR32`.

**Форма вызова [`pcre2_get_mark_32`](../text.lm2#L6525):**

```lm2
text\regex\pcre2\pcre2_get_mark_32(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:118 (pcre2_get_mark)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6520) · [pcre2_match_data.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6520)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_ba8fef296d69bc66"></a>
## `pcre2_get_mark_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |

**Тип результата LMX:** `PCRE2_SPTR8`.

```c
extern PCRE2_SPTR8 pcre2_get_mark_8 ( pcre2_match_data_8 * )
```

**Нативный результат:** `PCRE2_SPTR8`.

**Форма вызова [`pcre2_get_mark_8`](../text.lm2#L6580):**

```lm2
text\regex\pcre2\pcre2_get_mark_8(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:118 (pcre2_get_mark)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6575) · [pcre2_match_data.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6575)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_31f9dde6373f062a"></a>
## `pcre2_get_match_data_heapframes_size_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t pcre2_get_match_data_heapframes_size_16 ( pcre2_match_data_16 * )
```

**Нативный результат:** `size_t`.

**Форма вызова [`pcre2_get_match_data_heapframes_size_16`](../text.lm2#L6488):**

```lm2
text\regex\pcre2\pcre2_get_match_data_heapframes_size_16(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6483) · [pcre2_match_data.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6483)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_9be48b1f610321a3"></a>
## `pcre2_get_match_data_heapframes_size_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t pcre2_get_match_data_heapframes_size_32 ( pcre2_match_data_32 * )
```

**Нативный результат:** `size_t`.

**Форма вызова [`pcre2_get_match_data_heapframes_size_32`](../text.lm2#L6543):**

```lm2
text\regex\pcre2\pcre2_get_match_data_heapframes_size_32(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6538) · [pcre2_match_data.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6538)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_f0782d567b04fc1e"></a>
## `pcre2_get_match_data_heapframes_size_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t pcre2_get_match_data_heapframes_size_8 ( pcre2_match_data_8 * )
```

**Нативный результат:** `size_t`.

**Форма вызова [`pcre2_get_match_data_heapframes_size_8`](../text.lm2#L6598):**

```lm2
text\regex\pcre2\pcre2_get_match_data_heapframes_size_8(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6593) · [pcre2_match_data.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6593)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_fe43963ca63d16fb"></a>
## `pcre2_get_match_data_size_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t pcre2_get_match_data_size_16 ( pcre2_match_data_16 * )
```

**Нативный результат:** `size_t`.

**Форма вызова [`pcre2_get_match_data_size_16`](../text.lm2#L6493):**

```lm2
text\regex\pcre2\pcre2_get_match_data_size_16(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6483) · [pcre2_match_data.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6483)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_4253fa7b7444eed8"></a>
## `pcre2_get_match_data_size_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t pcre2_get_match_data_size_32 ( pcre2_match_data_32 * )
```

**Нативный результат:** `size_t`.

**Форма вызова [`pcre2_get_match_data_size_32`](../text.lm2#L6548):**

```lm2
text\regex\pcre2\pcre2_get_match_data_size_32(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6538) · [pcre2_match_data.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6538)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_007a864eb88ddccb"></a>
## `pcre2_get_match_data_size_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t pcre2_get_match_data_size_8 ( pcre2_match_data_8 * )
```

**Нативный результат:** `size_t`.

**Форма вызова [`pcre2_get_match_data_size_8`](../text.lm2#L6603):**

```lm2
text\regex\pcre2\pcre2_get_match_data_size_8(input_arg1)
```

<a id="worked-capi_007a864eb88ddccb"></a>
**Пример на LMX · `pcre2_get_match_data_size_8`**

Сравним результат `pcre2_get_match_data_size_8` с порогом 16, включая саму границу.

```lm2
measured :size_t text\regex\pcre2\pcre2_get_match_data_size_8(inputPcre2MatchData81)
atLeast16 :int (measured >= 16)
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6593) · [pcre2_match_data.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6593)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_1f2a32b07aed4bd4"></a>
## `pcre2_get_ovector_count_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t pcre2_get_ovector_count_16 ( pcre2_match_data_16 * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcre2_get_ovector_count_16`](../text.lm2#L6507):**

```lm2
text\regex\pcre2\pcre2_get_ovector_count_16(input_arg1)
```

<a id="worked-capi_1f2a32b07aed4bd4"></a>
**Пример на LMX · `pcre2_get_ovector_count_16`**

Сравним результат `pcre2_get_ovector_count_16` с порогом 16, включая саму границу.

```lm2
measured :uint32_t text\regex\pcre2\pcre2_get_ovector_count_16(inputPcre2MatchData161)
atLeast16 :int (measured >= 16)
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6502) · [pcre2_match_data.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6502)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_8c9b533b9c663673"></a>
## `pcre2_get_ovector_count_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t pcre2_get_ovector_count_32 ( pcre2_match_data_32 * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcre2_get_ovector_count_32`](../text.lm2#L6562):**

```lm2
text\regex\pcre2\pcre2_get_ovector_count_32(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6557) · [pcre2_match_data.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6557)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_0000e6895c02782f"></a>
## `pcre2_get_ovector_count_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |

**Тип результата LMX:** `uint32_t`.

```c
extern uint32_t pcre2_get_ovector_count_8 ( pcre2_match_data_8 * )
```

**Нативный результат:** `uint32_t`.

**Форма вызова [`pcre2_get_ovector_count_8`](../text.lm2#L6617):**

```lm2
text\regex\pcre2\pcre2_get_ovector_count_8(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6612](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6612) · [pcre2_match_data.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6612](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6612)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_629fdc1aff74df2e"></a>
## `pcre2_get_ovector_pointer_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |

**Тип результата LMX:** `@size_t`.

```c
extern size_t * pcre2_get_ovector_pointer_16 ( pcre2_match_data_16 * )
```

**Нативный результат:** `size_t *`.

**Форма вызова [`pcre2_get_ovector_pointer_16`](../text.lm2#L6479):**

```lm2
text\regex\pcre2\pcre2_get_ovector_pointer_16(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6474) · [pcre2_match_data.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6474)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_cfebdaf566211030"></a>
## `pcre2_get_ovector_pointer_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |

**Тип результата LMX:** `@size_t`.

```c
extern size_t * pcre2_get_ovector_pointer_32 ( pcre2_match_data_32 * )
```

**Нативный результат:** `size_t *`.

**Форма вызова [`pcre2_get_ovector_pointer_32`](../text.lm2#L6534):**

```lm2
text\regex\pcre2\pcre2_get_ovector_pointer_32(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6529) · [pcre2_match_data.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6529](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6529)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_b0c456b8b2afbc34"></a>
## `pcre2_get_ovector_pointer_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |

**Тип результата LMX:** `@size_t`.

```c
extern size_t * pcre2_get_ovector_pointer_8 ( pcre2_match_data_8 * )
```

**Нативный результат:** `size_t *`.

**Форма вызова [`pcre2_get_ovector_pointer_8`](../text.lm2#L6589):**

```lm2
text\regex\pcre2\pcre2_get_ovector_pointer_8(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6584) · [pcre2_match_data.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6584)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_44e00cc0c5ed136d"></a>
## `pcre2_get_startchar_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t pcre2_get_startchar_16 ( pcre2_match_data_16 * )
```

**Нативный результат:** `size_t`.

**Форма вызова [`pcre2_get_startchar_16`](../text.lm2#L6498):**

```lm2
text\regex\pcre2\pcre2_get_startchar_16(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6483) · [pcre2_match_data.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6483)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_e1b8832355f65b0d"></a>
## `pcre2_get_startchar_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t pcre2_get_startchar_32 ( pcre2_match_data_32 * )
```

**Нативный результат:** `size_t`.

**Форма вызова [`pcre2_get_startchar_32`](../text.lm2#L6553):**

```lm2
text\regex\pcre2\pcre2_get_startchar_32(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6538) · [pcre2_match_data.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6538)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_f8d1ff0e5b4d0807"></a>
## `pcre2_get_startchar_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |

**Тип результата LMX:** `size_t`.

```c
extern size_t pcre2_get_startchar_8 ( pcre2_match_data_8 * )
```

**Нативный результат:** `size_t`.

**Форма вызова [`pcre2_get_startchar_8`](../text.lm2#L6608):**

```lm2
text\regex\pcre2\pcre2_get_startchar_8(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6593) · [pcre2_match_data.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6593)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_d81d981a45a38bb0"></a>
## `pcre2_jit_compile_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_code_16` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `uint32_t` | Настройки JIT-компиляции, выбирающие режимы полного либо частичного совпадения. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_jit_compile_16 ( pcre2_code_16 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_jit_compile_16`](../text.lm2#L4672):**

```lm2
text\regex\pcre2\pcre2_jit_compile_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4665) · [pcre2_jit_compile.c:14304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4665)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_f0d7c374e7d1e521"></a>
## `pcre2_jit_compile_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_code_32` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `uint32_t` | Настройки JIT-компиляции, выбирающие режимы полного либо частичного совпадения. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_jit_compile_32 ( pcre2_code_32 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_jit_compile_32`](../text.lm2#L4684):**

```lm2
text\regex\pcre2\pcre2_jit_compile_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4677) · [pcre2_jit_compile.c:14304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4677](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4677)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_89a5671808c26ade"></a>
## `pcre2_jit_compile_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_code_8` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `uint32_t` | Настройки JIT-компиляции, выбирающие режимы полного либо частичного совпадения. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_jit_compile_8 ( pcre2_code_8 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_jit_compile_8`](../text.lm2#L4696):**

```lm2
text\regex\pcre2\pcre2_jit_compile_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4689) · [pcre2_jit_compile.c:14304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4689)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_bcd903f217d76365"></a>
## `pcre2_jit_free_unused_memory_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_16` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

```c
extern void pcre2_jit_free_unused_memory_16 ( pcre2_general_context_16 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_jit_free_unused_memory_16`](../text.lm2#L6261):**

```lm2
text\regex\pcre2\pcre2_jit_free_unused_memory_16(input_arg1)
```

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6252) · [pcre2_jit_misc_inc.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-107) · [Адаптер LMX: text.lm2:6252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6252) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6252](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6252)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_6cbef90ba7e51dae"></a>
## `pcre2_jit_free_unused_memory_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_32` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

```c
extern void pcre2_jit_free_unused_memory_32 ( pcre2_general_context_32 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_jit_free_unused_memory_32`](../text.lm2#L6320):**

```lm2
text\regex\pcre2\pcre2_jit_free_unused_memory_32(input_arg1)
```

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6311) · [pcre2_jit_misc_inc.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-107) · [Адаптер LMX: text.lm2:6311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6311) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6311)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_791a72767aac6626"></a>
## `pcre2_jit_free_unused_memory_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_8` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

```c
extern void pcre2_jit_free_unused_memory_8 ( pcre2_general_context_8 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_jit_free_unused_memory_8`](../text.lm2#L6379):**

```lm2
text\regex\pcre2\pcre2_jit_free_unused_memory_8(input_arg1)
```

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6370) · [pcre2_jit_misc_inc.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-107) · [Адаптер LMX: text.lm2:6370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6370) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6370)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_b198d646232f63cc"></a>
## `pcre2_jit_match_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_16` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `PCRE2_SPTR16` | Текст, в котором ищет совпадение регулярное выражение. † |
| `arg3` | `size_t` | Длина исследуемого текста в кодовых единицах либо поддерживаемое специальное значение для завершающего нуля. † |
| `arg4` | `size_t` | Смещение в кодовых единицах исследуемого текста, с которого начинается поиск совпадений. † |
| `arg5` | `uint32_t` | Флаги настройки выбранной операции PCRE2. † |
| `arg6` | `@pcre2_match_data_16` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg7` | `@pcre2_match_context_16` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_jit_match_16 ( const pcre2_code_16 * , PCRE2_SPTR16 , size_t , size_t , uint32_t , pcre2_match_data_16 * , pcre2_match_context_16 * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_jit_match_16`](../text.lm2#L4280):**

```lm2
text\regex\pcre2\pcre2_jit_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4264) · [pcre2_jit_match_inc.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_match_inc.h&lang=ru#line-91) · [Адаптер LMX: text.lm2:4264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4264) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4264)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_d119ea276cb4c71e"></a>
## `pcre2_jit_match_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_32` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `PCRE2_SPTR32` | Текст, в котором ищет совпадение регулярное выражение. † |
| `arg3` | `size_t` | Длина исследуемого текста в кодовых единицах либо поддерживаемое специальное значение для завершающего нуля. † |
| `arg4` | `size_t` | Смещение в кодовых единицах исследуемого текста, с которого начинается поиск совпадений. † |
| `arg5` | `uint32_t` | Флаги настройки выбранной операции PCRE2. † |
| `arg6` | `@pcre2_match_data_32` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg7` | `@pcre2_match_context_32` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_jit_match_32 ( const pcre2_code_32 * , PCRE2_SPTR32 , size_t , size_t , uint32_t , pcre2_match_data_32 * , pcre2_match_context_32 * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_jit_match_32`](../text.lm2#L4405):**

```lm2
text\regex\pcre2\pcre2_jit_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4389) · [pcre2_jit_match_inc.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_match_inc.h&lang=ru#line-91) · [Адаптер LMX: text.lm2:4389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4389) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4389)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_fa5c930b1ba20fd6"></a>
## `pcre2_jit_match_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_8` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `PCRE2_SPTR8` | Текст, в котором ищет совпадение регулярное выражение. † |
| `arg3` | `size_t` | Длина исследуемого текста в кодовых единицах либо поддерживаемое специальное значение для завершающего нуля. † |
| `arg4` | `size_t` | Смещение в кодовых единицах исследуемого текста, с которого начинается поиск совпадений. † |
| `arg5` | `uint32_t` | Флаги настройки выбранной операции PCRE2. † |
| `arg6` | `@pcre2_match_data_8` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg7` | `@pcre2_match_context_8` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_jit_match_8 ( const pcre2_code_8 * , PCRE2_SPTR8 , size_t , size_t , uint32_t , pcre2_match_data_8 * , pcre2_match_context_8 * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_jit_match_8`](../text.lm2#L4590):**

```lm2
text\regex\pcre2\pcre2_jit_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4574) · [pcre2_jit_match_inc.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_match_inc.h&lang=ru#line-91) · [Адаптер LMX: text.lm2:4574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4574) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4574)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_88e5b928605ab3c2"></a>
## `pcre2_jit_stack_assign_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `pcre2_jit_callback_16` | Обработчик приложения для выбранной операции с регулярным выражением. † |
| `arg3` | `@` | Контекст приложения, связанный с соответствующим обработчиком PCRE2. † |

```c
extern void pcre2_jit_stack_assign_16 ( pcre2_match_context_16 * , pcre2_jit_callback_16 , void * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_jit_stack_assign_16`](../text.lm2#L5060):**

```lm2
text\regex\pcre2\pcre2_jit_stack_assign_16(input_arg1 input_arg2 input_arg3)
```

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5052) · [pcre2_jit_misc_inc.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-166) · [Адаптер LMX: text.lm2:5052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5052) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5052)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_e4a157ebf31d94d8"></a>
## `pcre2_jit_stack_assign_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `pcre2_jit_callback_32` | Обработчик приложения для выбранной операции с регулярным выражением. † |
| `arg3` | `@` | Контекст приложения, связанный с соответствующим обработчиком PCRE2. † |

```c
extern void pcre2_jit_stack_assign_32 ( pcre2_match_context_32 * , pcre2_jit_callback_32 , void * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_jit_stack_assign_32`](../text.lm2#L5176):**

```lm2
text\regex\pcre2\pcre2_jit_stack_assign_32(input_arg1 input_arg2 input_arg3)
```

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5168) · [pcre2_jit_misc_inc.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-166) · [Адаптер LMX: text.lm2:5168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5168) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5168)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_042ea732ffa45a44"></a>
## `pcre2_jit_stack_assign_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `pcre2_jit_callback_8` | Обработчик приложения для выбранной операции с регулярным выражением. † |
| `arg3` | `@` | Контекст приложения, связанный с соответствующим обработчиком PCRE2. † |

```c
extern void pcre2_jit_stack_assign_8 ( pcre2_match_context_8 * , pcre2_jit_callback_8 , void * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_jit_stack_assign_8`](../text.lm2#L5292):**

```lm2
text\regex\pcre2\pcre2_jit_stack_assign_8(input_arg1 input_arg2 input_arg3)
```

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5284) · [pcre2_jit_misc_inc.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-166) · [Адаптер LMX: text.lm2:5284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5284) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5284)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_3eed2abb33e53315"></a>
## `pcre2_jit_stack_create_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `size_t` | Начальная вместимость JIT-стека PCRE2. † |
| `arg2` | `size_t` | Максимальная вместимость JIT-стека PCRE2. † |
| `arg3` | `@pcre2_general_context_16` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `@pcre2_jit_stack_16`.

```c
extern pcre2_jit_stack_16 * pcre2_jit_stack_create_16 ( size_t , size_t , pcre2_general_context_16 * )
```

**Нативный результат:** `pcre2_jit_stack_16 *`.

**Форма вызова [`pcre2_jit_stack_create_16`](../text.lm2#L5888):**

```lm2
text\regex\pcre2\pcre2_jit_stack_create_16(input_arg1 input_arg2 input_arg3)
```

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5880) · [pcre2_jit_misc_inc.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-126) · [Адаптер LMX: text.lm2:5880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5880) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5880](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5880)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_64745ce6073b2f0e"></a>
## `pcre2_jit_stack_create_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `size_t` | Начальная вместимость JIT-стека PCRE2. † |
| `arg2` | `size_t` | Максимальная вместимость JIT-стека PCRE2. † |
| `arg3` | `@pcre2_general_context_32` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `@pcre2_jit_stack_32`.

```c
extern pcre2_jit_stack_32 * pcre2_jit_stack_create_32 ( size_t , size_t , pcre2_general_context_32 * )
```

**Нативный результат:** `pcre2_jit_stack_32 *`.

**Форма вызова [`pcre2_jit_stack_create_32`](../text.lm2#L5901):**

```lm2
text\regex\pcre2\pcre2_jit_stack_create_32(input_arg1 input_arg2 input_arg3)
```

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5893) · [pcre2_jit_misc_inc.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-126) · [Адаптер LMX: text.lm2:5893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5893) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5893)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_29b095b03953d6d6"></a>
## `pcre2_jit_stack_create_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `size_t` | Начальная вместимость JIT-стека PCRE2. † |
| `arg2` | `size_t` | Максимальная вместимость JIT-стека PCRE2. † |
| `arg3` | `@pcre2_general_context_8` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `@pcre2_jit_stack_8`.

```c
extern pcre2_jit_stack_8 * pcre2_jit_stack_create_8 ( size_t , size_t , pcre2_general_context_8 * )
```

**Нативный результат:** `pcre2_jit_stack_8 *`.

**Форма вызова [`pcre2_jit_stack_create_8`](../text.lm2#L5914):**

```lm2
text\regex\pcre2\pcre2_jit_stack_create_8(input_arg1 input_arg2 input_arg3)
```

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5906) · [pcre2_jit_misc_inc.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-126) · [Адаптер LMX: text.lm2:5906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5906) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5906)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_e96f89a816fa88ec"></a>
## `pcre2_jit_stack_free_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_jit_stack_16` | Стек, используемый JIT-механизмом сопоставления PCRE2. † |

```c
extern void pcre2_jit_stack_free_16 ( pcre2_jit_stack_16 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_jit_stack_free_16`](../text.lm2#L6388):**

```lm2
text\regex\pcre2\pcre2_jit_stack_free_16(input_arg1)
```

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6384) · [pcre2_jit_misc_inc.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-188) · [Адаптер LMX: text.lm2:6384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6384) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6384)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_add64d96e0c115d4"></a>
## `pcre2_jit_stack_free_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_jit_stack_32` | Стек, используемый JIT-механизмом сопоставления PCRE2. † |

```c
extern void pcre2_jit_stack_free_32 ( pcre2_jit_stack_32 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_jit_stack_free_32`](../text.lm2#L6397):**

```lm2
text\regex\pcre2\pcre2_jit_stack_free_32(input_arg1)
```

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6393) · [pcre2_jit_misc_inc.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-188) · [Адаптер LMX: text.lm2:6393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6393) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6393](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6393)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_870bfbc9073975bf"></a>
## `pcre2_jit_stack_free_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_jit_stack_8` | Стек, используемый JIT-механизмом сопоставления PCRE2. † |

```c
extern void pcre2_jit_stack_free_8 ( pcre2_jit_stack_8 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_jit_stack_free_8`](../text.lm2#L6406):**

```lm2
text\regex\pcre2\pcre2_jit_stack_free_8(input_arg1)
```

<a id="worked-capi_870bfbc9073975bf"></a>
**Пример на LMX · `pcre2_jit_stack_free_8`**

Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

```lm2
if: releasePending
    text\regex\pcre2\pcre2_jit_stack_free_8(inputPcre2JitStack81)
    releasePending := 0
```

Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `pcre2_jit_stack_free_8`.

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6402) · [pcre2_jit_misc_inc.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-188) · [Адаптер LMX: text.lm2:6402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6402) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6402)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_51ddab3aa80e5f63"></a>
## `pcre2_maketables_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_16` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `const: @uint8_t`.

```c
extern const uint8_t * pcre2_maketables_16 ( pcre2_general_context_16 * )
```

**Нативный результат:** `const uint8_t *`.

**Форма вызова [`pcre2_maketables_16`](../text.lm2#L6221):**

```lm2
text\regex\pcre2\pcre2_maketables_16(input_arg1)
```

**Реализация C:** [pcre2_maketables.c:81 (pcre2_maketables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6216) · [pcre2_maketables.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6216)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_a68a1a344d86b028"></a>
## `pcre2_maketables_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_32` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `const: @uint8_t`.

```c
extern const uint8_t * pcre2_maketables_32 ( pcre2_general_context_32 * )
```

**Нативный результат:** `const uint8_t *`.

**Форма вызова [`pcre2_maketables_32`](../text.lm2#L6280):**

```lm2
text\regex\pcre2\pcre2_maketables_32(input_arg1)
```

**Реализация C:** [pcre2_maketables.c:81 (pcre2_maketables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6275) · [pcre2_maketables.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6275)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_dddf8a3369dd0416"></a>
## `pcre2_maketables_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_8` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `const: @uint8_t`.

```c
extern const uint8_t * pcre2_maketables_8 ( pcre2_general_context_8 * )
```

**Нативный результат:** `const uint8_t *`.

**Форма вызова [`pcre2_maketables_8`](../text.lm2#L6339):**

```lm2
text\regex\pcre2\pcre2_maketables_8(input_arg1)
```

**Реализация C:** [pcre2_maketables.c:81 (pcre2_maketables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6334) · [pcre2_maketables.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6334)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_db8f7cc299f686dd"></a>
## `pcre2_maketables_free_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_16` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |
| `arg2` | `const: @uint8_t` | Таблицы классов символов для компиляции или сопоставления PCRE2. † |

```c
extern void pcre2_maketables_free_16 ( pcre2_general_context_16 * , const uint8_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_maketables_free_16`](../text.lm2#L5025):**

```lm2
text\regex\pcre2\pcre2_maketables_free_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5019) · [pcre2_maketables.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5019)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_1e2b5d517fa6141c"></a>
## `pcre2_maketables_free_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_32` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |
| `arg2` | `const: @uint8_t` | Таблицы классов символов для компиляции или сопоставления PCRE2. † |

```c
extern void pcre2_maketables_free_32 ( pcre2_general_context_32 * , const uint8_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_maketables_free_32`](../text.lm2#L5036):**

```lm2
text\regex\pcre2\pcre2_maketables_free_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5030) · [pcre2_maketables.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5030)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_12460a7ecd699145"></a>
## `pcre2_maketables_free_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_8` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |
| `arg2` | `const: @uint8_t` | Таблицы классов символов для компиляции или сопоставления PCRE2. † |

```c
extern void pcre2_maketables_free_8 ( pcre2_general_context_8 * , const uint8_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_maketables_free_8`](../text.lm2#L5047):**

```lm2
text\regex\pcre2\pcre2_maketables_free_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5041) · [pcre2_maketables.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5041](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5041)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_4802d4b577d9b13c"></a>
## `pcre2_match_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_16` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `PCRE2_SPTR16` | Текст, в котором ищет совпадение регулярное выражение. † |
| `arg3` | `size_t` | Длина исследуемого текста в кодовых единицах либо поддерживаемое специальное значение для завершающего нуля. † |
| `arg4` | `size_t` | Смещение в кодовых единицах исследуемого текста, с которого начинается поиск совпадений. † |
| `arg5` | `uint32_t` | Флаги настройки выбранной операции PCRE2. † |
| `arg6` | `@pcre2_match_data_16` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg7` | `@pcre2_match_context_16` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_match_16 ( const pcre2_code_16 * , PCRE2_SPTR16 , size_t , size_t , uint32_t , pcre2_match_data_16 * , pcre2_match_context_16 * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_match_16`](../text.lm2#L4291):**

```lm2
text\regex\pcre2\pcre2_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

**Реализация C:** [pcre2_match.c:6973 (pcre2_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4264) · [pcre2_match.c:6973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4264)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_e021647bff5e6038"></a>
## `pcre2_match_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_32` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `PCRE2_SPTR32` | Текст, в котором ищет совпадение регулярное выражение. † |
| `arg3` | `size_t` | Длина исследуемого текста в кодовых единицах либо поддерживаемое специальное значение для завершающего нуля. † |
| `arg4` | `size_t` | Смещение в кодовых единицах исследуемого текста, с которого начинается поиск совпадений. † |
| `arg5` | `uint32_t` | Флаги настройки выбранной операции PCRE2. † |
| `arg6` | `@pcre2_match_data_32` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg7` | `@pcre2_match_context_32` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_match_32 ( const pcre2_code_32 * , PCRE2_SPTR32 , size_t , size_t , uint32_t , pcre2_match_data_32 * , pcre2_match_context_32 * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_match_32`](../text.lm2#L4416):**

```lm2
text\regex\pcre2\pcre2_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

**Реализация C:** [pcre2_match.c:6973 (pcre2_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4389) · [pcre2_match.c:6973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4389](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4389)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_8a39a9d24fd51cd9"></a>
## `pcre2_match_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_8` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `PCRE2_SPTR8` | Текст, в котором ищет совпадение регулярное выражение. † |
| `arg3` | `size_t` | Длина исследуемого текста в кодовых единицах либо поддерживаемое специальное значение для завершающего нуля. † |
| `arg4` | `size_t` | Смещение в кодовых единицах исследуемого текста, с которого начинается поиск совпадений. † |
| `arg5` | `uint32_t` | Флаги настройки выбранной операции PCRE2. † |
| `arg6` | `@pcre2_match_data_8` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg7` | `@pcre2_match_context_8` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_match_8 ( const pcre2_code_8 * , PCRE2_SPTR8 , size_t , size_t , uint32_t , pcre2_match_data_8 * , pcre2_match_context_8 * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_match_8`](../text.lm2#L4601):**

```lm2
text\regex\pcre2\pcre2_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

**Реализация C:** [pcre2_match.c:6973 (pcre2_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4574) · [pcre2_match.c:6973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4574)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_8c80c14c4047f59d"></a>
## `pcre2_match_context_copy_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |

**Тип результата LMX:** `@pcre2_match_context_16`.

```c
extern pcre2_match_context_16 * pcre2_match_context_copy_16 ( pcre2_match_context_16 * )
```

**Нативный результат:** `pcre2_match_context_16 *`.

**Форма вызова [`pcre2_match_context_copy_16`](../text.lm2#L6416):**

```lm2
text\regex\pcre2\pcre2_match_context_copy_16(input_arg1)
```

**Реализация C:** [pcre2_context.c:255 (pcre2_match_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6411) · [pcre2_context.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6411)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_72a8aaf16ee3b2a5"></a>
## `pcre2_match_context_copy_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |

**Тип результата LMX:** `@pcre2_match_context_32`.

```c
extern pcre2_match_context_32 * pcre2_match_context_copy_32 ( pcre2_match_context_32 * )
```

**Нативный результат:** `pcre2_match_context_32 *`.

**Форма вызова [`pcre2_match_context_copy_32`](../text.lm2#L6434):**

```lm2
text\regex\pcre2\pcre2_match_context_copy_32(input_arg1)
```

**Реализация C:** [pcre2_context.c:255 (pcre2_match_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6429) · [pcre2_context.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6429)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_aedf370eea21446c"></a>
## `pcre2_match_context_copy_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |

**Тип результата LMX:** `@pcre2_match_context_8`.

```c
extern pcre2_match_context_8 * pcre2_match_context_copy_8 ( pcre2_match_context_8 * )
```

**Нативный результат:** `pcre2_match_context_8 *`.

**Форма вызова [`pcre2_match_context_copy_8`](../text.lm2#L6452):**

```lm2
text\regex\pcre2\pcre2_match_context_copy_8(input_arg1)
```

**Реализация C:** [pcre2_context.c:255 (pcre2_match_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6447) · [pcre2_context.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6447)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_f7a9daeb558f5359"></a>
## `pcre2_match_context_create_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_16` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `@pcre2_match_context_16`.

```c
extern pcre2_match_context_16 * pcre2_match_context_create_16 ( pcre2_general_context_16 * )
```

**Нативный результат:** `pcre2_match_context_16 *`.

**Форма вызова [`pcre2_match_context_create_16`](../text.lm2#L6248):**

```lm2
text\regex\pcre2\pcre2_match_context_create_16(input_arg1)
```

**Реализация C:** [pcre2_context.c:184 (pcre2_match_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6243) · [pcre2_context.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6243)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_8b166d035b2561c5"></a>
## `pcre2_match_context_create_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_32` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `@pcre2_match_context_32`.

```c
extern pcre2_match_context_32 * pcre2_match_context_create_32 ( pcre2_general_context_32 * )
```

**Нативный результат:** `pcre2_match_context_32 *`.

**Форма вызова [`pcre2_match_context_create_32`](../text.lm2#L6307):**

```lm2
text\regex\pcre2\pcre2_match_context_create_32(input_arg1)
```

**Реализация C:** [pcre2_context.c:184 (pcre2_match_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6302) · [pcre2_context.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6302)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_ff54efdcaca9aebf"></a>
## `pcre2_match_context_create_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_general_context_8` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `@pcre2_match_context_8`.

```c
extern pcre2_match_context_8 * pcre2_match_context_create_8 ( pcre2_general_context_8 * )
```

**Нативный результат:** `pcre2_match_context_8 *`.

**Форма вызова [`pcre2_match_context_create_8`](../text.lm2#L6366):**

```lm2
text\regex\pcre2\pcre2_match_context_create_8(input_arg1)
```

**Реализация C:** [pcre2_context.c:184 (pcre2_match_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6361) · [pcre2_context.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6361)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_d26f31de42929b4e"></a>
## `pcre2_match_context_free_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |

```c
extern void pcre2_match_context_free_16 ( pcre2_match_context_16 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_match_context_free_16`](../text.lm2#L6424):**

```lm2
text\regex\pcre2\pcre2_match_context_free_16(input_arg1)
```

**Реализация C:** [pcre2_context.c:299 (pcre2_match_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6420) · [pcre2_context.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6420)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_a4506bb53eb73e0b"></a>
## `pcre2_match_context_free_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |

```c
extern void pcre2_match_context_free_32 ( pcre2_match_context_32 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_match_context_free_32`](../text.lm2#L6442):**

```lm2
text\regex\pcre2\pcre2_match_context_free_32(input_arg1)
```

**Реализация C:** [pcre2_context.c:299 (pcre2_match_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6438) · [pcre2_context.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6438)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_b8536afc82c33f39"></a>
## `pcre2_match_context_free_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |

```c
extern void pcre2_match_context_free_8 ( pcre2_match_context_8 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_match_context_free_8`](../text.lm2#L6460):**

```lm2
text\regex\pcre2\pcre2_match_context_free_8(input_arg1)
```

**Реализация C:** [pcre2_context.c:299 (pcre2_match_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6456) · [pcre2_context.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6456)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_3e4f26e5505e1bb0"></a>
## `pcre2_match_data_create_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Количество пар смещений захватов в векторе результатов сопоставления. † |
| `arg2` | `@pcre2_general_context_16` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `@pcre2_match_data_16`.

```c
extern pcre2_match_data_16 * pcre2_match_data_create_16 ( uint32_t , pcre2_general_context_16 * )
```

**Нативный результат:** `pcre2_match_data_16 *`.

**Форма вызова [`pcre2_match_data_create_16`](../text.lm2#L5950):**

```lm2
text\regex\pcre2\pcre2_match_data_create_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5943) · [pcre2_match_data.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5943](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5943)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_aa4cbb0df275ac1c"></a>
## `pcre2_match_data_create_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Количество пар смещений захватов в векторе результатов сопоставления. † |
| `arg2` | `@pcre2_general_context_32` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `@pcre2_match_data_32`.

```c
extern pcre2_match_data_32 * pcre2_match_data_create_32 ( uint32_t , pcre2_general_context_32 * )
```

**Нативный результат:** `pcre2_match_data_32 *`.

**Форма вызова [`pcre2_match_data_create_32`](../text.lm2#L5962):**

```lm2
text\regex\pcre2\pcre2_match_data_create_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5955) · [pcre2_match_data.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5955)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_af8adb9e1d0d062b"></a>
## `pcre2_match_data_create_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Количество пар смещений захватов в векторе результатов сопоставления. † |
| `arg2` | `@pcre2_general_context_8` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `@pcre2_match_data_8`.

```c
extern pcre2_match_data_8 * pcre2_match_data_create_8 ( uint32_t , pcre2_general_context_8 * )
```

**Нативный результат:** `pcre2_match_data_8 *`.

**Форма вызова [`pcre2_match_data_create_8`](../text.lm2#L5974):**

```lm2
text\regex\pcre2\pcre2_match_data_create_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5967) · [pcre2_match_data.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5967](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5967)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_d6c188e5237e52d5"></a>
## `pcre2_match_data_create_from_pattern_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_16` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `@pcre2_general_context_16` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `@pcre2_match_data_16`.

```c
extern pcre2_match_data_16 * pcre2_match_data_create_from_pattern_16 ( const pcre2_code_16 * , pcre2_general_context_16 * )
```

**Нативный результат:** `pcre2_match_data_16 *`.

**Форма вызова [`pcre2_match_data_create_from_pattern_16`](../text.lm2#L4318):**

```lm2
text\regex\pcre2\pcre2_match_data_create_from_pattern_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4311) · [pcre2_match_data.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4311)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_c30f2d594cbcce4d"></a>
## `pcre2_match_data_create_from_pattern_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_32` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `@pcre2_general_context_32` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `@pcre2_match_data_32`.

```c
extern pcre2_match_data_32 * pcre2_match_data_create_from_pattern_32 ( const pcre2_code_32 * , pcre2_general_context_32 * )
```

**Нативный результат:** `pcre2_match_data_32 *`.

**Форма вызова [`pcre2_match_data_create_from_pattern_32`](../text.lm2#L4473):**

```lm2
text\regex\pcre2\pcre2_match_data_create_from_pattern_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4466) · [pcre2_match_data.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4466)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_ac29cc71216764c1"></a>
## `pcre2_match_data_create_from_pattern_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_8` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `@pcre2_general_context_8` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `@pcre2_match_data_8`.

```c
extern pcre2_match_data_8 * pcre2_match_data_create_from_pattern_8 ( const pcre2_code_8 * , pcre2_general_context_8 * )
```

**Нативный результат:** `pcre2_match_data_8 *`.

**Форма вызова [`pcre2_match_data_create_from_pattern_8`](../text.lm2#L4628):**

```lm2
text\regex\pcre2\pcre2_match_data_create_from_pattern_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4621) · [pcre2_match_data.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4621)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_f57df5c732d112f8"></a>
## `pcre2_match_data_free_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |

```c
extern void pcre2_match_data_free_16 ( pcre2_match_data_16 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_match_data_free_16`](../text.lm2#L6515):**

```lm2
text\regex\pcre2\pcre2_match_data_free_16(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6511) · [pcre2_match_data.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6511](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6511)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_35e1b9b029977bc6"></a>
## `pcre2_match_data_free_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |

```c
extern void pcre2_match_data_free_32 ( pcre2_match_data_32 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_match_data_free_32`](../text.lm2#L6570):**

```lm2
text\regex\pcre2\pcre2_match_data_free_32(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6566) · [pcre2_match_data.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6566)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_2abd6f533f29fb9f"></a>
## `pcre2_match_data_free_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |

```c
extern void pcre2_match_data_free_8 ( pcre2_match_data_8 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_match_data_free_8`](../text.lm2#L6625):**

```lm2
text\regex\pcre2\pcre2_match_data_free_8(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6621) · [pcre2_match_data.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6621)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_609165445f4a6786"></a>
## `pcre2_next_match_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `@size_t` | Входное и выходное смещение текста, изменяемое для следующего неперекрывающегося совпадения. † |
| `arg3` | `@uint32_t` | Входные и выходные настройки поиска, изменяемые для продолжения после прежнего совпадения. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_next_match_16 ( pcre2_match_data_16 * , size_t * , uint32_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_next_match_16`](../text.lm2#L5469):**

```lm2
text\regex\pcre2\pcre2_next_match_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_match_next.c:97 (pcre2_next_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5460) · [pcre2_match_next.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5460](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5460)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_8f55d62929f15da6"></a>
## `pcre2_next_match_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `@size_t` | Входное и выходное смещение текста, изменяемое для следующего неперекрывающегося совпадения. † |
| `arg3` | `@uint32_t` | Входные и выходные настройки поиска, изменяемые для продолжения после прежнего совпадения. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_next_match_32 ( pcre2_match_data_32 * , size_t * , uint32_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_next_match_32`](../text.lm2#L5589):**

```lm2
text\regex\pcre2\pcre2_next_match_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_match_next.c:97 (pcre2_next_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5580) · [pcre2_match_next.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5580](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5580)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_973b8559d04fec29"></a>
## `pcre2_next_match_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `@size_t` | Входное и выходное смещение текста, изменяемое для следующего неперекрывающегося совпадения. † |
| `arg3` | `@uint32_t` | Входные и выходные настройки поиска, изменяемые для продолжения после прежнего совпадения. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_next_match_8 ( pcre2_match_data_8 * , size_t * , uint32_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_next_match_8`](../text.lm2#L5709):**

```lm2
text\regex\pcre2\pcre2_next_match_8(input_arg1 input_arg2 input_arg3)
```

<a id="worked-capi_973b8559d04fec29"></a>
**Пример на LMX · `pcre2_next_match_8`**

Сверим ответ `pcre2_next_match_8` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := text\regex\pcre2\pcre2_next_match_8(inputPcre2MatchData81 inputSizeT2 inputUint32T3)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [pcre2_match_next.c:97 (pcre2_next_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5700) · [pcre2_match_next.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5700)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_03ea177f25055600"></a>
## `pcre2_pattern_convert_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `PCRE2_SPTR16` | Шаблон регулярного выражения для компиляции или преобразования. † |
| `arg2` | `size_t` | Длина входного шаблона в кодовых единицах. † |
| `arg3` | `uint32_t` | Флаги настройки выбранной операции PCRE2. † |
| `arg4` | `@@PCRE2_UCHAR16` | Входной и выходной указатель для выбора предоставленного буфера либо получения выделенного преобразованного шаблона. † |
| `arg5` | `@size_t` | Входная и выходная вместимость буфера и длина полученного преобразованного шаблона в кодовых единицах. † |
| `arg6` | `@pcre2_convert_context_16` | Контекст преобразования шаблонов с обработчиками памяти, правилами экранирования glob и разделителем пути. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_pattern_convert_16 ( PCRE2_SPTR16 , size_t , uint32_t , PCRE2_UCHAR16 * * , size_t * , pcre2_convert_context_16 * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_pattern_convert_16`](../text.lm2#L3991):**

```lm2
text\regex\pcre2\pcre2_pattern_convert_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**Реализация C:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3974) · [pcre2_convert.c:1117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:3974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3974)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_0b2eb0eda85950fc"></a>
## `pcre2_pattern_convert_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `PCRE2_SPTR32` | Шаблон регулярного выражения для компиляции или преобразования. † |
| `arg2` | `size_t` | Длина входного шаблона в кодовых единицах. † |
| `arg3` | `uint32_t` | Флаги настройки выбранной операции PCRE2. † |
| `arg4` | `@@PCRE2_UCHAR32` | Входной и выходной указатель для выбора предоставленного буфера либо получения выделенного преобразованного шаблона. † |
| `arg5` | `@size_t` | Входная и выходная вместимость буфера и длина полученного преобразованного шаблона в кодовых единицах. † |
| `arg6` | `@pcre2_convert_context_32` | Контекст преобразования шаблонов с обработчиками памяти, правилами экранирования glob и разделителем пути. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_pattern_convert_32 ( PCRE2_SPTR32 , size_t , uint32_t , PCRE2_UCHAR32 * * , size_t * , pcre2_convert_context_32 * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_pattern_convert_32`](../text.lm2#L4033):**

```lm2
text\regex\pcre2\pcre2_pattern_convert_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**Реализация C:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4016) · [pcre2_convert.c:1117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4016)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_db93798dad2d1afa"></a>
## `pcre2_pattern_convert_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `PCRE2_SPTR8` | Шаблон регулярного выражения для компиляции или преобразования. † |
| `arg2` | `size_t` | Длина входного шаблона в кодовых единицах. † |
| `arg3` | `uint32_t` | Флаги настройки выбранной операции PCRE2. † |
| `arg4` | `@@PCRE2_UCHAR8` | Входной и выходной указатель для выбора предоставленного буфера либо получения выделенного преобразованного шаблона. † |
| `arg5` | `@size_t` | Входная и выходная вместимость буфера и длина полученного преобразованного шаблона в кодовых единицах. † |
| `arg6` | `@pcre2_convert_context_8` | Контекст преобразования шаблонов с обработчиками памяти, правилами экранирования glob и разделителем пути. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_pattern_convert_8 ( PCRE2_SPTR8 , size_t , uint32_t , PCRE2_UCHAR8 * * , size_t * , pcre2_convert_context_8 * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_pattern_convert_8`](../text.lm2#L4075):**

```lm2
text\regex\pcre2\pcre2_pattern_convert_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**Реализация C:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4058) · [pcre2_convert.c:1117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4058](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4058)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_4b1f487807b4b552"></a>
## `pcre2_pattern_info_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_16` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `uint32_t` | Выбор запрашиваемой настройки библиотеки либо свойства скомпилированного шаблона. † |
| `arg3` | `@` | Цель, тип содержимого которой должен соответствовать выбранному свойству. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_pattern_info_16 ( const pcre2_code_16 * , uint32_t , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_pattern_info_16`](../text.lm2#L4332):**

```lm2
text\regex\pcre2\pcre2_pattern_info_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4323) · [pcre2_pattern_info.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4323)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_70d1d05a90017579"></a>
## `pcre2_pattern_info_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_32` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `uint32_t` | Выбор запрашиваемой настройки библиотеки либо свойства скомпилированного шаблона. † |
| `arg3` | `@` | Цель, тип содержимого которой должен соответствовать выбранному свойству. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_pattern_info_32 ( const pcre2_code_32 * , uint32_t , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_pattern_info_32`](../text.lm2#L4487):**

```lm2
text\regex\pcre2\pcre2_pattern_info_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4478) · [pcre2_pattern_info.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4478](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4478)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_26d6952b33da226d"></a>
## `pcre2_pattern_info_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_8` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `uint32_t` | Выбор запрашиваемой настройки библиотеки либо свойства скомпилированного шаблона. † |
| `arg3` | `@` | Цель, тип содержимого которой должен соответствовать выбранному свойству. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_pattern_info_8 ( const pcre2_code_8 * , uint32_t , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_pattern_info_8`](../text.lm2#L4642):**

```lm2
text\regex\pcre2\pcre2_pattern_info_8(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4633) · [pcre2_pattern_info.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4633)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_de314a25f8f512ed"></a>
## `pcre2_regcomp`

function. Фактический код находится в function с именами pcre2_xxx для уникальности. Имена POSIX предоставляются в виде макросов для совместимости API с function регулярных выражений POSIX. Это сделано для того, чтобы гарантировать, что они всегда связаны с библиотекой PCRE2, а не случайно откуда-то еще (regex_t в других местах отличается по размеру).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@regex_t` | Указывает на структуру для сохранения скомпилированного выражения. |
| `arg2` | `const: @char` | шаблон для компиляции |
| `arg3` | `int` | Флаги компиляции. |

**Тип результата LMX:** `int_PCRE2_CALL_CONVENTION`.

```c
PCRE2POSIX_EXP_DECL int PCRE2_CALL_CONVENTION pcre2_regcomp ( regex_t * , const char * , int )
```

**Результат:** 0 в случае успеха различные ненулевые коды в случае неудачи

**Форма вызова [`pcre2_regcomp`](../text.lm2#L5875):**

```lm2
text\regex\pcre2\pcre2_regcomp(input_arg1 input_arg2 input_arg3)
```

<details>
<summary>Подробности из документации библиотеки</summary>

argument:
preg указывает на structure для записи шаблона скомпилированного выражения шаблон для компиляции flag компиляции cflags

</details>

**Реализация C:** [pcre2posix.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-278)

Источник: [pcre2posix.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-267) · [pcre2posix.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=ru#line-153) · [Адаптер LMX: text.lm2:5862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5862) · [pcre2posix.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=ru#line-159) · [Адаптер LMX: text.lm2:5862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5862) · [pcre2posix.c:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-269) · [pcre2posix.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-270) · [pcre2posix.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-271)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_a9a9caa5d244430e"></a>
## `pcre2_regerror`

********************************************** Перевести error code в string * ***********************************************

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `int` | Код ошибки регулярного выражения POSIX для форматирования в текст. † |
| `arg2` | `const: @regex_t` | Объект регулярного выражения POSIX со скомпилированным шаблоном и сведениями об ошибке. † |
| `arg3` | `@char` | Буфер для сообщения об ошибке с завершающим нулём. † |
| `arg4` | `size_t` | Длина или размер данных, на которые ссылается `errbuf`. † |

**Тип результата LMX:** `size_t_PCRE2_CALL_CONVENTION`.

```c
PCRE2POSIX_EXP_DECL size_t PCRE2_CALL_CONVENTION pcre2_regerror ( int , const regex_t * , char * , size_t )
```

**Нативный результат:** `size_t PCRE2_CALL_CONVENTION`.

**Форма вызова [`pcre2_regerror`](../text.lm2#L4135):**

```lm2
text\regex\pcre2\pcre2_regerror(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2posix.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-199)

Источник: [pcre2posix.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-194) · [pcre2posix.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=ru#line-162) · [Адаптер LMX: text.lm2:4122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4122) · [pcre2posix.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-199)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_851a4064028b0379"></a>
## `pcre2_regexec`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @regex_t` | Объект регулярного выражения POSIX со скомпилированным шаблоном и сведениями об ошибке. † |
| `arg2` | `const: @char` | Символьные данные, обрабатываемые текстовой операцией. † |
| `arg3` | `size_t` | Число записей диапазонов совпадения, доступных в pmatch. † |
| `arg4` | `@regmatch_t` | Выходной массив смещений текста для полного совпадения и захваченных подвыражений. † |
| `arg5` | `int` | Флаги выполнения POSIX, управляющие границами и поведением поиска. † |

**Тип результата LMX:** `int_PCRE2_CALL_CONVENTION`.

```c
PCRE2POSIX_EXP_DECL int PCRE2_CALL_CONVENTION pcre2_regexec ( const regex_t * , const char * , size_t , regmatch_t * , int )
```

**Нативный результат:** `int PCRE2_CALL_CONVENTION`.

**Форма вызова [`pcre2_regexec`](../text.lm2#L4660):**

```lm2
text\regex\pcre2\pcre2_regexec(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**Реализация C:** [pcre2posix.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-355)

Источник: [pcre2posix.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=ru#line-160) · [Адаптер LMX: text.lm2:4647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4647) · [pcre2posix.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-355)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_3243759cbdf7a8ec"></a>
## `pcre2_regfree`

********************************************** Свободное хранилище, хранимое с помощью регулярного выражения * ***********************************************

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@regex_t` | Объект регулярного выражения POSIX со скомпилированным шаблоном и сведениями об ошибке. † |

**Тип результата LMX:** `void_PCRE2_CALL_CONVENTION`.

```c
PCRE2POSIX_EXP_DECL void PCRE2_CALL_CONVENTION pcre2_regfree ( regex_t * )
```

**Нативный результат:** `void PCRE2_CALL_CONVENTION`.

**Форма вызова [`pcre2_regfree`](../text.lm2#L6664):**

```lm2
text\regex\pcre2\pcre2_regfree(input_arg1)
```

**Реализация C:** [pcre2posix.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-255)

Источник: [pcre2posix.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-250) · [pcre2posix.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=ru#line-163) · [Адаптер LMX: text.lm2:6657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6657) · [pcre2posix.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-255)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_291c7f85e888e7d4"></a>
## `pcre2_serialize_decode_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@@pcre2_code_16` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `int32_t` | Число объектов скомпилированных шаблонов для восстановления либо сериализации. † |
| `arg3` | `const: @uint8_t` | Сериализованные данные шаблонов PCRE2 для декодирования либо просмотра. † |
| `arg4` | `@pcre2_general_context_16` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t pcre2_serialize_decode_16 ( pcre2_code_16 * * , int32_t , const uint8_t * , pcre2_general_context_16 * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`pcre2_serialize_decode_16`](../text.lm2#L5825):**

```lm2
text\regex\pcre2\pcre2_serialize_decode_16(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5814) · [pcre2_serialize.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5814](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5814)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_07a8ced2dcb54985"></a>
## `pcre2_serialize_decode_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@@pcre2_code_32` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `int32_t` | Число объектов скомпилированных шаблонов для восстановления либо сериализации. † |
| `arg3` | `const: @uint8_t` | Сериализованные данные шаблонов PCRE2 для декодирования либо просмотра. † |
| `arg4` | `@pcre2_general_context_32` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t pcre2_serialize_decode_32 ( pcre2_code_32 * * , int32_t , const uint8_t * , pcre2_general_context_32 * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`pcre2_serialize_decode_32`](../text.lm2#L5841):**

```lm2
text\regex\pcre2\pcre2_serialize_decode_32(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5830) · [pcre2_serialize.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5830)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_a294758c446da8b6"></a>
## `pcre2_serialize_decode_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@@pcre2_code_8` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `int32_t` | Число объектов скомпилированных шаблонов для восстановления либо сериализации. † |
| `arg3` | `const: @uint8_t` | Сериализованные данные шаблонов PCRE2 для декодирования либо просмотра. † |
| `arg4` | `@pcre2_general_context_8` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t pcre2_serialize_decode_8 ( pcre2_code_8 * * , int32_t , const uint8_t * , pcre2_general_context_8 * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`pcre2_serialize_decode_8`](../text.lm2#L5857):**

```lm2
text\regex\pcre2\pcre2_serialize_decode_8(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5846) · [pcre2_serialize.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5846)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_b523b38bdc60c7ce"></a>
## `pcre2_serialize_encode_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @@pcre2_code_16` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `int32_t` | Число объектов скомпилированных шаблонов для восстановления либо сериализации. † |
| `arg3` | `@@uint8_t` | Принимает выделенный байтовый буфер сериализованных шаблонов. † |
| `arg4` | `@size_t` | Принимает длину сериализованного буфера в байтах. † |
| `arg5` | `@pcre2_general_context_16` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t pcre2_serialize_encode_16 ( const pcre2_code_16 * * , int32_t , uint8_t * * , size_t * , pcre2_general_context_16 * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`pcre2_serialize_encode_16`](../text.lm2#L5773):**

```lm2
text\regex\pcre2\pcre2_serialize_encode_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**Реализация C:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5760) · [pcre2_serialize.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5760)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_9db43266f8f56392"></a>
## `pcre2_serialize_encode_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @@pcre2_code_32` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `int32_t` | Число объектов скомпилированных шаблонов для восстановления либо сериализации. † |
| `arg3` | `@@uint8_t` | Принимает выделенный байтовый буфер сериализованных шаблонов. † |
| `arg4` | `@size_t` | Принимает длину сериализованного буфера в байтах. † |
| `arg5` | `@pcre2_general_context_32` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t pcre2_serialize_encode_32 ( const pcre2_code_32 * * , int32_t , uint8_t * * , size_t * , pcre2_general_context_32 * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`pcre2_serialize_encode_32`](../text.lm2#L5791):**

```lm2
text\regex\pcre2\pcre2_serialize_encode_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**Реализация C:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5778) · [pcre2_serialize.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5778)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_fa7af196a68e328e"></a>
## `pcre2_serialize_encode_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @@pcre2_code_8` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `int32_t` | Число объектов скомпилированных шаблонов для восстановления либо сериализации. † |
| `arg3` | `@@uint8_t` | Принимает выделенный байтовый буфер сериализованных шаблонов. † |
| `arg4` | `@size_t` | Принимает длину сериализованного буфера в байтах. † |
| `arg5` | `@pcre2_general_context_8` | Контекст выделения памяти PCRE2 для объектов шаблонов и сопоставления. † |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t pcre2_serialize_encode_8 ( const pcre2_code_8 * * , int32_t , uint8_t * * , size_t * , pcre2_general_context_8 * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`pcre2_serialize_encode_8`](../text.lm2#L5809):**

```lm2
text\regex\pcre2\pcre2_serialize_encode_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**Реализация C:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5796) · [pcre2_serialize.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5796)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_54f0993615cc77d7"></a>
## `pcre2_serialize_free_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@uint8_t` | Буфер сериализованных шаблонов, выделенный PCRE2, для освобождения. † |

```c
extern void pcre2_serialize_free_16 ( uint8_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_serialize_free_16`](../text.lm2#L6673):**

```lm2
text\regex\pcre2\pcre2_serialize_free_16(input_arg1)
```

**Реализация C:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6669) · [pcre2_serialize.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6669)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_cd6722dc66e2c4c6"></a>
## `pcre2_serialize_free_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@uint8_t` | Буфер сериализованных шаблонов, выделенный PCRE2, для освобождения. † |

```c
extern void pcre2_serialize_free_32 ( uint8_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_serialize_free_32`](../text.lm2#L6678):**

```lm2
text\regex\pcre2\pcre2_serialize_free_32(input_arg1)
```

**Реализация C:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6669) · [pcre2_serialize.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6669)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_bd08d594f3e2c9dc"></a>
## `pcre2_serialize_free_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@uint8_t` | Буфер сериализованных шаблонов, выделенный PCRE2, для освобождения. † |

```c
extern void pcre2_serialize_free_8 ( uint8_t * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_serialize_free_8`](../text.lm2#L6683):**

```lm2
text\regex\pcre2\pcre2_serialize_free_8(input_arg1)
```

**Реализация C:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6669) · [pcre2_serialize.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6669)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_4abaa1f556bf9e84"></a>
## `pcre2_serialize_get_number_of_codes_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @uint8_t` | Сериализованные данные шаблонов PCRE2 для декодирования либо просмотра. † |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t pcre2_serialize_get_number_of_codes_16 ( const uint8_t * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`pcre2_serialize_get_number_of_codes_16`](../text.lm2#L3939):**

```lm2
text\regex\pcre2\pcre2_serialize_get_number_of_codes_16(input_arg1)
```

**Реализация C:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:3934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3934) · [pcre2_serialize.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:3934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3934)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_55124a7b663ef95b"></a>
## `pcre2_serialize_get_number_of_codes_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @uint8_t` | Сериализованные данные шаблонов PCRE2 для декодирования либо просмотра. † |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t pcre2_serialize_get_number_of_codes_32 ( const uint8_t * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`pcre2_serialize_get_number_of_codes_32`](../text.lm2#L3944):**

```lm2
text\regex\pcre2\pcre2_serialize_get_number_of_codes_32(input_arg1)
```

**Реализация C:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:3934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3934) · [pcre2_serialize.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:3934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3934)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_5be393a8d5a237f2"></a>
## `pcre2_serialize_get_number_of_codes_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @uint8_t` | Сериализованные данные шаблонов PCRE2 для декодирования либо просмотра. † |

**Тип результата LMX:** `int32_t`.

```c
extern int32_t pcre2_serialize_get_number_of_codes_8 ( const uint8_t * )
```

**Нативный результат:** `int32_t`.

**Форма вызова [`pcre2_serialize_get_number_of_codes_8`](../text.lm2#L3949):**

```lm2
text\regex\pcre2\pcre2_serialize_get_number_of_codes_8(input_arg1)
```

<a id="worked-capi_5be393a8d5a237f2"></a>
**Пример на LMX · `pcre2_serialize_get_number_of_codes_8`**

Сравним результат `pcre2_serialize_get_number_of_codes_8` с порогом 16, включая саму границу.

```lm2
measured :int32_t text\regex\pcre2\pcre2_serialize_get_number_of_codes_8(inputUint8TPtr1)
atLeast16 :int (measured >= 16)
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:3934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3934) · [pcre2_serialize.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:3934](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3934)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_2c1f087327bb17f4"></a>
## `pcre2_set_bsr_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `uint32_t` | Соглашение перевода строки для обратной косой черты с R: переводы строк Unicode либо ограниченный набор CR/LF. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_bsr_16 ( pcre2_compile_context_16 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_bsr_16`](../text.lm2#L4752):**

```lm2
text\regex\pcre2\pcre2_set_bsr_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:334 (pcre2_set_bsr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4745) · [pcre2_context.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4745)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_1b376dcf3d3c24f7"></a>
## `pcre2_set_bsr_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `uint32_t` | Соглашение перевода строки для обратной косой черты с R: переводы строк Unicode либо ограниченный набор CR/LF. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_bsr_32 ( pcre2_compile_context_32 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_bsr_32`](../text.lm2#L4838):**

```lm2
text\regex\pcre2\pcre2_set_bsr_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:334 (pcre2_set_bsr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4831) · [pcre2_context.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4831)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_51177eb04fdc1adc"></a>
## `pcre2_set_bsr_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `uint32_t` | Соглашение перевода строки для обратной косой черты с R: переводы строк Unicode либо ограниченный набор CR/LF. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_bsr_8 ( pcre2_compile_context_8 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_bsr_8`](../text.lm2#L4924):**

```lm2
text\regex\pcre2\pcre2_set_bsr_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:334 (pcre2_set_bsr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4917) · [pcre2_context.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4917)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_02ba9a766bdc55ed"></a>
## `pcre2_set_callout_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `pcre2_set_callout_16_arg2_callback` | Обработчик приложения для выбранной операции с регулярным выражением. † |
| `arg3` | `@` | Контекст приложения, связанный с соответствующим обработчиком PCRE2. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_callout_16 ( pcre2_match_context_16 * , int ( * ) ( pcre2_callout_block_16 * , void * ) , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_callout_16`](../text.lm2#L5075):**

```lm2
text\regex\pcre2\pcre2_set_callout_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:447 (pcre2_set_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5065) · [pcre2_context.c:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5065)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_10f623aee4743407"></a>
## `pcre2_set_callout_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `pcre2_set_callout_32_arg2_callback` | Обработчик приложения для выбранной операции с регулярным выражением. † |
| `arg3` | `@` | Контекст приложения, связанный с соответствующим обработчиком PCRE2. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_callout_32 ( pcre2_match_context_32 * , int ( * ) ( pcre2_callout_block_32 * , void * ) , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_callout_32`](../text.lm2#L5191):**

```lm2
text\regex\pcre2\pcre2_set_callout_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:447 (pcre2_set_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5181) · [pcre2_context.c:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5181)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_5db9064efa15c4e3"></a>
## `pcre2_set_callout_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `pcre2_set_callout_8_arg2_callback` | Обработчик приложения для выбранной операции с регулярным выражением. † |
| `arg3` | `@` | Контекст приложения, связанный с соответствующим обработчиком PCRE2. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_callout_8 ( pcre2_match_context_8 * , int ( * ) ( pcre2_callout_block_8 * , void * ) , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_callout_8`](../text.lm2#L5307):**

```lm2
text\regex\pcre2\pcre2_set_callout_8(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:447 (pcre2_set_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5297) · [pcre2_context.c:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5297](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5297)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_2ce744dd1339bb18"></a>
## `pcre2_set_character_tables_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `const: @uint8_t` | Таблицы классов символов для компиляции или сопоставления PCRE2. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_character_tables_16 ( pcre2_compile_context_16 * , const uint8_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_character_tables_16`](../text.lm2#L4708):**

```lm2
text\regex\pcre2\pcre2_set_character_tables_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:326 (pcre2_set_character_tables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4701) · [pcre2_context.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4701](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4701)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_504a111d5c19073b"></a>
## `pcre2_set_character_tables_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `const: @uint8_t` | Таблицы классов символов для компиляции или сопоставления PCRE2. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_character_tables_32 ( pcre2_compile_context_32 * , const uint8_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_character_tables_32`](../text.lm2#L4794):**

```lm2
text\regex\pcre2\pcre2_set_character_tables_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:326 (pcre2_set_character_tables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4787) · [pcre2_context.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4787)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_b410c9463e5d7bb5"></a>
## `pcre2_set_character_tables_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `const: @uint8_t` | Таблицы классов символов для компиляции или сопоставления PCRE2. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_character_tables_8 ( pcre2_compile_context_8 * , const uint8_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_character_tables_8`](../text.lm2#L4880):**

```lm2
text\regex\pcre2\pcre2_set_character_tables_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:326 (pcre2_set_character_tables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4873) · [pcre2_context.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4873)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_8cf90c6e6a68c0d6"></a>
## `pcre2_set_compile_extra_options_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `uint32_t` | Флаги настройки выбранной операции PCRE2. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_compile_extra_options_16 ( pcre2_compile_context_16 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_compile_extra_options_16`](../text.lm2#L4758):**

```lm2
text\regex\pcre2\pcre2_set_compile_extra_options_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4745) · [pcre2_context.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4745)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_b96156a6938dd580"></a>
## `pcre2_set_compile_extra_options_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `uint32_t` | Флаги настройки выбранной операции PCRE2. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_compile_extra_options_32 ( pcre2_compile_context_32 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_compile_extra_options_32`](../text.lm2#L4844):**

```lm2
text\regex\pcre2\pcre2_set_compile_extra_options_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4831) · [pcre2_context.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4831)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_5db72d22ae77a968"></a>
## `pcre2_set_compile_extra_options_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `uint32_t` | Флаги настройки выбранной операции PCRE2. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_compile_extra_options_8 ( pcre2_compile_context_8 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_compile_extra_options_8`](../text.lm2#L4930):**

```lm2
text\regex\pcre2\pcre2_set_compile_extra_options_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4917) · [pcre2_context.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4917)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_7c49024b02f75c18"></a>
## `pcre2_set_compile_recursion_guard_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `pcre2_set_compile_recursion_guard_16_arg2_callback` | Обработчик контроля рекурсии компиляции регулярного выражения. † |
| `arg3` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_compile_recursion_guard_16 ( pcre2_compile_context_16 * , int ( * ) ( uint32_t , void * ) , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_compile_recursion_guard_16`](../text.lm2#L4722):**

```lm2
text\regex\pcre2\pcre2_set_compile_recursion_guard_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4713) · [pcre2_context.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4713)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_00da55609757d16b"></a>
## `pcre2_set_compile_recursion_guard_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `pcre2_set_compile_recursion_guard_32_arg2_callback` | Обработчик контроля рекурсии компиляции регулярного выражения. † |
| `arg3` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_compile_recursion_guard_32 ( pcre2_compile_context_32 * , int ( * ) ( uint32_t , void * ) , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_compile_recursion_guard_32`](../text.lm2#L4808):**

```lm2
text\regex\pcre2\pcre2_set_compile_recursion_guard_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4799) · [pcre2_context.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4799](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4799)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_171ccba2d2d648fa"></a>
## `pcre2_set_compile_recursion_guard_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `pcre2_set_compile_recursion_guard_8_arg2_callback` | Обработчик контроля рекурсии компиляции регулярного выражения. † |
| `arg3` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_compile_recursion_guard_8 ( pcre2_compile_context_8 * , int ( * ) ( uint32_t , void * ) , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_compile_recursion_guard_8`](../text.lm2#L4894):**

```lm2
text\regex\pcre2\pcre2_set_compile_recursion_guard_8(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4885) · [pcre2_context.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4885](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4885)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_82f6e1d20a01ac7a"></a>
## `pcre2_set_depth_limit_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `uint32_t` | Ограничение глубины рекурсии или возвратов механизма сопоставления. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_depth_limit_16 ( pcre2_match_context_16 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_depth_limit_16`](../text.lm2#L5145):**

```lm2
text\regex\pcre2\pcre2_set_depth_limit_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5138) · [pcre2_context.c:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5138)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_c81c8ea31f2d5c30"></a>
## `pcre2_set_depth_limit_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `uint32_t` | Ограничение глубины рекурсии или возвратов механизма сопоставления. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_depth_limit_32 ( pcre2_match_context_32 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_depth_limit_32`](../text.lm2#L5261):**

```lm2
text\regex\pcre2\pcre2_set_depth_limit_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5254) · [pcre2_context.c:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5254)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_a36432fba8576e64"></a>
## `pcre2_set_depth_limit_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `uint32_t` | Ограничение глубины рекурсии или возвратов механизма сопоставления. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_depth_limit_8 ( pcre2_match_context_8 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_depth_limit_8`](../text.lm2#L5377):**

```lm2
text\regex\pcre2\pcre2_set_depth_limit_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5370) · [pcre2_context.c:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5370)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_e8bfcb648a150cda"></a>
## `pcre2_set_glob_escape_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_convert_context_16` | Контекст преобразования шаблонов с обработчиками памяти, правилами экранирования glob и разделителем пути. † |
| `arg2` | `uint32_t` | Символ экранирования метасимволов glob при преобразовании. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_glob_escape_16 ( pcre2_convert_context_16 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_glob_escape_16`](../text.lm2#L4967):**

```lm2
text\regex\pcre2\pcre2_set_glob_escape_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4959) · [pcre2_context.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4959)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_72d26c6c40b6ee52"></a>
## `pcre2_set_glob_escape_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_convert_context_32` | Контекст преобразования шаблонов с обработчиками памяти, правилами экранирования glob и разделителем пути. † |
| `arg2` | `uint32_t` | Символ экранирования метасимволов glob при преобразовании. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_glob_escape_32 ( pcre2_convert_context_32 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_glob_escape_32`](../text.lm2#L4987):**

```lm2
text\regex\pcre2\pcre2_set_glob_escape_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4979) · [pcre2_context.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4979)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_4e9c579ee234a994"></a>
## `pcre2_set_glob_escape_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_convert_context_8` | Контекст преобразования шаблонов с обработчиками памяти, правилами экранирования glob и разделителем пути. † |
| `arg2` | `uint32_t` | Символ экранирования метасимволов glob при преобразовании. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_glob_escape_8 ( pcre2_convert_context_8 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_glob_escape_8`](../text.lm2#L5007):**

```lm2
text\regex\pcre2\pcre2_set_glob_escape_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4999) · [pcre2_context.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4999)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_33a6f348bdcac3c0"></a>
## `pcre2_set_glob_separator_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_convert_context_16` | Контекст преобразования шаблонов с обработчиками памяти, правилами экранирования glob и разделителем пути. † |
| `arg2` | `uint32_t` | Символ разделителя пути, распознаваемый при преобразовании glob. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_glob_separator_16 ( pcre2_convert_context_16 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_glob_separator_16`](../text.lm2#L4974):**

```lm2
text\regex\pcre2\pcre2_set_glob_separator_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4959) · [pcre2_context.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4959)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_6be380eb3494045b"></a>
## `pcre2_set_glob_separator_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_convert_context_32` | Контекст преобразования шаблонов с обработчиками памяти, правилами экранирования glob и разделителем пути. † |
| `arg2` | `uint32_t` | Символ разделителя пути, распознаваемый при преобразовании glob. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_glob_separator_32 ( pcre2_convert_context_32 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_glob_separator_32`](../text.lm2#L4994):**

```lm2
text\regex\pcre2\pcre2_set_glob_separator_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4979) · [pcre2_context.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4979)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_1ffeba5c212f82b8"></a>
## `pcre2_set_glob_separator_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_convert_context_8` | Контекст преобразования шаблонов с обработчиками памяти, правилами экранирования glob и разделителем пути. † |
| `arg2` | `uint32_t` | Символ разделителя пути, распознаваемый при преобразовании glob. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_glob_separator_8 ( pcre2_convert_context_8 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_glob_separator_8`](../text.lm2#L5014):**

```lm2
text\regex\pcre2\pcre2_set_glob_separator_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4999) · [pcre2_context.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4999](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4999)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_45c276d37e79eeb7"></a>
## `pcre2_set_heap_limit_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `uint32_t` | Ограничение динамической памяти механизма сопоставления. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_heap_limit_16 ( pcre2_match_context_16 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_heap_limit_16`](../text.lm2#L5151):**

```lm2
text\regex\pcre2\pcre2_set_heap_limit_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5138) · [pcre2_context.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5138)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_1ced021471262bf0"></a>
## `pcre2_set_heap_limit_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `uint32_t` | Ограничение динамической памяти механизма сопоставления. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_heap_limit_32 ( pcre2_match_context_32 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_heap_limit_32`](../text.lm2#L5267):**

```lm2
text\regex\pcre2\pcre2_set_heap_limit_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5254) · [pcre2_context.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5254)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_569b3ecf5fe62978"></a>
## `pcre2_set_heap_limit_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `uint32_t` | Ограничение динамической памяти механизма сопоставления. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_heap_limit_8 ( pcre2_match_context_8 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_heap_limit_8`](../text.lm2#L5383):**

```lm2
text\regex\pcre2\pcre2_set_heap_limit_8(input_arg1 input_arg2)
```

<a id="worked-capi_569b3ecf5fe62978"></a>
**Пример на LMX · `pcre2_set_heap_limit_8`**

Сверим ответ `pcre2_set_heap_limit_8` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := text\regex\pcre2\pcre2_set_heap_limit_8(inputPcre2MatchContext81 inputUint32T2)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5370) · [pcre2_context.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5370)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_14792b80377258ca"></a>
## `pcre2_set_match_limit_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `uint32_t` | Ограничение объёма работы сопоставления регулярного выражения. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_match_limit_16 ( pcre2_match_context_16 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_match_limit_16`](../text.lm2#L5157):**

```lm2
text\regex\pcre2\pcre2_set_match_limit_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:484 (pcre2_set_match_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5138) · [pcre2_context.c:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5138)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_794add0796a1f9f4"></a>
## `pcre2_set_match_limit_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `uint32_t` | Ограничение объёма работы сопоставления регулярного выражения. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_match_limit_32 ( pcre2_match_context_32 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_match_limit_32`](../text.lm2#L5273):**

```lm2
text\regex\pcre2\pcre2_set_match_limit_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:484 (pcre2_set_match_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5254) · [pcre2_context.c:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5254)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_dafba33fdb91c090"></a>
## `pcre2_set_match_limit_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `uint32_t` | Ограничение объёма работы сопоставления регулярного выражения. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_match_limit_8 ( pcre2_match_context_8 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_match_limit_8`](../text.lm2#L5389):**

```lm2
text\regex\pcre2\pcre2_set_match_limit_8(input_arg1 input_arg2)
```

<a id="worked-capi_dafba33fdb91c090"></a>
**Пример на LMX · `pcre2_set_match_limit_8`**

Сверим ответ `pcre2_set_match_limit_8` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := text\regex\pcre2\pcre2_set_match_limit_8(inputPcre2MatchContext81 inputUint32T2)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [pcre2_context.c:484 (pcre2_set_match_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5370) · [pcre2_context.c:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5370)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_46396bbee494de13"></a>
## `pcre2_set_max_pattern_compiled_length_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `size_t` | Максимальный разрешённый размер выделения скомпилированного шаблона в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_max_pattern_compiled_length_16 ( pcre2_compile_context_16 * , size_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_max_pattern_compiled_length_16`](../text.lm2#L4734):**

```lm2
text\regex\pcre2\pcre2_set_max_pattern_compiled_length_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4727) · [pcre2_context.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4727)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_c07865cc50c58035"></a>
## `pcre2_set_max_pattern_compiled_length_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `size_t` | Максимальный разрешённый размер выделения скомпилированного шаблона в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_max_pattern_compiled_length_32 ( pcre2_compile_context_32 * , size_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_max_pattern_compiled_length_32`](../text.lm2#L4820):**

```lm2
text\regex\pcre2\pcre2_set_max_pattern_compiled_length_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4813) · [pcre2_context.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4813)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_fa16763d5afd7f24"></a>
## `pcre2_set_max_pattern_compiled_length_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `size_t` | Максимальный разрешённый размер выделения скомпилированного шаблона в байтах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_max_pattern_compiled_length_8 ( pcre2_compile_context_8 * , size_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_max_pattern_compiled_length_8`](../text.lm2#L4906):**

```lm2
text\regex\pcre2\pcre2_set_max_pattern_compiled_length_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4899) · [pcre2_context.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4899)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_a2a88fc9cc3fd632"></a>
## `pcre2_set_max_pattern_length_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `size_t` | Максимальная разрешённая длина входного шаблона в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_max_pattern_length_16 ( pcre2_compile_context_16 * , size_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_max_pattern_length_16`](../text.lm2#L4740):**

```lm2
text\regex\pcre2\pcre2_set_max_pattern_length_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4727) · [pcre2_context.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4727](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4727)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_39f4b92ab13ecde5"></a>
## `pcre2_set_max_pattern_length_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `size_t` | Максимальная разрешённая длина входного шаблона в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_max_pattern_length_32 ( pcre2_compile_context_32 * , size_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_max_pattern_length_32`](../text.lm2#L4826):**

```lm2
text\regex\pcre2\pcre2_set_max_pattern_length_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4813) · [pcre2_context.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4813)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_fe4106436edcfb85"></a>
## `pcre2_set_max_pattern_length_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `size_t` | Максимальная разрешённая длина входного шаблона в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_max_pattern_length_8 ( pcre2_compile_context_8 * , size_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_max_pattern_length_8`](../text.lm2#L4912):**

```lm2
text\regex\pcre2\pcre2_set_max_pattern_length_8(input_arg1 input_arg2)
```

<a id="worked-capi_fe4106436edcfb85"></a>
**Пример на LMX · `pcre2_set_max_pattern_length_8`**

Сверим ответ `pcre2_set_max_pattern_length_8` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := text\regex\pcre2\pcre2_set_max_pattern_length_8(inputPcre2CompileContext81 inputSizeT2)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4899) · [pcre2_context.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4899](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4899)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_b8d24bdae54aa26a"></a>
## `pcre2_set_max_varlookbehind_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `uint32_t` | Максимальная длина в символах для проверок назад переменной длины. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_max_varlookbehind_16 ( pcre2_compile_context_16 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_max_varlookbehind_16`](../text.lm2#L4764):**

```lm2
text\regex\pcre2\pcre2_set_max_varlookbehind_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4745) · [pcre2_context.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4745)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_2d33ce8589818c03"></a>
## `pcre2_set_max_varlookbehind_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `uint32_t` | Максимальная длина в символах для проверок назад переменной длины. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_max_varlookbehind_32 ( pcre2_compile_context_32 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_max_varlookbehind_32`](../text.lm2#L4850):**

```lm2
text\regex\pcre2\pcre2_set_max_varlookbehind_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4831) · [pcre2_context.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4831)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_a15eda41dfadbae7"></a>
## `pcre2_set_max_varlookbehind_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `uint32_t` | Максимальная длина в символах для проверок назад переменной длины. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_max_varlookbehind_8 ( pcre2_compile_context_8 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_max_varlookbehind_8`](../text.lm2#L4936):**

```lm2
text\regex\pcre2\pcre2_set_max_varlookbehind_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4917) · [pcre2_context.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4917)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_d469bf36becdb391"></a>
## `pcre2_set_newline_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `uint32_t` | Соглашение перевода строки, используемое при компиляции шаблона. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_newline_16 ( pcre2_compile_context_16 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_newline_16`](../text.lm2#L4770):**

```lm2
text\regex\pcre2\pcre2_set_newline_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:363 (pcre2_set_newline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4745) · [pcre2_context.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4745)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_b76480aab98a0de0"></a>
## `pcre2_set_newline_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `uint32_t` | Соглашение перевода строки, используемое при компиляции шаблона. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_newline_32 ( pcre2_compile_context_32 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_newline_32`](../text.lm2#L4856):**

```lm2
text\regex\pcre2\pcre2_set_newline_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:363 (pcre2_set_newline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4831) · [pcre2_context.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4831)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_a6eaa0025eff2ac4"></a>
## `pcre2_set_newline_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `uint32_t` | Соглашение перевода строки, используемое при компиляции шаблона. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_newline_8 ( pcre2_compile_context_8 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_newline_8`](../text.lm2#L4942):**

```lm2
text\regex\pcre2\pcre2_set_newline_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:363 (pcre2_set_newline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4917) · [pcre2_context.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4917)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_6dfa940c6957720b"></a>
## `pcre2_set_offset_limit_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `size_t` | Максимальное смещение текста, с которого может начаться непривязанное совпадение. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_offset_limit_16 ( pcre2_match_context_16 * , size_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_offset_limit_16`](../text.lm2#L5133):**

```lm2
text\regex\pcre2\pcre2_set_offset_limit_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5126) · [pcre2_context.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5126)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_6072c4c59da81e91"></a>
## `pcre2_set_offset_limit_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `size_t` | Максимальное смещение текста, с которого может начаться непривязанное совпадение. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_offset_limit_32 ( pcre2_match_context_32 * , size_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_offset_limit_32`](../text.lm2#L5249):**

```lm2
text\regex\pcre2\pcre2_set_offset_limit_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5242) · [pcre2_context.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5242)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_5125e77efdfaabbe"></a>
## `pcre2_set_offset_limit_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `size_t` | Максимальное смещение текста, с которого может начаться непривязанное совпадение. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_offset_limit_8 ( pcre2_match_context_8 * , size_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_offset_limit_8`](../text.lm2#L5365):**

```lm2
text\regex\pcre2\pcre2_set_offset_limit_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5358) · [pcre2_context.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5358](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5358)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_5c1425a8eee330c2"></a>
## `pcre2_set_optimize_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `uint32_t` | Директива оптимизации, включающая либо выключающая выбранную оптимизацию компиляции. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_optimize_16 ( pcre2_compile_context_16 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_optimize_16`](../text.lm2#L4776):**

```lm2
text\regex\pcre2\pcre2_set_optimize_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:412 (pcre2_set_optimize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4745) · [pcre2_context.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4745)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_ee2e2b1a5350d0a9"></a>
## `pcre2_set_optimize_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `uint32_t` | Директива оптимизации, включающая либо выключающая выбранную оптимизацию компиляции. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_optimize_32 ( pcre2_compile_context_32 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_optimize_32`](../text.lm2#L4862):**

```lm2
text\regex\pcre2\pcre2_set_optimize_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:412 (pcre2_set_optimize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4831) · [pcre2_context.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4831)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_b9774b62f24ac7ec"></a>
## `pcre2_set_optimize_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `uint32_t` | Директива оптимизации, включающая либо выключающая выбранную оптимизацию компиляции. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_optimize_8 ( pcre2_compile_context_8 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_optimize_8`](../text.lm2#L4948):**

```lm2
text\regex\pcre2\pcre2_set_optimize_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:412 (pcre2_set_optimize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4917) · [pcre2_context.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4917)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_a3170051d96fe7dd"></a>
## `pcre2_set_parens_nest_limit_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_16` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `uint32_t` | Ограничение глубины вложенности скобок шаблона. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_parens_nest_limit_16 ( pcre2_compile_context_16 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_parens_nest_limit_16`](../text.lm2#L4782):**

```lm2
text\regex\pcre2\pcre2_set_parens_nest_limit_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4745) · [pcre2_context.c:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4745)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_4e5f79af61dc4905"></a>
## `pcre2_set_parens_nest_limit_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_32` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `uint32_t` | Ограничение глубины вложенности скобок шаблона. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_parens_nest_limit_32 ( pcre2_compile_context_32 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_parens_nest_limit_32`](../text.lm2#L4868):**

```lm2
text\regex\pcre2\pcre2_set_parens_nest_limit_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4831) · [pcre2_context.c:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4831)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_5cebbb5a17e0bdd2"></a>
## `pcre2_set_parens_nest_limit_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_compile_context_8` | Настройки компиляции шаблона регулярного выражения. † |
| `arg2` | `uint32_t` | Ограничение глубины вложенности скобок шаблона. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_parens_nest_limit_8 ( pcre2_compile_context_8 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_parens_nest_limit_8`](../text.lm2#L4954):**

```lm2
text\regex\pcre2\pcre2_set_parens_nest_limit_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4917) · [pcre2_context.c:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4917](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4917)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_abe4afda64af5b17"></a>
## `pcre2_set_recursion_limit_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `uint32_t` | Предел глубины поиска, задаваемый через прежний интерфейс ограничения рекурсии. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_recursion_limit_16 ( pcre2_match_context_16 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_recursion_limit_16`](../text.lm2#L5163):**

```lm2
text\regex\pcre2\pcre2_set_recursion_limit_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5138) · [pcre2_context.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5138)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_1356946083cc0d04"></a>
## `pcre2_set_recursion_limit_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `uint32_t` | Предел глубины поиска, задаваемый через прежний интерфейс ограничения рекурсии. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_recursion_limit_32 ( pcre2_match_context_32 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_recursion_limit_32`](../text.lm2#L5279):**

```lm2
text\regex\pcre2\pcre2_set_recursion_limit_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5254) · [pcre2_context.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5254)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_da82d771a2606a25"></a>
## `pcre2_set_recursion_limit_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `uint32_t` | Предел глубины поиска, задаваемый через прежний интерфейс ограничения рекурсии. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_recursion_limit_8 ( pcre2_match_context_8 * , uint32_t )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_recursion_limit_8`](../text.lm2#L5395):**

```lm2
text\regex\pcre2\pcre2_set_recursion_limit_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5370) · [pcre2_context.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5370)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_168593367d986178"></a>
## `pcre2_set_recursion_memory_management_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `pcre2_set_recursion_memory_management_16_arg2_callback` | Пользовательский обработчик выделения памяти объектов PCRE2. † |
| `arg3` | `pcre2_set_recursion_memory_management_16_arg3_callback` | Пользовательский обработчик освобождения памяти объектов PCRE2. † |
| `arg4` | `@` | Контекст приложения, связанный с соответствующим обработчиком PCRE2. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_recursion_memory_management_16 ( pcre2_match_context_16 * , void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_recursion_memory_management_16`](../text.lm2#L5091):**

```lm2
text\regex\pcre2\pcre2_set_recursion_memory_management_16(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5080) · [pcre2_context.c:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5080)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_a0809e546af8625a"></a>
## `pcre2_set_recursion_memory_management_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `pcre2_set_recursion_memory_management_32_arg2_callback` | Пользовательский обработчик выделения памяти объектов PCRE2. † |
| `arg3` | `pcre2_set_recursion_memory_management_32_arg3_callback` | Пользовательский обработчик освобождения памяти объектов PCRE2. † |
| `arg4` | `@` | Контекст приложения, связанный с соответствующим обработчиком PCRE2. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_recursion_memory_management_32 ( pcre2_match_context_32 * , void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_recursion_memory_management_32`](../text.lm2#L5207):**

```lm2
text\regex\pcre2\pcre2_set_recursion_memory_management_32(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5196) · [pcre2_context.c:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5196)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_554cb32a7f1ecb2d"></a>
## `pcre2_set_recursion_memory_management_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `pcre2_set_recursion_memory_management_8_arg2_callback` | Пользовательский обработчик выделения памяти объектов PCRE2. † |
| `arg3` | `pcre2_set_recursion_memory_management_8_arg3_callback` | Пользовательский обработчик освобождения памяти объектов PCRE2. † |
| `arg4` | `@` | Контекст приложения, связанный с соответствующим обработчиком PCRE2. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_recursion_memory_management_8 ( pcre2_match_context_8 * , void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_recursion_memory_management_8`](../text.lm2#L5323):**

```lm2
text\regex\pcre2\pcre2_set_recursion_memory_management_8(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5312) · [pcre2_context.c:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5312](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5312)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_6baf620022fe5e7e"></a>
## `pcre2_set_substitute_callout_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `pcre2_set_substitute_callout_16_arg2_callback` | Обработчик замены текста, найденного регулярным выражением. † |
| `arg3` | `@` | Контекст приложения, связанный с соответствующим обработчиком PCRE2. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_substitute_callout_16 ( pcre2_match_context_16 * , int ( * ) ( pcre2_substitute_callout_block_16 * , void * ) , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_substitute_callout_16`](../text.lm2#L5106):**

```lm2
text\regex\pcre2\pcre2_set_substitute_callout_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5096) · [pcre2_context.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5096)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_281d863ab01039d5"></a>
## `pcre2_set_substitute_callout_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `pcre2_set_substitute_callout_32_arg2_callback` | Обработчик замены текста, найденного регулярным выражением. † |
| `arg3` | `@` | Контекст приложения, связанный с соответствующим обработчиком PCRE2. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_substitute_callout_32 ( pcre2_match_context_32 * , int ( * ) ( pcre2_substitute_callout_block_32 * , void * ) , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_substitute_callout_32`](../text.lm2#L5222):**

```lm2
text\regex\pcre2\pcre2_set_substitute_callout_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5212) · [pcre2_context.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5212)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_b56faff9bfddc8d7"></a>
## `pcre2_set_substitute_callout_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `pcre2_set_substitute_callout_8_arg2_callback` | Обработчик замены текста, найденного регулярным выражением. † |
| `arg3` | `@` | Контекст приложения, связанный с соответствующим обработчиком PCRE2. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_substitute_callout_8 ( pcre2_match_context_8 * , int ( * ) ( pcre2_substitute_callout_block_8 * , void * ) , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_substitute_callout_8`](../text.lm2#L5338):**

```lm2
text\regex\pcre2\pcre2_set_substitute_callout_8(input_arg1 input_arg2 input_arg3)
```

<a id="worked-capi_b56faff9bfddc8d7"></a>
**Пример на LMX · `pcre2_set_substitute_callout_8`**

Сверим ответ `pcre2_set_substitute_callout_8` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := text\regex\pcre2\pcre2_set_substitute_callout_8(inputPcre2MatchContext81 inputPcre2SetSubstituteCallout8Arg2Callback2 arg3)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5328) · [pcre2_context.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5328)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_7dae3ef705b226dc"></a>
## `pcre2_set_substitute_case_callout_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_16` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `pcre2_set_substitute_case_callout_16_arg2_callback` | Обработчик преобразования регистра текста замены во время подстановки. † |
| `arg3` | `@` | Контекст приложения, передаваемый обработчику преобразования регистра при подстановке. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_substitute_case_callout_16 ( pcre2_match_context_16 * , size_t ( * ) ( PCRE2_SPTR16 , size_t , PCRE2_UCHAR16 * , size_t , int , void * ) , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_substitute_case_callout_16`](../text.lm2#L5121):**

```lm2
text\regex\pcre2\pcre2_set_substitute_case_callout_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5111) · [pcre2_context.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5111](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5111)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_80d25dc5aaa66d68"></a>
## `pcre2_set_substitute_case_callout_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_32` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `pcre2_set_substitute_case_callout_32_arg2_callback` | Обработчик преобразования регистра текста замены во время подстановки. † |
| `arg3` | `@` | Контекст приложения, передаваемый обработчику преобразования регистра при подстановке. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_substitute_case_callout_32 ( pcre2_match_context_32 * , size_t ( * ) ( PCRE2_SPTR32 , size_t , PCRE2_UCHAR32 * , size_t , int , void * ) , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_substitute_case_callout_32`](../text.lm2#L5237):**

```lm2
text\regex\pcre2\pcre2_set_substitute_case_callout_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5227) · [pcre2_context.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5227)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_8b6df1864a6ecf9f"></a>
## `pcre2_set_substitute_case_callout_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_context_8` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg2` | `pcre2_set_substitute_case_callout_8_arg2_callback` | Обработчик преобразования регистра текста замены во время подстановки. † |
| `arg3` | `@` | Контекст приложения, передаваемый обработчику преобразования регистра при подстановке. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_set_substitute_case_callout_8 ( pcre2_match_context_8 * , size_t ( * ) ( PCRE2_SPTR8 , size_t , PCRE2_UCHAR8 * , size_t , int , void * ) , void * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_set_substitute_case_callout_8`](../text.lm2#L5353):**

```lm2
text\regex\pcre2\pcre2_set_substitute_case_callout_8(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5343) · [pcre2_context.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5343)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_f92d64703d59b1df"></a>
## `pcre2_substitute_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_16` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `PCRE2_SPTR16` | Исходный исследуемый текст, в котором заменяются совпадения. † |
| `arg3` | `size_t` | Длина исследуемого текста в кодовых единицах либо PCRE2_ZERO_TERMINATED. † |
| `arg4` | `size_t` | Начальное смещение поиска совпадений в кодовых единицах исследуемого текста. † |
| `arg5` | `uint32_t` | Флаги поиска и подстановки, выбирающие глобальную замену и интерпретацию текста замены. † |
| `arg6` | `@pcre2_match_data_16` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg7` | `@pcre2_match_context_16` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg8` | `PCRE2_SPTR16` | Шаблон замены с буквальным текстом и поддерживаемыми ссылками на группы захвата. † |
| `arg9` | `size_t` | Длина шаблона замены в кодовых единицах либо PCRE2_ZERO_TERMINATED. † |
| `arg10` | `@PCRE2_UCHAR16` | Буфер для текста, полученного подстановкой. † |
| `arg11` | `@size_t` | Входная и выходная вместимость выходного буфера и длина результата в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substitute_16 ( const pcre2_code_16 * , PCRE2_SPTR16 , size_t , size_t , uint32_t , pcre2_match_data_16 * , pcre2_match_context_16 * , PCRE2_SPTR16 , size_t , PCRE2_UCHAR16 * , size_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substitute_16`](../text.lm2#L4259):**

```lm2
text\regex\pcre2\pcre2_substitute_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
```

**Реализация C:** [pcre2_substitute.c:743 (pcre2_substitute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4234) · [pcre2_substitute.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4234)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_f48d9a1799dfcbba"></a>
## `pcre2_substitute_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_32` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `PCRE2_SPTR32` | Исходный исследуемый текст, в котором заменяются совпадения. † |
| `arg3` | `size_t` | Длина исследуемого текста в кодовых единицах либо PCRE2_ZERO_TERMINATED. † |
| `arg4` | `size_t` | Начальное смещение поиска совпадений в кодовых единицах исследуемого текста. † |
| `arg5` | `uint32_t` | Флаги поиска и подстановки, выбирающие глобальную замену и интерпретацию текста замены. † |
| `arg6` | `@pcre2_match_data_32` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg7` | `@pcre2_match_context_32` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg8` | `PCRE2_SPTR32` | Шаблон замены с буквальным текстом и поддерживаемыми ссылками на группы захвата. † |
| `arg9` | `size_t` | Длина шаблона замены в кодовых единицах либо PCRE2_ZERO_TERMINATED. † |
| `arg10` | `@PCRE2_UCHAR32` | Буфер для текста, полученного подстановкой. † |
| `arg11` | `@size_t` | Входная и выходная вместимость выходного буфера и длина результата в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substitute_32 ( const pcre2_code_32 * , PCRE2_SPTR32 , size_t , size_t , uint32_t , pcre2_match_data_32 * , pcre2_match_context_32 * , PCRE2_SPTR32 , size_t , PCRE2_UCHAR32 * , size_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substitute_32`](../text.lm2#L4446):**

```lm2
text\regex\pcre2\pcre2_substitute_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
```

**Реализация C:** [pcre2_substitute.c:743 (pcre2_substitute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4421) · [pcre2_substitute.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4421](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4421)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_5d1f97bc7ea3ac38"></a>
## `pcre2_substitute_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_8` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `PCRE2_SPTR8` | Исходный исследуемый текст, в котором заменяются совпадения. † |
| `arg3` | `size_t` | Длина исследуемого текста в кодовых единицах либо PCRE2_ZERO_TERMINATED. † |
| `arg4` | `size_t` | Начальное смещение поиска совпадений в кодовых единицах исследуемого текста. † |
| `arg5` | `uint32_t` | Флаги поиска и подстановки, выбирающие глобальную замену и интерпретацию текста замены. † |
| `arg6` | `@pcre2_match_data_8` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg7` | `@pcre2_match_context_8` | Настройки, ограничения и обработчики сопоставления регулярного выражения. † |
| `arg8` | `PCRE2_SPTR8` | Шаблон замены с буквальным текстом и поддерживаемыми ссылками на группы захвата. † |
| `arg9` | `size_t` | Длина шаблона замены в кодовых единицах либо PCRE2_ZERO_TERMINATED. † |
| `arg10` | `@PCRE2_UCHAR8` | Буфер для текста, полученного подстановкой. † |
| `arg11` | `@size_t` | Входная и выходная вместимость выходного буфера и длина результата в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substitute_8 ( const pcre2_code_8 * , PCRE2_SPTR8 , size_t , size_t , uint32_t , pcre2_match_data_8 * , pcre2_match_context_8 * , PCRE2_SPTR8 , size_t , PCRE2_UCHAR8 * , size_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substitute_8`](../text.lm2#L4569):**

```lm2
text\regex\pcre2\pcre2_substitute_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
```

**Реализация C:** [pcre2_substitute.c:743 (pcre2_substitute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4544) · [pcre2_substitute.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4544](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4544)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_3807a4a261b55a6b"></a>
## `pcre2_substring_copy_byname_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `PCRE2_SPTR16` | Имя захваченной группы для поиска в шаблоне либо результате совпадения. † |
| `arg3` | `@PCRE2_UCHAR16` | Предоставленный вызывающим кодом буфер для захваченной подстроки и завершающего нуля. † |
| `arg4` | `@size_t` | Входная и выходная вместимость цели и длина скопированной подстроки в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_copy_byname_16 ( pcre2_match_data_16 * , PCRE2_SPTR16 , PCRE2_UCHAR16 * , size_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_copy_byname_16`](../text.lm2#L5411):**

```lm2
text\regex\pcre2\pcre2_substring_copy_byname_16(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5400) · [pcre2_substring.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5400](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5400)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_d5331cf0ca2f3616"></a>
## `pcre2_substring_copy_byname_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `PCRE2_SPTR32` | Имя захваченной группы для поиска в шаблоне либо результате совпадения. † |
| `arg3` | `@PCRE2_UCHAR32` | Предоставленный вызывающим кодом буфер для захваченной подстроки и завершающего нуля. † |
| `arg4` | `@size_t` | Входная и выходная вместимость цели и длина скопированной подстроки в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_copy_byname_32 ( pcre2_match_data_32 * , PCRE2_SPTR32 , PCRE2_UCHAR32 * , size_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_copy_byname_32`](../text.lm2#L5531):**

```lm2
text\regex\pcre2\pcre2_substring_copy_byname_32(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5520) · [pcre2_substring.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5520)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_a4f866ea8ba60944"></a>
## `pcre2_substring_copy_byname_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `PCRE2_SPTR8` | Имя захваченной группы для поиска в шаблоне либо результате совпадения. † |
| `arg3` | `@PCRE2_UCHAR8` | Предоставленный вызывающим кодом буфер для захваченной подстроки и завершающего нуля. † |
| `arg4` | `@size_t` | Входная и выходная вместимость цели и длина скопированной подстроки в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_copy_byname_8 ( pcre2_match_data_8 * , PCRE2_SPTR8 , PCRE2_UCHAR8 * , size_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_copy_byname_8`](../text.lm2#L5651):**

```lm2
text\regex\pcre2\pcre2_substring_copy_byname_8(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5640) · [pcre2_substring.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5640)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_e1566c08f86181d6"></a>
## `pcre2_substring_copy_bynumber_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `uint32_t` | Номер группы захвата, причём ноль выбирает полное совпадение. † |
| `arg3` | `@PCRE2_UCHAR16` | Предоставленный вызывающим кодом буфер для захваченной подстроки и завершающего нуля. † |
| `arg4` | `@size_t` | Входная и выходная вместимость цели и длина скопированной подстроки в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_copy_bynumber_16 ( pcre2_match_data_16 * , uint32_t , PCRE2_UCHAR16 * , size_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_copy_bynumber_16`](../text.lm2#L5485):**

```lm2
text\regex\pcre2\pcre2_substring_copy_bynumber_16(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5474) · [pcre2_substring.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5474)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_3608bcaf42ce5134"></a>
## `pcre2_substring_copy_bynumber_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `uint32_t` | Номер группы захвата, причём ноль выбирает полное совпадение. † |
| `arg3` | `@PCRE2_UCHAR32` | Предоставленный вызывающим кодом буфер для захваченной подстроки и завершающего нуля. † |
| `arg4` | `@size_t` | Входная и выходная вместимость цели и длина скопированной подстроки в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_copy_bynumber_32 ( pcre2_match_data_32 * , uint32_t , PCRE2_UCHAR32 * , size_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_copy_bynumber_32`](../text.lm2#L5605):**

```lm2
text\regex\pcre2\pcre2_substring_copy_bynumber_32(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5594) · [pcre2_substring.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5594)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_a3f471d54fc24def"></a>
## `pcre2_substring_copy_bynumber_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `uint32_t` | Номер группы захвата, причём ноль выбирает полное совпадение. † |
| `arg3` | `@PCRE2_UCHAR8` | Предоставленный вызывающим кодом буфер для захваченной подстроки и завершающего нуля. † |
| `arg4` | `@size_t` | Входная и выходная вместимость цели и длина скопированной подстроки в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_copy_bynumber_8 ( pcre2_match_data_8 * , uint32_t , PCRE2_UCHAR8 * , size_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_copy_bynumber_8`](../text.lm2#L5725):**

```lm2
text\regex\pcre2\pcre2_substring_copy_bynumber_8(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5714) · [pcre2_substring.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5714)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_5bc49f0e72b37529"></a>
## `pcre2_substring_free_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@PCRE2_UCHAR16` | Буфер захваченной подстроки, выделенный PCRE2, для освобождения. † |

```c
extern void pcre2_substring_free_16 ( PCRE2_UCHAR16 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_substring_free_16`](../text.lm2#L5988):**

```lm2
text\regex\pcre2\pcre2_substring_free_16(input_arg1)
```

**Реализация C:** [pcre2_substring.c:238 (pcre2_substring_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5979) · [pcre2_substring.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5979](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5979)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_31c4dc301f4cbaaa"></a>
## `pcre2_substring_free_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@PCRE2_UCHAR32` | Буфер захваченной подстроки, выделенный PCRE2, для освобождения. † |

```c
extern void pcre2_substring_free_32 ( PCRE2_UCHAR32 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_substring_free_32`](../text.lm2#L6002):**

```lm2
text\regex\pcre2\pcre2_substring_free_32(input_arg1)
```

**Реализация C:** [pcre2_substring.c:238 (pcre2_substring_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5993) · [pcre2_substring.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5993)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_cb5479e8508abe69"></a>
## `pcre2_substring_free_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@PCRE2_UCHAR8` | Буфер захваченной подстроки, выделенный PCRE2, для освобождения. † |

```c
extern void pcre2_substring_free_8 ( PCRE2_UCHAR8 * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_substring_free_8`](../text.lm2#L6016):**

```lm2
text\regex\pcre2\pcre2_substring_free_8(input_arg1)
```

**Реализация C:** [pcre2_substring.c:238 (pcre2_substring_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6007) · [pcre2_substring.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6007)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_5e33f43f7d1e4681"></a>
## `pcre2_substring_get_byname_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `PCRE2_SPTR16` | Имя захваченной группы для поиска в шаблоне либо результате совпадения. † |
| `arg3` | `@@PCRE2_UCHAR16` | Принимает выделенную копию захваченной подстроки. † |
| `arg4` | `@size_t` | Принимает длину захваченной подстроки в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_get_byname_16 ( pcre2_match_data_16 * , PCRE2_SPTR16 , PCRE2_UCHAR16 * * , size_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_get_byname_16`](../text.lm2#L5427):**

```lm2
text\regex\pcre2\pcre2_substring_get_byname_16(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5416) · [pcre2_substring.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5416)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_c5cddd326851ac8e"></a>
## `pcre2_substring_get_byname_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `PCRE2_SPTR32` | Имя захваченной группы для поиска в шаблоне либо результате совпадения. † |
| `arg3` | `@@PCRE2_UCHAR32` | Принимает выделенную копию захваченной подстроки. † |
| `arg4` | `@size_t` | Принимает длину захваченной подстроки в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_get_byname_32 ( pcre2_match_data_32 * , PCRE2_SPTR32 , PCRE2_UCHAR32 * * , size_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_get_byname_32`](../text.lm2#L5547):**

```lm2
text\regex\pcre2\pcre2_substring_get_byname_32(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5536) · [pcre2_substring.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5536)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_b585d7098e0a70dd"></a>
## `pcre2_substring_get_byname_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `PCRE2_SPTR8` | Имя захваченной группы для поиска в шаблоне либо результате совпадения. † |
| `arg3` | `@@PCRE2_UCHAR8` | Принимает выделенную копию захваченной подстроки. † |
| `arg4` | `@size_t` | Принимает длину захваченной подстроки в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_get_byname_8 ( pcre2_match_data_8 * , PCRE2_SPTR8 , PCRE2_UCHAR8 * * , size_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_get_byname_8`](../text.lm2#L5667):**

```lm2
text\regex\pcre2\pcre2_substring_get_byname_8(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5656) · [pcre2_substring.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5656)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_841a4c19245ba892"></a>
## `pcre2_substring_get_bynumber_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `uint32_t` | Номер группы захвата, причём ноль выбирает полное совпадение. † |
| `arg3` | `@@PCRE2_UCHAR16` | Принимает выделенную копию захваченной подстроки. † |
| `arg4` | `@size_t` | Принимает длину захваченной подстроки в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_get_bynumber_16 ( pcre2_match_data_16 * , uint32_t , PCRE2_UCHAR16 * * , size_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_get_bynumber_16`](../text.lm2#L5501):**

```lm2
text\regex\pcre2\pcre2_substring_get_bynumber_16(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5490) · [pcre2_substring.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5490)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_5ec9b376899c8225"></a>
## `pcre2_substring_get_bynumber_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `uint32_t` | Номер группы захвата, причём ноль выбирает полное совпадение. † |
| `arg3` | `@@PCRE2_UCHAR32` | Принимает выделенную копию захваченной подстроки. † |
| `arg4` | `@size_t` | Принимает длину захваченной подстроки в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_get_bynumber_32 ( pcre2_match_data_32 * , uint32_t , PCRE2_UCHAR32 * * , size_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_get_bynumber_32`](../text.lm2#L5621):**

```lm2
text\regex\pcre2\pcre2_substring_get_bynumber_32(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5610) · [pcre2_substring.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5610)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_7a4b30dc312aed89"></a>
## `pcre2_substring_get_bynumber_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `uint32_t` | Номер группы захвата, причём ноль выбирает полное совпадение. † |
| `arg3` | `@@PCRE2_UCHAR8` | Принимает выделенную копию захваченной подстроки. † |
| `arg4` | `@size_t` | Принимает длину захваченной подстроки в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_get_bynumber_8 ( pcre2_match_data_8 * , uint32_t , PCRE2_UCHAR8 * * , size_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_get_bynumber_8`](../text.lm2#L5741):**

```lm2
text\regex\pcre2\pcre2_substring_get_bynumber_8(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5730) · [pcre2_substring.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5730](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5730)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_7d76d439a0e19678"></a>
## `pcre2_substring_length_byname_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `PCRE2_SPTR16` | Имя захваченной группы для поиска в шаблоне либо результате совпадения. † |
| `arg3` | `@size_t` | Принимает длину захваченной подстроки в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_length_byname_16 ( pcre2_match_data_16 * , PCRE2_SPTR16 , size_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_length_byname_16`](../text.lm2#L5441):**

```lm2
text\regex\pcre2\pcre2_substring_length_byname_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5432) · [pcre2_substring.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5432)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_e37280549006a58e"></a>
## `pcre2_substring_length_byname_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `PCRE2_SPTR32` | Имя захваченной группы для поиска в шаблоне либо результате совпадения. † |
| `arg3` | `@size_t` | Принимает длину захваченной подстроки в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_length_byname_32 ( pcre2_match_data_32 * , PCRE2_SPTR32 , size_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_length_byname_32`](../text.lm2#L5561):**

```lm2
text\regex\pcre2\pcre2_substring_length_byname_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5552) · [pcre2_substring.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5552)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_fce6817944f28434"></a>
## `pcre2_substring_length_byname_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `PCRE2_SPTR8` | Имя захваченной группы для поиска в шаблоне либо результате совпадения. † |
| `arg3` | `@size_t` | Принимает длину захваченной подстроки в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_length_byname_8 ( pcre2_match_data_8 * , PCRE2_SPTR8 , size_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_length_byname_8`](../text.lm2#L5681):**

```lm2
text\regex\pcre2\pcre2_substring_length_byname_8(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5672](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5672) · [pcre2_substring.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5672](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5672)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_d99f5ed7a5a81aa9"></a>
## `pcre2_substring_length_bynumber_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `uint32_t` | Номер группы захвата, причём ноль выбирает полное совпадение. † |
| `arg3` | `@size_t` | Принимает длину захваченной подстроки в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_length_bynumber_16 ( pcre2_match_data_16 * , uint32_t , size_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_length_bynumber_16`](../text.lm2#L5515):**

```lm2
text\regex\pcre2\pcre2_substring_length_bynumber_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5506) · [pcre2_substring.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5506](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5506)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_f267963bd4c30e57"></a>
## `pcre2_substring_length_bynumber_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `uint32_t` | Номер группы захвата, причём ноль выбирает полное совпадение. † |
| `arg3` | `@size_t` | Принимает длину захваченной подстроки в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_length_bynumber_32 ( pcre2_match_data_32 * , uint32_t , size_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_length_bynumber_32`](../text.lm2#L5635):**

```lm2
text\regex\pcre2\pcre2_substring_length_bynumber_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5626) · [pcre2_substring.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5626)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_8a46bb01cf6154b9"></a>
## `pcre2_substring_length_bynumber_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `uint32_t` | Номер группы захвата, причём ноль выбирает полное совпадение. † |
| `arg3` | `@size_t` | Принимает длину захваченной подстроки в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_length_bynumber_8 ( pcre2_match_data_8 * , uint32_t , size_t * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_length_bynumber_8`](../text.lm2#L5755):**

```lm2
text\regex\pcre2\pcre2_substring_length_bynumber_8(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5746) · [pcre2_substring.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5746)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_a19591ba2f237819"></a>
## `pcre2_substring_list_free_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@@PCRE2_UCHAR16` | Выделенный список копий захваченных подстрок для освобождения. † |

```c
extern void pcre2_substring_list_free_16 ( PCRE2_UCHAR16 * * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_substring_list_free_16`](../text.lm2#L6634):**

```lm2
text\regex\pcre2\pcre2_substring_list_free_16(input_arg1)
```

**Реализация C:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:6630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6630) · [pcre2_substring.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6630)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_0626167113d2d90c"></a>
## `pcre2_substring_list_free_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@@PCRE2_UCHAR32` | Выделенный список копий захваченных подстрок для освобождения. † |

```c
extern void pcre2_substring_list_free_32 ( PCRE2_UCHAR32 * * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_substring_list_free_32`](../text.lm2#L6643):**

```lm2
text\regex\pcre2\pcre2_substring_list_free_32(input_arg1)
```

**Реализация C:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:6639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6639) · [pcre2_substring.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6639)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_a149898277a4b1a4"></a>
## `pcre2_substring_list_free_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@@PCRE2_UCHAR8` | Выделенный список копий захваченных подстрок для освобождения. † |

```c
extern void pcre2_substring_list_free_8 ( PCRE2_UCHAR8 * * )
```

**Нативный результат:** `void`.

**Форма вызова [`pcre2_substring_list_free_8`](../text.lm2#L6652):**

```lm2
text\regex\pcre2\pcre2_substring_list_free_8(input_arg1)
```

**Реализация C:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:6648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6648) · [pcre2_substring.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:6648](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6648)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_3d8c599a769a8771"></a>
## `pcre2_substring_list_get_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_16` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `@@@PCRE2_UCHAR16` | Принимает выделенный массив указателей на копии захваченных подстрок. † |
| `arg3` | `@@size_t` | Принимает соответствующий массив длин подстрок в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_list_get_16 ( pcre2_match_data_16 * , PCRE2_UCHAR16 * * * , size_t * * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_list_get_16`](../text.lm2#L5455):**

```lm2
text\regex\pcre2\pcre2_substring_list_get_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:5446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5446) · [pcre2_substring.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5446)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_b85e59a90130615c"></a>
## `pcre2_substring_list_get_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_32` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `@@@PCRE2_UCHAR32` | Принимает выделенный массив указателей на копии захваченных подстрок. † |
| `arg3` | `@@size_t` | Принимает соответствующий массив длин подстрок в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_list_get_32 ( pcre2_match_data_32 * , PCRE2_UCHAR32 * * * , size_t * * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_list_get_32`](../text.lm2#L5575):**

```lm2
text\regex\pcre2\pcre2_substring_list_get_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:5566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5566) · [pcre2_substring.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5566)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_b855e573d6688b59"></a>
## `pcre2_substring_list_get_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `@pcre2_match_data_8` | Результаты сопоставления регулярного выражения, включая смещения захваченных подстрок. † |
| `arg2` | `@@@PCRE2_UCHAR8` | Принимает выделенный массив указателей на копии захваченных подстрок. † |
| `arg3` | `@@size_t` | Принимает соответствующий массив длин подстрок в кодовых единицах. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_list_get_8 ( pcre2_match_data_8 * , PCRE2_UCHAR8 * * * , size_t * * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_list_get_8`](../text.lm2#L5695):**

```lm2
text\regex\pcre2\pcre2_substring_list_get_8(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:5686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5686) · [pcre2_substring.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:5686](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5686)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_8b5bc2b010b24bf9"></a>
## `pcre2_substring_nametable_scan_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_16` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `PCRE2_SPTR16` | Имя захваченной группы для поиска в шаблоне либо результате совпадения. † |
| `arg3` | `@PCRE2_SPTR16` | Принимает первую запись таблицы имён, соответствующую требуемому имени группы захвата. † |
| `arg4` | `@PCRE2_SPTR16` | Принимает последнюю запись таблицы имён, соответствующую требуемому имени группы захвата. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_nametable_scan_16 ( const pcre2_code_16 * , PCRE2_SPTR16 , PCRE2_SPTR16 * , PCRE2_SPTR16 * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_nametable_scan_16`](../text.lm2#L4204):**

```lm2
text\regex\pcre2\pcre2_substring_nametable_scan_16(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4194) · [pcre2_substring.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4194)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_5b23088b2c07b1ad"></a>
## `pcre2_substring_nametable_scan_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_32` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `PCRE2_SPTR32` | Имя захваченной группы для поиска в шаблоне либо результате совпадения. † |
| `arg3` | `@PCRE2_SPTR32` | Принимает первую запись таблицы имён, соответствующую требуемому имени группы захвата. † |
| `arg4` | `@PCRE2_SPTR32` | Принимает последнюю запись таблицы имён, соответствующую требуемому имени группы захвата. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_nametable_scan_32 ( const pcre2_code_32 * , PCRE2_SPTR32 , PCRE2_SPTR32 * , PCRE2_SPTR32 * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_nametable_scan_32`](../text.lm2#L4359):**

```lm2
text\regex\pcre2\pcre2_substring_nametable_scan_32(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4349) · [pcre2_substring.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4349)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_df927dc471012952"></a>
## `pcre2_substring_nametable_scan_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_8` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `PCRE2_SPTR8` | Имя захваченной группы для поиска в шаблоне либо результате совпадения. † |
| `arg3` | `@PCRE2_SPTR8` | Принимает первую запись таблицы имён, соответствующую требуемому имени группы захвата. † |
| `arg4` | `@PCRE2_SPTR8` | Принимает последнюю запись таблицы имён, соответствующую требуемому имени группы захвата. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_nametable_scan_8 ( const pcre2_code_8 * , PCRE2_SPTR8 , PCRE2_SPTR8 * , PCRE2_SPTR8 * )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_nametable_scan_8`](../text.lm2#L4514):**

```lm2
text\regex\pcre2\pcre2_substring_nametable_scan_8(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4504) · [pcre2_substring.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4504)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_57188f2bc4aeaa7c"></a>
## `pcre2_substring_number_from_name_16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_16` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `PCRE2_SPTR16` | Имя захваченной группы для поиска в шаблоне либо результате совпадения. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_number_from_name_16 ( const pcre2_code_16 * , PCRE2_SPTR16 )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_number_from_name_16`](../text.lm2#L4189):**

```lm2
text\regex\pcre2\pcre2_substring_number_from_name_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [Адаптер LMX: text.lm2:4182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4182) · [pcre2_substring.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4182)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_aeed4339fcea3814"></a>
## `pcre2_substring_number_from_name_32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_32` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `PCRE2_SPTR32` | Имя захваченной группы для поиска в шаблоне либо результате совпадения. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_number_from_name_32 ( const pcre2_code_32 * , PCRE2_SPTR32 )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_number_from_name_32`](../text.lm2#L4344):**

```lm2
text\regex\pcre2\pcre2_substring_number_from_name_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [Адаптер LMX: text.lm2:4337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4337) · [pcre2_substring.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4337)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)


<a id="method-capi_5cae0161a2c56c27"></a>
## `pcre2_substring_number_from_name_8`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arg1` | `const: @pcre2_code_8` | Скомпилированный шаблон регулярного выражения. † |
| `arg2` | `PCRE2_SPTR8` | Имя захваченной группы для поиска в шаблоне либо результате совпадения. † |

**Тип результата LMX:** `int`.

```c
extern int pcre2_substring_number_from_name_8 ( const pcre2_code_8 * , PCRE2_SPTR8 )
```

**Нативный результат:** `int`.

**Форма вызова [`pcre2_substring_number_from_name_8`](../text.lm2#L4499):**

```lm2
text\regex\pcre2\pcre2_substring_number_from_name_8(input_arg1 input_arg2)
```

<a id="worked-capi_5cae0161a2c56c27"></a>
**Пример на LMX · `pcre2_substring_number_from_name_8`**

В регулярном выражении у одной группы захвата есть имя. Найдём по нему номер группы для последующего чтения совпадения.

```lm2
int:
    groupNumber := text\regex\pcre2\pcre2_substring_number_from_name_8(pattern groupName)
    found := groupNumber > 0
```

Положительное число обозначает номер группы. Если имя отсутствует или ему соответствуют разные номера, получим отрицательный код.

**Реализация C:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [Адаптер LMX: text.lm2:4492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4492) · [pcre2_substring.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [Адаптер LMX: text.lm2:4492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4492)

**По теме:** [DevDocs: Байтовые строки: представление в C](https://devdocs.io/c/string/byte) · [Википедия: PCRE](https://ru.wikipedia.org/wiki/PCRE) · [Репозиторий: pcre2](https://github.com/PCRE2Project/pcre2)
