# knowledge_extra:pcre2 — справка по методам

Закреплённая версия исходников: `10.49`. Лицензия: BSD-3-Clause WITH PCRE2-exception; сохранённые уведомления исходников JIT — BSD-2-Clause.

<a id="example"></a>
## Пример на LMX · `pcre2_get_ovector_count_8`

В PCRE2 выделим место для трёх пар границ совпадений через `pcre2_match_data_create_8`. Одна пара нужна всему совпадению.

```lm2
CaptureCapacity:
    matchData :@text.regex\pcre2\pcre2_match_data_8
    return: uint32_t
    run:
        pairs :uint32_t text.regex\pcre2\pcre2_get_ovector_count_8(matchData)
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

**Форма вызова [`pcre2_callout_enumerate_16`](../text.lm2#L4305):**

```lm2
text.regex\pcre2\pcre2_callout_enumerate_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4295) · [pcre2_pattern_info.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4295)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_callout_enumerate_32`](../text.lm2#L4460):**

```lm2
text.regex\pcre2\pcre2_callout_enumerate_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4450) · [pcre2_pattern_info.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4450](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4450)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_callout_enumerate_8`](../text.lm2#L4615):**

```lm2
text.regex\pcre2\pcre2_callout_enumerate_8(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_pattern_info.c:266 (pcre2_callout_enumerate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4605) · [pcre2_pattern_info.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-266) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4605](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4605)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_code_copy_16`](../text.lm2#L6025):**

```lm2
text.regex\pcre2\pcre2_code_copy_16(input_arg1)
```

**Реализация C:** [pcre2_compile.c:1132 (pcre2_code_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6020) · [pcre2_compile.c:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6020)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_code_copy_32`](../text.lm2#L6040):**

```lm2
text.regex\pcre2\pcre2_code_copy_32(input_arg1)
```

**Реализация C:** [pcre2_compile.c:1132 (pcre2_code_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6035) · [pcre2_compile.c:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6035)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_code_copy_8`](../text.lm2#L6055):**

```lm2
text.regex\pcre2\pcre2_code_copy_8(input_arg1)
```

**Реализация C:** [pcre2_compile.c:1132 (pcre2_code_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6050) · [pcre2_compile.c:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1132) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6050)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_code_copy_with_tables_16`](../text.lm2#L6030):**

```lm2
text.regex\pcre2\pcre2_code_copy_with_tables_16(input_arg1)
```

**Реализация C:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6020) · [pcre2_compile.c:1166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6020](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6020)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_code_copy_with_tables_32`](../text.lm2#L6045):**

```lm2
text.regex\pcre2\pcre2_code_copy_with_tables_32(input_arg1)
```

**Реализация C:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6035) · [pcre2_compile.c:1166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6035)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_code_copy_with_tables_8`](../text.lm2#L6060):**

```lm2
text.regex\pcre2\pcre2_code_copy_with_tables_8(input_arg1)
```

**Реализация C:** [pcre2_compile.c:1166 (pcre2_code_copy_with_tables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6050) · [pcre2_compile.c:1166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1166) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6050)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_code_free_16`](../text.lm2#L6069):**

```lm2
text.regex\pcre2\pcre2_code_free_16(input_arg1)
```

**Реализация C:** [pcre2_compile.c:1201 (pcre2_code_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6065) · [pcre2_compile.c:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6065)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_code_free_32`](../text.lm2#L6078):**

```lm2
text.regex\pcre2\pcre2_code_free_32(input_arg1)
```

**Реализация C:** [pcre2_compile.c:1201 (pcre2_code_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6074) · [pcre2_compile.c:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6074)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_code_free_8`](../text.lm2#L6087):**

```lm2
text.regex\pcre2\pcre2_code_free_8(input_arg1)
```

**Реализация C:** [pcre2_compile.c:1201 (pcre2_code_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6083) · [pcre2_compile.c:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-1201) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6083](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6083)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_compile_16`](../text.lm2#L3968):**

```lm2
text.regex\pcre2\pcre2_compile_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**Реализация C:** [pcre2_compile.c:10308 (pcre2_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:3953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3953) · [pcre2_compile.c:10308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:3953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3953)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_compile_32`](../text.lm2#L4010):**

```lm2
text.regex\pcre2\pcre2_compile_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**Реализация C:** [pcre2_compile.c:10308 (pcre2_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:3995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3995) · [pcre2_compile.c:10308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:3995](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3995)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_compile_8`](../text.lm2#L4052):**

```lm2
text.regex\pcre2\pcre2_compile_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**Реализация C:** [pcre2_compile.c:10308 (pcre2_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4037) · [pcre2_compile.c:10308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_compile.c&lang=ru#line-10308) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4037](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4037)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)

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
        pattern :@text.regex\pcre2\pcre2_code_8 text.regex\pcre2_compile_8((cast: (text.regex\pcre2\PCRE2_SPTR8) "^([a-z]+)=([0-9]+)$"), knowledge_extra_pcre2.PCRE2_ZERO_TERMINATED(), 0, @error, @offset, 0)
        standard.assert(pattern != 0)
        match :@text.regex\pcre2\pcre2_match_data_8 text.regex\pcre2_match_data_create_from_pattern_8(pattern, 0)
        standard.assert(match != 0)
        standard.assert(text.regex\pcre2_match_8(pattern, (cast: (text.regex\pcre2\PCRE2_SPTR8) "item=42"), 7, 0, 0, match, 0) = 3)
        bounds :@size_t text.regex\pcre2_get_ovector_pointer_8(match)
        standard.assert(bounds[2] = 0 && bounds[3] = 4 && bounds[4] = 5 && bounds[5] = 7)
        standard.assert(text.regex\pcre2_match_8(pattern, (cast: (text.regex\pcre2\PCRE2_SPTR8) "item=x"), 6, 0, 0, match, 0) = knowledge_extra_pcre2.PCRE2_ERROR_NOMATCH())
        text.regex\pcre2_match_data_free_8(match)
        text.regex\pcre2_code_free_8(pattern)
        standard.puts("capture groups: item, 42; invalid record rejected")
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

**Форма вызова [`pcre2_compile_context_copy_16`](../text.lm2#L6097):**

```lm2
text.regex\pcre2\pcre2_compile_context_copy_16(input_arg1)
```

**Реализация C:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6092) · [pcre2_context.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6092)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_compile_context_copy_32`](../text.lm2#L6115):**

```lm2
text.regex\pcre2\pcre2_compile_context_copy_32(input_arg1)
```

**Реализация C:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6110) · [pcre2_context.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6110)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_compile_context_copy_8`](../text.lm2#L6133):**

```lm2
text.regex\pcre2\pcre2_compile_context_copy_8(input_arg1)
```

**Реализация C:** [pcre2_context.c:243 (pcre2_compile_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6128) · [pcre2_context.c:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-243) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6128)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_compile_context_create_16`](../text.lm2#L6229):**

```lm2
text.regex\pcre2\pcre2_compile_context_create_16(input_arg1)
```

**Реализация C:** [pcre2_context.c:148 (pcre2_compile_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6224) · [pcre2_context.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6224)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_compile_context_create_32`](../text.lm2#L6288):**

```lm2
text.regex\pcre2\pcre2_compile_context_create_32(input_arg1)
```

**Реализация C:** [pcre2_context.c:148 (pcre2_compile_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6283) · [pcre2_context.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6283)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_compile_context_create_8`](../text.lm2#L6347):**

```lm2
text.regex\pcre2\pcre2_compile_context_create_8(input_arg1)
```

**Реализация C:** [pcre2_context.c:148 (pcre2_compile_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6342) · [pcre2_context.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-148) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6342)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_compile_context_free_16`](../text.lm2#L6105):**

```lm2
text.regex\pcre2\pcre2_compile_context_free_16(input_arg1)
```

**Реализация C:** [pcre2_context.c:291 (pcre2_compile_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6101) · [pcre2_context.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6101)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_compile_context_free_32`](../text.lm2#L6123):**

```lm2
text.regex\pcre2\pcre2_compile_context_free_32(input_arg1)
```

**Реализация C:** [pcre2_context.c:291 (pcre2_compile_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6119) · [pcre2_context.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6119)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_compile_context_free_8`](../text.lm2#L6141):**

```lm2
text.regex\pcre2\pcre2_compile_context_free_8(input_arg1)
```

**Реализация C:** [pcre2_context.c:291 (pcre2_compile_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6137) · [pcre2_context.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-291) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6137)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_config_16`](../text.lm2#L5925):**

```lm2
text.regex\pcre2\pcre2_config_16(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [pcre2_config.c:71 (pcre2_config)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71) · [pcre2test.c:2952 (pcre2_config)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=ru#line-2952)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5918) · [pcre2_config.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5918)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_config_32`](../text.lm2#L5931):**

```lm2
text.regex\pcre2\pcre2_config_32(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [pcre2_config.c:71 (pcre2_config)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71) · [pcre2test.c:2952 (pcre2_config)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=ru#line-2952)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5918) · [pcre2_config.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5918)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_config_8`](../text.lm2#L5937):**

```lm2
text.regex\pcre2\pcre2_config_8(input_arg1 input_arg2)
```

**Реализация C — варианты исходников:** [pcre2_config.c:71 (pcre2_config)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71) · [pcre2test.c:2952 (pcre2_config)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2test.c&lang=ru#line-2952)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5918) · [pcre2_config.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_config.c&lang=ru#line-71) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5918)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_convert_context_copy_16`](../text.lm2#L6152):**

```lm2
text.regex\pcre2\pcre2_convert_context_copy_16(input_arg1)
```

**Реализация C:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6146) · [pcre2_context.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6146)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_convert_context_copy_32`](../text.lm2#L6172):**

```lm2
text.regex\pcre2\pcre2_convert_context_copy_32(input_arg1)
```

**Реализация C:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6166) · [pcre2_context.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6166)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_convert_context_copy_8`](../text.lm2#L6192):**

```lm2
text.regex\pcre2\pcre2_convert_context_copy_8(input_arg1)
```

**Реализация C:** [pcre2_context.c:267 (pcre2_convert_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6186) · [pcre2_context.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-267) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6186](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6186)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_convert_context_create_16`](../text.lm2#L6238):**

```lm2
text.regex\pcre2\pcre2_convert_context_create_16(input_arg1)
```

**Реализация C:** [pcre2_context.c:214 (pcre2_convert_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6233) · [pcre2_context.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6233)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_convert_context_create_32`](../text.lm2#L6297):**

```lm2
text.regex\pcre2\pcre2_convert_context_create_32(input_arg1)
```

**Реализация C:** [pcre2_context.c:214 (pcre2_convert_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6292) · [pcre2_context.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6292](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6292)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_convert_context_create_8`](../text.lm2#L6356):**

```lm2
text.regex\pcre2\pcre2_convert_context_create_8(input_arg1)
```

**Реализация C:** [pcre2_context.c:214 (pcre2_convert_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6351) · [pcre2_context.c:214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-214) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6351)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_convert_context_free_16`](../text.lm2#L6161):**

```lm2
text.regex\pcre2\pcre2_convert_context_free_16(input_arg1)
```

**Реализация C:** [pcre2_context.c:307 (pcre2_convert_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6156) · [pcre2_context.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6156)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_convert_context_free_32`](../text.lm2#L6181):**

```lm2
text.regex\pcre2\pcre2_convert_context_free_32(input_arg1)
```

**Реализация C:** [pcre2_context.c:307 (pcre2_convert_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6176) · [pcre2_context.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6176)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_convert_context_free_8`](../text.lm2#L6201):**

```lm2
text.regex\pcre2\pcre2_convert_context_free_8(input_arg1)
```

**Реализация C:** [pcre2_context.c:307 (pcre2_convert_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6196) · [pcre2_context.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-307) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6196)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_converted_pattern_free_16`](../text.lm2#L5982):**

```lm2
text.regex\pcre2\pcre2_converted_pattern_free_16(input_arg1)
```

**Реализация C:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5978) · [pcre2_convert.c:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5978)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_converted_pattern_free_32`](../text.lm2#L5996):**

```lm2
text.regex\pcre2\pcre2_converted_pattern_free_32(input_arg1)
```

**Реализация C:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5992) · [pcre2_convert.c:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5992)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_converted_pattern_free_8`](../text.lm2#L6010):**

```lm2
text.regex\pcre2\pcre2_converted_pattern_free_8(input_arg1)
```

**Реализация C:** [pcre2_convert.c:1253 (pcre2_converted_pattern_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6006) · [pcre2_convert.c:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1253) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6006)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_dfa_match_16`](../text.lm2#L4228):**

```lm2
text.regex\pcre2\pcre2_dfa_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
```

**Реализация C:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4208) · [pcre2_dfa_match.c:3370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4208)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_dfa_match_32`](../text.lm2#L4383):**

```lm2
text.regex\pcre2\pcre2_dfa_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
```

**Реализация C:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4363) · [pcre2_dfa_match.c:3370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4363](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4363)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_dfa_match_8`](../text.lm2#L4538):**

```lm2
text.regex\pcre2\pcre2_dfa_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9)
```

**Реализация C:** [pcre2_dfa_match.c:3370 (pcre2_dfa_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4518) · [pcre2_dfa_match.c:3370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_dfa_match.c&lang=ru#line-3370) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4518)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_general_context_copy_16`](../text.lm2#L6211):**

```lm2
text.regex\pcre2\pcre2_general_context_copy_16(input_arg1)
```

**Реализация C:** [pcre2_context.c:231 (pcre2_general_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6206) · [pcre2_context.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6206)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_general_context_copy_32`](../text.lm2#L6270):**

```lm2
text.regex\pcre2\pcre2_general_context_copy_32(input_arg1)
```

**Реализация C:** [pcre2_context.c:231 (pcre2_general_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6265) · [pcre2_context.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6265)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_general_context_copy_8`](../text.lm2#L6329):**

```lm2
text.regex\pcre2\pcre2_general_context_copy_8(input_arg1)
```

**Реализация C:** [pcre2_context.c:231 (pcre2_general_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6324) · [pcre2_context.c:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-231) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6324](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6324)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_general_context_create_16`](../text.lm2#L4148):**

```lm2
text.regex\pcre2\pcre2_general_context_create_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:111 (pcre2_general_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4139) · [pcre2_context.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4139](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4139)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_general_context_create_32`](../text.lm2#L4162):**

```lm2
text.regex\pcre2\pcre2_general_context_create_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:111 (pcre2_general_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4153) · [pcre2_context.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4153)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_general_context_create_8`](../text.lm2#L4176):**

```lm2
text.regex\pcre2\pcre2_general_context_create_8(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:111 (pcre2_general_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4167) · [pcre2_context.c:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-111) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4167)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_general_context_free_16`](../text.lm2#L6255):**

```lm2
text.regex\pcre2\pcre2_general_context_free_16(input_arg1)
```

**Реализация C:** [pcre2_context.c:283 (pcre2_general_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6251) · [pcre2_context.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6251)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_general_context_free_32`](../text.lm2#L6314):**

```lm2
text.regex\pcre2\pcre2_general_context_free_32(input_arg1)
```

**Реализация C:** [pcre2_context.c:283 (pcre2_general_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6310) · [pcre2_context.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6310)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_general_context_free_8`](../text.lm2#L6373):**

```lm2
text.regex\pcre2\pcre2_general_context_free_8(input_arg1)
```

**Реализация C:** [pcre2_context.c:283 (pcre2_general_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6369) · [pcre2_context.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-283) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6369)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_get_error_message_16`](../text.lm2#L4088):**

```lm2
text.regex\pcre2\pcre2_get_error_message_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_error.c:333 (pcre2_get_error_message)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4079) · [pcre2_error.c:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4079)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_get_error_message_32`](../text.lm2#L4102):**

```lm2
text.regex\pcre2\pcre2_get_error_message_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_error.c:333 (pcre2_get_error_message)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4093) · [pcre2_error.c:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4093)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_get_error_message_8`](../text.lm2#L4116):**

```lm2
text.regex\pcre2\pcre2_get_error_message_8(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_error.c:333 (pcre2_get_error_message)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4107) · [pcre2_error.c:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_error.c&lang=ru#line-333) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4107](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4107)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_get_mark_16`](../text.lm2#L6469):**

```lm2
text.regex\pcre2\pcre2_get_mark_16(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:118 (pcre2_get_mark)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6464) · [pcre2_match_data.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6464)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_get_mark_32`](../text.lm2#L6524):**

```lm2
text.regex\pcre2\pcre2_get_mark_32(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:118 (pcre2_get_mark)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6519) · [pcre2_match_data.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6519)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_get_mark_8`](../text.lm2#L6579):**

```lm2
text.regex\pcre2\pcre2_get_mark_8(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:118 (pcre2_get_mark)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6574) · [pcre2_match_data.c:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-118) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6574)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_get_match_data_heapframes_size_16`](../text.lm2#L6487):**

```lm2
text.regex\pcre2\pcre2_get_match_data_heapframes_size_16(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6482) · [pcre2_match_data.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6482)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_get_match_data_heapframes_size_32`](../text.lm2#L6542):**

```lm2
text.regex\pcre2\pcre2_get_match_data_heapframes_size_32(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6537) · [pcre2_match_data.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6537)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_get_match_data_heapframes_size_8`](../text.lm2#L6597):**

```lm2
text.regex\pcre2\pcre2_get_match_data_heapframes_size_8(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:179 (pcre2_get_match_data_heapframes_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6592) · [pcre2_match_data.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-179) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6592)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_get_match_data_size_16`](../text.lm2#L6492):**

```lm2
text.regex\pcre2\pcre2_get_match_data_size_16(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6482) · [pcre2_match_data.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6482)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_get_match_data_size_32`](../text.lm2#L6547):**

```lm2
text.regex\pcre2\pcre2_get_match_data_size_32(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6537) · [pcre2_match_data.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6537)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_get_match_data_size_8`](../text.lm2#L6602):**

```lm2
text.regex\pcre2\pcre2_get_match_data_size_8(input_arg1)
```

<a id="worked-capi_007a864eb88ddccb"></a>
**Пример на LMX · `pcre2_get_match_data_size_8`**

Сравним результат `pcre2_get_match_data_size_8` с порогом 16, включая саму границу.

```lm2
measured :size_t text.regex\pcre2\pcre2_get_match_data_size_8(inputPcre2MatchData81)
atLeast16 :int (measured >= 16)
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [pcre2_match_data.c:166 (pcre2_get_match_data_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6592) · [pcre2_match_data.c:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-166) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6592)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_get_ovector_count_16`](../text.lm2#L6506):**

```lm2
text.regex\pcre2\pcre2_get_ovector_count_16(input_arg1)
```

<a id="worked-capi_1f2a32b07aed4bd4"></a>
**Пример на LMX · `pcre2_get_ovector_count_16`**

Сравним результат `pcre2_get_ovector_count_16` с порогом 16, включая саму границу.

```lm2
measured :uint32_t text.regex\pcre2\pcre2_get_ovector_count_16(inputPcre2MatchData161)
atLeast16 :int (measured >= 16)
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6501) · [pcre2_match_data.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6501](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6501)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_get_ovector_count_32`](../text.lm2#L6561):**

```lm2
text.regex\pcre2\pcre2_get_ovector_count_32(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6556) · [pcre2_match_data.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6556)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_get_ovector_count_8`](../text.lm2#L6616):**

```lm2
text.regex\pcre2\pcre2_get_ovector_count_8(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:142 (pcre2_get_ovector_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6611) · [pcre2_match_data.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-142) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6611)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_get_ovector_pointer_16`](../text.lm2#L6478):**

```lm2
text.regex\pcre2\pcre2_get_ovector_pointer_16(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6473) · [pcre2_match_data.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6473)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_get_ovector_pointer_32`](../text.lm2#L6533):**

```lm2
text.regex\pcre2\pcre2_get_ovector_pointer_32(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6528) · [pcre2_match_data.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6528)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_get_ovector_pointer_8`](../text.lm2#L6588):**

```lm2
text.regex\pcre2\pcre2_get_ovector_pointer_8(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:130 (pcre2_get_ovector_pointer)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6583) · [pcre2_match_data.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-130) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6583](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6583)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_get_startchar_16`](../text.lm2#L6497):**

```lm2
text.regex\pcre2\pcre2_get_startchar_16(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6482) · [pcre2_match_data.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6482)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_get_startchar_32`](../text.lm2#L6552):**

```lm2
text.regex\pcre2\pcre2_get_startchar_32(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6537) · [pcre2_match_data.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6537](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6537)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_get_startchar_8`](../text.lm2#L6607):**

```lm2
text.regex\pcre2\pcre2_get_startchar_8(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:154 (pcre2_get_startchar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6592) · [pcre2_match_data.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-154) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6592](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6592)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_jit_compile_16`](../text.lm2#L4671):**

```lm2
text.regex\pcre2\pcre2_jit_compile_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4664) · [pcre2_jit_compile.c:14304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4664](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4664)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_jit_compile_32`](../text.lm2#L4683):**

```lm2
text.regex\pcre2\pcre2_jit_compile_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4676) · [pcre2_jit_compile.c:14304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4676](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4676)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_jit_compile_8`](../text.lm2#L4695):**

```lm2
text.regex\pcre2\pcre2_jit_compile_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_jit_compile.c:14304 (pcre2_jit_compile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4688) · [pcre2_jit_compile.c:14304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_compile.c&lang=ru#line-14304) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4688)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_jit_free_unused_memory_16`](../text.lm2#L6260):**

```lm2
text.regex\pcre2\pcre2_jit_free_unused_memory_16(input_arg1)
```

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6251) · [pcre2_jit_misc_inc.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-107) · [LMX adapter: text.lm2:6251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6251) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6251)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_jit_free_unused_memory_32`](../text.lm2#L6319):**

```lm2
text.regex\pcre2\pcre2_jit_free_unused_memory_32(input_arg1)
```

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6310) · [pcre2_jit_misc_inc.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-107) · [LMX adapter: text.lm2:6310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6310) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6310)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_jit_free_unused_memory_8`](../text.lm2#L6378):**

```lm2
text.regex\pcre2\pcre2_jit_free_unused_memory_8(input_arg1)
```

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6369) · [pcre2_jit_misc_inc.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-107) · [LMX adapter: text.lm2:6369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6369) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6369)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_jit_match_16`](../text.lm2#L4279):**

```lm2
text.regex\pcre2\pcre2_jit_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4263) · [pcre2_jit_match_inc.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_match_inc.h&lang=ru#line-91) · [LMX adapter: text.lm2:4263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4263) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4263)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_jit_match_32`](../text.lm2#L4404):**

```lm2
text.regex\pcre2\pcre2_jit_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4388) · [pcre2_jit_match_inc.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_match_inc.h&lang=ru#line-91) · [LMX adapter: text.lm2:4388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4388) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4388)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_jit_match_8`](../text.lm2#L4589):**

```lm2
text.regex\pcre2\pcre2_jit_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4573) · [pcre2_jit_match_inc.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_match_inc.h&lang=ru#line-91) · [LMX adapter: text.lm2:4573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4573) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4573)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_jit_stack_assign_16`](../text.lm2#L5059):**

```lm2
text.regex\pcre2\pcre2_jit_stack_assign_16(input_arg1 input_arg2 input_arg3)
```

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5051) · [pcre2_jit_misc_inc.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-166) · [LMX adapter: text.lm2:5051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5051) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5051)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_jit_stack_assign_32`](../text.lm2#L5175):**

```lm2
text.regex\pcre2\pcre2_jit_stack_assign_32(input_arg1 input_arg2 input_arg3)
```

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5167) · [pcre2_jit_misc_inc.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-166) · [LMX adapter: text.lm2:5167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5167) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5167)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_jit_stack_assign_8`](../text.lm2#L5291):**

```lm2
text.regex\pcre2\pcre2_jit_stack_assign_8(input_arg1 input_arg2 input_arg3)
```

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5283) · [pcre2_jit_misc_inc.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-166) · [LMX adapter: text.lm2:5283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5283) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5283)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_jit_stack_create_16`](../text.lm2#L5887):**

```lm2
text.regex\pcre2\pcre2_jit_stack_create_16(input_arg1 input_arg2 input_arg3)
```

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5879) · [pcre2_jit_misc_inc.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-126) · [LMX adapter: text.lm2:5879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5879) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5879)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_jit_stack_create_32`](../text.lm2#L5900):**

```lm2
text.regex\pcre2\pcre2_jit_stack_create_32(input_arg1 input_arg2 input_arg3)
```

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5892) · [pcre2_jit_misc_inc.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-126) · [LMX adapter: text.lm2:5892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5892) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5892](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5892)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_jit_stack_create_8`](../text.lm2#L5913):**

```lm2
text.regex\pcre2\pcre2_jit_stack_create_8(input_arg1 input_arg2 input_arg3)
```

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5905) · [pcre2_jit_misc_inc.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-126) · [LMX adapter: text.lm2:5905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5905) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5905](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5905)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_jit_stack_free_16`](../text.lm2#L6387):**

```lm2
text.regex\pcre2\pcre2_jit_stack_free_16(input_arg1)
```

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6383) · [pcre2_jit_misc_inc.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-188) · [LMX adapter: text.lm2:6383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6383) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6383)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_jit_stack_free_32`](../text.lm2#L6396):**

```lm2
text.regex\pcre2\pcre2_jit_stack_free_32(input_arg1)
```

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6392) · [pcre2_jit_misc_inc.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-188) · [LMX adapter: text.lm2:6392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6392) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6392)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_jit_stack_free_8`](../text.lm2#L6405):**

```lm2
text.regex\pcre2\pcre2_jit_stack_free_8(input_arg1)
```

<a id="worked-capi_870bfbc9073975bf"></a>
**Пример на LMX · `pcre2_jit_stack_free_8`**

Завершим работу с ресурсом один раз, даже если до этого места можно дойти повторно.

```lm2
if: releasePending
    text.regex\pcre2\pcre2_jit_stack_free_8(inputPcre2JitStack81)
    releasePending := 0
```

Владелец устанавливает `releasePending` после получения ресурса. Повторный проход с нулевым флагом пропустит вызов `pcre2_jit_stack_free_8`.

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6401) · [pcre2_jit_misc_inc.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_jit_misc_inc.h&lang=ru#line-188) · [LMX adapter: text.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6401) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6401](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6401)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_maketables_16`](../text.lm2#L6220):**

```lm2
text.regex\pcre2\pcre2_maketables_16(input_arg1)
```

**Реализация C:** [pcre2_maketables.c:81 (pcre2_maketables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6215) · [pcre2_maketables.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6215)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_maketables_32`](../text.lm2#L6279):**

```lm2
text.regex\pcre2\pcre2_maketables_32(input_arg1)
```

**Реализация C:** [pcre2_maketables.c:81 (pcre2_maketables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6274) · [pcre2_maketables.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6274)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_maketables_8`](../text.lm2#L6338):**

```lm2
text.regex\pcre2\pcre2_maketables_8(input_arg1)
```

**Реализация C:** [pcre2_maketables.c:81 (pcre2_maketables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6333) · [pcre2_maketables.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-81) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6333)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_maketables_free_16`](../text.lm2#L5024):**

```lm2
text.regex\pcre2\pcre2_maketables_free_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5018) · [pcre2_maketables.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5018)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_maketables_free_32`](../text.lm2#L5035):**

```lm2
text.regex\pcre2\pcre2_maketables_free_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5029) · [pcre2_maketables.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5029](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5029)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_maketables_free_8`](../text.lm2#L5046):**

```lm2
text.regex\pcre2\pcre2_maketables_free_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_maketables.c:168 (pcre2_maketables_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5040) · [pcre2_maketables.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_maketables.c&lang=ru#line-168) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5040](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5040)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_match_16`](../text.lm2#L4290):**

```lm2
text.regex\pcre2\pcre2_match_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

**Реализация C:** [pcre2_match.c:6973 (pcre2_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4263) · [pcre2_match.c:6973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4263)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_match_32`](../text.lm2#L4415):**

```lm2
text.regex\pcre2\pcre2_match_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

**Реализация C:** [pcre2_match.c:6973 (pcre2_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4388) · [pcre2_match.c:6973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4388](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4388)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_match_8`](../text.lm2#L4600):**

```lm2
text.regex\pcre2\pcre2_match_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7)
```

**Реализация C:** [pcre2_match.c:6973 (pcre2_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4573) · [pcre2_match.c:6973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match.c&lang=ru#line-6973) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4573)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_match_context_copy_16`](../text.lm2#L6415):**

```lm2
text.regex\pcre2\pcre2_match_context_copy_16(input_arg1)
```

**Реализация C:** [pcre2_context.c:255 (pcre2_match_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6410) · [pcre2_context.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6410](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6410)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_match_context_copy_32`](../text.lm2#L6433):**

```lm2
text.regex\pcre2\pcre2_match_context_copy_32(input_arg1)
```

**Реализация C:** [pcre2_context.c:255 (pcre2_match_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6428) · [pcre2_context.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6428)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_match_context_copy_8`](../text.lm2#L6451):**

```lm2
text.regex\pcre2\pcre2_match_context_copy_8(input_arg1)
```

**Реализация C:** [pcre2_context.c:255 (pcre2_match_context_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6446) · [pcre2_context.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-255) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6446](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6446)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_match_context_create_16`](../text.lm2#L6247):**

```lm2
text.regex\pcre2\pcre2_match_context_create_16(input_arg1)
```

**Реализация C:** [pcre2_context.c:184 (pcre2_match_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6242) · [pcre2_context.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6242)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_match_context_create_32`](../text.lm2#L6306):**

```lm2
text.regex\pcre2\pcre2_match_context_create_32(input_arg1)
```

**Реализация C:** [pcre2_context.c:184 (pcre2_match_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6301) · [pcre2_context.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6301)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_match_context_create_8`](../text.lm2#L6365):**

```lm2
text.regex\pcre2\pcre2_match_context_create_8(input_arg1)
```

**Реализация C:** [pcre2_context.c:184 (pcre2_match_context_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6360) · [pcre2_context.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-184) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6360)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_match_context_free_16`](../text.lm2#L6423):**

```lm2
text.regex\pcre2\pcre2_match_context_free_16(input_arg1)
```

**Реализация C:** [pcre2_context.c:299 (pcre2_match_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6419) · [pcre2_context.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6419](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6419)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_match_context_free_32`](../text.lm2#L6441):**

```lm2
text.regex\pcre2\pcre2_match_context_free_32(input_arg1)
```

**Реализация C:** [pcre2_context.c:299 (pcre2_match_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6437) · [pcre2_context.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6437)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_match_context_free_8`](../text.lm2#L6459):**

```lm2
text.regex\pcre2\pcre2_match_context_free_8(input_arg1)
```

**Реализация C:** [pcre2_context.c:299 (pcre2_match_context_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6455) · [pcre2_context.c:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-299) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6455)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_match_data_create_16`](../text.lm2#L5949):**

```lm2
text.regex\pcre2\pcre2_match_data_create_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5942) · [pcre2_match_data.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5942)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_match_data_create_32`](../text.lm2#L5961):**

```lm2
text.regex\pcre2\pcre2_match_data_create_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5954) · [pcre2_match_data.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5954](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5954)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_match_data_create_8`](../text.lm2#L5973):**

```lm2
text.regex\pcre2\pcre2_match_data_create_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_match_data.c:54 (pcre2_match_data_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5966) · [pcre2_match_data.c:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-54) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5966)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_match_data_create_from_pattern_16`](../text.lm2#L4317):**

```lm2
text.regex\pcre2\pcre2_match_data_create_from_pattern_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4310) · [pcre2_match_data.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4310)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_match_data_create_from_pattern_32`](../text.lm2#L4472):**

```lm2
text.regex\pcre2\pcre2_match_data_create_from_pattern_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4465) · [pcre2_match_data.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4465)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_match_data_create_from_pattern_8`](../text.lm2#L4627):**

```lm2
text.regex\pcre2\pcre2_match_data_create_from_pattern_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_match_data.c:81 (pcre2_match_data_create_from_pattern)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4620) · [pcre2_match_data.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-81) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4620)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_match_data_free_16`](../text.lm2#L6514):**

```lm2
text.regex\pcre2\pcre2_match_data_free_16(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6510) · [pcre2_match_data.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6510)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_match_data_free_32`](../text.lm2#L6569):**

```lm2
text.regex\pcre2\pcre2_match_data_free_32(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6565) · [pcre2_match_data.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6565)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_match_data_free_8`](../text.lm2#L6624):**

```lm2
text.regex\pcre2\pcre2_match_data_free_8(input_arg1)
```

**Реализация C:** [pcre2_match_data.c:97 (pcre2_match_data_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6620) · [pcre2_match_data.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_data.c&lang=ru#line-97) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6620)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_next_match_16`](../text.lm2#L5468):**

```lm2
text.regex\pcre2\pcre2_next_match_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_match_next.c:97 (pcre2_next_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5459) · [pcre2_match_next.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5459](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5459)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_next_match_32`](../text.lm2#L5588):**

```lm2
text.regex\pcre2\pcre2_next_match_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_match_next.c:97 (pcre2_next_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5579) · [pcre2_match_next.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5579)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_next_match_8`](../text.lm2#L5708):**

```lm2
text.regex\pcre2\pcre2_next_match_8(input_arg1 input_arg2 input_arg3)
```

<a id="worked-capi_973b8559d04fec29"></a>
**Пример на LMX · `pcre2_next_match_8`**

Сверим ответ `pcre2_next_match_8` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := text.regex\pcre2\pcre2_next_match_8(inputPcre2MatchData81 inputSizeT2 inputUint32T3)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [pcre2_match_next.c:97 (pcre2_next_match)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5699) · [pcre2_match_next.c:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_match_next.c&lang=ru#line-97) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5699)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_pattern_convert_16`](../text.lm2#L3990):**

```lm2
text.regex\pcre2\pcre2_pattern_convert_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**Реализация C:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:3973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3973) · [pcre2_convert.c:1117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:3973](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3973)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_pattern_convert_32`](../text.lm2#L4032):**

```lm2
text.regex\pcre2\pcre2_pattern_convert_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**Реализация C:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4015) · [pcre2_convert.c:1117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4015)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_pattern_convert_8`](../text.lm2#L4074):**

```lm2
text.regex\pcre2\pcre2_pattern_convert_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6)
```

**Реализация C:** [pcre2_convert.c:1117 (pcre2_pattern_convert)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4057) · [pcre2_convert.c:1117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_convert.c&lang=ru#line-1117) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4057](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4057)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_pattern_info_16`](../text.lm2#L4331):**

```lm2
text.regex\pcre2\pcre2_pattern_info_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4322](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4322) · [pcre2_pattern_info.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4322](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4322)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_pattern_info_32`](../text.lm2#L4486):**

```lm2
text.regex\pcre2\pcre2_pattern_info_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4477) · [pcre2_pattern_info.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4477)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_pattern_info_8`](../text.lm2#L4641):**

```lm2
text.regex\pcre2\pcre2_pattern_info_8(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_pattern_info.c:62 (pcre2_pattern_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4632) · [pcre2_pattern_info.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_pattern_info.c&lang=ru#line-62) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4632)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_regcomp`](../text.lm2#L5874):**

```lm2
text.regex\pcre2\pcre2_regcomp(input_arg1 input_arg2 input_arg3)
```

<details>
<summary>Подробности из документации библиотеки</summary>

argument:
preg указывает на structure для записи шаблона скомпилированного выражения шаблон для компиляции flag компиляции cflags

</details>

**Реализация C:** [pcre2posix.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-278)

Источник: [pcre2posix.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-267) · [pcre2posix.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=ru#line-153) · [LMX adapter: text.lm2:5861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5861) · [pcre2posix.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=ru#line-159) · [LMX adapter: text.lm2:5861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5861) · [pcre2posix.c:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-269) · [pcre2posix.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-270) · [pcre2posix.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-271)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_regerror`](../text.lm2#L4134):**

```lm2
text.regex\pcre2\pcre2_regerror(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2posix.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-199)

Источник: [pcre2posix.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-194) · [pcre2posix.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=ru#line-162) · [LMX adapter: text.lm2:4121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4121) · [pcre2posix.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-199)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_regexec`](../text.lm2#L4659):**

```lm2
text.regex\pcre2\pcre2_regexec(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**Реализация C:** [pcre2posix.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-355)

Источник: [pcre2posix.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=ru#line-160) · [LMX adapter: text.lm2:4646](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4646) · [pcre2posix.c:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-355)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_regfree`](../text.lm2#L6663):**

```lm2
text.regex\pcre2\pcre2_regfree(input_arg1)
```

**Реализация C:** [pcre2posix.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-255)

Источник: [pcre2posix.c:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-250) · [pcre2posix.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.h&lang=ru#line-163) · [LMX adapter: text.lm2:6656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6656) · [pcre2posix.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2posix.c&lang=ru#line-255)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_serialize_decode_16`](../text.lm2#L5824):**

```lm2
text.regex\pcre2\pcre2_serialize_decode_16(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5813) · [pcre2_serialize.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5813)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_serialize_decode_32`](../text.lm2#L5840):**

```lm2
text.regex\pcre2\pcre2_serialize_decode_32(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5829) · [pcre2_serialize.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5829)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_serialize_decode_8`](../text.lm2#L5856):**

```lm2
text.regex\pcre2\pcre2_serialize_decode_8(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_serialize.c:161 (pcre2_serialize_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5845) · [pcre2_serialize.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-161) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5845](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5845)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_serialize_encode_16`](../text.lm2#L5772):**

```lm2
text.regex\pcre2\pcre2_serialize_encode_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**Реализация C:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5759) · [pcre2_serialize.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5759](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5759)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_serialize_encode_32`](../text.lm2#L5790):**

```lm2
text.regex\pcre2\pcre2_serialize_encode_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**Реализация C:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5777) · [pcre2_serialize.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5777](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5777)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_serialize_encode_8`](../text.lm2#L5808):**

```lm2
text.regex\pcre2\pcre2_serialize_encode_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5)
```

**Реализация C:** [pcre2_serialize.c:70 (pcre2_serialize_encode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5795) · [pcre2_serialize.c:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-70) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5795)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_serialize_free_16`](../text.lm2#L6672):**

```lm2
text.regex\pcre2\pcre2_serialize_free_16(input_arg1)
```

**Реализация C:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6668) · [pcre2_serialize.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6668)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_serialize_free_32`](../text.lm2#L6677):**

```lm2
text.regex\pcre2\pcre2_serialize_free_32(input_arg1)
```

**Реализация C:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6668) · [pcre2_serialize.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6668)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_serialize_free_8`](../text.lm2#L6682):**

```lm2
text.regex\pcre2\pcre2_serialize_free_8(input_arg1)
```

**Реализация C:** [pcre2_serialize.c:286 (pcre2_serialize_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6668) · [pcre2_serialize.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-286) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6668)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_serialize_get_number_of_codes_16`](../text.lm2#L3938):**

```lm2
text.regex\pcre2\pcre2_serialize_get_number_of_codes_16(input_arg1)
```

**Реализация C:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:3933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3933) · [pcre2_serialize.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:3933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3933)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_serialize_get_number_of_codes_32`](../text.lm2#L3943):**

```lm2
text.regex\pcre2\pcre2_serialize_get_number_of_codes_32(input_arg1)
```

**Реализация C:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:3933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3933) · [pcre2_serialize.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:3933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3933)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_serialize_get_number_of_codes_8`](../text.lm2#L3948):**

```lm2
text.regex\pcre2\pcre2_serialize_get_number_of_codes_8(input_arg1)
```

<a id="worked-capi_5be393a8d5a237f2"></a>
**Пример на LMX · `pcre2_serialize_get_number_of_codes_8`**

Сравним результат `pcre2_serialize_get_number_of_codes_8` с порогом 16, включая саму границу.

```lm2
measured :int32_t text.regex\pcre2\pcre2_serialize_get_number_of_codes_8(inputUint8TPtr1)
atLeast16 :int (measured >= 16)
```

При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

**Реализация C:** [pcre2_serialize.c:268 (pcre2_serialize_get_number_of_codes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:3933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3933) · [pcre2_serialize.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_serialize.c&lang=ru#line-268) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:3933](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-3933)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_bsr_16`](../text.lm2#L4751):**

```lm2
text.regex\pcre2\pcre2_set_bsr_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:334 (pcre2_set_bsr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4744) · [pcre2_context.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4744)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_bsr_32`](../text.lm2#L4837):**

```lm2
text.regex\pcre2\pcre2_set_bsr_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:334 (pcre2_set_bsr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4830) · [pcre2_context.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4830)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_bsr_8`](../text.lm2#L4923):**

```lm2
text.regex\pcre2\pcre2_set_bsr_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:334 (pcre2_set_bsr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4916) · [pcre2_context.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-334) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4916)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_callout_16`](../text.lm2#L5074):**

```lm2
text.regex\pcre2\pcre2_set_callout_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:447 (pcre2_set_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5064) · [pcre2_context.c:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5064)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_callout_32`](../text.lm2#L5190):**

```lm2
text.regex\pcre2\pcre2_set_callout_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:447 (pcre2_set_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5180) · [pcre2_context.c:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5180](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5180)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_callout_8`](../text.lm2#L5306):**

```lm2
text.regex\pcre2\pcre2_set_callout_8(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:447 (pcre2_set_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5296) · [pcre2_context.c:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-447) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5296)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_character_tables_16`](../text.lm2#L4707):**

```lm2
text.regex\pcre2\pcre2_set_character_tables_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:326 (pcre2_set_character_tables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4700) · [pcre2_context.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4700](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4700)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_character_tables_32`](../text.lm2#L4793):**

```lm2
text.regex\pcre2\pcre2_set_character_tables_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:326 (pcre2_set_character_tables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4786) · [pcre2_context.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4786)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_character_tables_8`](../text.lm2#L4879):**

```lm2
text.regex\pcre2\pcre2_set_character_tables_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:326 (pcre2_set_character_tables)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4872) · [pcre2_context.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-326) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4872](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4872)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_compile_extra_options_16`](../text.lm2#L4757):**

```lm2
text.regex\pcre2\pcre2_set_compile_extra_options_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4744) · [pcre2_context.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4744)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_compile_extra_options_32`](../text.lm2#L4843):**

```lm2
text.regex\pcre2\pcre2_set_compile_extra_options_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4830) · [pcre2_context.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4830)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_compile_extra_options_8`](../text.lm2#L4929):**

```lm2
text.regex\pcre2\pcre2_set_compile_extra_options_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:396 (pcre2_set_compile_extra_options)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4916) · [pcre2_context.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-396) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4916)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_compile_recursion_guard_16`](../text.lm2#L4721):**

```lm2
text.regex\pcre2\pcre2_set_compile_recursion_guard_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4712) · [pcre2_context.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4712)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_compile_recursion_guard_32`](../text.lm2#L4807):**

```lm2
text.regex\pcre2\pcre2_set_compile_recursion_guard_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4798) · [pcre2_context.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4798)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_compile_recursion_guard_8`](../text.lm2#L4893):**

```lm2
text.regex\pcre2\pcre2_set_compile_recursion_guard_8(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:403 (pcre2_set_compile_recursion_guard)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4884) · [pcre2_context.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-403) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4884)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_depth_limit_16`](../text.lm2#L5144):**

```lm2
text.regex\pcre2\pcre2_set_depth_limit_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5137) · [pcre2_context.c:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5137)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_depth_limit_32`](../text.lm2#L5260):**

```lm2
text.regex\pcre2\pcre2_set_depth_limit_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5253) · [pcre2_context.c:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5253)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_depth_limit_8`](../text.lm2#L5376):**

```lm2
text.regex\pcre2\pcre2_set_depth_limit_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:491 (pcre2_set_depth_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5369) · [pcre2_context.c:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-491) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5369)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_glob_escape_16`](../text.lm2#L4966):**

```lm2
text.regex\pcre2\pcre2_set_glob_escape_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4958) · [pcre2_context.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4958)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_glob_escape_32`](../text.lm2#L4986):**

```lm2
text.regex\pcre2\pcre2_set_glob_escape_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4978) · [pcre2_context.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4978)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_glob_escape_8`](../text.lm2#L5006):**

```lm2
text.regex\pcre2\pcre2_set_glob_escape_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:548 (pcre2_set_glob_escape)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4998) · [pcre2_context.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-548) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4998)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_glob_separator_16`](../text.lm2#L4973):**

```lm2
text.regex\pcre2\pcre2_set_glob_separator_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4958) · [pcre2_context.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4958)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_glob_separator_32`](../text.lm2#L4993):**

```lm2
text.regex\pcre2\pcre2_set_glob_separator_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4978) · [pcre2_context.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4978)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_glob_separator_8`](../text.lm2#L5013):**

```lm2
text.regex\pcre2\pcre2_set_glob_separator_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:529 (pcre2_set_glob_separator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4998) · [pcre2_context.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-529) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4998)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_heap_limit_16`](../text.lm2#L5150):**

```lm2
text.regex\pcre2\pcre2_set_heap_limit_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5137) · [pcre2_context.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5137)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_heap_limit_32`](../text.lm2#L5266):**

```lm2
text.regex\pcre2\pcre2_set_heap_limit_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5253) · [pcre2_context.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5253)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_heap_limit_8`](../text.lm2#L5382):**

```lm2
text.regex\pcre2\pcre2_set_heap_limit_8(input_arg1 input_arg2)
```

<a id="worked-capi_569b3ecf5fe62978"></a>
**Пример на LMX · `pcre2_set_heap_limit_8`**

Сверим ответ `pcre2_set_heap_limit_8` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := text.regex\pcre2\pcre2_set_heap_limit_8(inputPcre2MatchContext81 inputUint32T2)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [pcre2_context.c:477 (pcre2_set_heap_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5369) · [pcre2_context.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-477) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5369)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_match_limit_16`](../text.lm2#L5156):**

```lm2
text.regex\pcre2\pcre2_set_match_limit_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:484 (pcre2_set_match_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5137) · [pcre2_context.c:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5137)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_match_limit_32`](../text.lm2#L5272):**

```lm2
text.regex\pcre2\pcre2_set_match_limit_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:484 (pcre2_set_match_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5253) · [pcre2_context.c:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5253)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_match_limit_8`](../text.lm2#L5388):**

```lm2
text.regex\pcre2\pcre2_set_match_limit_8(input_arg1 input_arg2)
```

<a id="worked-capi_dafba33fdb91c090"></a>
**Пример на LMX · `pcre2_set_match_limit_8`**

Сверим ответ `pcre2_set_match_limit_8` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := text.regex\pcre2\pcre2_set_match_limit_8(inputPcre2MatchContext81 inputUint32T2)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [pcre2_context.c:484 (pcre2_set_match_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5369) · [pcre2_context.c:484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-484) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5369)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_max_pattern_compiled_length_16`](../text.lm2#L4733):**

```lm2
text.regex\pcre2\pcre2_set_max_pattern_compiled_length_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4726) · [pcre2_context.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4726)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_max_pattern_compiled_length_32`](../text.lm2#L4819):**

```lm2
text.regex\pcre2\pcre2_set_max_pattern_compiled_length_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4812) · [pcre2_context.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4812)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_max_pattern_compiled_length_8`](../text.lm2#L4905):**

```lm2
text.regex\pcre2\pcre2_set_max_pattern_compiled_length_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:356 (pcre2_set_max_pattern_compiled_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4898) · [pcre2_context.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-356) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4898)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_max_pattern_length_16`](../text.lm2#L4739):**

```lm2
text.regex\pcre2\pcre2_set_max_pattern_length_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4726) · [pcre2_context.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4726)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_max_pattern_length_32`](../text.lm2#L4825):**

```lm2
text.regex\pcre2\pcre2_set_max_pattern_length_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4812) · [pcre2_context.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4812)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_max_pattern_length_8`](../text.lm2#L4911):**

```lm2
text.regex\pcre2\pcre2_set_max_pattern_length_8(input_arg1 input_arg2)
```

<a id="worked-capi_fe4106436edcfb85"></a>
**Пример на LMX · `pcre2_set_max_pattern_length_8`**

Сверим ответ `pcre2_set_max_pattern_length_8` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := text.regex\pcre2\pcre2_set_max_pattern_length_8(inputPcre2CompileContext81 inputSizeT2)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [pcre2_context.c:349 (pcre2_set_max_pattern_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4898) · [pcre2_context.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-349) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4898)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_max_varlookbehind_16`](../text.lm2#L4763):**

```lm2
text.regex\pcre2\pcre2_set_max_varlookbehind_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4744) · [pcre2_context.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4744)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_max_varlookbehind_32`](../text.lm2#L4849):**

```lm2
text.regex\pcre2\pcre2_set_max_varlookbehind_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4830) · [pcre2_context.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4830)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_max_varlookbehind_8`](../text.lm2#L4935):**

```lm2
text.regex\pcre2\pcre2_set_max_varlookbehind_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:382 (pcre2_set_max_varlookbehind)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4916) · [pcre2_context.c:382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-382) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4916)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_newline_16`](../text.lm2#L4769):**

```lm2
text.regex\pcre2\pcre2_set_newline_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:363 (pcre2_set_newline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4744) · [pcre2_context.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4744)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_newline_32`](../text.lm2#L4855):**

```lm2
text.regex\pcre2\pcre2_set_newline_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:363 (pcre2_set_newline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4830) · [pcre2_context.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4830)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_newline_8`](../text.lm2#L4941):**

```lm2
text.regex\pcre2\pcre2_set_newline_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:363 (pcre2_set_newline)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4916) · [pcre2_context.c:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-363) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4916)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_offset_limit_16`](../text.lm2#L5132):**

```lm2
text.regex\pcre2\pcre2_set_offset_limit_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5125) · [pcre2_context.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5125](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5125)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_offset_limit_32`](../text.lm2#L5248):**

```lm2
text.regex\pcre2\pcre2_set_offset_limit_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5241) · [pcre2_context.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5241)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_offset_limit_8`](../text.lm2#L5364):**

```lm2
text.regex\pcre2\pcre2_set_offset_limit_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:498 (pcre2_set_offset_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5357](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5357) · [pcre2_context.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-498) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5357](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5357)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_optimize_16`](../text.lm2#L4775):**

```lm2
text.regex\pcre2\pcre2_set_optimize_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:412 (pcre2_set_optimize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4744) · [pcre2_context.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4744)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_optimize_32`](../text.lm2#L4861):**

```lm2
text.regex\pcre2\pcre2_set_optimize_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:412 (pcre2_set_optimize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4830) · [pcre2_context.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4830)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_optimize_8`](../text.lm2#L4947):**

```lm2
text.regex\pcre2\pcre2_set_optimize_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:412 (pcre2_set_optimize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4916) · [pcre2_context.c:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-412) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4916)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_parens_nest_limit_16`](../text.lm2#L4781):**

```lm2
text.regex\pcre2\pcre2_set_parens_nest_limit_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4744) · [pcre2_context.c:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4744](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4744)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_parens_nest_limit_32`](../text.lm2#L4867):**

```lm2
text.regex\pcre2\pcre2_set_parens_nest_limit_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4830) · [pcre2_context.c:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4830](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4830)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_parens_nest_limit_8`](../text.lm2#L4953):**

```lm2
text.regex\pcre2\pcre2_set_parens_nest_limit_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:389 (pcre2_set_parens_nest_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4916) · [pcre2_context.c:389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-389) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4916](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4916)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_recursion_limit_16`](../text.lm2#L5162):**

```lm2
text.regex\pcre2\pcre2_set_recursion_limit_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5137) · [pcre2_context.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5137)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_recursion_limit_32`](../text.lm2#L5278):**

```lm2
text.regex\pcre2\pcre2_set_recursion_limit_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5253) · [pcre2_context.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5253)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_recursion_limit_8`](../text.lm2#L5394):**

```lm2
text.regex\pcre2\pcre2_set_recursion_limit_8(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_context.c:508 (pcre2_set_recursion_limit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5369) · [pcre2_context.c:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-508) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5369)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_recursion_memory_management_16`](../text.lm2#L5090):**

```lm2
text.regex\pcre2\pcre2_set_recursion_memory_management_16(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5079) · [pcre2_context.c:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5079)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_recursion_memory_management_32`](../text.lm2#L5206):**

```lm2
text.regex\pcre2\pcre2_set_recursion_memory_management_32(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5195) · [pcre2_context.c:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5195)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_recursion_memory_management_8`](../text.lm2#L5322):**

```lm2
text.regex\pcre2\pcre2_set_recursion_memory_management_8(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_context.c:514 (pcre2_set_recursion_memory_management)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5311) · [pcre2_context.c:514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-514) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5311)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_substitute_callout_16`](../text.lm2#L5105):**

```lm2
text.regex\pcre2\pcre2_set_substitute_callout_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5095) · [pcre2_context.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5095)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_substitute_callout_32`](../text.lm2#L5221):**

```lm2
text.regex\pcre2\pcre2_set_substitute_callout_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5211) · [pcre2_context.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5211)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_substitute_callout_8`](../text.lm2#L5337):**

```lm2
text.regex\pcre2\pcre2_set_substitute_callout_8(input_arg1 input_arg2 input_arg3)
```

<a id="worked-capi_b56faff9bfddc8d7"></a>
**Пример на LMX · `pcre2_set_substitute_callout_8`**

Сверим ответ `pcre2_set_substitute_callout_8` с контрольным значением `expected` того же типа.

```lm2
int:
    observed := text.regex\pcre2\pcre2_set_substitute_callout_8(inputPcre2MatchContext81 inputPcre2SetSubstituteCallout8Arg2Callback2 arg3)
    matches := observed = expected
```

Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

**Реализация C:** [pcre2_context.c:456 (pcre2_set_substitute_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5327) · [pcre2_context.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-456) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5327)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_substitute_case_callout_16`](../text.lm2#L5120):**

```lm2
text.regex\pcre2\pcre2_set_substitute_case_callout_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5110) · [pcre2_context.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5110)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_substitute_case_callout_32`](../text.lm2#L5236):**

```lm2
text.regex\pcre2\pcre2_set_substitute_case_callout_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5226) · [pcre2_context.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5226)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_set_substitute_case_callout_8`](../text.lm2#L5352):**

```lm2
text.regex\pcre2\pcre2_set_substitute_case_callout_8(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_context.c:466 (pcre2_set_substitute_case_callout)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5342) · [pcre2_context.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_context.c&lang=ru#line-466) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5342](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5342)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substitute_16`](../text.lm2#L4258):**

```lm2
text.regex\pcre2\pcre2_substitute_16(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
```

**Реализация C:** [pcre2_substitute.c:743 (pcre2_substitute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4233) · [pcre2_substitute.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4233)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substitute_32`](../text.lm2#L4445):**

```lm2
text.regex\pcre2\pcre2_substitute_32(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
```

**Реализация C:** [pcre2_substitute.c:743 (pcre2_substitute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4420) · [pcre2_substitute.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4420](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4420)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substitute_8`](../text.lm2#L4568):**

```lm2
text.regex\pcre2\pcre2_substitute_8(input_arg1 input_arg2 input_arg3 input_arg4 input_arg5 input_arg6 input_arg7 input_arg8 input_arg9 input_arg10 input_arg11)
```

**Реализация C:** [pcre2_substitute.c:743 (pcre2_substitute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4543) · [pcre2_substitute.c:743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substitute.c&lang=ru#line-743) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4543)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_copy_byname_16`](../text.lm2#L5410):**

```lm2
text.regex\pcre2\pcre2_substring_copy_byname_16(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5399) · [pcre2_substring.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5399)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_copy_byname_32`](../text.lm2#L5530):**

```lm2
text.regex\pcre2\pcre2_substring_copy_byname_32(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5519) · [pcre2_substring.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5519)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_copy_byname_8`](../text.lm2#L5650):**

```lm2
text.regex\pcre2\pcre2_substring_copy_byname_8(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:69 (pcre2_substring_copy_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5639) · [pcre2_substring.c:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-69) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5639](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5639)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_copy_bynumber_16`](../text.lm2#L5484):**

```lm2
text.regex\pcre2\pcre2_substring_copy_bynumber_16(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5473) · [pcre2_substring.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5473)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_copy_bynumber_32`](../text.lm2#L5604):**

```lm2
text.regex\pcre2\pcre2_substring_copy_bynumber_32(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5593) · [pcre2_substring.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5593](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5593)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_copy_bynumber_8`](../text.lm2#L5724):**

```lm2
text.regex\pcre2\pcre2_substring_copy_bynumber_8(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:117 (pcre2_substring_copy_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5713) · [pcre2_substring.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-117) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5713)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_free_16`](../text.lm2#L5987):**

```lm2
text.regex\pcre2\pcre2_substring_free_16(input_arg1)
```

**Реализация C:** [pcre2_substring.c:238 (pcre2_substring_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5978) · [pcre2_substring.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5978)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_free_32`](../text.lm2#L6001):**

```lm2
text.regex\pcre2\pcre2_substring_free_32(input_arg1)
```

**Реализация C:** [pcre2_substring.c:238 (pcre2_substring_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5992) · [pcre2_substring.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5992](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5992)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_free_8`](../text.lm2#L6015):**

```lm2
text.regex\pcre2\pcre2_substring_free_8(input_arg1)
```

**Реализация C:** [pcre2_substring.c:238 (pcre2_substring_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6006) · [pcre2_substring.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-238) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6006)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_get_byname_16`](../text.lm2#L5426):**

```lm2
text.regex\pcre2\pcre2_substring_get_byname_16(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5415) · [pcre2_substring.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5415)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_get_byname_32`](../text.lm2#L5546):**

```lm2
text.regex\pcre2\pcre2_substring_get_byname_32(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5535) · [pcre2_substring.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5535](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5535)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_get_byname_8`](../text.lm2#L5666):**

```lm2
text.regex\pcre2\pcre2_substring_get_byname_8(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:157 (pcre2_substring_get_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5655) · [pcre2_substring.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-157) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5655](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5655)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_get_bynumber_16`](../text.lm2#L5500):**

```lm2
text.regex\pcre2\pcre2_substring_get_bynumber_16(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5489) · [pcre2_substring.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5489](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5489)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_get_bynumber_32`](../text.lm2#L5620):**

```lm2
text.regex\pcre2\pcre2_substring_get_bynumber_32(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5609) · [pcre2_substring.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5609)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_get_bynumber_8`](../text.lm2#L5740):**

```lm2
text.regex\pcre2\pcre2_substring_get_bynumber_8(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:205 (pcre2_substring_get_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5729) · [pcre2_substring.c:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-205) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5729)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_length_byname_16`](../text.lm2#L5440):**

```lm2
text.regex\pcre2\pcre2_substring_length_byname_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5431) · [pcre2_substring.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5431)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_length_byname_32`](../text.lm2#L5560):**

```lm2
text.regex\pcre2\pcre2_substring_length_byname_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5551) · [pcre2_substring.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5551](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5551)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_length_byname_8`](../text.lm2#L5680):**

```lm2
text.regex\pcre2\pcre2_substring_length_byname_8(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_substring.c:265 (pcre2_substring_length_byname)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5671) · [pcre2_substring.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-265) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5671](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5671)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_length_bynumber_16`](../text.lm2#L5514):**

```lm2
text.regex\pcre2\pcre2_substring_length_bynumber_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5505) · [pcre2_substring.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5505)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_length_bynumber_32`](../text.lm2#L5634):**

```lm2
text.regex\pcre2\pcre2_substring_length_bynumber_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5625) · [pcre2_substring.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5625](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5625)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_length_bynumber_8`](../text.lm2#L5754):**

```lm2
text.regex\pcre2\pcre2_substring_length_bynumber_8(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_substring.c:313 (pcre2_substring_length_bynumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5745) · [pcre2_substring.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-313) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5745)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_list_free_16`](../text.lm2#L6633):**

```lm2
text.regex\pcre2\pcre2_substring_list_free_16(input_arg1)
```

**Реализация C:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:6629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6629) · [pcre2_substring.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6629)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_list_free_32`](../text.lm2#L6642):**

```lm2
text.regex\pcre2\pcre2_substring_list_free_32(input_arg1)
```

**Реализация C:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:6638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6638) · [pcre2_substring.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6638)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_list_free_8`](../text.lm2#L6651):**

```lm2
text.regex\pcre2\pcre2_substring_list_free_8(input_arg1)
```

**Реализация C:** [pcre2_substring.c:452 (pcre2_substring_list_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:6647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6647) · [pcre2_substring.c:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-452) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:6647](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-6647)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_list_get_16`](../text.lm2#L5454):**

```lm2
text.regex\pcre2\pcre2_substring_list_get_16(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:5445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5445) · [pcre2_substring.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5445](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5445)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_list_get_32`](../text.lm2#L5574):**

```lm2
text.regex\pcre2\pcre2_substring_list_get_32(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:5565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5565) · [pcre2_substring.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5565)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_list_get_8`](../text.lm2#L5694):**

```lm2
text.regex\pcre2\pcre2_substring_list_get_8(input_arg1 input_arg2 input_arg3)
```

**Реализация C:** [pcre2_substring.c:379 (pcre2_substring_list_get)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:5685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5685) · [pcre2_substring.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-379) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:5685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-5685)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_nametable_scan_16`](../text.lm2#L4203):**

```lm2
text.regex\pcre2\pcre2_substring_nametable_scan_16(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4193) · [pcre2_substring.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4193)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_nametable_scan_32`](../text.lm2#L4358):**

```lm2
text.regex\pcre2\pcre2_substring_nametable_scan_32(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4348) · [pcre2_substring.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4348)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_nametable_scan_8`](../text.lm2#L4513):**

```lm2
text.regex\pcre2\pcre2_substring_nametable_scan_8(input_arg1 input_arg2 input_arg3 input_arg4)
```

**Реализация C:** [pcre2_substring.c:487 (pcre2_substring_nametable_scan)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4503) · [pcre2_substring.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-487) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4503](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4503)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_number_from_name_16`](../text.lm2#L4188):**

```lm2
text.regex\pcre2\pcre2_substring_number_from_name_16(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548)

Источник: [pcre2.h.in:1026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1026) · [LMX adapter: text.lm2:4181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4181) · [pcre2_substring.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4181)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_number_from_name_32`](../text.lm2#L4343):**

```lm2
text.regex\pcre2\pcre2_substring_number_from_name_32(input_arg1 input_arg2)
```

**Реализация C:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548)

Источник: [pcre2.h.in:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1030) · [LMX adapter: text.lm2:4336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4336) · [pcre2_substring.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4336](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4336)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)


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

**Форма вызова [`pcre2_substring_number_from_name_8`](../text.lm2#L4498):**

```lm2
text.regex\pcre2\pcre2_substring_number_from_name_8(input_arg1 input_arg2)
```

<a id="worked-capi_5cae0161a2c56c27"></a>
**Пример на LMX · `pcre2_substring_number_from_name_8`**

В регулярном выражении у одной группы захвата есть имя. Найдём по нему номер группы для последующего чтения совпадения.

```lm2
int:
    groupNumber := text.regex\pcre2\pcre2_substring_number_from_name_8(pattern groupName)
    found := groupNumber > 0
```

Положительное число обозначает номер группы. Если имя отсутствует или ему соответствуют разные номера, получим отрицательный код.

**Реализация C:** [pcre2_substring.c:548 (pcre2_substring_number_from_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548)

Источник: [pcre2.h.in:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.in&lang=ru#line-1022) · [LMX adapter: text.lm2:4491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4491) · [pcre2_substring.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2_substring.c&lang=ru#line-548) · [pcre2.h.generic:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpcre2%2Fsrc%2Fpcre2.h.generic&lang=ru#line-881) · [LMX adapter: text.lm2:4491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=ru#line-4491)

[По теме: Как regular expressions и parser раскрывают структуру текста](../../../../html/read.html?doc=html/reading/patterns-parsing.ru.md&lang=ru)
