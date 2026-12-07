# knowledge_extra:pcre2 — справка по методам

Закреплённая версия исходников: `10.49`. Лицензия: BSD-3-Clause WITH PCRE2-exception; сохранённые уведомления исходников JIT — BSD-2-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_23c1eb7aa47a22f9"></a>
## `pcre2_callout_enumerate_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_16 *` | Параметр исходного C-объявления. |
| `arg2` | `int ( * ) ( pcre2_callout_enumerate_block_16 * , void * )` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_callout_enumerate_16 ( const pcre2_code_16 * , int ( * ) ( pcre2_callout_enumerate_block_16 * , void * ) , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_callout_enumerate_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_47ed3fdbd3bbfa02"></a>
## `pcre2_callout_enumerate_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_32 *` | Параметр исходного C-объявления. |
| `arg2` | `int ( * ) ( pcre2_callout_enumerate_block_32 * , void * )` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_callout_enumerate_32 ( const pcre2_code_32 * , int ( * ) ( pcre2_callout_enumerate_block_32 * , void * ) , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_callout_enumerate_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6a832d44ea04d905"></a>
## `pcre2_callout_enumerate_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_8 *` | Параметр исходного C-объявления. |
| `arg2` | `int ( * ) ( pcre2_callout_enumerate_block_8 * , void * )` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_callout_enumerate_8 ( const pcre2_code_8 * , int ( * ) ( pcre2_callout_enumerate_block_8 * , void * ) , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_callout_enumerate_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d5e51d8f79f48ad7"></a>
## `pcre2_code_copy_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_16 *` | Параметр исходного C-объявления. |

```c
extern pcre2_code_16 * pcre2_code_copy_16 ( const pcre2_code_16 * )
```

**Native result:** `pcre2_code_16 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_code_copy_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b19e64325a37c4d5"></a>
## `pcre2_code_copy_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_32 *` | Параметр исходного C-объявления. |

```c
extern pcre2_code_32 * pcre2_code_copy_32 ( const pcre2_code_32 * )
```

**Native result:** `pcre2_code_32 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_code_copy_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ab5e736f4b9173a3"></a>
## `pcre2_code_copy_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_8 *` | Параметр исходного C-объявления. |

```c
extern pcre2_code_8 * pcre2_code_copy_8 ( const pcre2_code_8 * )
```

**Native result:** `pcre2_code_8 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_code_copy_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_60d83b46a3ef0d47"></a>
## `pcre2_code_copy_with_tables_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_16 *` | Параметр исходного C-объявления. |

```c
extern pcre2_code_16 * pcre2_code_copy_with_tables_16 ( const pcre2_code_16 * )
```

**Native result:** `pcre2_code_16 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_code_copy_with_tables_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_49be99c31e3dd2fb"></a>
## `pcre2_code_copy_with_tables_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_32 *` | Параметр исходного C-объявления. |

```c
extern pcre2_code_32 * pcre2_code_copy_with_tables_32 ( const pcre2_code_32 * )
```

**Native result:** `pcre2_code_32 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_code_copy_with_tables_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_24c9b02afbcaaca9"></a>
## `pcre2_code_copy_with_tables_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_8 *` | Параметр исходного C-объявления. |

```c
extern pcre2_code_8 * pcre2_code_copy_with_tables_8 ( const pcre2_code_8 * )
```

**Native result:** `pcre2_code_8 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_code_copy_with_tables_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_46e8a35be165211a"></a>
## `pcre2_code_free_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_code_16 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_code_free_16 ( pcre2_code_16 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_code_free_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_40b5e2ab1649f6df"></a>
## `pcre2_code_free_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_code_32 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_code_free_32 ( pcre2_code_32 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_code_free_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3964b79b85194e22"></a>
## `pcre2_code_free_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_code_8 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_code_free_8 ( pcre2_code_8 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_code_free_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fc5693ebe692ac93"></a>
## `pcre2_compile_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `PCRE2_SPTR16` | Параметр исходного C-объявления. |
| `arg2` | `size_t` | Параметр исходного C-объявления. |
| `arg3` | `uint32_t` | Параметр исходного C-объявления. |
| `arg4` | `int *` | Параметр исходного C-объявления. |
| `arg5` | `size_t *` | Параметр исходного C-объявления. |
| `arg6` | `pcre2_compile_context_16 *` | Параметр исходного C-объявления. |

```c
extern pcre2_code_16 * pcre2_compile_16 ( PCRE2_SPTR16 , size_t , uint32_t , int * , size_t * , pcre2_compile_context_16 * )
```

**Native result:** `pcre2_code_16 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_compile_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ce1271ec749975fd"></a>
## `pcre2_compile_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `PCRE2_SPTR32` | Параметр исходного C-объявления. |
| `arg2` | `size_t` | Параметр исходного C-объявления. |
| `arg3` | `uint32_t` | Параметр исходного C-объявления. |
| `arg4` | `int *` | Параметр исходного C-объявления. |
| `arg5` | `size_t *` | Параметр исходного C-объявления. |
| `arg6` | `pcre2_compile_context_32 *` | Параметр исходного C-объявления. |

```c
extern pcre2_code_32 * pcre2_compile_32 ( PCRE2_SPTR32 , size_t , uint32_t , int * , size_t * , pcre2_compile_context_32 * )
```

**Native result:** `pcre2_code_32 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_compile_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3b42b079f6eddae4"></a>
## `pcre2_compile_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `PCRE2_SPTR8` | Параметр исходного C-объявления. |
| `arg2` | `size_t` | Параметр исходного C-объявления. |
| `arg3` | `uint32_t` | Параметр исходного C-объявления. |
| `arg4` | `int *` | Параметр исходного C-объявления. |
| `arg5` | `size_t *` | Параметр исходного C-объявления. |
| `arg6` | `pcre2_compile_context_8 *` | Параметр исходного C-объявления. |

```c
extern pcre2_code_8 * pcre2_compile_8 ( PCRE2_SPTR8 , size_t , uint32_t , int * , size_t * , pcre2_compile_context_8 * )
```

**Native result:** `pcre2_code_8 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_compile_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6ede87d66fae9b64"></a>
## `pcre2_compile_context_copy_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_16 *` | Параметр исходного C-объявления. |

```c
extern pcre2_compile_context_16 * pcre2_compile_context_copy_16 ( pcre2_compile_context_16 * )
```

**Native result:** `pcre2_compile_context_16 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_compile_context_copy_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_68066e09cc1fb0a9"></a>
## `pcre2_compile_context_copy_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_32 *` | Параметр исходного C-объявления. |

```c
extern pcre2_compile_context_32 * pcre2_compile_context_copy_32 ( pcre2_compile_context_32 * )
```

**Native result:** `pcre2_compile_context_32 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_compile_context_copy_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f6da28bd15752f43"></a>
## `pcre2_compile_context_copy_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_8 *` | Параметр исходного C-объявления. |

```c
extern pcre2_compile_context_8 * pcre2_compile_context_copy_8 ( pcre2_compile_context_8 * )
```

**Native result:** `pcre2_compile_context_8 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_compile_context_copy_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1c183883f0c6e9ab"></a>
## `pcre2_compile_context_create_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_16 *` | Параметр исходного C-объявления. |

```c
extern pcre2_compile_context_16 * pcre2_compile_context_create_16 ( pcre2_general_context_16 * )
```

**Native result:** `pcre2_compile_context_16 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_compile_context_create_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4a7b424a6c29ddcf"></a>
## `pcre2_compile_context_create_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_32 *` | Параметр исходного C-объявления. |

```c
extern pcre2_compile_context_32 * pcre2_compile_context_create_32 ( pcre2_general_context_32 * )
```

**Native result:** `pcre2_compile_context_32 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_compile_context_create_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd811deca7129799"></a>
## `pcre2_compile_context_create_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_8 *` | Параметр исходного C-объявления. |

```c
extern pcre2_compile_context_8 * pcre2_compile_context_create_8 ( pcre2_general_context_8 * )
```

**Native result:** `pcre2_compile_context_8 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_compile_context_create_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f424479c390a09fd"></a>
## `pcre2_compile_context_free_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_16 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_compile_context_free_16 ( pcre2_compile_context_16 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_compile_context_free_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_171c2d389011cb72"></a>
## `pcre2_compile_context_free_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_32 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_compile_context_free_32 ( pcre2_compile_context_32 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_compile_context_free_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b712599bfae9ec0"></a>
## `pcre2_compile_context_free_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_8 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_compile_context_free_8 ( pcre2_compile_context_8 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_compile_context_free_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf97f661c9b673d3"></a>
## `pcre2_config_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Параметр исходного C-объявления. |
| `arg2` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_config_16 ( uint32_t , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_config_16(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c4df4574e8800ee9"></a>
## `pcre2_config_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Параметр исходного C-объявления. |
| `arg2` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_config_32 ( uint32_t , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_config_32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ab92873387d05efc"></a>
## `pcre2_config_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Параметр исходного C-объявления. |
| `arg2` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_config_8 ( uint32_t , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_config_8(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c8f4a4b0ecb9af2e"></a>
## `pcre2_convert_context_copy_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_convert_context_16 *` | Параметр исходного C-объявления. |

```c
extern pcre2_convert_context_16 * pcre2_convert_context_copy_16 ( pcre2_convert_context_16 * )
```

**Native result:** `pcre2_convert_context_16 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_convert_context_copy_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f301af3c0591d962"></a>
## `pcre2_convert_context_copy_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_convert_context_32 *` | Параметр исходного C-объявления. |

```c
extern pcre2_convert_context_32 * pcre2_convert_context_copy_32 ( pcre2_convert_context_32 * )
```

**Native result:** `pcre2_convert_context_32 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_convert_context_copy_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c21a470c62548377"></a>
## `pcre2_convert_context_copy_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_convert_context_8 *` | Параметр исходного C-объявления. |

```c
extern pcre2_convert_context_8 * pcre2_convert_context_copy_8 ( pcre2_convert_context_8 * )
```

**Native result:** `pcre2_convert_context_8 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_convert_context_copy_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4ccce1012d31fcfc"></a>
## `pcre2_convert_context_create_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_16 *` | Параметр исходного C-объявления. |

```c
extern pcre2_convert_context_16 * pcre2_convert_context_create_16 ( pcre2_general_context_16 * )
```

**Native result:** `pcre2_convert_context_16 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_convert_context_create_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_453d425367a13a1a"></a>
## `pcre2_convert_context_create_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_32 *` | Параметр исходного C-объявления. |

```c
extern pcre2_convert_context_32 * pcre2_convert_context_create_32 ( pcre2_general_context_32 * )
```

**Native result:** `pcre2_convert_context_32 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_convert_context_create_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9a828a3da29ca1d5"></a>
## `pcre2_convert_context_create_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_8 *` | Параметр исходного C-объявления. |

```c
extern pcre2_convert_context_8 * pcre2_convert_context_create_8 ( pcre2_general_context_8 * )
```

**Native result:** `pcre2_convert_context_8 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_convert_context_create_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3c5000505480370b"></a>
## `pcre2_convert_context_free_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_convert_context_16 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_convert_context_free_16 ( pcre2_convert_context_16 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_convert_context_free_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c94538699dc702c3"></a>
## `pcre2_convert_context_free_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_convert_context_32 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_convert_context_free_32 ( pcre2_convert_context_32 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_convert_context_free_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_112c45e7cb14e47d"></a>
## `pcre2_convert_context_free_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_convert_context_8 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_convert_context_free_8 ( pcre2_convert_context_8 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_convert_context_free_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a43970af5c7b0ff4"></a>
## `pcre2_converted_pattern_free_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `PCRE2_UCHAR16 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_converted_pattern_free_16 ( PCRE2_UCHAR16 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_converted_pattern_free_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e6da2839c8eddf66"></a>
## `pcre2_converted_pattern_free_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `PCRE2_UCHAR32 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_converted_pattern_free_32 ( PCRE2_UCHAR32 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_converted_pattern_free_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1a6f2081b677227b"></a>
## `pcre2_converted_pattern_free_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `PCRE2_UCHAR8 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_converted_pattern_free_8 ( PCRE2_UCHAR8 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_converted_pattern_free_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9053470de16475e8"></a>
## `pcre2_dfa_match_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_16 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR16` | Параметр исходного C-объявления. |
| `arg3` | `size_t` | Параметр исходного C-объявления. |
| `arg4` | `size_t` | Параметр исходного C-объявления. |
| `arg5` | `uint32_t` | Параметр исходного C-объявления. |
| `arg6` | `pcre2_match_data_16 *` | Параметр исходного C-объявления. |
| `arg7` | `pcre2_match_context_16 *` | Параметр исходного C-объявления. |
| `arg8` | `int *` | Параметр исходного C-объявления. |
| `arg9` | `size_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_dfa_match_16 ( const pcre2_code_16 * , PCRE2_SPTR16 , size_t , size_t , uint32_t , pcre2_match_data_16 * , pcre2_match_context_16 * , int * , size_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_dfa_match_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7; arg8 := input_arg8; arg9 := input_arg9)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9ead8ddccc6541ea"></a>
## `pcre2_dfa_match_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_32 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR32` | Параметр исходного C-объявления. |
| `arg3` | `size_t` | Параметр исходного C-объявления. |
| `arg4` | `size_t` | Параметр исходного C-объявления. |
| `arg5` | `uint32_t` | Параметр исходного C-объявления. |
| `arg6` | `pcre2_match_data_32 *` | Параметр исходного C-объявления. |
| `arg7` | `pcre2_match_context_32 *` | Параметр исходного C-объявления. |
| `arg8` | `int *` | Параметр исходного C-объявления. |
| `arg9` | `size_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_dfa_match_32 ( const pcre2_code_32 * , PCRE2_SPTR32 , size_t , size_t , uint32_t , pcre2_match_data_32 * , pcre2_match_context_32 * , int * , size_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_dfa_match_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7; arg8 := input_arg8; arg9 := input_arg9)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bdcda5bdfa8e25f2"></a>
## `pcre2_dfa_match_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_8 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR8` | Параметр исходного C-объявления. |
| `arg3` | `size_t` | Параметр исходного C-объявления. |
| `arg4` | `size_t` | Параметр исходного C-объявления. |
| `arg5` | `uint32_t` | Параметр исходного C-объявления. |
| `arg6` | `pcre2_match_data_8 *` | Параметр исходного C-объявления. |
| `arg7` | `pcre2_match_context_8 *` | Параметр исходного C-объявления. |
| `arg8` | `int *` | Параметр исходного C-объявления. |
| `arg9` | `size_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_dfa_match_8 ( const pcre2_code_8 * , PCRE2_SPTR8 , size_t , size_t , uint32_t , pcre2_match_data_8 * , pcre2_match_context_8 * , int * , size_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_dfa_match_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7; arg8 := input_arg8; arg9 := input_arg9)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a60d7dfb60bb9ee4"></a>
## `pcre2_general_context_copy_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_16 *` | Параметр исходного C-объявления. |

```c
extern pcre2_general_context_16 * pcre2_general_context_copy_16 ( pcre2_general_context_16 * )
```

**Native result:** `pcre2_general_context_16 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_general_context_copy_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cf13c67d8d8923b3"></a>
## `pcre2_general_context_copy_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_32 *` | Параметр исходного C-объявления. |

```c
extern pcre2_general_context_32 * pcre2_general_context_copy_32 ( pcre2_general_context_32 * )
```

**Native result:** `pcre2_general_context_32 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_general_context_copy_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7341db1fe9601a44"></a>
## `pcre2_general_context_copy_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_8 *` | Параметр исходного C-объявления. |

```c
extern pcre2_general_context_8 * pcre2_general_context_copy_8 ( pcre2_general_context_8 * )
```

**Native result:** `pcre2_general_context_8 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_general_context_copy_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_48301d6027a1abf6"></a>
## `pcre2_general_context_create_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `void * ( * ) ( size_t , void * )` | Параметр исходного C-объявления. |
| `arg2` | `void ( * ) ( void * , void * )` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern pcre2_general_context_16 * pcre2_general_context_create_16 ( void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )
```

**Native result:** `pcre2_general_context_16 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_general_context_create_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a466018561340e4a"></a>
## `pcre2_general_context_create_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `void * ( * ) ( size_t , void * )` | Параметр исходного C-объявления. |
| `arg2` | `void ( * ) ( void * , void * )` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern pcre2_general_context_32 * pcre2_general_context_create_32 ( void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )
```

**Native result:** `pcre2_general_context_32 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_general_context_create_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_226c8e13d8ae6367"></a>
## `pcre2_general_context_create_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `void * ( * ) ( size_t , void * )` | Параметр исходного C-объявления. |
| `arg2` | `void ( * ) ( void * , void * )` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern pcre2_general_context_8 * pcre2_general_context_create_8 ( void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )
```

**Native result:** `pcre2_general_context_8 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_general_context_create_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_da5ab2033dccfc94"></a>
## `pcre2_general_context_free_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_16 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_general_context_free_16 ( pcre2_general_context_16 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_general_context_free_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d0e75e6688a9ecf"></a>
## `pcre2_general_context_free_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_32 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_general_context_free_32 ( pcre2_general_context_32 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_general_context_free_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e0b30ebb3a44a305"></a>
## `pcre2_general_context_free_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_8 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_general_context_free_8 ( pcre2_general_context_8 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_general_context_free_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dba1330896f79227"></a>
## `pcre2_get_error_message_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `int` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_UCHAR16 *` | Параметр исходного C-объявления. |
| `arg3` | `size_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_get_error_message_16 ( int , PCRE2_UCHAR16 * , size_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_get_error_message_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_acae1add0e6be54e"></a>
## `pcre2_get_error_message_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `int` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_UCHAR32 *` | Параметр исходного C-объявления. |
| `arg3` | `size_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_get_error_message_32 ( int , PCRE2_UCHAR32 * , size_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_get_error_message_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7dcd9c4c451e897f"></a>
## `pcre2_get_error_message_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `int` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_UCHAR8 *` | Параметр исходного C-объявления. |
| `arg3` | `size_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_get_error_message_8 ( int , PCRE2_UCHAR8 * , size_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_get_error_message_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d72c2899c9cd7dd4"></a>
## `pcre2_get_mark_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_16 *` | Параметр исходного C-объявления. |

```c
extern PCRE2_SPTR16 pcre2_get_mark_16 ( pcre2_match_data_16 * )
```

**Native result:** `PCRE2_SPTR16`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_get_mark_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ca853e51a115403c"></a>
## `pcre2_get_mark_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_32 *` | Параметр исходного C-объявления. |

```c
extern PCRE2_SPTR32 pcre2_get_mark_32 ( pcre2_match_data_32 * )
```

**Native result:** `PCRE2_SPTR32`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_get_mark_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ba8fef296d69bc66"></a>
## `pcre2_get_mark_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_8 *` | Параметр исходного C-объявления. |

```c
extern PCRE2_SPTR8 pcre2_get_mark_8 ( pcre2_match_data_8 * )
```

**Native result:** `PCRE2_SPTR8`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_get_mark_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_31f9dde6373f062a"></a>
## `pcre2_get_match_data_heapframes_size_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_16 *` | Параметр исходного C-объявления. |

```c
extern size_t pcre2_get_match_data_heapframes_size_16 ( pcre2_match_data_16 * )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_get_match_data_heapframes_size_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9be48b1f610321a3"></a>
## `pcre2_get_match_data_heapframes_size_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_32 *` | Параметр исходного C-объявления. |

```c
extern size_t pcre2_get_match_data_heapframes_size_32 ( pcre2_match_data_32 * )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_get_match_data_heapframes_size_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f0782d567b04fc1e"></a>
## `pcre2_get_match_data_heapframes_size_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_8 *` | Параметр исходного C-объявления. |

```c
extern size_t pcre2_get_match_data_heapframes_size_8 ( pcre2_match_data_8 * )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_get_match_data_heapframes_size_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe43963ca63d16fb"></a>
## `pcre2_get_match_data_size_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_16 *` | Параметр исходного C-объявления. |

```c
extern size_t pcre2_get_match_data_size_16 ( pcre2_match_data_16 * )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_get_match_data_size_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4253fa7b7444eed8"></a>
## `pcre2_get_match_data_size_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_32 *` | Параметр исходного C-объявления. |

```c
extern size_t pcre2_get_match_data_size_32 ( pcre2_match_data_32 * )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_get_match_data_size_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_007a864eb88ddccb"></a>
## `pcre2_get_match_data_size_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_8 *` | Параметр исходного C-объявления. |

```c
extern size_t pcre2_get_match_data_size_8 ( pcre2_match_data_8 * )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_get_match_data_size_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1f2a32b07aed4bd4"></a>
## `pcre2_get_ovector_count_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_16 *` | Параметр исходного C-объявления. |

```c
extern uint32_t pcre2_get_ovector_count_16 ( pcre2_match_data_16 * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_get_ovector_count_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8c9b533b9c663673"></a>
## `pcre2_get_ovector_count_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_32 *` | Параметр исходного C-объявления. |

```c
extern uint32_t pcre2_get_ovector_count_32 ( pcre2_match_data_32 * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_get_ovector_count_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0000e6895c02782f"></a>
## `pcre2_get_ovector_count_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_8 *` | Параметр исходного C-объявления. |

```c
extern uint32_t pcre2_get_ovector_count_8 ( pcre2_match_data_8 * )
```

**Native result:** `uint32_t`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_get_ovector_count_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_629fdc1aff74df2e"></a>
## `pcre2_get_ovector_pointer_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_16 *` | Параметр исходного C-объявления. |

```c
extern size_t * pcre2_get_ovector_pointer_16 ( pcre2_match_data_16 * )
```

**Native result:** `size_t *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_get_ovector_pointer_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cfebdaf566211030"></a>
## `pcre2_get_ovector_pointer_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_32 *` | Параметр исходного C-объявления. |

```c
extern size_t * pcre2_get_ovector_pointer_32 ( pcre2_match_data_32 * )
```

**Native result:** `size_t *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_get_ovector_pointer_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b0c456b8b2afbc34"></a>
## `pcre2_get_ovector_pointer_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_8 *` | Параметр исходного C-объявления. |

```c
extern size_t * pcre2_get_ovector_pointer_8 ( pcre2_match_data_8 * )
```

**Native result:** `size_t *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_get_ovector_pointer_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_44e00cc0c5ed136d"></a>
## `pcre2_get_startchar_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_16 *` | Параметр исходного C-объявления. |

```c
extern size_t pcre2_get_startchar_16 ( pcre2_match_data_16 * )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_get_startchar_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e1b8832355f65b0d"></a>
## `pcre2_get_startchar_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_32 *` | Параметр исходного C-объявления. |

```c
extern size_t pcre2_get_startchar_32 ( pcre2_match_data_32 * )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_get_startchar_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f8d1ff0e5b4d0807"></a>
## `pcre2_get_startchar_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_8 *` | Параметр исходного C-объявления. |

```c
extern size_t pcre2_get_startchar_8 ( pcre2_match_data_8 * )
```

**Native result:** `size_t`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_get_startchar_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d81d981a45a38bb0"></a>
## `pcre2_jit_compile_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_code_16 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_jit_compile_16 ( pcre2_code_16 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_jit_compile_16(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f0d7c374e7d1e521"></a>
## `pcre2_jit_compile_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_code_32 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_jit_compile_32 ( pcre2_code_32 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_jit_compile_32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_89a5671808c26ade"></a>
## `pcre2_jit_compile_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_code_8 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_jit_compile_8 ( pcre2_code_8 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_jit_compile_8(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bcd903f217d76365"></a>
## `pcre2_jit_free_unused_memory_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_16 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_jit_free_unused_memory_16 ( pcre2_general_context_16 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_jit_free_unused_memory_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6cbef90ba7e51dae"></a>
## `pcre2_jit_free_unused_memory_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_32 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_jit_free_unused_memory_32 ( pcre2_general_context_32 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_jit_free_unused_memory_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_791a72767aac6626"></a>
## `pcre2_jit_free_unused_memory_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_8 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_jit_free_unused_memory_8 ( pcre2_general_context_8 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_jit_free_unused_memory_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b198d646232f63cc"></a>
## `pcre2_jit_match_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_16 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR16` | Параметр исходного C-объявления. |
| `arg3` | `size_t` | Параметр исходного C-объявления. |
| `arg4` | `size_t` | Параметр исходного C-объявления. |
| `arg5` | `uint32_t` | Параметр исходного C-объявления. |
| `arg6` | `pcre2_match_data_16 *` | Параметр исходного C-объявления. |
| `arg7` | `pcre2_match_context_16 *` | Параметр исходного C-объявления. |

```c
extern int pcre2_jit_match_16 ( const pcre2_code_16 * , PCRE2_SPTR16 , size_t , size_t , uint32_t , pcre2_match_data_16 * , pcre2_match_context_16 * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_jit_match_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d119ea276cb4c71e"></a>
## `pcre2_jit_match_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_32 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR32` | Параметр исходного C-объявления. |
| `arg3` | `size_t` | Параметр исходного C-объявления. |
| `arg4` | `size_t` | Параметр исходного C-объявления. |
| `arg5` | `uint32_t` | Параметр исходного C-объявления. |
| `arg6` | `pcre2_match_data_32 *` | Параметр исходного C-объявления. |
| `arg7` | `pcre2_match_context_32 *` | Параметр исходного C-объявления. |

```c
extern int pcre2_jit_match_32 ( const pcre2_code_32 * , PCRE2_SPTR32 , size_t , size_t , uint32_t , pcre2_match_data_32 * , pcre2_match_context_32 * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_jit_match_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa5c930b1ba20fd6"></a>
## `pcre2_jit_match_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_8 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR8` | Параметр исходного C-объявления. |
| `arg3` | `size_t` | Параметр исходного C-объявления. |
| `arg4` | `size_t` | Параметр исходного C-объявления. |
| `arg5` | `uint32_t` | Параметр исходного C-объявления. |
| `arg6` | `pcre2_match_data_8 *` | Параметр исходного C-объявления. |
| `arg7` | `pcre2_match_context_8 *` | Параметр исходного C-объявления. |

```c
extern int pcre2_jit_match_8 ( const pcre2_code_8 * , PCRE2_SPTR8 , size_t , size_t , uint32_t , pcre2_match_data_8 * , pcre2_match_context_8 * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_jit_match_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_88e5b928605ab3c2"></a>
## `pcre2_jit_stack_assign_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `pcre2_jit_callback_16` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern void pcre2_jit_stack_assign_16 ( pcre2_match_context_16 * , pcre2_jit_callback_16 , void * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_jit_stack_assign_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e4a157ebf31d94d8"></a>
## `pcre2_jit_stack_assign_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `pcre2_jit_callback_32` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern void pcre2_jit_stack_assign_32 ( pcre2_match_context_32 * , pcre2_jit_callback_32 , void * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_jit_stack_assign_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_042ea732ffa45a44"></a>
## `pcre2_jit_stack_assign_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `pcre2_jit_callback_8` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern void pcre2_jit_stack_assign_8 ( pcre2_match_context_8 * , pcre2_jit_callback_8 , void * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_jit_stack_assign_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3eed2abb33e53315"></a>
## `pcre2_jit_stack_create_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `size_t` | Параметр исходного C-объявления. |
| `arg2` | `size_t` | Параметр исходного C-объявления. |
| `arg3` | `pcre2_general_context_16 *` | Параметр исходного C-объявления. |

```c
extern pcre2_jit_stack_16 * pcre2_jit_stack_create_16 ( size_t , size_t , pcre2_general_context_16 * )
```

**Native result:** `pcre2_jit_stack_16 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_jit_stack_create_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_64745ce6073b2f0e"></a>
## `pcre2_jit_stack_create_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `size_t` | Параметр исходного C-объявления. |
| `arg2` | `size_t` | Параметр исходного C-объявления. |
| `arg3` | `pcre2_general_context_32 *` | Параметр исходного C-объявления. |

```c
extern pcre2_jit_stack_32 * pcre2_jit_stack_create_32 ( size_t , size_t , pcre2_general_context_32 * )
```

**Native result:** `pcre2_jit_stack_32 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_jit_stack_create_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_29b095b03953d6d6"></a>
## `pcre2_jit_stack_create_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `size_t` | Параметр исходного C-объявления. |
| `arg2` | `size_t` | Параметр исходного C-объявления. |
| `arg3` | `pcre2_general_context_8 *` | Параметр исходного C-объявления. |

```c
extern pcre2_jit_stack_8 * pcre2_jit_stack_create_8 ( size_t , size_t , pcre2_general_context_8 * )
```

**Native result:** `pcre2_jit_stack_8 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_jit_stack_create_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e96f89a816fa88ec"></a>
## `pcre2_jit_stack_free_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_jit_stack_16 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_jit_stack_free_16 ( pcre2_jit_stack_16 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_jit_stack_free_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_add64d96e0c115d4"></a>
## `pcre2_jit_stack_free_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_jit_stack_32 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_jit_stack_free_32 ( pcre2_jit_stack_32 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_jit_stack_free_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_870bfbc9073975bf"></a>
## `pcre2_jit_stack_free_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_jit_stack_8 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_jit_stack_free_8 ( pcre2_jit_stack_8 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_jit_stack_free_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_51ddab3aa80e5f63"></a>
## `pcre2_maketables_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_16 *` | Параметр исходного C-объявления. |

```c
extern const uint8_t * pcre2_maketables_16 ( pcre2_general_context_16 * )
```

**Native result:** `const uint8_t *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_maketables_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a68a1a344d86b028"></a>
## `pcre2_maketables_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_32 *` | Параметр исходного C-объявления. |

```c
extern const uint8_t * pcre2_maketables_32 ( pcre2_general_context_32 * )
```

**Native result:** `const uint8_t *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_maketables_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dddf8a3369dd0416"></a>
## `pcre2_maketables_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_8 *` | Параметр исходного C-объявления. |

```c
extern const uint8_t * pcre2_maketables_8 ( pcre2_general_context_8 * )
```

**Native result:** `const uint8_t *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_maketables_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_db8f7cc299f686dd"></a>
## `pcre2_maketables_free_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
extern void pcre2_maketables_free_16 ( pcre2_general_context_16 * , const uint8_t * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_maketables_free_16(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1e2b5d517fa6141c"></a>
## `pcre2_maketables_free_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
extern void pcre2_maketables_free_32 ( pcre2_general_context_32 * , const uint8_t * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_maketables_free_32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_12460a7ecd699145"></a>
## `pcre2_maketables_free_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
extern void pcre2_maketables_free_8 ( pcre2_general_context_8 * , const uint8_t * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_maketables_free_8(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4802d4b577d9b13c"></a>
## `pcre2_match_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_16 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR16` | Параметр исходного C-объявления. |
| `arg3` | `size_t` | Параметр исходного C-объявления. |
| `arg4` | `size_t` | Параметр исходного C-объявления. |
| `arg5` | `uint32_t` | Параметр исходного C-объявления. |
| `arg6` | `pcre2_match_data_16 *` | Параметр исходного C-объявления. |
| `arg7` | `pcre2_match_context_16 *` | Параметр исходного C-объявления. |

```c
extern int pcre2_match_16 ( const pcre2_code_16 * , PCRE2_SPTR16 , size_t , size_t , uint32_t , pcre2_match_data_16 * , pcre2_match_context_16 * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_match_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e021647bff5e6038"></a>
## `pcre2_match_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_32 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR32` | Параметр исходного C-объявления. |
| `arg3` | `size_t` | Параметр исходного C-объявления. |
| `arg4` | `size_t` | Параметр исходного C-объявления. |
| `arg5` | `uint32_t` | Параметр исходного C-объявления. |
| `arg6` | `pcre2_match_data_32 *` | Параметр исходного C-объявления. |
| `arg7` | `pcre2_match_context_32 *` | Параметр исходного C-объявления. |

```c
extern int pcre2_match_32 ( const pcre2_code_32 * , PCRE2_SPTR32 , size_t , size_t , uint32_t , pcre2_match_data_32 * , pcre2_match_context_32 * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_match_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8a39a9d24fd51cd9"></a>
## `pcre2_match_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_8 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR8` | Параметр исходного C-объявления. |
| `arg3` | `size_t` | Параметр исходного C-объявления. |
| `arg4` | `size_t` | Параметр исходного C-объявления. |
| `arg5` | `uint32_t` | Параметр исходного C-объявления. |
| `arg6` | `pcre2_match_data_8 *` | Параметр исходного C-объявления. |
| `arg7` | `pcre2_match_context_8 *` | Параметр исходного C-объявления. |

```c
extern int pcre2_match_8 ( const pcre2_code_8 * , PCRE2_SPTR8 , size_t , size_t , uint32_t , pcre2_match_data_8 * , pcre2_match_context_8 * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_match_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8c80c14c4047f59d"></a>
## `pcre2_match_context_copy_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_16 *` | Параметр исходного C-объявления. |

```c
extern pcre2_match_context_16 * pcre2_match_context_copy_16 ( pcre2_match_context_16 * )
```

**Native result:** `pcre2_match_context_16 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_match_context_copy_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_72a8aaf16ee3b2a5"></a>
## `pcre2_match_context_copy_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_32 *` | Параметр исходного C-объявления. |

```c
extern pcre2_match_context_32 * pcre2_match_context_copy_32 ( pcre2_match_context_32 * )
```

**Native result:** `pcre2_match_context_32 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_match_context_copy_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aedf370eea21446c"></a>
## `pcre2_match_context_copy_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_8 *` | Параметр исходного C-объявления. |

```c
extern pcre2_match_context_8 * pcre2_match_context_copy_8 ( pcre2_match_context_8 * )
```

**Native result:** `pcre2_match_context_8 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_match_context_copy_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f7a9daeb558f5359"></a>
## `pcre2_match_context_create_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_16 *` | Параметр исходного C-объявления. |

```c
extern pcre2_match_context_16 * pcre2_match_context_create_16 ( pcre2_general_context_16 * )
```

**Native result:** `pcre2_match_context_16 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_match_context_create_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b166d035b2561c5"></a>
## `pcre2_match_context_create_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_32 *` | Параметр исходного C-объявления. |

```c
extern pcre2_match_context_32 * pcre2_match_context_create_32 ( pcre2_general_context_32 * )
```

**Native result:** `pcre2_match_context_32 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_match_context_create_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ff54efdcaca9aebf"></a>
## `pcre2_match_context_create_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_general_context_8 *` | Параметр исходного C-объявления. |

```c
extern pcre2_match_context_8 * pcre2_match_context_create_8 ( pcre2_general_context_8 * )
```

**Native result:** `pcre2_match_context_8 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_match_context_create_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d26f31de42929b4e"></a>
## `pcre2_match_context_free_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_16 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_match_context_free_16 ( pcre2_match_context_16 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_match_context_free_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a4506bb53eb73e0b"></a>
## `pcre2_match_context_free_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_32 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_match_context_free_32 ( pcre2_match_context_32 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_match_context_free_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b8536afc82c33f39"></a>
## `pcre2_match_context_free_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_8 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_match_context_free_8 ( pcre2_match_context_8 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_match_context_free_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e4f26e5505e1bb0"></a>
## `pcre2_match_data_create_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Параметр исходного C-объявления. |
| `arg2` | `pcre2_general_context_16 *` | Параметр исходного C-объявления. |

```c
extern pcre2_match_data_16 * pcre2_match_data_create_16 ( uint32_t , pcre2_general_context_16 * )
```

**Native result:** `pcre2_match_data_16 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_match_data_create_16(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aa4cbb0df275ac1c"></a>
## `pcre2_match_data_create_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Параметр исходного C-объявления. |
| `arg2` | `pcre2_general_context_32 *` | Параметр исходного C-объявления. |

```c
extern pcre2_match_data_32 * pcre2_match_data_create_32 ( uint32_t , pcre2_general_context_32 * )
```

**Native result:** `pcre2_match_data_32 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_match_data_create_32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_af8adb9e1d0d062b"></a>
## `pcre2_match_data_create_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `uint32_t` | Параметр исходного C-объявления. |
| `arg2` | `pcre2_general_context_8 *` | Параметр исходного C-объявления. |

```c
extern pcre2_match_data_8 * pcre2_match_data_create_8 ( uint32_t , pcre2_general_context_8 * )
```

**Native result:** `pcre2_match_data_8 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_match_data_create_8(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d6c188e5237e52d5"></a>
## `pcre2_match_data_create_from_pattern_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_16 *` | Параметр исходного C-объявления. |
| `arg2` | `pcre2_general_context_16 *` | Параметр исходного C-объявления. |

```c
extern pcre2_match_data_16 * pcre2_match_data_create_from_pattern_16 ( const pcre2_code_16 * , pcre2_general_context_16 * )
```

**Native result:** `pcre2_match_data_16 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_match_data_create_from_pattern_16(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c30f2d594cbcce4d"></a>
## `pcre2_match_data_create_from_pattern_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_32 *` | Параметр исходного C-объявления. |
| `arg2` | `pcre2_general_context_32 *` | Параметр исходного C-объявления. |

```c
extern pcre2_match_data_32 * pcre2_match_data_create_from_pattern_32 ( const pcre2_code_32 * , pcre2_general_context_32 * )
```

**Native result:** `pcre2_match_data_32 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_match_data_create_from_pattern_32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ac29cc71216764c1"></a>
## `pcre2_match_data_create_from_pattern_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_8 *` | Параметр исходного C-объявления. |
| `arg2` | `pcre2_general_context_8 *` | Параметр исходного C-объявления. |

```c
extern pcre2_match_data_8 * pcre2_match_data_create_from_pattern_8 ( const pcre2_code_8 * , pcre2_general_context_8 * )
```

**Native result:** `pcre2_match_data_8 *`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_match_data_create_from_pattern_8(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f57df5c732d112f8"></a>
## `pcre2_match_data_free_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_16 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_match_data_free_16 ( pcre2_match_data_16 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_match_data_free_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_35e1b9b029977bc6"></a>
## `pcre2_match_data_free_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_32 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_match_data_free_32 ( pcre2_match_data_32 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_match_data_free_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2abd6f533f29fb9f"></a>
## `pcre2_match_data_free_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_8 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_match_data_free_8 ( pcre2_match_data_8 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_match_data_free_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_609165445f4a6786"></a>
## `pcre2_next_match_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_16 *` | Параметр исходного C-объявления. |
| `arg2` | `size_t *` | Параметр исходного C-объявления. |
| `arg3` | `uint32_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_next_match_16 ( pcre2_match_data_16 * , size_t * , uint32_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_next_match_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8f55d62929f15da6"></a>
## `pcre2_next_match_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_32 *` | Параметр исходного C-объявления. |
| `arg2` | `size_t *` | Параметр исходного C-объявления. |
| `arg3` | `uint32_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_next_match_32 ( pcre2_match_data_32 * , size_t * , uint32_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_next_match_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_973b8559d04fec29"></a>
## `pcre2_next_match_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_8 *` | Параметр исходного C-объявления. |
| `arg2` | `size_t *` | Параметр исходного C-объявления. |
| `arg3` | `uint32_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_next_match_8 ( pcre2_match_data_8 * , size_t * , uint32_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_next_match_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_03ea177f25055600"></a>
## `pcre2_pattern_convert_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `PCRE2_SPTR16` | Параметр исходного C-объявления. |
| `arg2` | `size_t` | Параметр исходного C-объявления. |
| `arg3` | `uint32_t` | Параметр исходного C-объявления. |
| `arg4` | `PCRE2_UCHAR16 * *` | Параметр исходного C-объявления. |
| `arg5` | `size_t *` | Параметр исходного C-объявления. |
| `arg6` | `pcre2_convert_context_16 *` | Параметр исходного C-объявления. |

```c
extern int pcre2_pattern_convert_16 ( PCRE2_SPTR16 , size_t , uint32_t , PCRE2_UCHAR16 * * , size_t * , pcre2_convert_context_16 * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_pattern_convert_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0b2eb0eda85950fc"></a>
## `pcre2_pattern_convert_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `PCRE2_SPTR32` | Параметр исходного C-объявления. |
| `arg2` | `size_t` | Параметр исходного C-объявления. |
| `arg3` | `uint32_t` | Параметр исходного C-объявления. |
| `arg4` | `PCRE2_UCHAR32 * *` | Параметр исходного C-объявления. |
| `arg5` | `size_t *` | Параметр исходного C-объявления. |
| `arg6` | `pcre2_convert_context_32 *` | Параметр исходного C-объявления. |

```c
extern int pcre2_pattern_convert_32 ( PCRE2_SPTR32 , size_t , uint32_t , PCRE2_UCHAR32 * * , size_t * , pcre2_convert_context_32 * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_pattern_convert_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_db93798dad2d1afa"></a>
## `pcre2_pattern_convert_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `PCRE2_SPTR8` | Параметр исходного C-объявления. |
| `arg2` | `size_t` | Параметр исходного C-объявления. |
| `arg3` | `uint32_t` | Параметр исходного C-объявления. |
| `arg4` | `PCRE2_UCHAR8 * *` | Параметр исходного C-объявления. |
| `arg5` | `size_t *` | Параметр исходного C-объявления. |
| `arg6` | `pcre2_convert_context_8 *` | Параметр исходного C-объявления. |

```c
extern int pcre2_pattern_convert_8 ( PCRE2_SPTR8 , size_t , uint32_t , PCRE2_UCHAR8 * * , size_t * , pcre2_convert_context_8 * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_pattern_convert_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4b1f487807b4b552"></a>
## `pcre2_pattern_info_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_16 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_pattern_info_16 ( const pcre2_code_16 * , uint32_t , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_pattern_info_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_70d1d05a90017579"></a>
## `pcre2_pattern_info_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_32 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_pattern_info_32 ( const pcre2_code_32 * , uint32_t , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_pattern_info_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_26d6952b33da226d"></a>
## `pcre2_pattern_info_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_8 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_pattern_info_8 ( const pcre2_code_8 * , uint32_t , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_pattern_info_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_de314a25f8f512ed"></a>
## `pcre2_regcomp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `regex_t *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |
| `arg3` | `int` | Параметр исходного C-объявления. |

```c
PCRE2POSIX_EXP_DECL int PCRE2_CALL_CONVENTION pcre2_regcomp ( regex_t * , const char * , int )
```

function. Фактический код находится в function с именами pcre2_xxx для уникальности. Имена POSIX предоставляются в виде макросов для совместимости API с function регулярных выражений POSIX. Это сделано для того, чтобы гарантировать, что они всегда связаны с библиотекой PCRE2, а не случайно откуда-то еще (regex_t в других местах отличается по размеру).

argument:
preg указывает на structure для записи шаблона скомпилированного выражения шаблон для компиляции flag компиляции cflags

**Результат:** 0 в случае успеха различные ненулевые коды в случае неудачи

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_regcomp(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2posix.c:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.c#L267) · [pcre2posix.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.h#L153) · [pcre2posix.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.h#L159)


<a id="method-capi_a9a9caa5d244430e"></a>
## `pcre2_regerror`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `int` | Параметр исходного C-объявления. |
| `arg2` | `const regex_t *` | Параметр исходного C-объявления. |
| `arg3` | `char *` | Параметр исходного C-объявления. |
| `arg4` | `size_t` | Параметр исходного C-объявления. |

```c
PCRE2POSIX_EXP_DECL size_t PCRE2_CALL_CONVENTION pcre2_regerror ( int , const regex_t * , char * , size_t )
```

********************************************** Перевести error code в string * ***********************************************

**Native result:** `size_t PCRE2_CALL_CONVENTION`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_regerror(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2posix.c:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.c#L194) · [pcre2posix.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.h#L162)


<a id="method-capi_851a4064028b0379"></a>
## `pcre2_regexec`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const regex_t *` | Параметр исходного C-объявления. |
| `arg2` | `const char *` | Параметр исходного C-объявления. |
| `arg3` | `size_t` | Параметр исходного C-объявления. |
| `arg4` | `regmatch_t *` | Параметр исходного C-объявления. |
| `arg5` | `int` | Параметр исходного C-объявления. |

```c
PCRE2POSIX_EXP_DECL int PCRE2_CALL_CONVENTION pcre2_regexec ( const regex_t * , const char * , size_t , regmatch_t * , int )
```

**Native result:** `int PCRE2_CALL_CONVENTION`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_regexec(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2posix.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.h#L160)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3243759cbdf7a8ec"></a>
## `pcre2_regfree`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `regex_t *` | Параметр исходного C-объявления. |

```c
PCRE2POSIX_EXP_DECL void PCRE2_CALL_CONVENTION pcre2_regfree ( regex_t * )
```

********************************************** Свободное хранилище, хранимое с помощью регулярного выражения * ***********************************************

**Native result:** `void PCRE2_CALL_CONVENTION`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_regfree(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2posix.c:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.c#L250) · [pcre2posix.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2posix.h#L163)


<a id="method-capi_291c7f85e888e7d4"></a>
## `pcre2_serialize_decode_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_code_16 * *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t` | Параметр исходного C-объявления. |
| `arg3` | `const uint8_t *` | Параметр исходного C-объявления. |
| `arg4` | `pcre2_general_context_16 *` | Параметр исходного C-объявления. |

```c
extern int32_t pcre2_serialize_decode_16 ( pcre2_code_16 * * , int32_t , const uint8_t * , pcre2_general_context_16 * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_serialize_decode_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_07a8ced2dcb54985"></a>
## `pcre2_serialize_decode_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_code_32 * *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t` | Параметр исходного C-объявления. |
| `arg3` | `const uint8_t *` | Параметр исходного C-объявления. |
| `arg4` | `pcre2_general_context_32 *` | Параметр исходного C-объявления. |

```c
extern int32_t pcre2_serialize_decode_32 ( pcre2_code_32 * * , int32_t , const uint8_t * , pcre2_general_context_32 * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_serialize_decode_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a294758c446da8b6"></a>
## `pcre2_serialize_decode_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_code_8 * *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t` | Параметр исходного C-объявления. |
| `arg3` | `const uint8_t *` | Параметр исходного C-объявления. |
| `arg4` | `pcre2_general_context_8 *` | Параметр исходного C-объявления. |

```c
extern int32_t pcre2_serialize_decode_8 ( pcre2_code_8 * * , int32_t , const uint8_t * , pcre2_general_context_8 * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_serialize_decode_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b523b38bdc60c7ce"></a>
## `pcre2_serialize_encode_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_16 * *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t` | Параметр исходного C-объявления. |
| `arg3` | `uint8_t * *` | Параметр исходного C-объявления. |
| `arg4` | `size_t *` | Параметр исходного C-объявления. |
| `arg5` | `pcre2_general_context_16 *` | Параметр исходного C-объявления. |

```c
extern int32_t pcre2_serialize_encode_16 ( const pcre2_code_16 * * , int32_t , uint8_t * * , size_t * , pcre2_general_context_16 * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_serialize_encode_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9db43266f8f56392"></a>
## `pcre2_serialize_encode_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_32 * *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t` | Параметр исходного C-объявления. |
| `arg3` | `uint8_t * *` | Параметр исходного C-объявления. |
| `arg4` | `size_t *` | Параметр исходного C-объявления. |
| `arg5` | `pcre2_general_context_32 *` | Параметр исходного C-объявления. |

```c
extern int32_t pcre2_serialize_encode_32 ( const pcre2_code_32 * * , int32_t , uint8_t * * , size_t * , pcre2_general_context_32 * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_serialize_encode_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa7af196a68e328e"></a>
## `pcre2_serialize_encode_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_8 * *` | Параметр исходного C-объявления. |
| `arg2` | `int32_t` | Параметр исходного C-объявления. |
| `arg3` | `uint8_t * *` | Параметр исходного C-объявления. |
| `arg4` | `size_t *` | Параметр исходного C-объявления. |
| `arg5` | `pcre2_general_context_8 *` | Параметр исходного C-объявления. |

```c
extern int32_t pcre2_serialize_encode_8 ( const pcre2_code_8 * * , int32_t , uint8_t * * , size_t * , pcre2_general_context_8 * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_serialize_encode_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_54f0993615cc77d7"></a>
## `pcre2_serialize_free_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `uint8_t *` | Параметр исходного C-объявления. |

```c
extern void pcre2_serialize_free_16 ( uint8_t * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_serialize_free_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd6722dc66e2c4c6"></a>
## `pcre2_serialize_free_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `uint8_t *` | Параметр исходного C-объявления. |

```c
extern void pcre2_serialize_free_32 ( uint8_t * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_serialize_free_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bd08d594f3e2c9dc"></a>
## `pcre2_serialize_free_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `uint8_t *` | Параметр исходного C-объявления. |

```c
extern void pcre2_serialize_free_8 ( uint8_t * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_serialize_free_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4abaa1f556bf9e84"></a>
## `pcre2_serialize_get_number_of_codes_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
extern int32_t pcre2_serialize_get_number_of_codes_16 ( const uint8_t * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_serialize_get_number_of_codes_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_55124a7b663ef95b"></a>
## `pcre2_serialize_get_number_of_codes_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
extern int32_t pcre2_serialize_get_number_of_codes_32 ( const uint8_t * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_serialize_get_number_of_codes_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5be393a8d5a237f2"></a>
## `pcre2_serialize_get_number_of_codes_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
extern int32_t pcre2_serialize_get_number_of_codes_8 ( const uint8_t * )
```

**Native result:** `int32_t`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_serialize_get_number_of_codes_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2c1f087327bb17f4"></a>
## `pcre2_set_bsr_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_bsr_16 ( pcre2_compile_context_16 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_bsr_16(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1b376dcf3d3c24f7"></a>
## `pcre2_set_bsr_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_bsr_32 ( pcre2_compile_context_32 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_bsr_32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_51177eb04fdc1adc"></a>
## `pcre2_set_bsr_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_bsr_8 ( pcre2_compile_context_8 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_bsr_8(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_02ba9a766bdc55ed"></a>
## `pcre2_set_callout_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `int ( * ) ( pcre2_callout_block_16 * , void * )` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_callout_16 ( pcre2_match_context_16 * , int ( * ) ( pcre2_callout_block_16 * , void * ) , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_callout_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_10f623aee4743407"></a>
## `pcre2_set_callout_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `int ( * ) ( pcre2_callout_block_32 * , void * )` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_callout_32 ( pcre2_match_context_32 * , int ( * ) ( pcre2_callout_block_32 * , void * ) , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_callout_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5db9064efa15c4e3"></a>
## `pcre2_set_callout_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `int ( * ) ( pcre2_callout_block_8 * , void * )` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_callout_8 ( pcre2_match_context_8 * , int ( * ) ( pcre2_callout_block_8 * , void * ) , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_callout_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2ce744dd1339bb18"></a>
## `pcre2_set_character_tables_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_character_tables_16 ( pcre2_compile_context_16 * , const uint8_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_character_tables_16(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_504a111d5c19073b"></a>
## `pcre2_set_character_tables_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_character_tables_32 ( pcre2_compile_context_32 * , const uint8_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_character_tables_32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b410c9463e5d7bb5"></a>
## `pcre2_set_character_tables_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `const uint8_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_character_tables_8 ( pcre2_compile_context_8 * , const uint8_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_character_tables_8(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8cf90c6e6a68c0d6"></a>
## `pcre2_set_compile_extra_options_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_compile_extra_options_16 ( pcre2_compile_context_16 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_compile_extra_options_16(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b96156a6938dd580"></a>
## `pcre2_set_compile_extra_options_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_compile_extra_options_32 ( pcre2_compile_context_32 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_compile_extra_options_32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5db72d22ae77a968"></a>
## `pcre2_set_compile_extra_options_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_compile_extra_options_8 ( pcre2_compile_context_8 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_compile_extra_options_8(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7c49024b02f75c18"></a>
## `pcre2_set_compile_recursion_guard_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `int ( * ) ( uint32_t , void * )` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_compile_recursion_guard_16 ( pcre2_compile_context_16 * , int ( * ) ( uint32_t , void * ) , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_compile_recursion_guard_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_00da55609757d16b"></a>
## `pcre2_set_compile_recursion_guard_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `int ( * ) ( uint32_t , void * )` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_compile_recursion_guard_32 ( pcre2_compile_context_32 * , int ( * ) ( uint32_t , void * ) , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_compile_recursion_guard_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_171ccba2d2d648fa"></a>
## `pcre2_set_compile_recursion_guard_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `int ( * ) ( uint32_t , void * )` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_compile_recursion_guard_8 ( pcre2_compile_context_8 * , int ( * ) ( uint32_t , void * ) , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_compile_recursion_guard_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_82f6e1d20a01ac7a"></a>
## `pcre2_set_depth_limit_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_depth_limit_16 ( pcre2_match_context_16 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_depth_limit_16(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c81c8ea31f2d5c30"></a>
## `pcre2_set_depth_limit_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_depth_limit_32 ( pcre2_match_context_32 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_depth_limit_32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a36432fba8576e64"></a>
## `pcre2_set_depth_limit_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_depth_limit_8 ( pcre2_match_context_8 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_depth_limit_8(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e8bfcb648a150cda"></a>
## `pcre2_set_glob_escape_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_convert_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_glob_escape_16 ( pcre2_convert_context_16 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_glob_escape_16(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_72d26c6c40b6ee52"></a>
## `pcre2_set_glob_escape_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_convert_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_glob_escape_32 ( pcre2_convert_context_32 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_glob_escape_32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4e9c579ee234a994"></a>
## `pcre2_set_glob_escape_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_convert_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_glob_escape_8 ( pcre2_convert_context_8 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_glob_escape_8(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_33a6f348bdcac3c0"></a>
## `pcre2_set_glob_separator_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_convert_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_glob_separator_16 ( pcre2_convert_context_16 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_glob_separator_16(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6be380eb3494045b"></a>
## `pcre2_set_glob_separator_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_convert_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_glob_separator_32 ( pcre2_convert_context_32 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_glob_separator_32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ffeba5c212f82b8"></a>
## `pcre2_set_glob_separator_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_convert_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_glob_separator_8 ( pcre2_convert_context_8 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_glob_separator_8(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_45c276d37e79eeb7"></a>
## `pcre2_set_heap_limit_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_heap_limit_16 ( pcre2_match_context_16 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_heap_limit_16(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ced021471262bf0"></a>
## `pcre2_set_heap_limit_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_heap_limit_32 ( pcre2_match_context_32 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_heap_limit_32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_569b3ecf5fe62978"></a>
## `pcre2_set_heap_limit_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_heap_limit_8 ( pcre2_match_context_8 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_heap_limit_8(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_14792b80377258ca"></a>
## `pcre2_set_match_limit_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_match_limit_16 ( pcre2_match_context_16 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_match_limit_16(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_794add0796a1f9f4"></a>
## `pcre2_set_match_limit_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_match_limit_32 ( pcre2_match_context_32 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_match_limit_32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dafba33fdb91c090"></a>
## `pcre2_set_match_limit_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_match_limit_8 ( pcre2_match_context_8 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_match_limit_8(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_46396bbee494de13"></a>
## `pcre2_set_max_pattern_compiled_length_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `size_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_max_pattern_compiled_length_16 ( pcre2_compile_context_16 * , size_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_max_pattern_compiled_length_16(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c07865cc50c58035"></a>
## `pcre2_set_max_pattern_compiled_length_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `size_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_max_pattern_compiled_length_32 ( pcre2_compile_context_32 * , size_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_max_pattern_compiled_length_32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fa16763d5afd7f24"></a>
## `pcre2_set_max_pattern_compiled_length_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `size_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_max_pattern_compiled_length_8 ( pcre2_compile_context_8 * , size_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_max_pattern_compiled_length_8(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a2a88fc9cc3fd632"></a>
## `pcre2_set_max_pattern_length_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `size_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_max_pattern_length_16 ( pcre2_compile_context_16 * , size_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_max_pattern_length_16(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_39f4b92ab13ecde5"></a>
## `pcre2_set_max_pattern_length_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `size_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_max_pattern_length_32 ( pcre2_compile_context_32 * , size_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_max_pattern_length_32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe4106436edcfb85"></a>
## `pcre2_set_max_pattern_length_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `size_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_max_pattern_length_8 ( pcre2_compile_context_8 * , size_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_max_pattern_length_8(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b8d24bdae54aa26a"></a>
## `pcre2_set_max_varlookbehind_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_max_varlookbehind_16 ( pcre2_compile_context_16 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_max_varlookbehind_16(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d33ce8589818c03"></a>
## `pcre2_set_max_varlookbehind_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_max_varlookbehind_32 ( pcre2_compile_context_32 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_max_varlookbehind_32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a15eda41dfadbae7"></a>
## `pcre2_set_max_varlookbehind_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_max_varlookbehind_8 ( pcre2_compile_context_8 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_max_varlookbehind_8(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d469bf36becdb391"></a>
## `pcre2_set_newline_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_newline_16 ( pcre2_compile_context_16 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_newline_16(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b76480aab98a0de0"></a>
## `pcre2_set_newline_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_newline_32 ( pcre2_compile_context_32 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_newline_32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a6eaa0025eff2ac4"></a>
## `pcre2_set_newline_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_newline_8 ( pcre2_compile_context_8 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_newline_8(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6dfa940c6957720b"></a>
## `pcre2_set_offset_limit_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `size_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_offset_limit_16 ( pcre2_match_context_16 * , size_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_offset_limit_16(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6072c4c59da81e91"></a>
## `pcre2_set_offset_limit_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `size_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_offset_limit_32 ( pcre2_match_context_32 * , size_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_offset_limit_32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5125e77efdfaabbe"></a>
## `pcre2_set_offset_limit_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `size_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_offset_limit_8 ( pcre2_match_context_8 * , size_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_offset_limit_8(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5c1425a8eee330c2"></a>
## `pcre2_set_optimize_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_optimize_16 ( pcre2_compile_context_16 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_optimize_16(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ee2e2b1a5350d0a9"></a>
## `pcre2_set_optimize_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_optimize_32 ( pcre2_compile_context_32 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_optimize_32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b9774b62f24ac7ec"></a>
## `pcre2_set_optimize_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_optimize_8 ( pcre2_compile_context_8 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_optimize_8(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a3170051d96fe7dd"></a>
## `pcre2_set_parens_nest_limit_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_parens_nest_limit_16 ( pcre2_compile_context_16 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_parens_nest_limit_16(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4e5f79af61dc4905"></a>
## `pcre2_set_parens_nest_limit_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_parens_nest_limit_32 ( pcre2_compile_context_32 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_parens_nest_limit_32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5cebbb5a17e0bdd2"></a>
## `pcre2_set_parens_nest_limit_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_compile_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_parens_nest_limit_8 ( pcre2_compile_context_8 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_parens_nest_limit_8(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_abe4afda64af5b17"></a>
## `pcre2_set_recursion_limit_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_recursion_limit_16 ( pcre2_match_context_16 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_recursion_limit_16(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1356946083cc0d04"></a>
## `pcre2_set_recursion_limit_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_recursion_limit_32 ( pcre2_match_context_32 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_recursion_limit_32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_da82d771a2606a25"></a>
## `pcre2_set_recursion_limit_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_recursion_limit_8 ( pcre2_match_context_8 * , uint32_t )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_recursion_limit_8(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_168593367d986178"></a>
## `pcre2_set_recursion_memory_management_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `void * ( * ) ( size_t , void * )` | Параметр исходного C-объявления. |
| `arg3` | `void ( * ) ( void * , void * )` | Параметр исходного C-объявления. |
| `arg4` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_recursion_memory_management_16 ( pcre2_match_context_16 * , void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_recursion_memory_management_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a0809e546af8625a"></a>
## `pcre2_set_recursion_memory_management_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `void * ( * ) ( size_t , void * )` | Параметр исходного C-объявления. |
| `arg3` | `void ( * ) ( void * , void * )` | Параметр исходного C-объявления. |
| `arg4` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_recursion_memory_management_32 ( pcre2_match_context_32 * , void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_recursion_memory_management_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_554cb32a7f1ecb2d"></a>
## `pcre2_set_recursion_memory_management_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `void * ( * ) ( size_t , void * )` | Параметр исходного C-объявления. |
| `arg3` | `void ( * ) ( void * , void * )` | Параметр исходного C-объявления. |
| `arg4` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_recursion_memory_management_8 ( pcre2_match_context_8 * , void * ( * ) ( size_t , void * ) , void ( * ) ( void * , void * ) , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_recursion_memory_management_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6baf620022fe5e7e"></a>
## `pcre2_set_substitute_callout_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `int ( * ) ( pcre2_substitute_callout_block_16 * , void * )` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_substitute_callout_16 ( pcre2_match_context_16 * , int ( * ) ( pcre2_substitute_callout_block_16 * , void * ) , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_substitute_callout_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_281d863ab01039d5"></a>
## `pcre2_set_substitute_callout_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `int ( * ) ( pcre2_substitute_callout_block_32 * , void * )` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_substitute_callout_32 ( pcre2_match_context_32 * , int ( * ) ( pcre2_substitute_callout_block_32 * , void * ) , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_substitute_callout_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b56faff9bfddc8d7"></a>
## `pcre2_set_substitute_callout_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `int ( * ) ( pcre2_substitute_callout_block_8 * , void * )` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_substitute_callout_8 ( pcre2_match_context_8 * , int ( * ) ( pcre2_substitute_callout_block_8 * , void * ) , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_substitute_callout_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7dae3ef705b226dc"></a>
## `pcre2_set_substitute_case_callout_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_16 *` | Параметр исходного C-объявления. |
| `arg2` | `size_t ( * ) ( PCRE2_SPTR16 , size_t , PCRE2_UCHAR16 * , size_t , int , void * )` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_substitute_case_callout_16 ( pcre2_match_context_16 * , size_t ( * ) ( PCRE2_SPTR16 , size_t , PCRE2_UCHAR16 * , size_t , int , void * ) , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_substitute_case_callout_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_80d25dc5aaa66d68"></a>
## `pcre2_set_substitute_case_callout_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_32 *` | Параметр исходного C-объявления. |
| `arg2` | `size_t ( * ) ( PCRE2_SPTR32 , size_t , PCRE2_UCHAR32 * , size_t , int , void * )` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_substitute_case_callout_32 ( pcre2_match_context_32 * , size_t ( * ) ( PCRE2_SPTR32 , size_t , PCRE2_UCHAR32 * , size_t , int , void * ) , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_substitute_case_callout_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b6df1864a6ecf9f"></a>
## `pcre2_set_substitute_case_callout_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_context_8 *` | Параметр исходного C-объявления. |
| `arg2` | `size_t ( * ) ( PCRE2_SPTR8 , size_t , PCRE2_UCHAR8 * , size_t , int , void * )` | Параметр исходного C-объявления. |
| `arg3` | `void *` | Параметр исходного C-объявления. |

```c
extern int pcre2_set_substitute_case_callout_8 ( pcre2_match_context_8 * , size_t ( * ) ( PCRE2_SPTR8 , size_t , PCRE2_UCHAR8 * , size_t , int , void * ) , void * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_set_substitute_case_callout_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f92d64703d59b1df"></a>
## `pcre2_substitute_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_16 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR16` | Параметр исходного C-объявления. |
| `arg3` | `size_t` | Параметр исходного C-объявления. |
| `arg4` | `size_t` | Параметр исходного C-объявления. |
| `arg5` | `uint32_t` | Параметр исходного C-объявления. |
| `arg6` | `pcre2_match_data_16 *` | Параметр исходного C-объявления. |
| `arg7` | `pcre2_match_context_16 *` | Параметр исходного C-объявления. |
| `arg8` | `PCRE2_SPTR16` | Параметр исходного C-объявления. |
| `arg9` | `size_t` | Параметр исходного C-объявления. |
| `arg10` | `PCRE2_UCHAR16 *` | Параметр исходного C-объявления. |
| `arg11` | `size_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substitute_16 ( const pcre2_code_16 * , PCRE2_SPTR16 , size_t , size_t , uint32_t , pcre2_match_data_16 * , pcre2_match_context_16 * , PCRE2_SPTR16 , size_t , PCRE2_UCHAR16 * , size_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substitute_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7; arg8 := input_arg8; arg9 := input_arg9; arg10 := input_arg10; arg11 := input_arg11)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f48d9a1799dfcbba"></a>
## `pcre2_substitute_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_32 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR32` | Параметр исходного C-объявления. |
| `arg3` | `size_t` | Параметр исходного C-объявления. |
| `arg4` | `size_t` | Параметр исходного C-объявления. |
| `arg5` | `uint32_t` | Параметр исходного C-объявления. |
| `arg6` | `pcre2_match_data_32 *` | Параметр исходного C-объявления. |
| `arg7` | `pcre2_match_context_32 *` | Параметр исходного C-объявления. |
| `arg8` | `PCRE2_SPTR32` | Параметр исходного C-объявления. |
| `arg9` | `size_t` | Параметр исходного C-объявления. |
| `arg10` | `PCRE2_UCHAR32 *` | Параметр исходного C-объявления. |
| `arg11` | `size_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substitute_32 ( const pcre2_code_32 * , PCRE2_SPTR32 , size_t , size_t , uint32_t , pcre2_match_data_32 * , pcre2_match_context_32 * , PCRE2_SPTR32 , size_t , PCRE2_UCHAR32 * , size_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substitute_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7; arg8 := input_arg8; arg9 := input_arg9; arg10 := input_arg10; arg11 := input_arg11)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d1f97bc7ea3ac38"></a>
## `pcre2_substitute_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_8 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR8` | Параметр исходного C-объявления. |
| `arg3` | `size_t` | Параметр исходного C-объявления. |
| `arg4` | `size_t` | Параметр исходного C-объявления. |
| `arg5` | `uint32_t` | Параметр исходного C-объявления. |
| `arg6` | `pcre2_match_data_8 *` | Параметр исходного C-объявления. |
| `arg7` | `pcre2_match_context_8 *` | Параметр исходного C-объявления. |
| `arg8` | `PCRE2_SPTR8` | Параметр исходного C-объявления. |
| `arg9` | `size_t` | Параметр исходного C-объявления. |
| `arg10` | `PCRE2_UCHAR8 *` | Параметр исходного C-объявления. |
| `arg11` | `size_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substitute_8 ( const pcre2_code_8 * , PCRE2_SPTR8 , size_t , size_t , uint32_t , pcre2_match_data_8 * , pcre2_match_context_8 * , PCRE2_SPTR8 , size_t , PCRE2_UCHAR8 * , size_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substitute_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4; arg5 := input_arg5; arg6 := input_arg6; arg7 := input_arg7; arg8 := input_arg8; arg9 := input_arg9; arg10 := input_arg10; arg11 := input_arg11)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3807a4a261b55a6b"></a>
## `pcre2_substring_copy_byname_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_16 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR16` | Параметр исходного C-объявления. |
| `arg3` | `PCRE2_UCHAR16 *` | Параметр исходного C-объявления. |
| `arg4` | `size_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_copy_byname_16 ( pcre2_match_data_16 * , PCRE2_SPTR16 , PCRE2_UCHAR16 * , size_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_copy_byname_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d5331cf0ca2f3616"></a>
## `pcre2_substring_copy_byname_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_32 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR32` | Параметр исходного C-объявления. |
| `arg3` | `PCRE2_UCHAR32 *` | Параметр исходного C-объявления. |
| `arg4` | `size_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_copy_byname_32 ( pcre2_match_data_32 * , PCRE2_SPTR32 , PCRE2_UCHAR32 * , size_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_copy_byname_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a4f866ea8ba60944"></a>
## `pcre2_substring_copy_byname_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_8 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR8` | Параметр исходного C-объявления. |
| `arg3` | `PCRE2_UCHAR8 *` | Параметр исходного C-объявления. |
| `arg4` | `size_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_copy_byname_8 ( pcre2_match_data_8 * , PCRE2_SPTR8 , PCRE2_UCHAR8 * , size_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_copy_byname_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e1566c08f86181d6"></a>
## `pcre2_substring_copy_bynumber_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_16 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `PCRE2_UCHAR16 *` | Параметр исходного C-объявления. |
| `arg4` | `size_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_copy_bynumber_16 ( pcre2_match_data_16 * , uint32_t , PCRE2_UCHAR16 * , size_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_copy_bynumber_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3608bcaf42ce5134"></a>
## `pcre2_substring_copy_bynumber_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_32 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `PCRE2_UCHAR32 *` | Параметр исходного C-объявления. |
| `arg4` | `size_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_copy_bynumber_32 ( pcre2_match_data_32 * , uint32_t , PCRE2_UCHAR32 * , size_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_copy_bynumber_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a3f471d54fc24def"></a>
## `pcre2_substring_copy_bynumber_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_8 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `PCRE2_UCHAR8 *` | Параметр исходного C-объявления. |
| `arg4` | `size_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_copy_bynumber_8 ( pcre2_match_data_8 * , uint32_t , PCRE2_UCHAR8 * , size_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_copy_bynumber_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5bc49f0e72b37529"></a>
## `pcre2_substring_free_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `PCRE2_UCHAR16 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_substring_free_16 ( PCRE2_UCHAR16 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_free_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_31c4dc301f4cbaaa"></a>
## `pcre2_substring_free_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `PCRE2_UCHAR32 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_substring_free_32 ( PCRE2_UCHAR32 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_free_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cb5479e8508abe69"></a>
## `pcre2_substring_free_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `PCRE2_UCHAR8 *` | Параметр исходного C-объявления. |

```c
extern void pcre2_substring_free_8 ( PCRE2_UCHAR8 * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_free_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5e33f43f7d1e4681"></a>
## `pcre2_substring_get_byname_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_16 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR16` | Параметр исходного C-объявления. |
| `arg3` | `PCRE2_UCHAR16 * *` | Параметр исходного C-объявления. |
| `arg4` | `size_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_get_byname_16 ( pcre2_match_data_16 * , PCRE2_SPTR16 , PCRE2_UCHAR16 * * , size_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_get_byname_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c5cddd326851ac8e"></a>
## `pcre2_substring_get_byname_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_32 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR32` | Параметр исходного C-объявления. |
| `arg3` | `PCRE2_UCHAR32 * *` | Параметр исходного C-объявления. |
| `arg4` | `size_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_get_byname_32 ( pcre2_match_data_32 * , PCRE2_SPTR32 , PCRE2_UCHAR32 * * , size_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_get_byname_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b585d7098e0a70dd"></a>
## `pcre2_substring_get_byname_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_8 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR8` | Параметр исходного C-объявления. |
| `arg3` | `PCRE2_UCHAR8 * *` | Параметр исходного C-объявления. |
| `arg4` | `size_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_get_byname_8 ( pcre2_match_data_8 * , PCRE2_SPTR8 , PCRE2_UCHAR8 * * , size_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_get_byname_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_841a4c19245ba892"></a>
## `pcre2_substring_get_bynumber_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_16 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `PCRE2_UCHAR16 * *` | Параметр исходного C-объявления. |
| `arg4` | `size_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_get_bynumber_16 ( pcre2_match_data_16 * , uint32_t , PCRE2_UCHAR16 * * , size_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_get_bynumber_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5ec9b376899c8225"></a>
## `pcre2_substring_get_bynumber_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_32 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `PCRE2_UCHAR32 * *` | Параметр исходного C-объявления. |
| `arg4` | `size_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_get_bynumber_32 ( pcre2_match_data_32 * , uint32_t , PCRE2_UCHAR32 * * , size_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_get_bynumber_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7a4b30dc312aed89"></a>
## `pcre2_substring_get_bynumber_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_8 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `PCRE2_UCHAR8 * *` | Параметр исходного C-объявления. |
| `arg4` | `size_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_get_bynumber_8 ( pcre2_match_data_8 * , uint32_t , PCRE2_UCHAR8 * * , size_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_get_bynumber_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7d76d439a0e19678"></a>
## `pcre2_substring_length_byname_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_16 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR16` | Параметр исходного C-объявления. |
| `arg3` | `size_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_length_byname_16 ( pcre2_match_data_16 * , PCRE2_SPTR16 , size_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_length_byname_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e37280549006a58e"></a>
## `pcre2_substring_length_byname_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_32 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR32` | Параметр исходного C-объявления. |
| `arg3` | `size_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_length_byname_32 ( pcre2_match_data_32 * , PCRE2_SPTR32 , size_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_length_byname_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fce6817944f28434"></a>
## `pcre2_substring_length_byname_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_8 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR8` | Параметр исходного C-объявления. |
| `arg3` | `size_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_length_byname_8 ( pcre2_match_data_8 * , PCRE2_SPTR8 , size_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_length_byname_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d99f5ed7a5a81aa9"></a>
## `pcre2_substring_length_bynumber_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_16 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `size_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_length_bynumber_16 ( pcre2_match_data_16 * , uint32_t , size_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_length_bynumber_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f267963bd4c30e57"></a>
## `pcre2_substring_length_bynumber_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_32 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `size_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_length_bynumber_32 ( pcre2_match_data_32 * , uint32_t , size_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_length_bynumber_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8a46bb01cf6154b9"></a>
## `pcre2_substring_length_bynumber_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_8 *` | Параметр исходного C-объявления. |
| `arg2` | `uint32_t` | Параметр исходного C-объявления. |
| `arg3` | `size_t *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_length_bynumber_8 ( pcre2_match_data_8 * , uint32_t , size_t * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_length_bynumber_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a19591ba2f237819"></a>
## `pcre2_substring_list_free_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `PCRE2_UCHAR16 * *` | Параметр исходного C-объявления. |

```c
extern void pcre2_substring_list_free_16 ( PCRE2_UCHAR16 * * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_list_free_16(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0626167113d2d90c"></a>
## `pcre2_substring_list_free_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `PCRE2_UCHAR32 * *` | Параметр исходного C-объявления. |

```c
extern void pcre2_substring_list_free_32 ( PCRE2_UCHAR32 * * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_list_free_32(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a149898277a4b1a4"></a>
## `pcre2_substring_list_free_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `PCRE2_UCHAR8 * *` | Параметр исходного C-объявления. |

```c
extern void pcre2_substring_list_free_8 ( PCRE2_UCHAR8 * * )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_list_free_8(arg1 := input_arg1)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3d8c599a769a8771"></a>
## `pcre2_substring_list_get_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_16 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_UCHAR16 * * *` | Параметр исходного C-объявления. |
| `arg3` | `size_t * *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_list_get_16 ( pcre2_match_data_16 * , PCRE2_UCHAR16 * * * , size_t * * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_list_get_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b85e59a90130615c"></a>
## `pcre2_substring_list_get_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_32 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_UCHAR32 * * *` | Параметр исходного C-объявления. |
| `arg3` | `size_t * *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_list_get_32 ( pcre2_match_data_32 * , PCRE2_UCHAR32 * * * , size_t * * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_list_get_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b855e573d6688b59"></a>
## `pcre2_substring_list_get_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `pcre2_match_data_8 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_UCHAR8 * * *` | Параметр исходного C-объявления. |
| `arg3` | `size_t * *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_list_get_8 ( pcre2_match_data_8 * , PCRE2_UCHAR8 * * * , size_t * * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_list_get_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8b5bc2b010b24bf9"></a>
## `pcre2_substring_nametable_scan_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_16 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR16` | Параметр исходного C-объявления. |
| `arg3` | `PCRE2_SPTR16 *` | Параметр исходного C-объявления. |
| `arg4` | `PCRE2_SPTR16 *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_nametable_scan_16 ( const pcre2_code_16 * , PCRE2_SPTR16 , PCRE2_SPTR16 * , PCRE2_SPTR16 * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_nametable_scan_16(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5b23088b2c07b1ad"></a>
## `pcre2_substring_nametable_scan_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_32 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR32` | Параметр исходного C-объявления. |
| `arg3` | `PCRE2_SPTR32 *` | Параметр исходного C-объявления. |
| `arg4` | `PCRE2_SPTR32 *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_nametable_scan_32 ( const pcre2_code_32 * , PCRE2_SPTR32 , PCRE2_SPTR32 * , PCRE2_SPTR32 * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_nametable_scan_32(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df927dc471012952"></a>
## `pcre2_substring_nametable_scan_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_8 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR8` | Параметр исходного C-объявления. |
| `arg3` | `PCRE2_SPTR8 *` | Параметр исходного C-объявления. |
| `arg4` | `PCRE2_SPTR8 *` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_nametable_scan_8 ( const pcre2_code_8 * , PCRE2_SPTR8 , PCRE2_SPTR8 * , PCRE2_SPTR8 * )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_nametable_scan_8(arg1 := input_arg1; arg2 := input_arg2; arg3 := input_arg3; arg4 := input_arg4)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_57188f2bc4aeaa7c"></a>
## `pcre2_substring_number_from_name_16`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_16 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR16` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_number_from_name_16 ( const pcre2_code_16 * , PCRE2_SPTR16 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_number_from_name_16(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1026](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1026)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aeed4339fcea3814"></a>
## `pcre2_substring_number_from_name_32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_32 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR32` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_number_from_name_32 ( const pcre2_code_32 * , PCRE2_SPTR32 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_number_from_name_32(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1030)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5cae0161a2c56c27"></a>
## `pcre2_substring_number_from_name_8`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg1` | `const pcre2_code_8 *` | Параметр исходного C-объявления. |
| `arg2` | `PCRE2_SPTR8` | Параметр исходного C-объявления. |

```c
extern int pcre2_substring_number_from_name_8 ( const pcre2_code_8 * , PCRE2_SPTR8 )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
text\regex\pcre2\pcre2_substring_number_from_name_8(arg1 := input_arg1; arg2 := input_arg2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pcre2.h.in:1022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/pcre2/src/pcre2.h.in#L1022)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.
