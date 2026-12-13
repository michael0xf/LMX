# base:sljit — справка по методам

Закреплённая версия исходников: `0.95 header API; untagged snapshot`. Лицензия: BSD-2-Clause.

<a id="example"></a>
## Пример на LMX · `sljit_get_compiler_error`

Создадим компилятор SLJIT и убедимся, что получили действительный указатель. Перед выводом первой инструкции прочитаем код ошибки.

```lm2
ReadyToCompile:
    @code\jit\sljit\struct_sljit_compiler: compiler
    return: int
    run:
        code\jit\sljit\sljit_s32: status := code\jit\sljit\sljit_get_compiler_error(compiler)
        return: status = 0
```

У только что созданного компилятора код равен нулю. Если код иной, продолжать генерацию нельзя.

[`sljit_get_compiler_error`](#method-capi_b9a63a4225f0c477)

## Практические примеры

- [Скомпилировать сложение двух аргументов в памяти](#scenario-more_systems_sljit_sum)

## Примеры вызовов

[`sljit_emit_fcopy`](#worked-capi_57c4dfc0095f6ae5) · [`sljit_emit_label`](#worked-capi_d88ccb833f6ff19b) · [`sljit_emit_op0`](#worked-capi_3d0c4359f8810532) · [`sljit_emit_simd_mov`](#worked-capi_fe406532e63186fd)

[`sljit_get_generated_code_size`](#worked-capi_406080f344b99a1e) · [`sljit_has_cpu_feature`](#worked-capi_fa5718aae5b7d38b) · [`sljit_jump_is_mov_addr`](#worked-capi_2d956b71920baa4d) · [`sljit_stack_resize`](#worked-capi_118ab28167165076)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_e89b0a52ecf8cbb8"></a>
## `sljit_alloc_memory`

Выделите небольшой объем memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `size` | `sljit_s32` | Число вспомогательных байтов для выделения на время жизни компилятора. † |

**Тип результата LMX:** `@SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void * sljit_alloc_memory ( struct sljit_compiler * compiler , sljit_s32 size )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void *`.

**Форма вызова [`sljit_alloc_memory`](../code.lm2#L968):**

```lm2
code\jit\sljit\sljit_alloc_memory(input_compiler input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Выделите небольшой объем memory. Размер должен быть <= 64 byte для битовой архитектуры 32 и <= 128 byte для битовой архитектуры 64. Область memory принадлежит compiler и освобождается sljit_free_compiler. Возвращаемый pointer выравнивается по sizeof(sljit_sw). Отлично подходит для выделения небольших блоков во время компиляции и не нужно беспокоиться об их освобождении. Размера достаточно, чтобы вместить не более pointer 16. Если размер находится за пределами диапазона, function вернет значение NULL. Однако это return value не указывает на то, что memory больше нет (не устанавливает текущий error code compiler в состояние нехватки memory).

</details>

**Реализация C:** [sljitLir.c:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-715)

Источник: [sljitLir.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-690) · [Адаптер LMX: code.lm2:957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-957) · [sljitLir.h:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-699) · [Адаптер LMX: code.lm2:957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-957)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:699 (sljit: sljit_alloc_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-699) · [Адаптер LMX: code.lm2:957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-957)


<a id="method-capi_c0d0ccc561e36951"></a>
## `sljit_allocate_stack`

Выделяет новый stack. Возвращает NULL в случае неудачи.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `start_size` | `sljit_uw` | Начальный размер обеспеченной памятью части стека в байтах. † |
| `max_size` | `sljit_uw` | Максимальный зарезервированный размер стека в байтах. † |
| `allocator_data` | `@` | Пользовательский контекст, передаваемый настроенному выделителю памяти компилятора либо стека. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_stack_ptr_SLJIT_FUNC`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_stack * SLJIT_FUNC sljit_allocate_stack ( sljit_uw start_size , sljit_uw max_size , void * allocator_data )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_stack * SLJIT_FUNC`.

**Форма вызова [`sljit_allocate_stack`](../code.lm2#L1861):**

```lm2
code\jit\sljit\sljit_allocate_stack(input_start_size input_max_size input_allocator_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Выделяет новый stack. Возвращает NULL в случае неудачи.

Примечание: см. sljit_create_compiler для объяснения allocator_data.

</details>

**Реализация C — варианты исходников:** [sljitUtils.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-190) · [sljitUtils.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-267)

Источник: [sljitLir.h:2714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2714) · [Адаптер LMX: code.lm2:1851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1851) · [sljitLir.h:2716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2716) · [Адаптер LMX: code.lm2:1851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1851)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2716 (sljit: sljit_allocate_stack)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2716) · [Адаптер LMX: code.lm2:1851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1851)


<a id="method-capi_242972bdfcc2c16c"></a>
## `sljit_cmp_info`

Если type находится между SLJIT_ORDERED_EQUAL и SLJIT_ORDERED_LESS_EQUAL, sljit_cmp_info , возвращается: ноль — если процессор поддерживает type сравнения с плавающей запятой один — если для сравнения требуется две машинные инструкции два — если для сравнения требуется более двух машинных инструкций

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `sljit_s32` | Условие сравнения, для которого запрашивается поддержка процессором либо свойства эмуляции. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_cmp_info ( sljit_s32 type )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_cmp_info`](../code.lm2#L2261):**

```lm2
code\jit\sljit\sljit_cmp_info(input_type)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если результат ненулевой, рекомендуется избегать использования указанного type сравнения, если это легко сделать.

В противном случае он возвращает ноль.

</details>

<details>
<summary>Реализация C — варианты исходников (9)</summary>

- [sljitLir.c:3652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3652)
- [sljitNativeALPHA_64.c:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-608)
- [sljitNativeARM_64.c:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-667)
- [sljitNativeLOONGARCH_64.c:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-860)
- [sljitNativeMIPS_common.c:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-921)
- [sljitNativePPC_common.c:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-805)
- [sljitNativeRISCV_common.c:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1113)
- [sljitNativeS390X.c:1681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1681)
- [sljitNativeX86_common.c:1103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-1103)

</details>

Источник: [sljitLir.h:818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-818) · [Адаптер LMX: code.lm2:2253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2253) · [sljitLir.h:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-828) · [Адаптер LMX: code.lm2:2253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2253)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:828 (sljit: sljit_cmp_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-828) · [Адаптер LMX: code.lm2:2253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2253)


<a id="method-capi_fe7cf6c412eca20e"></a>
## `sljit_compiler_get_allocator_data`

Возвращает данные allocator, переданные в sljit_create_compiler.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |

**Тип результата LMX:** `@`.

```c
static SLJIT_INLINE void * sljit_compiler_get_allocator_data ( struct sljit_compiler * compiler )
```

**Нативный результат:** `SLJIT_INLINE void *`.

**Форма вызова [`sljit_compiler_get_allocator_data`](../code.lm2#L1993):**

```lm2
code\jit\sljit\sljit_compiler_get_allocator_data(input_compiler)
```

**Реализация в заголовке:** [sljitLir.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-702) · [Адаптер LMX: code.lm2:1987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1987)

Источник: [sljitLir.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-701) · [Адаптер LMX: code.lm2:1987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1987) · [sljitLir.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-702) · [Адаптер LMX: code.lm2:1987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1987)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:702 (sljit: sljit_compiler_get_allocator_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-702) · [Адаптер LMX: code.lm2:1987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1987)


<a id="method-capi_b1e07e9c1248f388"></a>
## `sljit_compiler_get_user_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |

**Тип результата LMX:** `@`.

```c
static SLJIT_INLINE void * sljit_compiler_get_user_data ( struct sljit_compiler * compiler )
```

**Нативный результат:** `SLJIT_INLINE void *`.

**Форма вызова [`sljit_compiler_get_user_data`](../code.lm2#L1998):**

```lm2
code\jit\sljit\sljit_compiler_get_user_data(input_compiler)
```

**Реализация в заголовке:** [sljitLir.h:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-705) · [Адаптер LMX: code.lm2:1987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1987)

Источник: [sljitLir.h:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-705) · [Адаптер LMX: code.lm2:1987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1987)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:705 (sljit: sljit_compiler_get_user_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-705) · [Адаптер LMX: code.lm2:1987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1987)


<a id="method-capi_48c07dc146d75ffa"></a>
## `sljit_compiler_set_user_data`

Устанавливает/получает пользовательские данные для compiler.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static SLJIT_INLINE void sljit_compiler_set_user_data ( struct sljit_compiler * compiler , void * user_data )
```

**Нативный результат:** `SLJIT_INLINE void`.

**Форма вызова [`sljit_compiler_set_user_data`](../code.lm2#L896):**

```lm2
code\jit\sljit\sljit_compiler_set_user_data(input_compiler input_user_data)
```

**Реализация в заголовке:** [sljitLir.h:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-704) · [Адаптер LMX: code.lm2:889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-889)

Источник: [sljitLir.h:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-703) · [Адаптер LMX: code.lm2:889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-889) · [sljitLir.h:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-704) · [Адаптер LMX: code.lm2:889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-889)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:704 (sljit: sljit_compiler_set_user_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-704) · [Адаптер LMX: code.lm2:889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-889)


<a id="method-capi_06b5b0ec035a99da"></a>
## `sljit_compiler_verbose`

Передача NULL отключает подробную информацию.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `verbose` | `@FILE` | Файловый поток C, используемый операцией. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_compiler_verbose ( struct sljit_compiler * compiler , FILE * verbose )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_compiler_verbose`](../code.lm2#L909):**

```lm2
code\jit\sljit\sljit_compiler_verbose(input_compiler input_verbose)
```

**Реализация C:** [sljitLir.c:1168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-1168)

Источник: [sljitLir.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-708) · [Адаптер LMX: code.lm2:901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-901) · [sljitLir.h:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-709) · [Адаптер LMX: code.lm2:901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-901)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:709 (sljit: sljit_compiler_verbose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-709) · [Адаптер LMX: code.lm2:901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-901)


<a id="method-capi_a4af95035a7ed909"></a>
## `sljit_create_compiler`

Создает compiler SLJIT. allocator_data требуется некоторым специальным менеджерам memory. Этот pointer передается макросам SLJIT_MALLOC и SLJIT_FREE. Большинство allocator (в том числе и по умолчанию) игнорируют это значение, и рекомендуется передавать NULL в качестве фиктивного значения для allocator_data.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `allocator_data` | `@` | Пользовательский контекст, передаваемый настроенному выделителю памяти компилятора либо стека. † |

**Тип результата LMX:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_compiler`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_compiler * sljit_create_compiler ( void * allocator_data )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_compiler *`.

**Форма вызова [`sljit_create_compiler`](../code.lm2#L1940):**

```lm2
code\jit\sljit\sljit_create_compiler(input_allocator_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Возвращает NULL в случае неудачи.

</details>

**Реализация C:** [sljitLir.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-486)

Источник: [sljitLir.h:663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-663) · [Адаптер LMX: code.lm2:1932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1932) · [sljitLir.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-670) · [Адаптер LMX: code.lm2:1932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1932)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:670 (sljit: sljit_create_compiler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-670) · [Адаптер LMX: code.lm2:1932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1932)

<a id="scenario-more_systems_sljit_sum"></a>
**Скомпилировать сложение двух аргументов в памяти**

SLJIT создаёт машинный код во время работы программы. Опишем функцию с двумя целыми аргументами, сложением и возвратом результата.

```lm3
include: "../bindings/code.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/base_sljit.lm2"

MoreSystemsSljitSum:
    return: int
    run:
        @code\jit\sljit\struct_sljit_compiler: compiler := code\jit\sljit\sljit_create_compiler(0)
        Standard\assert(compiler != 0)
        Standard\assert(code\jit\sljit\sljit_emit_enter(compiler 0 SljitNative\MORE_SYSTEMS_SUM_SIGNATURE() 1 2 0) = SljitNative\SLJIT_SUCCESS())
        Standard\assert(code\jit\sljit\sljit_emit_op2(compiler SljitNative\SLJIT_ADD() SljitNative\SLJIT_R0() 0 SljitNative\SLJIT_S0() 0 SljitNative\SLJIT_S1() 0) = SljitNative\SLJIT_SUCCESS())
        Standard\assert(code\jit\sljit\sljit_emit_return(compiler SljitNative\SLJIT_MOV() SljitNative\SLJIT_R0() 0) = SljitNative\SLJIT_SUCCESS())
        @: machineCode := code\jit\sljit\sljit_generate_code(compiler 0 0)
        Standard\assert(machineCode != 0)
        code\jit\sljit\sljit_free_compiler(compiler)
        Standard\assert(SljitNative\callSum(machineCode 20 22) = 42)
        Standard\assert(SljitNative\callSum(machineCode, -3, 4) = 1)
        code\jit\sljit\sljit_free_code(machineCode 0)
        Standard\puts("JIT sums: 20 + 22 = 42; -3 + 4 = 1")
        return: 0
```

Сгенерированный код вычисляет 20 + 22 = 42 и −3 + 4 = 1. Память компилятора и исполняемый код освобождаются отдельными вызовами.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sljit_sum.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sljit_sum.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_872a5a2a475c00bb"></a>
## `sljit_deserialize_compiler`

Создайте новый instance compiler из buffer, созданного sljit_serialize_compiler(). Если операция прошла успешно, возвращается новый instance compiler. В противном случае возвращаемое значение — NULL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `buffer` | `@sljit_uw` | Байты сериализованного состояния для восстановления экземпляра компилятора. † |
| `size` | `sljit_uw` | Длина сериализованного входного буфера в байтах. † |
| `options` | `sljit_s32` | Флаги десериализации, управляющие восстановлением состояния компилятора. † |
| `allocator_data` | `@` | Пользовательский контекст, передаваемый настроенному выделителю памяти компилятора либо стека. † |

**Тип результата LMX:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_compiler`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_compiler * sljit_deserialize_compiler ( sljit_uw * buffer , sljit_uw size , sljit_s32 options , void * allocator_data )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_compiler *`.

**Форма вызова [`sljit_deserialize_compiler`](../code.lm2#L884):**

```lm2
code\jit\sljit\sljit_deserialize_compiler(input_buffer input_size input_options input_allocator_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

buffer указывает на данные memory, выровненные по словам, которые были созданы с помощью sljit_serialize_compiler(). Размер — это размер в byte. Опции buffer должны быть 0
allocator_data . укажите данные, специфичные для allocator, дополнительные сведения см. в sljit_create_compiler().

Примечания:
— Метки, назначенные переходам, восстанавливаются с соответствующей меткой в наборе меток, созданном десериализатором. Целевые address, присвоенные переходам, также восстанавливаются. Неинициализированные прыжки остаются неинициализированными.
- После десериализации sljit_generate_code() выполняет
не обязательно должна быть следующей операцией над возвращенным compiler, генерацию кода можно продолжить.
Даже sljit_serialize_compiler() можно вызвать снова.
— Если отладка включена, buffer без отладочной информации не могут быть десериализованы.

</details>

**Реализация C:** [sljitSerialize.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-323)

Источник: [sljitLir.h:2637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2637) · [Адаптер LMX: code.lm2:871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-871) · [sljitLir.h:2661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2661) · [Адаптер LMX: code.lm2:871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-871)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2661 (sljit: sljit_deserialize_compiler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2661) · [Адаптер LMX: code.lm2:871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-871)


<a id="method-capi_296c709d002e404d"></a>
## `sljit_emit_aligned_label`

Создает метку, адрес которой соответствует степени значения 2. Когда для выравнивания метки необходимо добавить дополнительное пространство, оно заполняется инструкциями SLJIT_NOP. Эти метки обычно обозначают конец блока компиляции, а за ним следуют новая function или некоторые данные, доступные read-only (например, таблица переходов). В этих типичных случаях SLJIT_NOPs никогда не выполняется.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `alignment` | `sljit_s32` | Требуемое выравнивание выделяемой или обрабатываемой памяти. † |
| `buffers` | `@struct_sljit_read_only_buffer` | Связанные описатели блоков данных для чтения, размещаемых у выровненной метки. † |

**Тип результата LMX:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_label`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_label * sljit_emit_aligned_label ( struct sljit_compiler * compiler , sljit_s32 alignment , struct sljit_read_only_buffer * buffers )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_label *`.

**Форма вызова [`sljit_emit_aligned_label`](../code.lm2#L1033):**

```lm2
code\jit\sljit\sljit_emit_aligned_label(input_compiler input_alignment input_buffers)
```

<details>
<summary>Подробности из документации библиотеки</summary>

При желании с помощью этой операции можно выделить buffer для хранения данных или кода, доступных read-only. buffer передаются в виде цепочного списка, и для каждого элемента списка выделяется отдельная область memory. Все buffer выравниваются по размеру инструкции SLJIT_NOP, а их начальный адрес возвращается в виде метки. Для получения реального адреса можно использовать function sljit_get_label_abs_addr или операцию SLJIT_MOV_ABS_ADDR.

Метка первого buffer всегда совпадает с возвращаемой меткой. buffer изначально инициализируются инструкциями SLJIT_NOP. alignment buffer можно управлять по их начальному адресу и размерам. Если начальный адрес выровнен по N, а размер также делится на N, следующий buffer выравнивается по N. Т.е. если buffer выровнен по byte 16 и его размер делится на 4, следующий buffer выравнивается по byte 4.

Примечание. Если buffer выровнен по N (>=2) byte, он также выровнен по N/2 по byte.

align представляет alignment, и его значение может быть указано константами SLJIT_LABEL_*.

buffers — это список buffer, доступных read-only, хранящихся в цепном списке.
После вызова sljit_generate_code эти buffer можно изменить с помощью function sljit_read_only_buffer_start_writing() /
sljit_read_only_buffer_end_writing() .

Примечание: пул констант (если имеется) может храниться перед меткой.

</details>

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:2739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2739)
- [sljitNativeARM_32.c:3225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3225)
- [sljitNativeARM_64.c:2473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2473)
- [sljitNativeARM_T2_32.c:2790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2790)
- [sljitNativeLOONGARCH_64.c:2751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2751)
- [sljitNativeMIPS_common.c:3401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3401)
- [sljitNativePPC_common.c:2522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2522)
- [sljitNativeRISCV_common.c:3388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3388)
- [sljitNativeS390X.c:3697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3697)
- [sljitNativeX86_common.c:3590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3590)

</details>

Источник: [sljitLir.h:1681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1681) · [Адаптер LMX: code.lm2:1019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1019) · [sljitLir.h:1711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1711) · [Адаптер LMX: code.lm2:1019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1019)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1711 (sljit: sljit_emit_aligned_label)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1711) · [Адаптер LMX: code.lm2:1019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1019)


<a id="method-capi_6aa5a5f908f7baf1"></a>
## `sljit_emit_atomic_load`

Пара операций sljit_emit_atomic_load и sljit_emit_atomic_store может выполнять atomic операцию чтения-изменения-записи. Сначала необходимо загрузить unsigned значение из memory с помощью sljit_emit_atomic_load. Затем обновленное значение должно быть записано обратно в ту же ячейку memory с помощью sljit_emit_atomic_store. thread может выполнять только одну atomic операцию за раз.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `op` | `sljit_s32` | Код операции SLJIT вместе с поддерживаемыми модификаторами разрядности операндов и флагов результата. † |
| `dst_reg` | `sljit_s32` | Целевой регистр общего назначения, принимающий результат операции. † |
| `mem_reg` | `sljit_s32` | Регистр общего назначения с адресом памяти, к которой выполняется атомарный доступ. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_atomic_load ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst_reg , sljit_s32 mem_reg )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_atomic_load`](../code.lm2#L1097):**

```lm2
code\jit\sljit\sljit_emit_atomic_load(input_compiler input_op input_dst_reg input_mem_reg)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Следующие условия должны быть удовлетворены, иначе операция не определена:
- адрес, указанный в mem_reg, должен быть кратен размеру значения (поддерживаются только обновления с естественным выравниванием)
- между операциями загрузки и сохранения не допускаются никакие операции с memory
- операция с memory (op) и базовый адрес (хранящийся в mem_reg), передаваемые операциям загрузки/сохранения, должны быть одинаковыми (mem_reg может быть другим регистром, только его значение должно быть одинаковым)
— магазин всегда должен следить за загрузкой одной и той же транзакции.

op должен быть между SLJIT_MOV и SLJIT_MOV_P
dst_reg  — это регистр, куда будут загружаться данные, в mem_reg — базовый адрес загрузки memory (это не может быть SLJIT_SP или виртуальный регистр на x86-32)

flag: - (не изменяет flag)

</details>

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:3464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3464)
- [sljitNativeARM_32.c:4765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4765)
- [sljitNativeARM_64.c:3518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3518)
- [sljitNativeARM_T2_32.c:4442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4442)
- [sljitNativeLOONGARCH_64.c:3811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3811)
- [sljitNativeMIPS_common.c:4436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4436)
- [sljitNativePPC_common.c:3310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3310)
- [sljitNativeRISCV_common.c:4143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4143)
- [sljitNativeS390X.c:4604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4604)
- [sljitNativeX86_common.c:5067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5067)

</details>

Источник: [sljitLir.h:2378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2378) · [Адаптер LMX: code.lm2:1084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1084) · [sljitLir.h:2401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2401) · [Адаптер LMX: code.lm2:1084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1084)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2401 (sljit: sljit_emit_atomic_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2401) · [Адаптер LMX: code.lm2:1084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1084)


<a id="method-capi_22365a0f0e1ca400"></a>
## `sljit_emit_atomic_store`

Операции sljit_emit_atomic_load и sljit_emit_atomic_store позволяют выполнять atomic операции чтения-изменения-записи. См. описание sljit_emit_atomic_load.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `op` | `sljit_s32` | Код операции SLJIT вместе с поддерживаемыми модификаторами разрядности операндов и флагов результата. † |
| `src_reg` | `sljit_s32` | Регистр с новым значением для атомарной записи. † |
| `mem_reg` | `sljit_s32` | Регистр общего назначения с адресом памяти, к которой выполняется атомарный доступ. † |
| `temp_reg` | `sljit_s32` | Временный регистр, первоначально содержащий значение соответствующей атомарной загрузки для сравнения с обменом. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_atomic_store ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 src_reg , sljit_s32 mem_reg , sljit_s32 temp_reg )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_atomic_store`](../code.lm2#L1190):**

```lm2
code\jit\sljit\sljit_emit_atomic_store(input_compiler input_op input_src_reg input_mem_reg input_temp_reg)
```

<details>
<summary>Подробности из документации библиотеки</summary>

op должен находиться между SLJIT_MOV и SLJIT_MOV_P
src_reg  — это регистр, значение которого сохраняется в memory. mem_reg — базовый адрес хранилища memory (это не может быть SLJIT_SP или виртуальный регистр на x86 — 32)
temp_reg  — это рабочий регистр, который должен быть инициализирован значением, загруженным в dst_reg во время соответствующей операции sljit_emit_atomic_load, или операция не определена.
Регистр temp_reg сохраняет свое значение, если сохранение в memory прошло успешно. В противном случае его значение не определено.

flag: ATOMIC_STORED, если установлен flag ATOMIC_STORED, это означает, что memory обновляется новым значением. В противном случае memory не изменяется.

</details>

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:3495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3495)
- [sljitNativeARM_32.c:4800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4800)
- [sljitNativeARM_64.c:3579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3579)
- [sljitNativeARM_T2_32.c:4477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4477)
- [sljitNativeLOONGARCH_64.c:3876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3876)
- [sljitNativeMIPS_common.c:4470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4470)
- [sljitNativePPC_common.c:3344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3344)
- [sljitNativeRISCV_common.c:4177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4177)
- [sljitNativeS390X.c:4629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4629)
- [sljitNativeX86_common.c:5084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5084)

</details>

Источник: [sljitLir.h:2405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2405) · [Адаптер LMX: code.lm2:1177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1177) · [sljitLir.h:2422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2422) · [Адаптер LMX: code.lm2:1177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1177)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2422 (sljit: sljit_emit_atomic_store)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2422) · [Адаптер LMX: code.lm2:1177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1177)


<a id="method-capi_6b9ddf9c8f47f674"></a>
## `sljit_emit_call`

Вызов function, совместимой с compiler C (ABI). type должен быть SLJIT_CALL или SLJIT_CALL_REG_ARG. type можно комбинировать (или редактировать) с SLJIT_REWRITABLE_JUMP и/или SLJIT_CALL_RETURN arg_types , можно указать с помощью макроса SLJIT_ARGSx (SLJIT_ARG_RETURN / SLJIT_ARG_VALUE) .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `type` | `sljit_s32` | Флаги соглашения и поведения создаваемого вызова функции. † |
| `arg_types` | `sljit_s32` | Кодированные тип результата и упорядоченные типы аргументов, определяющие соглашение вызова создаваемой функции. † |

**Тип результата LMX:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_jump`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_call ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 arg_types )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Форма вызова [`sljit_emit_call`](../code.lm2#L1079):**

```lm2
code\jit\sljit\sljit_emit_call(input_compiler input_type input_arg_types)
```

<details>
<summary>Подробности из документации библиотеки</summary>

flag: уничтожить все flag.

</details>

<details>
<summary>Реализация C — варианты исходников (12)</summary>

- [sljitNativeALPHA_64.c:2904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2904)
- [sljitNativeARM_32.c:3503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3503)
- [sljitNativeARM_64.c:2553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2553)
- [sljitNativeARM_T2_32.c:3055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3055)
- [sljitNativeLOONGARCH_64.c:2891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2891)
- [sljitNativeMIPS_32.c:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=ru#line-338)
- [sljitNativeMIPS_64.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=ru#line-288)
- [sljitNativePPC_common.c:2697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2697)
- [sljitNativeRISCV_common.c:3545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3545)
- [sljitNativeS390X.c:3775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3775)
- [sljitNativeX86_32.c:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1039)
- [sljitNativeX86_64.c:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-897)

</details>

Источник: [sljitLir.h:1858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1858) · [Адаптер LMX: code.lm2:1067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1067) · [sljitLir.h:1864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1864) · [Адаптер LMX: code.lm2:1067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1067)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1864 (sljit: sljit_emit_call)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1864) · [Адаптер LMX: code.lm2:1067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1067)


<a id="method-capi_bf11b4c3cd5e9b56"></a>
## `sljit_emit_cmp`

Операция integer сравнения. В большинстве архитектур это реализовано как операция сравнения (sljit_emit_op2u с SLJIT_SUB), за которой следует sljit_emit_jump. Однако некоторые архитектуры (например, ARM64 или RISCV) могут дополнительно оптимизировать сгенерированный код. При необходимости рекомендуется использовать эту форму сравнения. type должен быть между SLJIT_EQUAL и SLJIT_SIG_LESS_EQUAL. type можно комбинировать (или редактировать) с SLJIT_32 или SLJIT_REWRITABLE_JUMP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `type` | `sljit_s32` | Условие перехода либо выбора вместе с поддерживаемыми флагами этой операции. † |
| `src1` | `sljit_s32` | Первый исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `src1w` | `sljit_sw` | Непосредственное значение либо расширение адресации первого исходного операнда. † |
| `src2` | `sljit_s32` | Второй исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `src2w` | `sljit_sw` | Непосредственное значение либо расширение адресации второго исходного операнда. † |

**Тип результата LMX:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_jump`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_cmp ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Форма вызова [`sljit_emit_cmp`](../code.lm2#L1616):**

```lm2
code\jit\sljit\sljit_emit_cmp(input_compiler input_type input_src1 input_src1w input_src2 input_src2w)
```

<details>
<summary>Подробности из документации библиотеки</summary>

flag: может уничтожать flag.

</details>

**Реализация C — варианты исходников:** [sljitLir.c:3572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3572) · [sljitNativeLOONGARCH_64.c:2907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2907) · [sljitNativeMIPS_common.c:3611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3611) · [sljitNativeRISCV_common.c:3561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3561)

Источник: [sljitLir.h:1866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1866) · [Адаптер LMX: code.lm2:1598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1598) · [sljitLir.h:1875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1875) · [Адаптер LMX: code.lm2:1598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1598)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1875 (sljit: sljit_emit_cmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1875) · [Адаптер LMX: code.lm2:1598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1598)


<a id="method-capi_f8269fd3ab88345d"></a>
## `sljit_emit_const`

Сохраните значение, которое можно изменить во время выполнения. Константой можно управлять с помощью sljit_get_const_addr и sljit_set_const.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `op` | `sljit_s32` | Код операции SLJIT вместе с поддерживаемыми модификаторами разрядности операндов и флагов результата. † |
| `dst` | `sljit_s32` | Целевой операнд, кодирующий регистр либо место в памяти. † |
| `dstw` | `sljit_sw` | Смещение адреса либо сдвиг индекса, связанное с целью в памяти. † |
| `init_value` | `sljit_sw` | Начальное значение создаваемой константы, которую впоследствии можно изменить. † |

**Тип результата LMX:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_const`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_const * sljit_emit_const ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_sw init_value )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_const *`.

**Форма вызова [`sljit_emit_const`](../code.lm2#L1737):**

```lm2
code\jit\sljit\sljit_emit_const(input_compiler input_op input_dst input_dstw input_init_value)
```

<details>
<summary>Подробности из документации библиотеки</summary>

op должен быть SLJIT_MOV, SLJIT_MOV32, SLJIT_MOV_S32,
SLJIT_MOV_U8, SLJIT_MOV32_U8

Примечание: когда используется SLJIT_MOV_U8, а dst является регистром, init_value поддерживает значение 9 со знаком bit между [-256..255]

Flags: - (не изменяет flag)

</details>

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:3531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3531)
- [sljitNativeARM_32.c:4846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4846)
- [sljitNativeARM_64.c:3715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3715)
- [sljitNativeARM_T2_32.c:4520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4520)
- [sljitNativeLOONGARCH_64.c:3998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3998)
- [sljitNativeMIPS_common.c:4510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4510)
- [sljitNativePPC_common.c:3382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3382)
- [sljitNativeRISCV_common.c:4729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4729)
- [sljitNativeS390X.c:4667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4667)
- [sljitNativeX86_common.c:5255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5255)

</details>

Источник: [sljitLir.h:2440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2440) · [Адаптер LMX: code.lm2:1724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1724) · [sljitLir.h:2450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2450) · [Адаптер LMX: code.lm2:1724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1724)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2450 (sljit: sljit_emit_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2450) · [Адаптер LMX: code.lm2:1724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1724)


<a id="method-capi_b9e11618c06dbbf5"></a>
## `sljit_emit_enter`

local_size должен быть >= 0 и <= SLJIT_MAX_LOCAL_SIZE.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `options` | `sljit_s32` | Настройки контекста функции, управляющие соглашением вызова, прологом и обращением с регистрами. † |
| `arg_types` | `sljit_s32` | Кодированные тип результата и упорядоченные типы аргументов, определяющие соглашение вызова создаваемой функции. † |
| `scratches` | `sljit_s32` | Кодированные количества временных регистров, доступных создаваемой функции. † |
| `saveds` | `sljit_s32` | Кодированные количества сохраняемых вызываемой стороной регистров, используемых создаваемой функцией. † |
| `local_size` | `sljit_s32` | Число байтов, резервируемых под локальные данные в стековом кадре функции. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_enter ( struct sljit_compiler * compiler , sljit_s32 options , sljit_s32 arg_types , sljit_s32 scratches , sljit_s32 saveds , sljit_s32 local_size )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_enter`](../code.lm2#L1223):**

```lm2
code\jit\sljit\sljit_emit_enter(input_compiler input_options input_arg_types input_scratches input_saveds input_local_size)
```

<details>
<summary>Реализация C — варианты исходников (11)</summary>

- [sljitNativeALPHA_64.c:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-736)
- [sljitNativeARM_32.c:1292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-1292)
- [sljitNativeARM_64.c:1274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1274)
- [sljitNativeARM_T2_32.c:1429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1429)
- [sljitNativeLOONGARCH_64.c:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-931)
- [sljitNativeMIPS_common.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-976)
- [sljitNativePPC_common.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-891)
- [sljitNativeRISCV_common.c:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1186)
- [sljitNativeS390X.c:1691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1691)
- [sljitNativeX86_32.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-313)
- [sljitNativeX86_64.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-456)

</details>

Источник: [sljitLir.h:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-934) · [Адаптер LMX: code.lm2:1210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1210) · [sljitLir.h:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-937) · [Адаптер LMX: code.lm2:1210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1210)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:937 (sljit: sljit_emit_enter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-937) · [Адаптер LMX: code.lm2:1210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1210)


<a id="method-capi_e0c4f88879c156c9"></a>
## `sljit_emit_fcmp`

Операция сравнения с плавающей запятой. В большинстве архитектур это реализовано как операция SLJIT_CMP_F32/64  (установка соответствующих flag), за которой следует sljit_emit_jump. Однако некоторые архитектуры (например: MIPS) могут дополнительно оптимизировать сгенерированный код. При необходимости рекомендуется использовать эту форму сравнения. type должен быть между SLJIT_F_EQUAL и SLJIT_ORDERED_LESS_EQUAL. type можно комбинировать (или редактировать) с SLJIT_32 или SLJIT_REWRITABLE_JUMP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `type` | `sljit_s32` | Условие перехода либо выбора вместе с поддерживаемыми флагами этой операции. † |
| `src1` | `sljit_s32` | Первый исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `src1w` | `sljit_sw` | Непосредственное значение либо расширение адресации первого исходного операнда. † |
| `src2` | `sljit_s32` | Второй исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `src2w` | `sljit_sw` | Непосредственное значение либо расширение адресации второго исходного операнда. † |

**Тип результата LMX:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_jump`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_fcmp ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Форма вызова [`sljit_emit_fcmp`](../code.lm2#L1630):**

```lm2
code\jit\sljit\sljit_emit_fcmp(input_compiler input_type input_src1 input_src1w input_src2 input_src2w)
```

<details>
<summary>Подробности из документации библиотеки</summary>

flag: уничтожить flag.
Примечание. Если какой-либо операнд имеет значение NaN, поведение зависит от type сравнения.

</details>

**Реализация C:** [sljitLir.c:3665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3665)

Источник: [sljitLir.h:1879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1879) · [Адаптер LMX: code.lm2:1598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1598) · [sljitLir.h:1889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1889) · [Адаптер LMX: code.lm2:1598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1598)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1889 (sljit: sljit_emit_fcmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1889) · [Адаптер LMX: code.lm2:1598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1598)


<a id="method-capi_57c4dfc0095f6ae5"></a>
## `sljit_emit_fcopy`

Специальное копирование данных, включающее регистры с плавающей запятой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `op` | `sljit_s32` | Код операции SLJIT вместе с поддерживаемыми модификаторами разрядности операндов и флагов результата. † |
| `freg` | `sljit_s32` | Регистр с плавающей точкой, участвующий в передаче без изменения битов. † |
| `reg` | `sljit_s32` | Целочисленный регистр либо пара регистров, участвующие в передаче без изменения битов. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fcopy ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 freg , sljit_s32 reg )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_fcopy`](../code.lm2#L1111):**

```lm2
code\jit\sljit\sljit_emit_fcopy(input_compiler input_op input_freg input_reg)
```

<a id="worked-capi_57c4dfc0095f6ae5"></a>
**Пример на LMX · `sljit_emit_fcopy`**

Соберём входные данные для `sljit_emit_fcopy` в одном описании метода.

```lm2
ReadSljitEmitFcopy:
    @code\jit\sljit\struct_sljit_compiler: compiler
    code\jit\sljit\sljit_s32: op
    code\jit\sljit\sljit_s32: freg
    code\jit\sljit\sljit_s32: reg
    return: code\jit\sljit\SLJIT_API_FUNC_ATTRIBUTE_sljit_s32
    run:
        return: code\jit\sljit\sljit_emit_fcopy(compiler op freg reg)
```

При вызове `run` получим значение типа `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

op должен быть между SLJIT_COPY_TO_F64 и SLJIT_COPY32_FROM_F32 freg должен быть регистром с плавающей запятой reg должен быть регистром или парой регистров

</details>

<details>
<summary>Реализация C — варианты исходников (14)</summary>

- [sljitNativeALPHA_64.c:2707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2707)
- [sljitNativeARM_32.c:3089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3089)
- [sljitNativeARM_64.c:2345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2345)
- [sljitNativeARM_T2_32.c:2654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2654)
- [sljitNativeLOONGARCH_64.c:2716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2716)
- [sljitNativeMIPS_32.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=ru#line-128)
- [sljitNativeMIPS_64.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=ru#line-177)
- [sljitNativePPC_32.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_32.c&lang=ru#line-431)
- [sljitNativePPC_64.c:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_64.c&lang=ru#line-691)
- [sljitNativeRISCV_32.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_32.c&lang=ru#line-81)
- [sljitNativeRISCV_64.c:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_64.c&lang=ru#line-221)
- [sljitNativeS390X.c:3650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3650)
- [sljitNativeX86_32.c:1609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1609)
- [sljitNativeX86_64.c:1378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-1378)

</details>

Источник: [sljitLir.h:1656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1656) · [Адаптер LMX: code.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1101) · [sljitLir.h:1662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1662) · [Адаптер LMX: code.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1101)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1662 (sljit: sljit_emit_fcopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1662) · [Адаптер LMX: code.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1101)


<a id="method-capi_12710799cc4f94d4"></a>
## `sljit_emit_fmem`

То же, что sljit_emit_mem, за исключением следующего:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `type` | `sljit_s32` | Вид загрузки либо записи, разрядность данных и поддерживаемые флаги изменения адреса памяти. † |
| `freg` | `sljit_s32` | Регистр со значением для записи либо принимающий значение из памяти. † |
| `mem` | `sljit_s32` | Операнд памяти, кодирующий базовый и необязательный индексный регистр. † |
| `memw` | `sljit_sw` | Смещение адреса либо сдвиг индекса, связанный с операндом памяти. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fmem ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 freg , sljit_s32 mem , sljit_sw memw )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_fmem`](../code.lm2#L1311):**

```lm2
code\jit\sljit\sljit_emit_fmem(input_compiler input_type input_freg input_mem input_memw)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Загрузка или сохранение пары регистров не поддерживается.

type должен быть SLJIT_MOV_F64 или SLJIT_MOV_F32 и может комбинироваться (или редактироваться) с flag SLJIT_MEM_*.
freg — это исходный или целевой регистр операции с плавающей запятой. mem должен быть операндом memory.

flag: - (не изменяет flag)

</details>

<details>
<summary>Реализация C — варианты исходников (5)</summary>

- [sljitLir.c:3745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3745)
- [sljitNativeALPHA_64.c:3386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3386)
- [sljitNativeARM_32.c:4041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4041)
- [sljitNativeARM_T2_32.c:3718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3718)
- [sljitNativeMIPS_common.c:4330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4330)

</details>

Источник: [sljitLir.h:2104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2104) · [Адаптер LMX: code.lm2:1299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1299) · [sljitLir.h:2116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2116) · [Адаптер LMX: code.lm2:1299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1299)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2116 (sljit: sljit_emit_fmem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2116) · [Адаптер LMX: code.lm2:1299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1299)


<a id="method-capi_58369f4d532d513e"></a>
## `sljit_emit_fmem_update`

То же, что sljit_emit_mem_update, за исключением следующего:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `type` | `sljit_s32` | Вид загрузки либо записи, разрядность данных и поддерживаемые флаги изменения адреса памяти. † |
| `freg` | `sljit_s32` | Регистр со значением для записи либо принимающий значение из памяти. † |
| `mem` | `sljit_s32` | Операнд памяти, кодирующий базовый и необязательный индексный регистр. † |
| `memw` | `sljit_sw` | Смещение адреса либо сдвиг индекса, связанный с операндом памяти. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fmem_update ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 freg , sljit_s32 mem , sljit_sw memw )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_fmem_update`](../code.lm2#L1321):**

```lm2
code\jit\sljit\sljit_emit_fmem_update(input_compiler input_type input_freg input_mem input_memw)
```

<details>
<summary>Подробности из документации библиотеки</summary>

type должен быть SLJIT_MOV_F64 или SLJIT_MOV_F32 и может комбинироваться (или редактироваться) с flag SLJIT_MEM_*. freg — это исходный или целевой регистр операции с плавающей запятой. mem должен быть операндом memory.

flag: - (не изменяет flag)

</details>

**Реализация C — варианты исходников:** [sljitLir.c:3760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3760) · [sljitNativeARM_64.c:2909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2909) · [sljitNativePPC_common.c:3271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3271)

Источник: [sljitLir.h:2120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2120) · [Адаптер LMX: code.lm2:1299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1299) · [sljitLir.h:2130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2130) · [Адаптер LMX: code.lm2:1299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1299)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2130 (sljit: sljit_emit_fmem_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2130) · [Адаптер LMX: code.lm2:1299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1299)


<a id="method-capi_83b455229edfb9da"></a>
## `sljit_emit_fop1`

flag: - (может уничтожить flag)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `op` | `sljit_s32` | Код операции SLJIT вместе с поддерживаемыми модификаторами разрядности операндов и флагов результата. † |
| `dst` | `sljit_s32` | Целевой операнд, кодирующий регистр либо место в памяти. † |
| `dstw` | `sljit_sw` | Смещение адреса либо сдвиг индекса, связанное с целью в памяти. † |
| `src` | `sljit_s32` | Исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `srcw` | `sljit_sw` | Непосредственное значение, смещение памяти либо сдвиг индекса, связанное с src. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fop1 ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src , sljit_sw srcw )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_fop1`](../code.lm2#L1562):**

```lm2
code\jit\sljit\sljit_emit_fop1(input_compiler input_op input_dst input_dstw input_src input_srcw)
```

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:2548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2548)
- [sljitNativeARM_32.c:2919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2919)
- [sljitNativeARM_64.c:2195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2195)
- [sljitNativeARM_T2_32.c:2488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2488)
- [sljitNativeLOONGARCH_64.c:2527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2527)
- [sljitNativeMIPS_common.c:3234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3234)
- [sljitNativePPC_common.c:2369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2369)
- [sljitNativeRISCV_common.c:3218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3218)
- [sljitNativeS390X.c:3466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3466)
- [sljitNativeX86_common.c:3384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3384)

</details>

Источник: [sljitLir.h:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1578) · [Адаптер LMX: code.lm2:1547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1547) · [sljitLir.h:1582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1582) · [Адаптер LMX: code.lm2:1547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1547)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1582 (sljit: sljit_emit_fop1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1582) · [Адаптер LMX: code.lm2:1547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1547)


<a id="method-capi_b340ec0317bbb8ec"></a>
## `sljit_emit_fop2`

flag: - (может уничтожить flag)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `op` | `sljit_s32` | Код операции SLJIT вместе с поддерживаемыми модификаторами разрядности операндов и флагов результата. † |
| `dst` | `sljit_s32` | Целевой операнд, кодирующий регистр либо место в памяти. † |
| `dstw` | `sljit_sw` | Смещение адреса либо сдвиг индекса, связанное с целью в памяти. † |
| `src1` | `sljit_s32` | Первый исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `src1w` | `sljit_sw` | Непосредственное значение либо расширение адресации первого исходного операнда. † |
| `src2` | `sljit_s32` | Второй исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `src2w` | `sljit_sw` | Непосредственное значение либо расширение адресации второго исходного операнда. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fop2 ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_fop2`](../code.lm2#L1679):**

```lm2
code\jit\sljit\sljit_emit_fop2(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w)
```

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:2595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2595)
- [sljitNativeARM_32.c:2966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2966)
- [sljitNativeARM_64.c:2240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2240)
- [sljitNativeARM_T2_32.c:2535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2535)
- [sljitNativeLOONGARCH_64.c:2577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2577)
- [sljitNativeMIPS_common.c:3284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3284)
- [sljitNativePPC_common.c:2419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2419)
- [sljitNativeRISCV_common.c:3268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3268)
- [sljitNativeS390X.c:3522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3522)
- [sljitNativeX86_common.c:3466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3466)

</details>

Источник: [sljitLir.h:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1598) · [Адаптер LMX: code.lm2:1660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1660) · [sljitLir.h:1602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1602) · [Адаптер LMX: code.lm2:1660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1660)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1602 (sljit: sljit_emit_fop2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1602) · [Адаптер LMX: code.lm2:1660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1660)


<a id="method-capi_b9f62ba062960d38"></a>
## `sljit_emit_fop2r`

Аналогично sljit_emit_fop2, за исключением того, что местом назначения всегда является регистр.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `op` | `sljit_s32` | Код операции SLJIT вместе с поддерживаемыми модификаторами разрядности операндов и флагов результата. † |
| `dst_freg` | `sljit_s32` | Целевой регистр с плавающей точкой, принимающий результат операции. † |
| `src1` | `sljit_s32` | Первый исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `src1w` | `sljit_sw` | Непосредственное значение либо расширение адресации первого исходного операнда. † |
| `src2` | `sljit_s32` | Второй исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `src2w` | `sljit_sw` | Непосредственное значение либо расширение адресации второго исходного операнда. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fop2r ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst_freg , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_fop2r`](../code.lm2#L1132):**

```lm2
code\jit\sljit\sljit_emit_fop2r(input_compiler input_op input_dst_freg input_src1 input_src1w input_src2 input_src2w)
```

**Реализация C — варианты исходников:** [sljitLir.c:3552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3552) · [sljitNativeLOONGARCH_64.c:2650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2650) · [sljitNativeS390X.c:3590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3590) · [sljitNativeX86_common.c:3525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3525)

Источник: [sljitLir.h:1614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1614) · [Адаптер LMX: code.lm2:1116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1116) · [sljitLir.h:1615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1615) · [Адаптер LMX: code.lm2:1116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1116)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1615 (sljit: sljit_emit_fop2r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1615) · [Адаптер LMX: code.lm2:1116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1116)


<a id="method-capi_731e65a0d6314bfa"></a>
## `sljit_emit_fselect`

Выдайте команду условного выбора с плавающей запятой, которая перемещает src1 в dst_reg, если установлен условный flag, или src2_reg в dst_reg в противном случае. Условный flag должен быть установлен перед выполнением инструкции выбора.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `type` | `sljit_s32` | Условие перехода либо выбора вместе с поддерживаемыми флагами этой операции. † |
| `dst_freg` | `sljit_s32` | Целевой регистр с плавающей точкой, принимающий результат операции. † |
| `src1` | `sljit_s32` | Первый исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `src1w` | `sljit_sw` | Непосредственное значение либо расширение адресации первого исходного операнда. † |
| `src2_freg` | `sljit_s32` | Регистр с альтернативным значением, выбираемым при ложном условии. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fselect ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 dst_freg , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2_freg )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_fselect`](../code.lm2#L1429):**

```lm2
code\jit\sljit\sljit_emit_fselect(input_compiler input_type input_dst_freg input_src1 input_src1w input_src2_freg)
```

<details>
<summary>Подробности из документации библиотеки</summary>

type должен быть между SLJIT_EQUAL и SLJIT_ORDERED_LESS_EQUAL. type можно комбинировать (или редактировать) с SLJIT_32 для перемещения битовых значений 32 с плавающей запятой вместо битовых значений 64. dst_freg и src2_freg должны быть действительными. Регистры с плавающей запятой src1 должны быть действительными. операнд

Примечание. Если src1 является операндом memory, его значение может быть загружено, даже если условие ложно.

flag: - (не изменяет flag)

</details>

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:3141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3141)
- [sljitNativeARM_32.c:3813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3813)
- [sljitNativeARM_64.c:2762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2762)
- [sljitNativeARM_T2_32.c:3394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3394)
- [sljitNativeLOONGARCH_64.c:3245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3245)
- [sljitNativeMIPS_common.c:4052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4052)
- [sljitNativePPC_common.c:3056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3056)
- [sljitNativeRISCV_common.c:4043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4043)
- [sljitNativeS390X.c:4042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4042)
- [sljitNativeX86_common.c:3864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3864)

</details>

Источник: [sljitLir.h:2000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2000) · [Адаптер LMX: code.lm2:1413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1413) · [sljitLir.h:2015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2015) · [Адаптер LMX: code.lm2:1413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1413)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2015 (sljit: sljit_emit_fselect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2015) · [Адаптер LMX: code.lm2:1413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1413)


<a id="method-capi_a9ad0efac3ae5827"></a>
## `sljit_emit_fset32`

Устанавливает в регистр с плавающей запятой немедленное значение.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `freg` | `sljit_s32` | Целевой регистр с плавающей точкой для непосредственного значения. † |
| `value` | `sljit_f32` | Константа с плавающей точкой для загрузки в выбранный регистр. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fset32 ( struct sljit_compiler * compiler , sljit_s32 freg , sljit_f32 value )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_fset32`](../code.lm2#L1048):**

```lm2
code\jit\sljit\sljit_emit_fset32(input_compiler input_freg input_value)
```

<details>
<summary>Реализация C — варианты исходников (11)</summary>

- [sljitNativeALPHA_64.c:2667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2667)
- [sljitNativeARM_32.c:3021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3021)
- [sljitNativeARM_64.c:2289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2289)
- [sljitNativeARM_T2_32.c:2586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2586)
- [sljitNativeLOONGARCH_64.c:2676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2676)
- [sljitNativeMIPS_common.c:3360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3360)
- [sljitNativePPC_common.c:2482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2482)
- [sljitNativeRISCV_common.c:3348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3348)
- [sljitNativeS390X.c:3616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3616)
- [sljitNativeX86_32.c:1507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1507)
- [sljitNativeX86_64.c:1336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-1336)

</details>

Источник: [sljitLir.h:1620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1620) · [Адаптер LMX: code.lm2:1038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1038) · [sljitLir.h:1622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1622) · [Адаптер LMX: code.lm2:1038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1038)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1622 (sljit: sljit_emit_fset32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1622) · [Адаптер LMX: code.lm2:1038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1038)


<a id="method-capi_6da5fc994adf04f6"></a>
## `sljit_emit_fset64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `freg` | `sljit_s32` | Целевой регистр с плавающей точкой для непосредственного значения. † |
| `value` | `sljit_f64` | Константа с плавающей точкой для загрузки в выбранный регистр. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fset64 ( struct sljit_compiler * compiler , sljit_s32 freg , sljit_f64 value )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_fset64`](../code.lm2#L1062):**

```lm2
code\jit\sljit\sljit_emit_fset64(input_compiler input_freg input_value)
```

<details>
<summary>Реализация C — варианты исходников (14)</summary>

- [sljitNativeALPHA_64.c:2687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2687)
- [sljitNativeARM_32.c:3053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3053)
- [sljitNativeARM_64.c:2317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2317)
- [sljitNativeARM_T2_32.c:2618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2618)
- [sljitNativeLOONGARCH_64.c:2696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2696)
- [sljitNativeMIPS_32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=ru#line-88)
- [sljitNativeMIPS_64.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=ru#line-148)
- [sljitNativePPC_32.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_32.c&lang=ru#line-407)
- [sljitNativePPC_64.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_64.c&lang=ru#line-671)
- [sljitNativeRISCV_32.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_32.c&lang=ru#line-56)
- [sljitNativeRISCV_64.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_64.c&lang=ru#line-201)
- [sljitNativeS390X.c:3633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3633)
- [sljitNativeX86_32.c:1542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1542)
- [sljitNativeX86_64.c:1357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-1357)

</details>

Источник: [sljitLir.h:1624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1624) · [Адаптер LMX: code.lm2:1053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1053)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1624 (sljit: sljit_emit_fset64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1624) · [Адаптер LMX: code.lm2:1053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1053)


<a id="method-capi_49bae83f20a9a67e"></a>
## `sljit_emit_icall`

Вызов function, совместимой с compiler C (ABI). Прямая форма: установите src в SLJIT_IMM() и srcw в адрес Косвенная форма: любой другой допустимый type режима адресации должен быть SLJIT_CALL или SLJIT_CALL_REG_ARG. type можно комбинировать (или редактировать) с SLJIT_CALL_RETURN arg_types может быть указан с помощью макроса SLJIT_ARGSx (SLJIT_ARG_RETURN / SLJIT_ARG_VALUE) .

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `type` | `sljit_s32` | Флаги соглашения и поведения создаваемого вызова функции. † |
| `arg_types` | `sljit_s32` | Кодированные тип результата и упорядоченные типы аргументов, определяющие соглашение вызова создаваемой функции. † |
| `src` | `sljit_s32` | Операнд, задающий адрес целевой функции либо продолжения. † |
| `srcw` | `sljit_sw` | Непосредственный целевой адрес либо расширение адресации, связанное с src. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_icall ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 arg_types , sljit_s32 src , sljit_sw srcw )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_icall`](../code.lm2#L1295):**

```lm2
code\jit\sljit\sljit_emit_icall(input_compiler input_type input_arg_types input_src input_srcw)
```

<details>
<summary>Подробности из документации библиотеки</summary>

flag: уничтожить все flag.

</details>

<details>
<summary>Реализация C — варианты исходников (12)</summary>

- [sljitNativeALPHA_64.c:2953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2953)
- [sljitNativeARM_32.c:3603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3603)
- [sljitNativeARM_64.c:2634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2634)
- [sljitNativeARM_T2_32.c:3145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3145)
- [sljitNativeLOONGARCH_64.c:3037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3037)
- [sljitNativeMIPS_32.c:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=ru#line-394)
- [sljitNativeMIPS_64.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=ru#line-330)
- [sljitNativePPC_common.c:2767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2767)
- [sljitNativeRISCV_common.c:3725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3725)
- [sljitNativeS390X.c:3825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3825)
- [sljitNativeX86_32.c:1089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1089)
- [sljitNativeX86_64.c:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-917)

</details>

Источник: [sljitLir.h:1929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1929) · [Адаптер LMX: code.lm2:1279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1279) · [sljitLir.h:1937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1937) · [Адаптер LMX: code.lm2:1279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1279)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1937 (sljit: sljit_emit_icall)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1937) · [Адаптер LMX: code.lm2:1279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1279)


<a id="method-capi_749a507ea3af7d07"></a>
## `sljit_emit_ijump`

Выполните непрямой прыжок или быстрый вызов. Прямая форма: установите для src значение SLJIT_IMM() и для srcw адрес. Косвенная форма: любой другой допустимый type режима адресации должен находиться между SLJIT_JUMP и SLJIT_FAST_CALL.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `type` | `sljit_s32` | Условие перехода либо выбора вместе с поддерживаемыми флагами этой операции. † |
| `src` | `sljit_s32` | Операнд, задающий адрес целевой функции либо продолжения. † |
| `srcw` | `sljit_sw` | Непосредственный целевой адрес либо расширение адресации, связанное с src. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_ijump ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 src , sljit_sw srcw )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_ijump`](../code.lm2#L1522):**

```lm2
code\jit\sljit\sljit_emit_ijump(input_compiler input_type input_src input_srcw)
```

<details>
<summary>Подробности из документации библиотеки</summary>

flag: не изменяет flag.

</details>

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:2922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2922)
- [sljitNativeARM_32.c:3559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3559)
- [sljitNativeARM_64.c:2606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2606)
- [sljitNativeARM_T2_32.c:3112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3112)
- [sljitNativeLOONGARCH_64.c:3006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3006)
- [sljitNativeMIPS_common.c:3750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3750)
- [sljitNativePPC_common.c:2719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2719)
- [sljitNativeRISCV_common.c:3691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3691)
- [sljitNativeS390X.c:3791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3791)
- [sljitNativeX86_common.c:3689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3689)

</details>

Источник: [sljitLir.h:1921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1921) · [Адаптер LMX: code.lm2:1510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1510) · [sljitLir.h:1927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1927) · [Адаптер LMX: code.lm2:1510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1510)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1927 (sljit: sljit_emit_ijump)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1927) · [Адаптер LMX: code.lm2:1510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1510)


<a id="method-capi_13cfe4257a58a99d"></a>
## `sljit_emit_jump`

Выдать команду перехода. Пункт назначения не задан, только type прыжка. type должен быть между SLJIT_JUMP и SLJIT_FAST_CALL. type можно комбинировать (или редактировать) с SLJIT_REWRITABLE_JUMP.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `type` | `sljit_s32` | Условие перехода либо выбора вместе с поддерживаемыми флагами этой операции. † |

**Тип результата LMX:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_jump`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_jump ( struct sljit_compiler * compiler , sljit_s32 type )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Форма вызова [`sljit_emit_jump`](../code.lm2#L981):**

```lm2
code\jit\sljit\sljit_emit_jump(input_compiler input_type)
```

<details>
<summary>Подробности из документации библиотеки</summary>

flag: не изменяет flag.

</details>

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:2844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2844)
- [sljitNativeARM_32.c:3284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3284)
- [sljitNativeARM_64.c:2527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2527)
- [sljitNativeARM_T2_32.c:2844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2844)
- [sljitNativeLOONGARCH_64.c:2856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2856)
- [sljitNativeMIPS_common.c:3495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3495)
- [sljitNativePPC_common.c:2661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2661)
- [sljitNativeRISCV_common.c:3513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3513)
- [sljitNativeS390X.c:3751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3751)
- [sljitNativeX86_common.c:3666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3666)

</details>

Источник: [sljitLir.h:1851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1851) · [Адаптер LMX: code.lm2:972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-972) · [sljitLir.h:1856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1856) · [Адаптер LMX: code.lm2:972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-972)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1856 (sljit: sljit_emit_jump)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1856) · [Адаптер LMX: code.lm2:972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-972)


<a id="method-capi_d88ccb833f6ff19b"></a>
## `sljit_emit_label`

Создает метку, которая может быть целью инструкций перехода / mov_addr.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |

**Тип результата LMX:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_label`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_label * sljit_emit_label ( struct sljit_compiler * compiler )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_label *`.

**Форма вызова [`sljit_emit_label`](../code.lm2#L2008):**

```lm2
code\jit\sljit\sljit_emit_label(input_compiler)
```

<a id="worked-capi_d88ccb833f6ff19b"></a>
**Пример на LMX · `sljit_emit_label`**

Сохраним адрес, возвращённый `sljit_emit_label`, и проверим его перед обращением к данным.

```lm2
@code\jit\sljit\SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_label: address := code\jit\sljit\sljit_emit_label(compiler)
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:2723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2723)
- [sljitNativeARM_32.c:3209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3209)
- [sljitNativeARM_64.c:2457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2457)
- [sljitNativeARM_T2_32.c:2774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2774)
- [sljitNativeLOONGARCH_64.c:2735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2735)
- [sljitNativeMIPS_common.c:3384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3384)
- [sljitNativePPC_common.c:2506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2506)
- [sljitNativeRISCV_common.c:3372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3372)
- [sljitNativeS390X.c:3681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3681)
- [sljitNativeX86_common.c:3568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3568)

</details>

Источник: [sljitLir.h:1667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1667) · [Адаптер LMX: code.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2002) · [sljitLir.h:1669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1669) · [Адаптер LMX: code.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2002)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1669 (sljit: sljit_emit_label)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1669) · [Адаптер LMX: code.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2002)


<a id="method-capi_ddc85f4a8ee2b31e"></a>
## `sljit_emit_mem`

sljit_emit_mem выдает инструкции для различных операций с memory:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `type` | `sljit_s32` | Вид загрузки либо записи, разрядность данных и поддерживаемые флаги изменения адреса памяти. † |
| `reg` | `sljit_s32` | Регистр со значением для записи либо принимающий значение из памяти. † |
| `mem` | `sljit_s32` | Операнд памяти, кодирующий базовый и необязательный индексный регистр. † |
| `memw` | `sljit_sw` | Смещение адреса либо сдвиг индекса, связанный с операндом памяти. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_mem ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 reg , sljit_s32 mem , sljit_sw memw )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_mem`](../code.lm2#L1337):**

```lm2
code\jit\sljit\sljit_emit_mem(input_compiler input_type input_reg input_mem input_memw)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Когда SLJIT_MEM_UNALIGNED / SLJIT_MEM_ALIGNED_16 /
SLJIT_MEM_ALIGNED_32  установлен в argument type:
Выдавать инструкции для загрузки или сохранения невыровненной memory. Если SLJIT_UNALIGNED не определен, единственным способом доступа к данным невыровненной memory является использование sljit_emit_mem. В противном случае все операции (например.
sljit_emit_op1/2,  или sljit_emit_fop1/2)  поддерживает несогласованный доступ.
В общем, производительность невыровненного доступа к memory часто ниже, чем выровненного, и его следует избегать.

Когда в argument reg передается пара регистров:
Выдавайте инструкции для перемещения данных между парой регистров и memory. Пара регистров может быть указана макросом SLJIT_REG_PAIR. Первый регистр загружается или сохраняется в месте, указанном argument mem/memw, а конечный адрес этой операции является начальным адресом передачи данных между вторым регистром и memory. argument type должен быть SLJIT_MOV. Для этой операции разрешены параметры SLJIT_MEM_UNALIGNED / SLJIT_MEM_ALIGNED_*
.

type должен находиться между SLJIT_MOV и SLJIT_MOV_P и может комбинироваться (или редактироваться) с flag SLJIT_MEM_*. reg — это регистр или пара регистров, которые являются источником или местом назначения операции. mem должен быть операндом memory.

flag: - (не изменяет flag)

</details>

<details>
<summary>Реализация C — варианты исходников (11)</summary>

- [sljitNativeALPHA_64.c:3307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3307)
- [sljitNativeARM_32.c:3909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3909)
- [sljitNativeARM_64.c:2784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2784)
- [sljitNativeARM_T2_32.c:3424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3424)
- [sljitNativeLOONGARCH_64.c:3281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3281)
- [sljitNativeMIPS_common.c:4177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4177)
- [sljitNativePPC_common.c:3110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3110)
- [sljitNativeRISCV_common.c:4087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4087)
- [sljitNativeS390X.c:4085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4085)
- [sljitNativeX86_32.c:1333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1333)
- [sljitNativeX86_64.c:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-1082)

</details>

Источник: [sljitLir.h:2051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2051) · [Адаптер LMX: code.lm2:1325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1325) · [sljitLir.h:2079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2079) · [Адаптер LMX: code.lm2:1325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1325)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2079 (sljit: sljit_emit_mem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2079) · [Адаптер LMX: code.lm2:1325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1325)


<a id="method-capi_e53b20a91e5cd4b5"></a>
## `sljit_emit_mem_update`

Выполните одну загрузку или сохранение memory с помощью инструкции обновления. Если запрошенная форма инструкции не поддерживается CPU, она возвращает SLJIT_ERR_UNSUPPORTED вместо эмуляции инструкции. Это позволяет специализировать жесткие циклы на основе поддерживаемых форм инструкций (см. flag SLJIT_MEM_SUPP). Формы абсолютного адреса (SLJIT_MEM0) никогда не поддерживаются, а базовый (первый) регистр, указанный argument mem, не должен быть SLJIT_SP, а также должен отличаться от регистра, указанного argument reg.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `type` | `sljit_s32` | Вид загрузки либо записи, разрядность данных и поддерживаемые флаги изменения адреса памяти. † |
| `reg` | `sljit_s32` | Регистр со значением для записи либо принимающий значение из памяти. † |
| `mem` | `sljit_s32` | Операнд памяти, кодирующий базовый и необязательный индексный регистр. † |
| `memw` | `sljit_sw` | Смещение адреса либо сдвиг индекса, связанный с операндом памяти. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_mem_update ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 reg , sljit_s32 mem , sljit_sw memw )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_mem_update`](../code.lm2#L1349):**

```lm2
code\jit\sljit\sljit_emit_mem_update(input_compiler input_type input_reg input_mem input_memw)
```

<details>
<summary>Подробности из документации библиотеки</summary>

type должен находиться между SLJIT_MOV и SLJIT_MOV_P и может комбинироваться (или редактироваться) с flag SLJIT_MEM_*. reg — это регистр источника или назначения операции. mem должен быть операндом memory.

flag: - (не изменяет flag)

</details>

<details>
<summary>Реализация C — варианты исходников (5)</summary>

- [sljitLir.c:3725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3725)
- [sljitNativeARM_32.c:3940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3940)
- [sljitNativeARM_64.c:2855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2855)
- [sljitNativeARM_T2_32.c:3599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3599)
- [sljitNativePPC_common.c:3175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3175)

</details>

Источник: [sljitLir.h:2083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2083) · [Адаптер LMX: code.lm2:1325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1325) · [sljitLir.h:2100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2100) · [Адаптер LMX: code.lm2:1325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1325)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2100 (sljit: sljit_emit_mem_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2100) · [Адаптер LMX: code.lm2:1325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1325)


<a id="method-capi_3d0c4359f8810532"></a>
## `sljit_emit_op0`

flag: - (может уничтожить flag) Пропускать stack frame перед возвратом, если включена технология Intel Control-flow Enforcement (CET). Для других архитектур инструкции не выдаются.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `op` | `sljit_s32` | Код операции SLJIT вместе с поддерживаемыми модификаторами разрядности операндов и флагов результата. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op0 ( struct sljit_compiler * compiler , sljit_s32 op )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_op0`](../code.lm2#L953):**

```lm2
code\jit\sljit\sljit_emit_op0(input_compiler input_op)
```

<a id="worked-capi_3d0c4359f8810532"></a>
**Пример на LMX · `sljit_emit_op0`**

Соберём входные данные для `sljit_emit_op0` в одном описании метода.

```lm2
ReadSljitEmitOp0:
    @code\jit\sljit\struct_sljit_compiler: compiler
    code\jit\sljit\sljit_s32: op
    return: code\jit\sljit\SLJIT_API_FUNC_ATTRIBUTE_sljit_s32
    run:
        return: code\jit\sljit\sljit_emit_op0(compiler op)
```

При вызове `run` получим значение типа `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:1912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-1912)
- [sljitNativeARM_32.c:2376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2376)
- [sljitNativeARM_64.c:1607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1607)
- [sljitNativeARM_T2_32.c:1894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1894)
- [sljitNativeLOONGARCH_64.c:1910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-1910)
- [sljitNativeMIPS_common.c:2447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2447)
- [sljitNativePPC_common.c:1413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1413)
- [sljitNativeRISCV_common.c:2596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2596)
- [sljitNativeS390X.c:1918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1918)
- [sljitNativeX86_common.c:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-1420)

</details>

Источник: [sljitLir.h:1224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1224) · [Адаптер LMX: code.lm2:944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-944) · [sljitLir.h:1230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1230) · [Адаптер LMX: code.lm2:944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-944)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1230 (sljit: sljit_emit_op0)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1230) · [Адаптер LMX: code.lm2:944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-944)


<a id="method-capi_e9f435b919df9c97"></a>
## `sljit_emit_op1`

Следующие унарные операции поддерживаются с помощью sljit_emit_op2: - двоичное not: SLJIT_XOR с немедленным -1 в качестве src1 или src2 - отрицание: SLJIT_SUB с немедленным 0 в качестве src1

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `op` | `sljit_s32` | Код операции SLJIT вместе с поддерживаемыми модификаторами разрядности операндов и флагов результата. † |
| `dst` | `sljit_s32` | Целевой операнд, кодирующий регистр либо место в памяти. † |
| `dstw` | `sljit_sw` | Смещение адреса либо сдвиг индекса, связанное с целью в памяти. † |
| `src` | `sljit_s32` | Исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `srcw` | `sljit_sw` | Непосредственное значение, смещение памяти либо сдвиг индекса, связанное с src. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op1 ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src , sljit_sw srcw )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_op1`](../code.lm2#L1575):**

```lm2
code\jit\sljit\sljit_emit_op1(input_compiler input_op input_dst input_dstw input_src input_srcw)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Следующие унарные операции поддерживаются с помощью sljit_emit_op2: - двоичное not: SLJIT_XOR с немедленным -1 в качестве src1 или src2 - отрицание: SLJIT_SUB с немедленным 0 в качестве src1

Примечание: эти операции оптимизируются compiler, если цель CPU имеет для них специальные формы инструкций.

LEVAL будет определен позже с другими parameter по мере необходимости.

</details>

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:1953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-1953)
- [sljitNativeARM_32.c:2458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2458)
- [sljitNativeARM_64.c:1644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1644)
- [sljitNativeARM_T2_32.c:1990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1990)
- [sljitNativeLOONGARCH_64.c:1951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-1951)
- [sljitNativeMIPS_common.c:2595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2595)
- [sljitNativePPC_common.c:1622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1622)
- [sljitNativeRISCV_common.c:2646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2646)
- [sljitNativeS390X.c:2121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-2121)
- [sljitNativeX86_common.c:1899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-1899)

</details>

Источник: [sljitNativeS390X.c:2118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-2118) · [sljitLir.h:1313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1313) · [Адаптер LMX: code.lm2:1547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1547) · [sljitLir.h:1319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1319) · [Адаптер LMX: code.lm2:1547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1547)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1319 (sljit: sljit_emit_op1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1319) · [Адаптер LMX: code.lm2:1547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1547)


<a id="method-capi_cee8276803d6605e"></a>
## `sljit_emit_op2`

flag: - (может уничтожить flag) Пусть bit_length будет длиной операции поворота: 32 или 64. Второй операнд всегда маскируется (bit_length - 1).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `op` | `sljit_s32` | Код операции SLJIT вместе с поддерживаемыми модификаторами разрядности операндов и флагов результата. † |
| `dst` | `sljit_s32` | Целевой операнд, кодирующий регистр либо место в памяти. † |
| `dstw` | `sljit_sw` | Смещение адреса либо сдвиг индекса, связанное с целью в памяти. † |
| `src1` | `sljit_s32` | Первый исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `src1w` | `sljit_sw` | Непосредственное значение либо расширение адресации первого исходного операнда. † |
| `src2` | `sljit_s32` | Второй исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `src2w` | `sljit_sw` | Непосредственное значение либо расширение адресации второго исходного операнда. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op2 ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_op2`](../code.lm2#L1693):**

```lm2
code\jit\sljit\sljit_emit_op2(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w)
```

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:2009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2009)
- [sljitNativeARM_32.c:2502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2502)
- [sljitNativeARM_64.c:1751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1751)
- [sljitNativeARM_T2_32.c:2075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2075)
- [sljitNativeLOONGARCH_64.c:2008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2008)
- [sljitNativeMIPS_common.c:2660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2660)
- [sljitNativePPC_common.c:1765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1765)
- [sljitNativeRISCV_common.c:2712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2712)
- [sljitNativeS390X.c:2929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-2929)
- [sljitNativeX86_common.c:2691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-2691)

</details>

Источник: [sljitLir.h:1394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1394) · [Адаптер LMX: code.lm2:1660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1660) · [sljitLir.h:1400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1400) · [Адаптер LMX: code.lm2:1660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1660)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1400 (sljit: sljit_emit_op2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1400) · [Адаптер LMX: code.lm2:1660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1660)


<a id="method-capi_cd75c21c3dc411b2"></a>
## `sljit_emit_op2_shift`

Выполняет операцию сложения, при которой второй argument сдвигается на значение.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `op` | `sljit_s32` | Код операции SLJIT вместе с поддерживаемыми модификаторами разрядности операндов и флагов результата. † |
| `dst` | `sljit_s32` | Целевой операнд, кодирующий регистр либо место в памяти. † |
| `dstw` | `sljit_sw` | Смещение адреса либо сдвиг индекса, связанное с целью в памяти. † |
| `src1` | `sljit_s32` | Первый исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `src1w` | `sljit_sw` | Непосредственное значение либо расширение адресации первого исходного операнда. † |
| `src2` | `sljit_s32` | Второй исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `src2w` | `sljit_sw` | Непосредственное значение либо расширение адресации второго исходного операнда. † |
| `shift_arg` | `sljit_sw` | Непосредственная величина сдвига операнда сложения со сдвигом. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op2_shift ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w , sljit_sw shift_arg )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_op2_shift`](../code.lm2#L1655):**

```lm2
code\jit\sljit\sljit_emit_op2_shift(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w input_shift_arg)
```

<details>
<summary>Подробности из документации библиотеки</summary>

op должен быть SLJIT_ADD | SLJIT_SHL_IMM, , где непосредственное значение хранится в shift_arg.

flag: - (может уничтожить flag)

</details>

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:2195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2195)
- [sljitNativeARM_32.c:2636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2636)
- [sljitNativeARM_64.c:1900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1900)
- [sljitNativeARM_T2_32.c:2203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2203)
- [sljitNativeLOONGARCH_64.c:2177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2177)
- [sljitNativeMIPS_common.c:2848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2848)
- [sljitNativePPC_common.c:2128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2128)
- [sljitNativeRISCV_common.c:2899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2899)
- [sljitNativeS390X.c:3148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3148)
- [sljitNativeX86_common.c:3031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3031)

</details>

Источник: [sljitLir.h:1477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1477) · [Адаптер LMX: code.lm2:1635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1635) · [sljitLir.h:1482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1482) · [Адаптер LMX: code.lm2:1635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1635)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1482 (sljit: sljit_emit_op2_shift)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1482) · [Адаптер LMX: code.lm2:1635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1635)


<a id="method-capi_6544ad6fbf9e7e21"></a>
## `sljit_emit_op2cmpz`

Выполните integer арифметическую операцию, затем ее результат сравнивается с нулем. В большинстве архитектур он реализуется как sljit_emit_op2, за которым следует sljit_emit_jump. Однако некоторые архитектуры (например: RISCV) могут дополнительно оптимизировать сгенерированный код. Рекомендуется использовать эту форму операции, когда это необходимо (например, для циклов со счетчиками).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `op` | `sljit_s32` | Код операции SLJIT вместе с поддерживаемыми модификаторами разрядности операндов и флагов результата. † |
| `dst` | `sljit_s32` | Целевой операнд, кодирующий регистр либо место в памяти. † |
| `dstw` | `sljit_sw` | Смещение адреса либо сдвиг индекса, связанное с целью в памяти. † |
| `src1` | `sljit_s32` | Первый исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `src1w` | `sljit_sw` | Непосредственное значение либо расширение адресации первого исходного операнда. † |
| `src2` | `sljit_s32` | Второй исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `src2w` | `sljit_sw` | Непосредственное значение либо расширение адресации второго исходного операнда. † |

**Тип результата LMX:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_jump`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_op2cmpz ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Форма вызова [`sljit_emit_op2cmpz`](../code.lm2#L1719):**

```lm2
code\jit\sljit\sljit_emit_op2cmpz(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w)
```

<details>
<summary>Подробности из документации библиотеки</summary>

op должна быть операцией sljit_emit_op2, где может быть установлен нулевой flag, op можно комбинировать с установками flag состояния SLJIT_SET_*, за исключением bit опции SLJIT_SET_Z, SLJIT_REWRITABLE_JUMP  или SLJIT_JUMP_IF_*.

Примечание. SLJIT_JUMP_IF_NON_ZERO является операцией по умолчанию, если не указан ни SLJIT_JUMP_IF_ZERO, ни SLJIT_JUMP_IF_NON_ZERO.
flag: устанавливает flag переменной в зависимости от argument операции, нулевой flag не определен.

</details>

**Реализация C — варианты исходников:** [sljitLir.c:3683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3683) · [sljitLir.c:3700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3700)

Источник: [sljitLir.h:1897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1897) · [Адаптер LMX: code.lm2:1697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1697) · [sljitLir.h:1911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1911) · [Адаптер LMX: code.lm2:1697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1697)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1911 (sljit: sljit_emit_op2cmpz)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1911) · [Адаптер LMX: code.lm2:1697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1697)


<a id="method-capi_e65778ab4885b559"></a>
## `sljit_emit_op2r`

Аналогично sljit_emit_fop2, за исключением того, что местом назначения всегда является регистр.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `op` | `sljit_s32` | Код операции SLJIT вместе с поддерживаемыми модификаторами разрядности операндов и флагов результата. † |
| `dst_reg` | `sljit_s32` | Целевой регистр общего назначения, принимающий результат операции. † |
| `src1` | `sljit_s32` | Первый исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `src1w` | `sljit_sw` | Непосредственное значение либо расширение адресации первого исходного операнда. † |
| `src2` | `sljit_s32` | Второй исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `src2w` | `sljit_sw` | Непосредственное значение либо расширение адресации второго исходного операнда. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op2r ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst_reg , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_op2r`](../code.lm2#L1152):**

```lm2
code\jit\sljit\sljit_emit_op2r(input_compiler input_op input_dst_reg input_src1 input_src1w input_src2 input_src2w)
```

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:2082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2082)
- [sljitNativeARM_32.c:2569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2569)
- [sljitNativeARM_64.c:1814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1814)
- [sljitNativeARM_T2_32.c:2129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2129)
- [sljitNativeLOONGARCH_64.c:2083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2083)
- [sljitNativeMIPS_common.c:2750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2750)
- [sljitNativePPC_common.c:2022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2022)
- [sljitNativeRISCV_common.c:2792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2792)
- [sljitNativeS390X.c:3012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3012)
- [sljitNativeX86_common.c:2808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-2808)

</details>

Источник: [sljitLir.h:1419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1419) · [Адаптер LMX: code.lm2:1136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1136) · [sljitLir.h:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1420) · [Адаптер LMX: code.lm2:1136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1136)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1420 (sljit: sljit_emit_op2r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1420) · [Адаптер LMX: code.lm2:1136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1136)


<a id="method-capi_7c9af844d1b221d1"></a>
## `sljit_emit_op2u`

function sljit_emit_op2u аналогична sljit_emit_op2, за исключением того, что результат отбрасывается.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `op` | `sljit_s32` | Код операции SLJIT вместе с поддерживаемыми модификаторами разрядности операндов и флагов результата. † |
| `src1` | `sljit_s32` | Первый исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `src1w` | `sljit_sw` | Непосредственное значение либо расширение адресации первого исходного операнда. † |
| `src2` | `sljit_s32` | Второй исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `src2w` | `sljit_sw` | Непосредственное значение либо расширение адресации второго исходного операнда. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op2u ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_op2u`](../code.lm2#L1594):**

```lm2
code\jit\sljit\sljit_emit_op2u(input_compiler input_op input_src1 input_src1w input_src2 input_src2w)
```

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:2071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2071)
- [sljitNativeARM_32.c:2558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2558)
- [sljitNativeARM_64.c:1803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1803)
- [sljitNativeARM_T2_32.c:2118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2118)
- [sljitNativeLOONGARCH_64.c:2072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2072)
- [sljitNativeMIPS_common.c:2733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2733)
- [sljitNativePPC_common.c:2007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2007)
- [sljitNativeRISCV_common.c:2781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2781)
- [sljitNativeS390X.c:2999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-2999)
- [sljitNativeX86_common.c:2779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-2779)

</details>

Источник: [sljitLir.h:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1405) · [Адаптер LMX: code.lm2:1579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1579) · [sljitLir.h:1408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1408) · [Адаптер LMX: code.lm2:1579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1579)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1408 (sljit: sljit_emit_op2u)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1408) · [Адаптер LMX: code.lm2:1579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1579)


<a id="method-capi_b5375daf8329889f"></a>
## `sljit_emit_op_addr`

Сохраните значение метки (см.: sljit_set_label / sljit_set_target) Flags: - (не изменяет flag)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `op` | `sljit_s32` | Код операции SLJIT вместе с поддерживаемыми модификаторами разрядности операндов и флагов результата. † |
| `dst` | `sljit_s32` | Целевой операнд, кодирующий регистр либо место в памяти. † |
| `dstw` | `sljit_sw` | Смещение адреса либо сдвиг индекса, связанное с целью в памяти. † |

**Тип результата LMX:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_jump`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_op_addr ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Форма вызова [`sljit_emit_op_addr`](../code.lm2#L1481):**

```lm2
code\jit\sljit\sljit_emit_op_addr(input_compiler input_op input_dst input_dstw)
```

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:3577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3577)
- [sljitNativeARM_32.c:4883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4883)
- [sljitNativeARM_64.c:3761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3761)
- [sljitNativeARM_T2_32.c:4550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4550)
- [sljitNativeLOONGARCH_64.c:4046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-4046)
- [sljitNativeMIPS_common.c:4560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4560)
- [sljitNativePPC_common.c:3432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3432)
- [sljitNativeRISCV_common.c:4782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4782)
- [sljitNativeS390X.c:4777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4777)
- [sljitNativeX86_common.c:5342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5342)

</details>

Источник: [sljitLir.h:2463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2463) · [Адаптер LMX: code.lm2:1470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1470) · [sljitLir.h:2465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2465) · [Адаптер LMX: code.lm2:1470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1470)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2465 (sljit: sljit_emit_op_addr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2465) · [Адаптер LMX: code.lm2:1470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1470)


<a id="method-capi_bada82f2c1c0695b"></a>
## `sljit_emit_op_custom`

Любая инструкция может быть вставлена в stream команд с помощью sljit_emit_op_custom. Он имеет ту же цель, что и встроенная сборка. parameter size должен соответствовать размеру инструкции целевой архитектуры:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `instruction` | `@` | Байты машинной инструкции для вставки в создаваемый код. † |
| `size` | `sljit_u32` | Число байтов переданной машинной инструкции. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op_custom ( struct sljit_compiler * compiler , void * instruction , sljit_u32 size )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_op_custom`](../code.lm2#L925):**

```lm2
code\jit\sljit\sljit_emit_op_custom(input_compiler input_instruction input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

x86: 0 < размер <= 15, argument инструкции может быть выровнен по byte.
Thumb2: если размер == 2, argument инструкции должен быть выровнен по byte 2.
если размер == 4, argument инструкции должен быть выровнен по byte 4.
s390x: размер может быть 2, 4,  или 6, argument инструкции может быть выровнен по byte.
В противном случае: размер должен быть 4, а argument инструкции должен быть выровнен по byte 4.

</details>

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:2337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2337)
- [sljitNativeARM_32.c:2774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2774)
- [sljitNativeARM_64.c:2031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2031)
- [sljitNativeARM_T2_32.c:2340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2340)
- [sljitNativeLOONGARCH_64.c:2312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2312)
- [sljitNativeMIPS_common.c:2982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2982)
- [sljitNativePPC_common.c:2269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2269)
- [sljitNativeRISCV_common.c:3041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3041)
- [sljitNativeS390X.c:3299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3299)
- [sljitNativeX86_common.c:3214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3214)

</details>

Источник: [sljitLir.h:2529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2529) · [Адаптер LMX: code.lm2:914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-914) · [sljitLir.h:2540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2540) · [Адаптер LMX: code.lm2:914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-914)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2540 (sljit: sljit_emit_op_custom)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2540) · [Адаптер LMX: code.lm2:914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-914)


<a id="method-capi_505ea03dc1f47d16"></a>
## `sljit_emit_op_dst`

Копирует обратный адрес в dst. Адрес возврата — это адрес, по которому выполнение продолжается после возврата вызванной function (см.: sljit_emit_return / sljit_emit_return_void). Flags: — (не изменяет flag)

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `op` | `sljit_s32` | Код операции SLJIT вместе с поддерживаемыми модификаторами разрядности операндов и флагов результата. † |
| `dst` | `sljit_s32` | Целевой операнд, кодирующий регистр либо место в памяти. † |
| `dstw` | `sljit_sw` | Смещение адреса либо сдвиг индекса, связанное с целью в памяти. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op_dst ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_op_dst`](../code.lm2#L1466):**

```lm2
code\jit\sljit\sljit_emit_op_dst(input_compiler input_op input_dst input_dstw)
```

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:2299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2299)
- [sljitNativeARM_32.c:2715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2715)
- [sljitNativeARM_64.c:1989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1989)
- [sljitNativeARM_T2_32.c:2281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2281)
- [sljitNativeLOONGARCH_64.c:2268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2268)
- [sljitNativeMIPS_common.c:2936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2936)
- [sljitNativePPC_common.c:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2228)
- [sljitNativeRISCV_common.c:2997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2997)
- [sljitNativeS390X.c:3252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3252)
- [sljitNativeX86_common.c:3177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3177)

</details>

Источник: [sljitLir.h:1532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1532) · [Адаптер LMX: code.lm2:1454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1454) · [sljitLir.h:1538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1538) · [Адаптер LMX: code.lm2:1454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1454)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1538 (sljit: sljit_emit_op_dst)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1538) · [Адаптер LMX: code.lm2:1454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1454)


<a id="method-capi_74952049f64c7b61"></a>
## `sljit_emit_op_flags`

Выполните операцию, используя условные flag в качестве второго argument. type всегда должен находиться в диапазоне от SLJIT_EQUAL до SLJIT_ORDERED_LESS_EQUAL. Значение, представленное type, равно 1, если условие, представленное type, выполнено, и 0 в противном случае.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `op` | `sljit_s32` | Код операции SLJIT вместе с поддерживаемыми модификаторами разрядности операндов и флагов результата. † |
| `dst` | `sljit_s32` | Целевой операнд, кодирующий регистр либо место в памяти. † |
| `dstw` | `sljit_sw` | Смещение адреса либо сдвиг индекса, связанное с целью в памяти. † |
| `type` | `sljit_s32` | Условие перехода либо выбора вместе с поддерживаемыми флагами этой операции. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op_flags ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 type )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_op_flags`](../code.lm2#L1542):**

```lm2
code\jit\sljit\sljit_emit_op_flags(input_compiler input_op input_dst input_dstw input_type)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Когда op — SLJIT_MOV или SLJIT_MOV32:
Установите для dst значение, представленное type (0 или 1).
flag: - (не изменяет flag) Если op равен SLJIT_AND, SLJIT_AND32, SLJIT_OR, SLJIT_OR32, SLJIT_XOR,  или SLJIT_XOR32. Выполняет двоичную операцию, используя dst в качестве первого argument и значение, представленное type, в качестве второго argument. Результат записывается в dst.
flag: Z (может уничтожить flag)

</details>

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:2983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2983)
- [sljitNativeARM_32.c:3692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3692)
- [sljitNativeARM_64.c:2662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2662)
- [sljitNativeARM_T2_32.c:3235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3235)
- [sljitNativeLOONGARCH_64.c:3065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3065)
- [sljitNativeMIPS_common.c:3792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3792)
- [sljitNativePPC_common.c:2801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2801)
- [sljitNativeRISCV_common.c:3753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3753)
- [sljitNativeS390X.c:3858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3858)
- [sljitNativeX86_common.c:3726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3726)

</details>

Источник: [sljitLir.h:1939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1939) · [Адаптер LMX: code.lm2:1527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1527) · [sljitLir.h:1951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1951) · [Адаптер LMX: code.lm2:1527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1527)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1951 (sljit: sljit_emit_op_flags)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1951) · [Адаптер LMX: code.lm2:1527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1527)


<a id="method-capi_b018c06c5401ee25"></a>
## `sljit_emit_op_src`

Предварительная выборка значения, которое используется только один раз (и может быть впоследствии удалено).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `op` | `sljit_s32` | Код операции SLJIT вместе с поддерживаемыми модификаторами разрядности операндов и флагов результата. † |
| `src` | `sljit_s32` | Исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `srcw` | `sljit_sw` | Непосредственное значение, смещение памяти либо сдвиг индекса, связанное с src. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op_src ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 src , sljit_sw srcw )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_op_src`](../code.lm2#L1498):**

```lm2
code\jit\sljit\sljit_emit_op_src(input_compiler input_op input_src input_srcw)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Предварительная выборка значения, которое используется только один раз (и может быть впоследствии удалено).

Примечание: то же, что и SLJIT_PREFETCH_L1, если целевой CPU не поддерживает эту форму инструкции.

Примечание: эта инструкция никогда не дает сбоя, даже если адрес memory недействителен. flag: - (не изменяет flag)

</details>

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:2245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2245)
- [sljitNativeARM_32.c:2684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2684)
- [sljitNativeARM_64.c:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1948)
- [sljitNativeARM_T2_32.c:2251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2251)
- [sljitNativeLOONGARCH_64.c:2226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2226)
- [sljitNativeMIPS_common.c:2903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2903)
- [sljitNativePPC_common.c:2199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2199)
- [sljitNativeRISCV_common.c:2969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2969)
- [sljitNativeS390X.c:3217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3217)
- [sljitNativeX86_common.c:3150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3150)

</details>

Источник: [sljitLir.h:1518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1518) · [Адаптер LMX: code.lm2:1485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1485) · [sljitLir.h:1525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1525) · [Адаптер LMX: code.lm2:1485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1485)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1525 (sljit: sljit_emit_op_src)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1525) · [Адаптер LMX: code.lm2:1485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1485)


<a id="method-capi_27c67c56ff6514d4"></a>
## `sljit_emit_return`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `op` | `sljit_s32` | Код операции SLJIT вместе с поддерживаемыми модификаторами разрядности операндов и флагов результата. † |
| `src` | `sljit_s32` | Исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `srcw` | `sljit_sw` | Непосредственное значение, смещение памяти либо сдвиг индекса, связанное с src. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_return ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 src , sljit_sw srcw )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_return`](../code.lm2#L1506):**

```lm2
code\jit\sljit\sljit_emit_return(input_compiler input_op input_src input_srcw)
```

**Реализация C:** [sljitLir.c:3533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3533)

Источник: [sljitLir.h:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-967) · [Адаптер LMX: code.lm2:1485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1485)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:967 (sljit: sljit_emit_return)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-967) · [Адаптер LMX: code.lm2:1485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1485)


<a id="method-capi_37a2c9f6df6f1bf7"></a>
## `sljit_emit_return_to`

Восстанавливает сохраненные регистры и освобождает область stack, затем выполнение продолжается с адреса, указанного исходным операндом. Эта операция аналогична sljit_emit_return, но игнорирует обратный адрес. Код, в котором продолжается выполнение, должен использовать тот же context, что и вызывающая function (см. sljit_set_context). Значение слова (pointer) можно передать в регистр SLJIT_RETURN_REG. Эту function можно использовать для перехода к обработчикам исключений.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `src` | `sljit_s32` | Операнд, задающий адрес целевой функции либо продолжения. † |
| `srcw` | `sljit_sw` | Непосредственный целевой адрес либо расширение адресации, связанное с src. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_return_to ( struct sljit_compiler * compiler , sljit_s32 src , sljit_sw srcw )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_return_to`](../code.lm2#L1755):**

```lm2
code\jit\sljit\sljit_emit_return_to(input_compiler input_src input_srcw)
```

<details>
<summary>Реализация C — варианты исходников (11)</summary>

- [sljitNativeALPHA_64.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-914)
- [sljitNativeARM_32.c:1644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-1644)
- [sljitNativeARM_64.c:1580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1580)
- [sljitNativeARM_T2_32.c:1846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1846)
- [sljitNativeLOONGARCH_64.c:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-1105)
- [sljitNativeMIPS_common.c:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-1314)
- [sljitNativePPC_common.c:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1107)
- [sljitNativeRISCV_common.c:1426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1426)
- [sljitNativeS390X.c:1891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1891)
- [sljitNativeX86_32.c:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-647)
- [sljitNativeX86_64.c:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-760)

</details>

Источник: [sljitLir.h:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-970) · [Адаптер LMX: code.lm2:1742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1742) · [sljitLir.h:978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-978) · [Адаптер LMX: code.lm2:1742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1742)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:978 (sljit: sljit_emit_return_to)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-978) · [Адаптер LMX: code.lm2:1742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1742)


<a id="method-capi_f57e898c45e43f9c"></a>
## `sljit_emit_return_void`

Вернитесь к вызывающей function. function sljit_emit_return_void не возвращает никакого значения. function sljit_emit_return возвращает одно значение, загруженное из исходного операнда. Операция загрузки может быть между SLJIT_MOV и SLJIT_MOV_P (см. sljit_emit_op1) и SLJIT_MOV_F32/SLJIT_MOV_F64 ( (см. sljit_emit_fop1) в зависимости от return value, указанного sljit_emit_enter/sljit_set_context..

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_return_void ( struct sljit_compiler * compiler )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_return_void`](../code.lm2#L1965):**

```lm2
code\jit\sljit\sljit_emit_return_void(input_compiler)
```

<details>
<summary>Реализация C — варианты исходников (11)</summary>

- [sljitNativeALPHA_64.c:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-905)
- [sljitNativeARM_32.c:1636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-1636)
- [sljitNativeARM_64.c:1570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1570)
- [sljitNativeARM_T2_32.c:1838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1838)
- [sljitNativeLOONGARCH_64.c:1096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-1096)
- [sljitNativeMIPS_common.c:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-1301)
- [sljitNativePPC_common.c:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1098)
- [sljitNativeRISCV_common.c:1417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1417)
- [sljitNativeS390X.c:1882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1882)
- [sljitNativeX86_32.c:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-634)
- [sljitNativeX86_64.c:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-749)

</details>

Источник: [sljitLir.h:958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-958) · [Адаптер LMX: code.lm2:1956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1956) · [sljitLir.h:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-965) · [Адаптер LMX: code.lm2:1956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1956)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:965 (sljit: sljit_emit_return_void)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-965) · [Адаптер LMX: code.lm2:1956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1956)


<a id="method-capi_710286f6686cd228"></a>
## `sljit_emit_select`

Выдайте команду условного выбора, которая перемещает src1 в dst_reg, если установлен условный flag, или src2_reg в dst_reg в противном случае. Условный flag должен быть установлен перед выполнением инструкции выбора, если не указан SLJIT_COMPARE_SELECT.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `type` | `sljit_s32` | Условие перехода либо выбора вместе с поддерживаемыми флагами этой операции. † |
| `dst_reg` | `sljit_s32` | Целевой регистр общего назначения, принимающий результат операции. † |
| `src1` | `sljit_s32` | Первый исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `src1w` | `sljit_sw` | Непосредственное значение либо расширение адресации первого исходного операнда. † |
| `src2_reg` | `sljit_s32` | Регистр с альтернативным значением, выбираемым при ложном условии. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_select ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 dst_reg , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2_reg )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_select`](../code.lm2#L1449):**

```lm2
code\jit\sljit\sljit_emit_select(input_compiler input_type input_dst_reg input_src1 input_src1w input_src2_reg)
```

<details>
<summary>Подробности из документации библиотеки</summary>

type должен находиться между SLJIT_EQUAL и SLJIT_ORDERED_LESS_EQUAL, если опция SLJIT_COMPARE_SELECT не указана, type должен быть между SLJIT_LESS и SLJIT_SET_SIG_LESS_EQUAL, если указана опция SLJIT_COMPARE_SELECT, type можно комбинировать (или объединять) с SLJIT_32 для перемещения Значения битовых регистров 32 вместо type размером в слово можно объединить (или объединить) с SLJIT_COMPARE_SELECT, который сравнивает src1 и src2_reg перед выполнением выбора. dst_reg и src2_reg должны быть действительными регистрами src1 должен быть допустимым операндом.

Примечание. Если src1 является операндом memory, его значение может быть загружено, даже если условие ложно.

Примечание. Если указан SLJIT_COMPARE_SELECT, bit flag состояния могут не представлять результат обычной операции сравнения, поэтому flag не указываются после операции.

Примечание. Если sljit_has_cpu_feature(SLJIT_HAS_CMOV)  возвращает ненулевое значение:
(a) условное перемещение регистра (dst_reg==src2_reg, src1 — регистр) может быть выполнено с помощью одной инструкции, за исключением RISCV, где необходимы три инструкции.
(b) условный сброс (dst_reg==src2_reg, src1==SLJIT_IMM, src1w==0) может быть выполнен с помощью одной инструкции, за исключением x86, где необходимы две инструкции

flag:
Если SLJIT_COMPARE_SELECT не указан: - (не изменяет flag) Если указан SLJIT_COMPARE_SELECT: - (может уничтожить flag)

</details>

<details>
<summary>Реализация C — варианты исходников (11)</summary>

- [sljitNativeALPHA_64.c:3035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3035)
- [sljitNativeARM_32.c:3733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3733)
- [sljitNativeARM_64.c:2710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2710)
- [sljitNativeARM_T2_32.c:3288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3288)
- [sljitNativeLOONGARCH_64.c:3154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3154)
- [sljitNativeMIPS_common.c:3944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3944)
- [sljitNativePPC_common.c:2957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2957)
- [sljitNativeRISCV_common.c:3844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3844)
- [sljitNativeS390X.c:3929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3929)
- [sljitNativeX86_32.c:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1253)
- [sljitNativeX86_64.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-1027)

</details>

Источник: [sljitLir.h:1961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1961) · [Адаптер LMX: code.lm2:1433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1433) · [sljitLir.h:1995](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1995) · [Адаптер LMX: code.lm2:1433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1433)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1995 (sljit: sljit_emit_select)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1995) · [Адаптер LMX: code.lm2:1433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1433)


<a id="method-capi_32703b839d146144"></a>
## `sljit_emit_shift_into`

Операнд src3 содержит ненулевое значение. Улучшает сгенерированный код на определенных архитектурах, что обеспечивает небольшое повышение производительности.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `op` | `sljit_s32` | Код операции SLJIT вместе с поддерживаемыми модификаторами разрядности операндов и флагов результата. † |
| `dst_reg` | `sljit_s32` | Целевой регистр общего назначения, принимающий результат операции. † |
| `src1_reg` | `sljit_s32` | Регистр с первым словом составного сдвига. † |
| `src2_reg` | `sljit_s32` | Регистр, предоставляющий биты, вдвигаемые в первое слово. † |
| `src3` | `sljit_s32` | Операнд, задающий величину сдвига. † |
| `src3w` | `sljit_sw` | Непосредственная величина сдвига либо расширение адресации, связанное с src3. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_shift_into ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst_reg , sljit_s32 src1_reg , sljit_s32 src2_reg , sljit_s32 src3 , sljit_sw src3w )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_shift_into`](../code.lm2#L1172):**

```lm2
code\jit\sljit\sljit_emit_shift_into(input_compiler input_op input_dst_reg input_src1_reg input_src2_reg input_src3 input_src3w)
```

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:2101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2101)
- [sljitNativeARM_32.c:2587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2587)
- [sljitNativeARM_64.c:1831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1831)
- [sljitNativeARM_T2_32.c:2146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2146)
- [sljitNativeLOONGARCH_64.c:2101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2101)
- [sljitNativeMIPS_common.c:2768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2768)
- [sljitNativePPC_common.c:2040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2040)
- [sljitNativeRISCV_common.c:2816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2816)
- [sljitNativeS390X.c:3030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3030)
- [sljitNativeX86_common.c:2840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-2840)

</details>

Источник: [sljitLir.h:1459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1459) · [Адаптер LMX: code.lm2:1157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1157) · [sljitLir.h:1464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1464) · [Адаптер LMX: code.lm2:1157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1157)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1464 (sljit: sljit_emit_shift_into)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1464) · [Адаптер LMX: code.lm2:1157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1157)


<a id="method-capi_24434f760eb220a0"></a>
## `sljit_emit_simd_extend`

Расширяет элементы и сохраняет их в векторном регистре. Операция расширения увеличивает размер элементов (например, с bit 16 до bit 64). Для integer значений расширение может быть подписанным или unsigned.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `type` | `sljit_s32` | Флаги SIMD-операции, выбирающие ширину вектора, ширину элемента и режимы конкретной операции. † |
| `vreg` | `sljit_s32` | Целевой векторный регистр для расширенных либо повторённых элементов. † |
| `src` | `sljit_s32` | Исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `srcw` | `sljit_sw` | Непосредственное значение, смещение памяти либо сдвиг индекса, связанное с src. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_extend ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 vreg , sljit_s32 src , sljit_sw srcw )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_simd_extend`](../code.lm2#L1382):**

```lm2
code\jit\sljit\sljit_emit_simd_extend(input_compiler input_type input_vreg input_src input_srcw)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

type должен быть комбинацией опций SLJIT_SIMD_* и SLJIT_SIMD_EXTEND_*, за исключением SLJIT_SIMD_STORE. vreg — векторный регистр назначения операции src, который должен быть операндом memory или векторным регистром.
В последнем случае исходные элементы сохраняются в нижней половине регистра.

flag: - (не изменяет flag)

</details>

<details>
<summary>Реализация C — варианты исходников (8)</summary>

- [sljitLir.c:3843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3843)
- [sljitNativeARM_32.c:4543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4543)
- [sljitNativeARM_64.c:3321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3321)
- [sljitNativeARM_T2_32.c:4220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4220)
- [sljitNativeLOONGARCH_64.c:3645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3645)
- [sljitNativeRISCV_common.c:4569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4569)
- [sljitNativeS390X.c:4433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4433)
- [sljitNativeX86_common.c:4785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-4785)

</details>

Источник: [sljitLir.h:2295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2295) · [Адаптер LMX: code.lm2:1369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1369) · [sljitLir.h:2313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2313) · [Адаптер LMX: code.lm2:1369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1369)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2313 (sljit: sljit_emit_simd_extend)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2313) · [Адаптер LMX: code.lm2:1369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1369)


<a id="method-capi_f4e79027b1601892"></a>
## `sljit_emit_simd_lane_mov`

Перемещает данные между дорожкой векторного регистра и регистром или memory. Если argument srcdst является регистром, он должен быть регистром с плавающей запятой, если указан SLJIT_SIMD_FLOAT, или регистром общего назначения в противном случае.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `type` | `sljit_s32` | Флаги SIMD-операции, выбирающие ширину вектора, ширину элемента и режимы конкретной операции. † |
| `vreg` | `sljit_s32` | Векторный регистр, загружаемый либо записываемый согласно флагу направления операции. † |
| `lane_index` | `sljit_s32` | Индекс передаваемого элемента вектора, начиная с нуля. † |
| `srcdst` | `sljit_s32` | Операнд регистра либо памяти, используемый как источник либо цель согласно флагу загрузки или записи. † |
| `srcdstw` | `sljit_sw` | Непосредственное значение либо расширение адресации операнда передачи. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_lane_mov ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 vreg , sljit_s32 lane_index , sljit_s32 srcdst , sljit_sw srcdstw )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_simd_lane_mov`](../code.lm2#L1274):**

```lm2
code\jit\sljit\sljit_emit_simd_lane_mov(input_compiler input_type input_vreg input_lane_index input_srcdst input_srcdstw)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

type должен представлять собой комбинацию опций SLJIT_SIMD_*. Дополнительные опции:
SLJIT_32 — когда SLJIT_SIMD_FLOAT не установлен SLJIT_SIMD_LANE_SIGNED — когда SLJIT_SIMD_STORE установлен и SLJIT_SIMD_FLOAT не установлен SLJIT_SIMD_LANE_ZERO — когда указан SLJIT_SIMD_LOAD vreg — векторный регистр источника или назначения операции lane_index — index полосы. srcdst — операнд назначения для загрузки и операнд источника для магазинов.

Примечание:
Размер элемента должен быть меньше размера регистра.

flag: - (не изменяет flag)

</details>

<details>
<summary>Реализация C — варианты исходников (8)</summary>

- [sljitLir.c:3812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3812)
- [sljitNativeARM_32.c:4377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4377)
- [sljitNativeARM_64.c:3199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3199)
- [sljitNativeARM_T2_32.c:4054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4054)
- [sljitNativeLOONGARCH_64.c:3471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3471)
- [sljitNativeRISCV_common.c:4436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4436)
- [sljitNativeS390X.c:4270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4270)
- [sljitNativeX86_common.c:4212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-4212)

</details>

Источник: [sljitLir.h:2234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2234) · [Адаптер LMX: code.lm2:1260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1260) · [sljitLir.h:2261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2261) · [Адаптер LMX: code.lm2:1260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1260)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2261 (sljit: sljit_emit_simd_lane_mov)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2261) · [Адаптер LMX: code.lm2:1260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1260)


<a id="method-capi_35d416cd69e0bd0f"></a>
## `sljit_emit_simd_lane_replicate`

Реплицирует скалярное значение из дорожки во все дорожки векторного регистра.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `type` | `sljit_s32` | Флаги SIMD-операции, выбирающие ширину вектора, ширину элемента и режимы конкретной операции. † |
| `vreg` | `sljit_s32` | Целевой векторный регистр для расширенных либо повторённых элементов. † |
| `src` | `sljit_s32` | Исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `src_lane_index` | `sljit_s32` | Индекс исходного элемента, начиная с нуля, значение которого повторяется во всех целевых элементах. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_lane_replicate ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 vreg , sljit_s32 src , sljit_s32 src_lane_index )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_simd_lane_replicate`](../code.lm2#L1205):**

```lm2
code\jit\sljit\sljit_emit_simd_lane_replicate(input_compiler input_type input_vreg input_src input_src_lane_index)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

type должен представлять собой комбинацию опций SLJIT_SIMD_*, кроме SLJIT_SIMD_STORE.
vreg — векторный регистр назначения операции. src — векторный регистр, дорожка которого реплицируется. src_lane_index — index дорожки регистра src.

flag: - (не изменяет flag)

</details>

<details>
<summary>Реализация C — варианты исходников (8)</summary>

- [sljitLir.c:3828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3828)
- [sljitNativeARM_32.c:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4494)
- [sljitNativeARM_64.c:3289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3289)
- [sljitNativeARM_T2_32.c:4171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4171)
- [sljitNativeLOONGARCH_64.c:3612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3612)
- [sljitNativeRISCV_common.c:4542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4542)
- [sljitNativeS390X.c:4410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4410)
- [sljitNativeX86_common.c:4547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-4547)

</details>

Источник: [sljitLir.h:2265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2265) · [Адаптер LMX: code.lm2:1194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1194) · [sljitLir.h:2280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2280) · [Адаптер LMX: code.lm2:1194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1194)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2280 (sljit: sljit_emit_simd_lane_replicate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2280) · [Адаптер LMX: code.lm2:1194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1194)


<a id="method-capi_fe406532e63186fd"></a>
## `sljit_emit_simd_mov`

Перемещает данные между векторным регистром и memory.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `type` | `sljit_s32` | Флаги SIMD-операции, выбирающие ширину вектора, ширину элемента и режимы конкретной операции. † |
| `vreg` | `sljit_s32` | Векторный регистр, загружаемый либо записываемый согласно флагу направления операции. † |
| `srcdst` | `sljit_s32` | Операнд регистра либо памяти, используемый как источник либо цель согласно флагу загрузки или записи. † |
| `srcdstw` | `sljit_sw` | Непосредственное значение либо расширение адресации операнда передачи. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_mov ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 vreg , sljit_s32 srcdst , sljit_sw srcdstw )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_simd_mov`](../code.lm2#L1408):**

```lm2
code\jit\sljit\sljit_emit_simd_mov(input_compiler input_type input_vreg input_srcdst input_srcdstw)
```

<a id="worked-capi_fe406532e63186fd"></a>
**Пример на LMX · `sljit_emit_simd_mov`**

Соберём входные данные для `sljit_emit_simd_mov` в одном описании метода.

```lm2
ReadSljitEmitSimdMov:
    @code\jit\sljit\struct_sljit_compiler: compiler
    code\jit\sljit\sljit_s32: givenType
    code\jit\sljit\sljit_s32: vreg
    code\jit\sljit\sljit_s32: srcdst
    code\jit\sljit\sljit_sw: srcdstw
    return: code\jit\sljit\SLJIT_API_FUNC_ATTRIBUTE_sljit_s32
    run:
        return: code\jit\sljit\sljit_emit_simd_mov(compiler givenType vreg srcdst srcdstw)
```

При вызове `run` получим значение типа `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

type должен быть комбинацией опций SLJIT_SIMD_* и SLJIT_SIMD_MEM_*. vreg — векторный регистр источника или назначения операции. srcdst должен быть операндом memory или векторным регистром.

Примечание:
alignment и размер элемента должны быть меньше или равны размеру векторного регистра.

flag: - (не изменяет flag)

</details>

<details>
<summary>Реализация C — варианты исходников (8)</summary>

- [sljitLir.c:3782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3782)
- [sljitNativeARM_32.c:4124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4124)
- [sljitNativeARM_64.c:2987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2987)
- [sljitNativeARM_T2_32.c:3801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3801)
- [sljitNativeLOONGARCH_64.c:3365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3365)
- [sljitNativeRISCV_common.c:4309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4309)
- [sljitNativeS390X.c:4144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4144)
- [sljitNativeX86_common.c:3902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3902)

</details>

Источник: [sljitLir.h:2183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2183) · [Адаптер LMX: code.lm2:1396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1396) · [sljitLir.h:2201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2201) · [Адаптер LMX: code.lm2:1396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1396)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2201 (sljit: sljit_emit_simd_mov)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2201) · [Адаптер LMX: code.lm2:1396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1396)


<a id="method-capi_44249766b2c6bf1a"></a>
## `sljit_emit_simd_op2`

Выполняйте операции SIMD с использованием векторных регистров.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `type` | `sljit_s32` | Флаги SIMD-операции, выбирающие ширину вектора, ширину элемента и режимы конкретной операции. † |
| `dst_vreg` | `sljit_s32` | Целевой векторный регистр, принимающий результат SIMD. † |
| `src1_vreg` | `sljit_s32` | Первый исходный векторный регистр SIMD-операции. † |
| `src2` | `sljit_s32` | Второй исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `src2w` | `sljit_sw` | Непосредственное значение либо расширение адресации второго исходного операнда. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_op2 ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 dst_vreg , sljit_s32 src1_vreg , sljit_s32 src2 , sljit_sw src2w )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_simd_op2`](../code.lm2#L1256):**

```lm2
code\jit\sljit\sljit_emit_simd_op2(input_compiler input_type input_dst_vreg input_src1_vreg input_src2 input_src2w)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

type должен быть комбинацией опций SLJIT_SIMD_*, SLJIT_SIMD_MEM_*
 и SLJIT_SIMD_OP2_*, за исключением SLJIT_SIMD_LOAD и SLJIT_SIMD_STORE
dst_vreg  — регистр назначения операции. src1_vreg — первый исходный регистр операции. src2 — второй исходный операнд операции.

flag: - (не изменяет flag)

</details>

<details>
<summary>Реализация C — варианты исходников (8)</summary>

- [sljitLir.c:3873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3873)
- [sljitNativeARM_32.c:4685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4685)
- [sljitNativeARM_64.c:3463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3463)
- [sljitNativeARM_T2_32.c:4362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4362)
- [sljitNativeLOONGARCH_64.c:3759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3759)
- [sljitNativeRISCV_common.c:4666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4666)
- [sljitNativeS390X.c:4547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4547)
- [sljitNativeX86_common.c:4974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-4974)

</details>

Источник: [sljitLir.h:2346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2346) · [Адаптер LMX: code.lm2:1243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1243) · [sljitLir.h:2361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2361) · [Адаптер LMX: code.lm2:1243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1243)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2361 (sljit: sljit_emit_simd_op2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2361) · [Адаптер LMX: code.lm2:1243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1243)


<a id="method-capi_62fad6277fa678c6"></a>
## `sljit_emit_simd_replicate`

Реплицирует скалярное значение на все дорожки векторного регистра.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `type` | `sljit_s32` | Флаги SIMD-операции, выбирающие ширину вектора, ширину элемента и режимы конкретной операции. † |
| `vreg` | `sljit_s32` | Целевой векторный регистр для расширенных либо повторённых элементов. † |
| `src` | `sljit_s32` | Исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти. † |
| `srcw` | `sljit_sw` | Непосредственное значение, смещение памяти либо сдвиг индекса, связанное с src. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_replicate ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 vreg , sljit_s32 src , sljit_sw srcw )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_simd_replicate`](../code.lm2#L1392):**

```lm2
code\jit\sljit\sljit_emit_simd_replicate(input_compiler input_type input_vreg input_src input_srcw)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если операция не поддерживается, возвращается SLJIT_ERR_UNSUPPORTED. При передаче SLJIT_SIMD_TEST машинные инструкции не генерируются.

type должен быть комбинацией параметров SLJIT_SIMD_*, кроме SLJIT_SIMD_STORE.
vreg — целевой векторный регистр операции.
src — значение для многократного повторения.

Примечание:
Сочетание src == SLJIT_IMM и srcw == 0 можно использовать для обнуления регистра даже при установленном SLJIT_SIMD_FLOAT.

flag: - (не изменяются).

</details>

<details>
<summary>Реализация C — варианты исходников (8)</summary>

- [sljitLir.c:3797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3797)
- [sljitNativeARM_32.c:4277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4277)
- [sljitNativeARM_64.c:3135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3135)
- [sljitNativeARM_T2_32.c:3954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3954)
- [sljitNativeLOONGARCH_64.c:3413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3413)
- [sljitNativeRISCV_common.c:4378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4378)
- [sljitNativeS390X.c:4188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4188)
- [sljitNativeX86_common.c:3961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3961)

</details>

Источник: [sljitLir.h:2205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2205) · [Адаптер LMX: code.lm2:1369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1369) · [sljitLir.h:2223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2223) · [Адаптер LMX: code.lm2:1369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1369)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2223 (sljit: sljit_emit_simd_replicate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2223) · [Адаптер LMX: code.lm2:1369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1369)


<a id="method-capi_df1a6fd74c14c05f"></a>
## `sljit_emit_simd_sign`

Извлеките старший bit (обычно знаковый bit) из каждого элемента вектора.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `type` | `sljit_s32` | Флаги SIMD-операции, выбирающие ширину вектора, ширину элемента и режимы конкретной операции. † |
| `vreg` | `sljit_s32` | Исходный вектор, из элементов которого собираются знаковые биты. † |
| `dst` | `sljit_s32` | Целевой операнд, кодирующий регистр либо место в памяти. † |
| `dstw` | `sljit_sw` | Смещение адреса либо сдвиг индекса, связанное с целью в памяти. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_sign ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 vreg , sljit_s32 dst , sljit_sw dstw )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_simd_sign`](../code.lm2#L1365):**

```lm2
code\jit\sljit\sljit_emit_simd_sign(input_compiler input_type input_vreg input_dst input_dstw)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

type должен представлять собой комбинацию опций SLJIT_SIMD_* и SLJIT_32, за исключением SLJIT_SIMD_LOAD. vreg — это исходный векторный регистр операции. dst — операнд назначения.

flag: - (не изменяет flag)

</details>

<details>
<summary>Реализация C — варианты исходников (8)</summary>

- [sljitLir.c:3858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3858)
- [sljitNativeARM_32.c:4608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4608)
- [sljitNativeARM_64.c:3386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3386)
- [sljitNativeARM_T2_32.c:4285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4285)
- [sljitNativeLOONGARCH_64.c:3712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3712)
- [sljitNativeRISCV_common.c:4635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4635)
- [sljitNativeS390X.c:4493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4493)
- [sljitNativeX86_common.c:4860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-4860)

</details>

Источник: [sljitLir.h:2317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2317) · [Адаптер LMX: code.lm2:1353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1353) · [sljitLir.h:2331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2331) · [Адаптер LMX: code.lm2:1353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1353)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2331 (sljit: sljit_emit_simd_sign)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2331) · [Адаптер LMX: code.lm2:1353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1353)


<a id="method-capi_9501204662de9933"></a>
## `sljit_free_code`

Бесплатный исполняемый код.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `code` | `@` | Блок созданного исполняемого кода для освобождения. † |
| `exec_allocator_data` | `@` | Пользовательский контекст, передаваемый выделителю исполняемой памяти. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_free_code ( void * code , void * exec_allocator_data )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_free_code`](../code.lm2#L1951):**

```lm2
code\jit\sljit\sljit_free_code(input_code input_exec_allocator_data)
```

**Реализация C:** [sljitLir.c:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-624)

Источник: [sljitLir.h:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-733) · [Адаптер LMX: code.lm2:1944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1944) · [sljitLir.h:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-735) · [Адаптер LMX: code.lm2:1944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1944)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:735 (sljit: sljit_free_code)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-735) · [Адаптер LMX: code.lm2:1944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1944)


<a id="method-capi_7dfaf473734e3b73"></a>
## `sljit_free_compiler`

Освобождает все, кроме скомпилированного машинного кода.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_free_compiler ( struct sljit_compiler * compiler )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_free_compiler`](../code.lm2#L1975):**

```lm2
code\jit\sljit\sljit_free_compiler(input_compiler)
```

**Реализация C:** [sljitLir.c:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-591)

Источник: [sljitLir.h:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-672) · [Адаптер LMX: code.lm2:1969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1969) · [sljitLir.h:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-673) · [Адаптер LMX: code.lm2:1969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1969)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:673 (sljit: sljit_free_compiler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-673) · [Адаптер LMX: code.lm2:1969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1969)


<a id="method-capi_4f0fb179182bcbb8"></a>
## `sljit_free_stack`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stack` | `@struct_sljit_stack` | Описатель расширяемого стека с текущим и зарезервированным диапазонами адресов. † |
| `allocator_data` | `@` | Пользовательский контекст, передаваемый настроенному выделителю памяти компилятора либо стека. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_void_SLJIT_FUNC`.

```c
SLJIT_API_FUNC_ATTRIBUTE void SLJIT_FUNC sljit_free_stack ( struct sljit_stack * stack , void * allocator_data )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void SLJIT_FUNC`.

**Форма вызова [`sljit_free_stack`](../code.lm2#L1811):**

```lm2
code\jit\sljit\sljit_free_stack(input_stack input_allocator_data)
```

**Реализация C — варианты исходников:** [sljitUtils.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-220) · [sljitUtils.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-245) · [sljitUtils.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-255)

Источник: [sljitLir.h:2717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2717) · [Адаптер LMX: code.lm2:1804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1804)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2717 (sljit: sljit_free_stack)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2717) · [Адаптер LMX: code.lm2:1804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1804)


<a id="method-capi_56bef411404977c5"></a>
## `sljit_free_unused_memory_exec`

Свободная неиспользуемая исполняемая memory. allocator сохраняет некоторую свободную memory, чтобы уменьшить количество выделений memory для исполняемых файлов OS. Это повышает производительность, поскольку такие вызовы являются дорогостоящими. Однако иногда желательно освободить все неиспользуемые области memory, например. до завершения работы приложения.

### Аргументы

Без аргументов.

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_free_unused_memory_exec ( void )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_free_unused_memory_exec`](../code.lm2#L1917):**

```lm2
code\jit\sljit\sljit_free_unused_memory_exec()
```

**Реализация C — варианты исходников:** [sljitExecAllocatorCore.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2Fallocator_src%2FsljitExecAllocatorCore.c&lang=ru#line-297) · [sljitWXExecAllocatorPosix.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2Fallocator_src%2FsljitWXExecAllocatorPosix.c&lang=ru#line-141) · [sljitWXExecAllocatorWindows.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2Fallocator_src%2FsljitWXExecAllocatorWindows.c&lang=ru#line-99)

Источник: [sljitLir.h:2776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2776) · [Адаптер LMX: code.lm2:1909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1909) · [sljitLir.h:2781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2781) · [Адаптер LMX: code.lm2:1909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1909)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2781 (sljit: sljit_free_unused_memory_exec)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2781) · [Адаптер LMX: code.lm2:1909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1909)


<a id="method-capi_19caaac27d8c7c51"></a>
## `sljit_generate_code`

Создайте исполняемый код из stream инструкций. Это последний шаг генерации кода, и после этого вызова больше никаких инструкций выдаваться не может.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `options` | `sljit_s32` | Флаги генерации кода, управляющие исполняемой памятью и поддерживаемыми настройками генерации. † |
| `exec_allocator_data` | `@` | Пользовательский контекст, передаваемый выделителю исполняемой памяти. † |

**Тип результата LMX:** `@SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void * sljit_generate_code ( struct sljit_compiler * compiler , sljit_s32 options , void * exec_allocator_data )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void *`.

**Форма вызова [`sljit_generate_code`](../code.lm2#L997):**

```lm2
code\jit\sljit\sljit_generate_code(input_compiler input_options input_exec_allocator_data)
```

<details>
<summary>Подробности из документации библиотеки</summary>

опции — это комбинация bit SLJIT_GENERATE_CODE_*. exec_allocator_data передается function SLJIT_MALLOC_EXEC и SLJIT_MALLOC_FREE.

</details>

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-440)
- [sljitNativeARM_32.c:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-865)
- [sljitNativeARM_64.c:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-519)
- [sljitNativeARM_T2_32.c:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-611)
- [sljitNativeLOONGARCH_64.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-687)
- [sljitNativeMIPS_common.c:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-733)
- [sljitNativePPC_common.c:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-609)
- [sljitNativeRISCV_common.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-911)
- [sljitNativeS390X.c:1406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1406)
- [sljitNativeX86_common.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-919)

</details>

Источник: [sljitLir.h:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-724) · [Адаптер LMX: code.lm2:986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-986) · [sljitLir.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-731) · [Адаптер LMX: code.lm2:986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-986)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:731 (sljit: sljit_generate_code)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-731) · [Адаптер LMX: code.lm2:986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-986)


<a id="method-capi_b9a63a4225f0c477"></a>
## `sljit_get_compiler_error`

Возвращает текущий error code. Если возникает ошибка, будущие вызовы, использующие тот же argument compiler, возвращаются раньше с тем же error code. Таким образом, нет необходимости проверять ошибку после каждого вызова, достаточно сделать это после компиляции кода. Удаление этих проверок повышает производительность процесса компиляции.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |

**Тип результата LMX:** `sljit_s32`.

```c
static SLJIT_INLINE sljit_s32 sljit_get_compiler_error ( struct sljit_compiler * compiler )
```

**Нативный результат:** `SLJIT_INLINE sljit_s32`.

**Форма вызова [`sljit_get_compiler_error`](../code.lm2#L2050):**

```lm2
code\jit\sljit\sljit_get_compiler_error(input_compiler)
```

**Реализация в заголовке:** [sljitLir.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-680) · [Адаптер LMX: code.lm2:2042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2042)

Источник: [sljitLir.h:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-675) · [Адаптер LMX: code.lm2:2042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2042) · [sljitLir.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-680) · [Адаптер LMX: code.lm2:2042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2042)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:680 (sljit: sljit_get_compiler_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-680) · [Адаптер LMX: code.lm2:2042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2042)


<a id="method-capi_15d73ba7aaf58862"></a>
## `sljit_get_const_addr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `const_` | `@struct_sljit_const` | Описатель созданной изменяемой константы, для которой запрашивается адрес кода либо следующая запись списка. † |

**Тип результата LMX:** `sljit_uw`.

```c
static SLJIT_INLINE sljit_uw sljit_get_const_addr ( struct sljit_const * const_ )
```

**Нативный результат:** `SLJIT_INLINE sljit_uw`.

**Форма вызова [`sljit_get_const_addr`](../code.lm2#L2095):**

```lm2
code\jit\sljit\sljit_get_const_addr(input_const_)
```

**Реализация в заголовке:** [sljitLir.h:2488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2488) · [Адаптер LMX: code.lm2:2089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2089)

Источник: [sljitLir.h:2488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2488) · [Адаптер LMX: code.lm2:2089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2089)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2488 (sljit: sljit_get_const_addr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2488) · [Адаптер LMX: code.lm2:2089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2089)


<a id="method-capi_37f7766a0f632dd7"></a>
## `sljit_get_executable_offset`

Когда используется защищенный allocator исполняемых файлов, код JIT сопоставляется дважды.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |

**Тип результата LMX:** `sljit_sw`.

```c
static SLJIT_INLINE sljit_sw sljit_get_executable_offset ( struct sljit_compiler * compiler )
```

**Нативный результат:** `SLJIT_INLINE sljit_sw`.

**Форма вызова [`sljit_get_executable_offset`](../code.lm2#L2063):**

```lm2
code\jit\sljit\sljit_get_executable_offset(input_compiler)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Когда используется защищенный allocator исполняемых файлов, код JIT сопоставляется дважды. Первое сопоставление имеет разрешения на чтение/запись, а второе сопоставление имеет разрешения на чтение/исполнение. Эта function возвращает относительное offset исполняемого сопоставления, используя записываемое сопоставление в качестве основы после успешной генерации машинного кода. Возвращаемое значение всегда равно 0 для обычного allocator исполняемых файлов, поскольку он использует только одно сопоставление с разрешениями на чтение/запись/исполнение. Для динамических модификаций кода требуется это значение.

Перед успешной генерацией кода эта function возвращает 0.

</details>

**Реализация в заголовке:** [sljitLir.h:746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-746) · [Адаптер LMX: code.lm2:2054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2054)

Источник: [sljitLir.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-737) · [Адаптер LMX: code.lm2:2054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2054) · [sljitLir.h:746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-746) · [Адаптер LMX: code.lm2:2054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2054)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:746 (sljit: sljit_get_executable_offset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-746) · [Адаптер LMX: code.lm2:2054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2054)


<a id="method-capi_46300508dc8ab139"></a>
## `sljit_get_first_const`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |

**Тип результата LMX:** `@struct_sljit_const`.

```c
static SLJIT_INLINE struct sljit_const * sljit_get_first_const ( struct sljit_compiler * compiler )
```

**Нативный результат:** `SLJIT_INLINE struct sljit_const *`.

**Форма вызова [`sljit_get_first_const`](../code.lm2#L2017):**

```lm2
code\jit\sljit\sljit_get_first_const(input_compiler)
```

**Реализация в заголовке:** [sljitLir.h:2579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2579) · [Адаптер LMX: code.lm2:2012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2012)

Источник: [sljitLir.h:2579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2579) · [Адаптер LMX: code.lm2:2012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2012)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2579 (sljit: sljit_get_first_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2579) · [Адаптер LMX: code.lm2:2012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2012)


<a id="method-capi_5a839b5f4ebd55b6"></a>
## `sljit_get_first_jump`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |

**Тип результата LMX:** `@struct_sljit_jump`.

```c
static SLJIT_INLINE struct sljit_jump * sljit_get_first_jump ( struct sljit_compiler * compiler )
```

**Нативный результат:** `SLJIT_INLINE struct sljit_jump *`.

**Форма вызова [`sljit_get_first_jump`](../code.lm2#L2026):**

```lm2
code\jit\sljit\sljit_get_first_jump(input_compiler)
```

**Реализация в заголовке:** [sljitLir.h:2578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2578) · [Адаптер LMX: code.lm2:2021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2021)

Источник: [sljitLir.h:2578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2578) · [Адаптер LMX: code.lm2:2021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2021)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2578 (sljit: sljit_get_first_jump)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2578) · [Адаптер LMX: code.lm2:2021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2021)


<a id="method-capi_d095412b00b097f6"></a>
## `sljit_get_first_label`

function перечисления меток/переходов/констант. Элементы в каждой группе нумеруются в порядке создания. Сериализация/десериализация сохраняет этот порядок для каждой группы. Например, пятая метка после десериализации относится к тому же местоположению машинного кода, что и пятая метка до сериализации.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |

**Тип результата LMX:** `@struct_sljit_label`.

```c
static SLJIT_INLINE struct sljit_label * sljit_get_first_label ( struct sljit_compiler * compiler )
```

**Нативный результат:** `SLJIT_INLINE struct sljit_label *`.

**Форма вызова [`sljit_get_first_label`](../code.lm2#L2038):**

```lm2
code\jit\sljit\sljit_get_first_label(input_compiler)
```

**Реализация в заголовке:** [sljitLir.h:2577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2577) · [Адаптер LMX: code.lm2:2030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2030)

Источник: [sljitLir.h:2572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2572) · [Адаптер LMX: code.lm2:2030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2030) · [sljitLir.h:2577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2577) · [Адаптер LMX: code.lm2:2030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2030)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2577 (sljit: sljit_get_first_label)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2577) · [Адаптер LMX: code.lm2:2030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2030)


<a id="method-capi_406080f344b99a1e"></a>
## `sljit_get_generated_code_size`

С помощью этой function можно получить информацию о потреблении исполняемой memory сгенерированного кода. Возвращаемое значение можно использовать в статистических целях.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |

**Тип результата LMX:** `sljit_uw`.

```c
static SLJIT_INLINE sljit_uw sljit_get_generated_code_size ( struct sljit_compiler * compiler )
```

**Нативный результат:** `SLJIT_INLINE sljit_uw`.

**Форма вызова [`sljit_get_generated_code_size`](../code.lm2#L2074):**

```lm2
code\jit\sljit\sljit_get_generated_code_size(input_compiler)
```

<a id="worked-capi_406080f344b99a1e"></a>
**Пример на LMX · `sljit_get_generated_code_size`**

Соберём входные данные для `sljit_get_generated_code_size` в одном описании метода.

```lm2
ReadSljitGetGeneratedCodeSize:
    @code\jit\sljit\struct_sljit_compiler: compiler
    return: code\jit\sljit\sljit_uw
    run:
        return: code\jit\sljit\sljit_get_generated_code_size(compiler)
```

При вызове `run` получим значение типа `sljit_uw`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

Перед успешной генерацией кода эта function возвращает 0.

</details>

**Реализация в заголовке:** [sljitLir.h:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-752) · [Адаптер LMX: code.lm2:2067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2067)

Источник: [sljitLir.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-748) · [Адаптер LMX: code.lm2:2067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2067) · [sljitLir.h:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-752) · [Адаптер LMX: code.lm2:2067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2067)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:752 (sljit: sljit_get_generated_code_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-752) · [Адаптер LMX: code.lm2:2067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2067)


<a id="method-capi_aee8914cb283a0d3"></a>
## `sljit_get_jump_addr`

Возвращает address инструкций перехода и константы после вызова sljit_generate_code и до освобождения compiler с помощью sljit_free_compiler. Рекомендуется сохранить эти address в другом месте до вызова sljit_free_compiler.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Сгенерированный переход или вызов, для которого задаётся цель. † |

**Тип результата LMX:** `sljit_uw`.

```c
static SLJIT_INLINE sljit_uw sljit_get_jump_addr ( struct sljit_jump * jump )
```

**Нативный результат:** `SLJIT_INLINE sljit_uw`.

**Форма вызова [`sljit_get_jump_addr`](../code.lm2#L2148):**

```lm2
code\jit\sljit\sljit_get_jump_addr(input_jump)
```

**Реализация в заголовке:** [sljitLir.h:2487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2487) · [Адаптер LMX: code.lm2:2140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2140)

Источник: [sljitLir.h:2483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2483) · [Адаптер LMX: code.lm2:2140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2140) · [sljitLir.h:2487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2487) · [Адаптер LMX: code.lm2:2140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2140)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2487 (sljit: sljit_get_jump_addr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2487) · [Адаптер LMX: code.lm2:2140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2140)


<a id="method-capi_0f1a0192338594a0"></a>
## `sljit_get_label_abs_addr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `label` | `@struct_sljit_label` | Метка позиции в сгенерированном потоке инструкций. † |

**Тип результата LMX:** `sljit_uw`.

```c
static SLJIT_INLINE sljit_uw sljit_get_label_abs_addr ( struct sljit_label * label )
```

**Нативный результат:** `SLJIT_INLINE sljit_uw`.

**Форма вызова [`sljit_get_label_abs_addr`](../code.lm2#L2184):**

```lm2
code\jit\sljit\sljit_get_label_abs_addr(input_label)
```

**Реализация в заголовке — варианты исходников:** [sljitLir.h:2478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2478) · [Адаптер LMX: code.lm2:2179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2179) · [sljitLir.h:2480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2480) · [Адаптер LMX: code.lm2:2179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2179)

Источник: [sljitLir.h:2478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2478) · [Адаптер LMX: code.lm2:2179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2179)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2478 (sljit: sljit_get_label_abs_addr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2478) · [Адаптер LMX: code.lm2:2179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2179)


<a id="method-capi_1d168eeab7ab7dd9"></a>
## `sljit_get_label_addr`

Возвращает address метки после вызова sljit_generate_code и до освобождения compiler с помощью sljit_free_compiler. Рекомендуется сохранить эти address в другом месте до вызова sljit_free_compiler.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `label` | `@struct_sljit_label` | Метка позиции в сгенерированном потоке инструкций. † |

**Тип результата LMX:** `sljit_uw`.

```c
static SLJIT_INLINE sljit_uw sljit_get_label_addr ( struct sljit_label * label )
```

**Нативный результат:** `SLJIT_INLINE sljit_uw`.

**Форма вызова [`sljit_get_label_addr`](../code.lm2#L2191):**

```lm2
code\jit\sljit\sljit_get_label_addr(input_label)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Адрес, возвращаемый sljit_get_label_addr, подходит для цели перехода/вызова, а адрес, возвращаемый sljit_get_label_abs_addr, подходит для чтения memory.

</details>

**Реализация в заголовке:** [sljitLir.h:2476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2476) · [Адаптер LMX: code.lm2:2179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2179)

Источник: [sljitLir.h:2468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2468) · [Адаптер LMX: code.lm2:2179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2179) · [sljitLir.h:2476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2476) · [Адаптер LMX: code.lm2:2179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2179)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2476 (sljit: sljit_get_label_addr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2476) · [Адаптер LMX: code.lm2:2179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2179)


<a id="method-capi_3e1db3cf0361fb88"></a>
## `sljit_get_label_index`

Каждой метке присваивается номер, начинающийся с 0, который представляет index ее создания. Первая метка, созданная compiler, имеет index 0, вторая — index 1, третья — index 2 и так далее. Возвращаемое значение не указано после вызова sljit_generate_code().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `label` | `@struct_sljit_label` | Метка позиции в сгенерированном потоке инструкций. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_uw`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_uw sljit_get_label_index ( struct sljit_label * label )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_uw`.

**Форма вызова [`sljit_get_label_index`](../code.lm2#L2175):**

```lm2
code\jit\sljit\sljit_get_label_index(input_label)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Рекомендуется использовать эту function для получения index создания метки, поскольку sljit_emit_label() может вернуть последнюю метку, если с момента последнего вызова sljit_emit_label() код не был сгенерирован.

</details>

**Реализация C:** [sljitSerialize.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-30)

Источник: [sljitLir.h:2585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2585) · [Адаптер LMX: code.lm2:2167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2167) · [sljitLir.h:2594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2594) · [Адаптер LMX: code.lm2:2167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2167)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2594 (sljit: sljit_get_label_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2594) · [Адаптер LMX: code.lm2:2167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2167)


<a id="method-capi_a59a49327611f990"></a>
## `sljit_get_local_base`

Копирует базовый адрес SLJIT_SP + offset в dst. offset может представлять начальный адрес значения в локальных данных (stack). offset не ограничено пределами локальных данных и может иметь любое значение. Например, если в stack хранится array byte со offset 0x40, а R0 содержит offset элемента array плюс 0x120, этот элемент можно изменить двумя инструкциями SLJIT:

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `dst` | `sljit_s32` | Целевой операнд, кодирующий регистр либо место в памяти. † |
| `dstw` | `sljit_sw` | Смещение адреса либо сдвиг индекса, связанное с целью в памяти. † |
| `offset` | `sljit_sw` | Смещение в байтах относительно базы локального стека создаваемой функции. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_get_local_base ( struct sljit_compiler * compiler , sljit_s32 dst , sljit_sw dstw , sljit_sw offset )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_get_local_base`](../code.lm2#L1773):**

```lm2
code\jit\sljit\sljit_get_local_base(input_compiler input_dst input_dstw input_offset)
```

<details>
<summary>Подробности из документации библиотеки</summary>

sljit_get_local_base(compiler, SLJIT_R1, 0, 0x40 - 0x120); sljit_emit_op1(compiler, SLJIT_MOV_U8, SLJIT_MEM2(SLJIT_R1, SLJIT_R0), 0, SLJIT_IMM, 0x5);

flag: - (может уничтожить flag)

</details>

**Реализация C — варианты исходников:** [sljitLir.c:3893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3893) · [sljitNativeARM_64.c:3669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3669) · [sljitNativeX86_common.c:5225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5225)

Источник: [sljitLir.h:2427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2427) · [Адаптер LMX: code.lm2:1760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1760) · [sljitLir.h:2438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2438) · [Адаптер LMX: code.lm2:1760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1760)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2438 (sljit: sljit_get_local_base)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2438) · [Адаптер LMX: code.lm2:1760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1760)


<a id="method-capi_15e35a565499d4c7"></a>
## `sljit_get_next_const`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `const_` | `@struct_sljit_const` | Описатель созданной изменяемой константы, для которой запрашивается адрес кода либо следующая запись списка. † |

**Тип результата LMX:** `@struct_sljit_const`.

```c
static SLJIT_INLINE struct sljit_const * sljit_get_next_const ( struct sljit_const * const_ )
```

**Нативный результат:** `SLJIT_INLINE struct sljit_const *`.

**Форма вызова [`sljit_get_next_const`](../code.lm2#L2085):**

```lm2
code\jit\sljit\sljit_get_next_const(input_const_)
```

**Реализация в заголовке:** [sljitLir.h:2583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2583) · [Адаптер LMX: code.lm2:2079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2079)

Источник: [sljitLir.h:2583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2583) · [Адаптер LMX: code.lm2:2079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2079)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2583 (sljit: sljit_get_next_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2583) · [Адаптер LMX: code.lm2:2079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2079)


<a id="method-capi_2f7cc0cfca1c0862"></a>
## `sljit_get_next_jump`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Сгенерированный переход или вызов, для которого задаётся цель. † |

**Тип результата LMX:** `@struct_sljit_jump`.

```c
static SLJIT_INLINE struct sljit_jump * sljit_get_next_jump ( struct sljit_jump * jump )
```

**Нативный результат:** `SLJIT_INLINE struct sljit_jump *`.

**Форма вызова [`sljit_get_next_jump`](../code.lm2#L2105):**

```lm2
code\jit\sljit\sljit_get_next_jump(input_jump)
```

**Реализация в заголовке:** [sljitLir.h:2582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2582) · [Адаптер LMX: code.lm2:2100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2100)

Источник: [sljitLir.h:2582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2582) · [Адаптер LMX: code.lm2:2100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2100)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2582 (sljit: sljit_get_next_jump)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2582) · [Адаптер LMX: code.lm2:2100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2100)


<a id="method-capi_0f5e97140ac38178"></a>
## `sljit_get_next_label`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `label` | `@struct_sljit_label` | Метка позиции в сгенерированном потоке инструкций. † |

**Тип результата LMX:** `@struct_sljit_label`.

```c
static SLJIT_INLINE struct sljit_label * sljit_get_next_label ( struct sljit_label * label )
```

**Нативный результат:** `SLJIT_INLINE struct sljit_label *`.

**Форма вызова [`sljit_get_next_label`](../code.lm2#L2163):**

```lm2
code\jit\sljit\sljit_get_next_label(input_label)
```

**Реализация в заголовке:** [sljitLir.h:2581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2581) · [Адаптер LMX: code.lm2:2158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2158)

Источник: [sljitLir.h:2581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2581) · [Адаптер LMX: code.lm2:2158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2158)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2581 (sljit: sljit_get_next_label)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2581) · [Адаптер LMX: code.lm2:2158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2158)


<a id="method-capi_33ffb3378d7e33f7"></a>
## `sljit_get_platform_name`

Получите удобочитаемое имя платформы. Может быть полезно на таких платформах, как ARM, где function ARM и Thumb2 могут быть смешаны, и полезно знать type генератора кода.

### Аргументы

Без аргументов.

**Тип результата LMX:** `@SLJIT_API_FUNC_ATTRIBUTE_const_char`.

```c
SLJIT_API_FUNC_ATTRIBUTE const char * sljit_get_platform_name ( void )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE const char *`.

**Форма вызова [`sljit_get_platform_name`](../code.lm2#L1927):**

```lm2
code\jit\sljit\sljit_get_platform_name()
```

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-33)
- [sljitNativeARM_32.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-33)
- [sljitNativeARM_64.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-33)
- [sljitNativeARM_T2_32.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-27)
- [sljitNativeLOONGARCH_64.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-27)
- [sljitNativeMIPS_common.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-38)
- [sljitNativePPC_common.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-27)
- [sljitNativeRISCV_common.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-157)
- [sljitNativeS390X.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-36)
- [sljitNativeX86_common.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-27)

</details>

Источник: [sljitLir.h:2668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2668) · [Адаптер LMX: code.lm2:1920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1920) · [sljitLir.h:2671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2671) · [Адаптер LMX: code.lm2:1920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1920)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2671 (sljit: sljit_get_platform_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2671) · [Адаптер LMX: code.lm2:1920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1920)


<a id="method-capi_c1043f8d4f46cc27"></a>
## `sljit_get_register_index`

Следующая function является вспомогательной для sljit_emit_op_custom. Он возвращает реальный index регистра машины ( >=0 ) всех регистров.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `sljit_s32` | Класс регистра: общего назначения, с плавающей точкой либо поддерживаемой ширины SIMD. † |
| `reg` | `sljit_s32` | Абстрактный идентификатор регистра SLJIT для преобразования в номер машинного регистра. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_get_register_index ( sljit_s32 type , sljit_s32 reg )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_get_register_index`](../code.lm2#L2249):**

```lm2
code\jit\sljit\sljit_get_register_index(input_type input_reg)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Если type SLJIT_GP_REGISTER:
reg должен быть регистром SLJIT_R(i), SLJIT_S(i) или SLJIT_SP.

Если type SLJIT_FLOAT_REGISTER:
reg должен быть регистром SLJIT_FR(i) или SLJIT_FS(i)

Если type SLJIT_SIMD_REG_64 / 128 / 256 / 512 :
reg, это должен быть регистр SLJIT_FR(i) или SLJIT_FS(i).

Примечание. Он возвращает -1 для неизвестных регистров, таких как виртуальные регистры на x86-32 или неподдерживаемые регистры SIMD.

</details>

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:2327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2327)
- [sljitNativeARM_32.c:2758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2758)
- [sljitNativeARM_64.c:2018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2018)
- [sljitNativeARM_T2_32.c:2324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2324)
- [sljitNativeLOONGARCH_64.c:2299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2299)
- [sljitNativeMIPS_common.c:2969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2969)
- [sljitNativePPC_common.c:2256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2256)
- [sljitNativeRISCV_common.c:3028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3028)
- [sljitNativeS390X.c:3286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3286)
- [sljitNativeX86_common.c:3196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3196)

</details>

Источник: [sljitLir.h:2512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2512) · [Адаптер LMX: code.lm2:2241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2241) · [sljitLir.h:2527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2527) · [Адаптер LMX: code.lm2:2241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2241)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2527 (sljit: sljit_get_register_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2527) · [Адаптер LMX: code.lm2:2241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2241)


<a id="method-capi_fa5718aae5b7d38b"></a>
## `sljit_has_cpu_feature`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `feature_type` | `sljit_s32` | Идентификатор возможности процессора, наличие которой запрашивается. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_has_cpu_feature ( sljit_s32 feature_type )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_has_cpu_feature`](../code.lm2#L2237):**

```lm2
code\jit\sljit\sljit_has_cpu_feature(input_feature_type)
```

<a id="worked-capi_fa5718aae5b7d38b"></a>
**Пример на LMX · `sljit_has_cpu_feature`**

Соберём входные данные для `sljit_has_cpu_feature` в одном описании метода.

```lm2
ReadSljitHasCpuFeature:
    code\jit\sljit\sljit_s32: feature_type
    return: code\jit\sljit\SLJIT_API_FUNC_ATTRIBUTE_sljit_s32
    run:
        return: code\jit\sljit\sljit_has_cpu_feature(feature_type)
```

При вызове `run` получим значение типа `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-574)
- [sljitNativeARM_32.c:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-1164)
- [sljitNativeARM_64.c:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-638)
- [sljitNativeARM_T2_32.c:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-733)
- [sljitNativeLOONGARCH_64.c:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-826)
- [sljitNativeMIPS_common.c:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-880)
- [sljitNativePPC_common.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-772)
- [sljitNativeRISCV_common.c:1079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1079)
- [sljitNativeS390X.c:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1650)
- [sljitNativeX86_common.c:1032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-1032)

</details>

Источник: [sljitLir.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-816) · [Адаптер LMX: code.lm2:2232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2232)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:816 (sljit: sljit_has_cpu_feature)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-816) · [Адаптер LMX: code.lm2:2232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2232)


<a id="method-capi_20f5537baa7c3a08"></a>
## `sljit_jump_get_label`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Сгенерированный переход или вызов, для которого задаётся цель. † |

**Тип результата LMX:** `@struct_sljit_label`.

```c
static SLJIT_INLINE struct sljit_label * sljit_jump_get_label ( struct sljit_jump * jump )
```

**Нативный результат:** `SLJIT_INLINE struct sljit_label *`.

**Форма вызова [`sljit_jump_get_label`](../code.lm2#L2136):**

```lm2
code\jit\sljit\sljit_jump_get_label(input_jump)
```

**Реализация в заголовке:** [sljitLir.h:2601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2601) · [Адаптер LMX: code.lm2:2131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2131)

Источник: [sljitLir.h:2601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2601) · [Адаптер LMX: code.lm2:2131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2131)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2601 (sljit: sljit_jump_get_label)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2601) · [Адаптер LMX: code.lm2:2131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2131)


<a id="method-capi_b4def31a1a0d27b6"></a>
## `sljit_jump_get_target`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Сгенерированный переход или вызов, для которого задаётся цель. † |

**Тип результата LMX:** `sljit_uw`.

```c
static SLJIT_INLINE sljit_uw sljit_jump_get_target ( struct sljit_jump * jump )
```

**Нативный результат:** `SLJIT_INLINE sljit_uw`.

**Форма вызова [`sljit_jump_get_target`](../code.lm2#L2153):**

```lm2
code\jit\sljit\sljit_jump_get_target(input_jump)
```

**Реализация в заголовке:** [sljitLir.h:2603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2603) · [Адаптер LMX: code.lm2:2140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2140)

Источник: [sljitLir.h:2603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2603) · [Адаптер LMX: code.lm2:2140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2140)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2603 (sljit: sljit_jump_get_target)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2603) · [Адаптер LMX: code.lm2:2140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2140)


<a id="method-capi_2fd3eb74e4e623bc"></a>
## `sljit_jump_has_label`

function sljit_jump_has_label() и sljit_jump_has_target() возвращают ненулевое значение, если для перехода установлена метка или цель соответственно. Оба могут вернуться с нулевым значением. Две другие function возвращают значение, присвоенное переходу.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Сгенерированный переход или вызов, для которого задаётся цель. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_jump_has_label ( struct sljit_jump * jump )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_jump_has_label`](../code.lm2#L2117):**

```lm2
code\jit\sljit\sljit_jump_has_label(input_jump)
```

**Реализация C:** [sljitSerialize.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-35)

Источник: [sljitLir.h:2596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2596) · [Адаптер LMX: code.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2109) · [sljitLir.h:2600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2600) · [Адаптер LMX: code.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2109)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2600 (sljit: sljit_jump_has_label)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2600) · [Адаптер LMX: code.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2109)


<a id="method-capi_32cc30e5e6f91921"></a>
## `sljit_jump_has_target`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Сгенерированный переход или вызов, для которого задаётся цель. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_jump_has_target ( struct sljit_jump * jump )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_jump_has_target`](../code.lm2#L2122):**

```lm2
code\jit\sljit\sljit_jump_has_target(input_jump)
```

**Реализация C:** [sljitSerialize.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-40)

Источник: [sljitLir.h:2602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2602) · [Адаптер LMX: code.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2109)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2602 (sljit: sljit_jump_has_target)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2602) · [Адаптер LMX: code.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2109)


<a id="method-capi_2d956b71920baa4d"></a>
## `sljit_jump_is_mov_addr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Сгенерированный переход или вызов, для которого задаётся цель. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_jump_is_mov_addr ( struct sljit_jump * jump )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_jump_is_mov_addr`](../code.lm2#L2127):**

```lm2
code\jit\sljit\sljit_jump_is_mov_addr(input_jump)
```

<a id="worked-capi_2d956b71920baa4d"></a>
**Пример на LMX · `sljit_jump_is_mov_addr`**

Соберём входные данные для `sljit_jump_is_mov_addr` в одном описании метода.

```lm2
ReadSljitJumpIsMovAddr:
    @code\jit\sljit\struct_sljit_jump: jump
    return: code\jit\sljit\SLJIT_API_FUNC_ATTRIBUTE_sljit_s32
    run:
        return: code\jit\sljit\sljit_jump_is_mov_addr(jump)
```

При вызове `run` получим значение типа `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`. Его можно передать следующему методу с таким же типом входа.

**Реализация C:** [sljitSerialize.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-45)

Источник: [sljitLir.h:2604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2604) · [Адаптер LMX: code.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2109)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2604 (sljit: sljit_jump_is_mov_addr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2604) · [Адаптер LMX: code.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2109)


<a id="method-capi_a79ca1cd787517cf"></a>
## `sljit_read_only_buffer_end_writing`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addr` | `sljit_uw` | Адрес созданной области данных для чтения, режим записи которой изменяется. † |
| `size` | `sljit_uw` | Длина в байтах области данных, режим записи которой изменяется. † |
| `executable_offset` | `sljit_sw` | Разность адресов отображений созданного кода для записи и исполнения. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_read_only_buffer_end_writing ( sljit_uw addr , sljit_uw size , sljit_sw executable_offset )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_read_only_buffer_end_writing`](../code.lm2#L1890):**

```lm2
code\jit\sljit\sljit_read_only_buffer_end_writing(input_addr input_size input_executable_offset)
```

**Реализация C:** [sljitLir.c:3918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3918)

Источник: [sljitLir.h:2499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2499) · [Адаптер LMX: code.lm2:1881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1881)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2499 (sljit: sljit_read_only_buffer_end_writing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2499) · [Адаптер LMX: code.lm2:1881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1881)


<a id="method-capi_ce2eda03dea317c4"></a>
## `sljit_read_only_buffer_start_writing`

Одновременно доступен для записи только один buffer, поэтому sljit_read_only_buffer_end_writing() необходимо вызвать перед повторным вызовом sljit_read_only_buffer_start_writing().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addr` | `sljit_uw` | Адрес созданной области данных для чтения, режим записи которой изменяется. † |
| `size` | `sljit_uw` | Длина в байтах области данных, режим записи которой изменяется. † |
| `executable_offset` | `sljit_sw` | Разность адресов отображений созданного кода для записи и исполнения. † |

**Тип результата LMX:** `@SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void * sljit_read_only_buffer_start_writing ( sljit_uw addr , sljit_uw size , sljit_sw executable_offset )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void *`.

**Форма вызова [`sljit_read_only_buffer_start_writing`](../code.lm2#L1905):**

```lm2
code\jit\sljit\sljit_read_only_buffer_start_writing(input_addr input_size input_executable_offset)
```

**Реализация C:** [sljitLir.c:3909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3909)

Источник: [sljitLir.h:2496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2496) · [Адаптер LMX: code.lm2:1894](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1894) · [sljitLir.h:2498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2498) · [Адаптер LMX: code.lm2:1894](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1894)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2498 (sljit: sljit_read_only_buffer_start_writing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2498) · [Адаптер LMX: code.lm2:1894](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1894)


<a id="method-capi_e2201e439a5d8198"></a>
## `sljit_serialize_compiler`

Сериализуйте внутреннюю structure compiler в buffer. Если сериализация прошла успешно, возвращаемое значение представляет собой вновь выделенный buffer, который выделяется memory allocator, назначенным compiler. В противном случае возвращаемое значение — NULL. В отличие от sljit_generate_code(), сериализация не изменяет внутреннее состояние compiler, поэтому генерацию кода можно продолжить.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `options` | `sljit_s32` | Флаги сериализации, выбирающие сохраняемые сведения компилятора. † |
| `size` | `@sljit_uw` | Принимает размер сериализованного выходного буфера в байтах. † |

**Тип результата LMX:** `@SLJIT_API_FUNC_ATTRIBUTE_sljit_uw`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_uw * sljit_serialize_compiler ( struct sljit_compiler * compiler , sljit_s32 options , sljit_uw * size )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_uw *`.

**Форма вызова [`sljit_serialize_compiler`](../code.lm2#L1014):**

```lm2
code\jit\sljit\sljit_serialize_compiler(input_compiler input_options input_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

параметры должны быть комбинацией bit параметра SLJIT_SERIALIZE_*. Размер — это выходной argument, который устанавливается в байтовый размер buffer результата, если операция прошла успешно.

Примечания:
- Эта function полезна для предварительной компиляции (AOT).
- Возвращенный buffer должен быть позже освобожден вызывающей стороной.
Для этой цели подходит макрос SLJIT_FREE():
SLJIT_FREE(returned_buffer, sljit_get_allocator_data(compiler))
- memory, выделенная sljit_alloc_memory(), не сериализуется.
- type возвращаемого buffer — sljit_uw*, чтобы подчеркнуть, что buffer выровнен по словам. Однако выходной argument 'size' содержит размер в byte, поэтому это значение всегда делится на sizeof(sljit_uw).

</details>

**Реализация C:** [sljitSerialize.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-129)

Источник: [sljitLir.h:2612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2612) · [Адаптер LMX: code.lm2:1002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1002) · [sljitLir.h:2634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2634) · [Адаптер LMX: code.lm2:1002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1002)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2634 (sljit: sljit_serialize_compiler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2634) · [Адаптер LMX: code.lm2:1002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1002)


<a id="method-capi_7c032810fffdca05"></a>
## `sljit_set_compiler_memory_error`

Устанавливает error code compiler SLJIT_ERR_ALLOC_FAILED, за исключением случаев, когда ошибка была обнаружена ранее. После установки error code compiler ведет себя так, как если бы ошибка выделения произошла во время вызова function SLJIT. Это может значительно упростить проверку ошибок, поскольку достаточно проверить состояние compiler после компиляции кода.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_compiler_memory_error ( struct sljit_compiler * compiler )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_set_compiler_memory_error`](../code.lm2#L1983):**

```lm2
code\jit\sljit\sljit_set_compiler_memory_error(input_compiler)
```

**Реализация C:** [sljitLir.c:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-618)

Источник: [sljitLir.h:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-682) · [Адаптер LMX: code.lm2:1969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1969) · [sljitLir.h:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-688) · [Адаптер LMX: code.lm2:1969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1969)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:688 (sljit: sljit_set_compiler_memory_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-688) · [Адаптер LMX: code.lm2:1969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1969)


<a id="method-capi_2cd05aab0b797262"></a>
## `sljit_set_const`

Для кода операции должно быть установлено то же значение, которое было передано в sljit_emit_const.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addr` | `sljit_uw` | Адрес места изменения созданной константы. † |
| `op` | `sljit_s32` | Исходный код операции переноса, использованный при создании изменяемой константы. † |
| `new_constant` | `sljit_sw` | Новое значение для записи в созданную инструкцию константы. † |
| `executable_offset` | `sljit_sw` | Разность адресов отображений созданного кода для записи и исполнения. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_const ( sljit_uw addr , sljit_s32 op , sljit_sw new_constant , sljit_sw executable_offset )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_set_const`](../code.lm2#L1846):**

```lm2
code\jit\sljit\sljit_set_const(input_addr input_op input_new_constant input_executable_offset)
```

<details>
<summary>Реализация C — варианты исходников (10)</summary>

- [sljitNativeALPHA_64.c:3639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3639)
- [sljitNativeARM_32.c:4933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4933)
- [sljitNativeARM_64.c:3820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3820)
- [sljitNativeARM_T2_32.c:4601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4601)
- [sljitNativeLOONGARCH_64.c:4085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-4085)
- [sljitNativeMIPS_common.c:4602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4602)
- [sljitNativePPC_common.c:3474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3474)
- [sljitNativeRISCV_common.c:4824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4824)
- [sljitNativeS390X.c:4729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4729)
- [sljitNativeX86_common.c:5418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5418)

</details>

Источник: [sljitLir.h:2493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2493) · [Адаптер LMX: code.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1834) · [sljitLir.h:2494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2494) · [Адаптер LMX: code.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1834)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2494 (sljit: sljit_set_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2494) · [Адаптер LMX: code.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1834)


<a id="method-capi_0e16c90d30ed64b3"></a>
## `sljit_set_context`

compiler SLJIT имеет текущий context (который содержит размер локального стекового пространства, количество используемых регистров и т. д.), который инициализируется sljit_emit_enter. Некоторым function (например, sljit_emit_return) требуется этот context, чтобы иметь возможность генерировать соответствующий код. Однако некоторые фрагменты кода (скомпилированные отдельно) могут не иметь нормальной точки входа, поэтому их context неизвестен compiler.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `options` | `sljit_s32` | Настройки контекста функции, управляющие соглашением вызова, прологом и обращением с регистрами. † |
| `arg_types` | `sljit_s32` | Кодированные тип результата и упорядоченные типы аргументов, определяющие соглашение вызова создаваемой функции. † |
| `scratches` | `sljit_s32` | Кодированные количества временных регистров, доступных создаваемой функции. † |
| `saveds` | `sljit_s32` | Кодированные количества сохраняемых вызываемой стороной регистров, используемых создаваемой функцией. † |
| `local_size` | `sljit_s32` | Число байтов, резервируемых под локальные данные в стековом кадре функции. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_set_context ( struct sljit_compiler * compiler , sljit_s32 options , sljit_s32 arg_types , sljit_s32 scratches , sljit_s32 saveds , sljit_s32 local_size )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_set_context`](../code.lm2#L1238):**

```lm2
code\jit\sljit\sljit_set_context(input_compiler input_options input_arg_types input_scratches input_saveds input_local_size)
```

<details>
<summary>Подробности из документации библиотеки</summary>

sljit_set_context и sljit_emit_enter имеют одинаковые argument, но sljit_set_context не генерирует никакого машинного кода.

Примечание. Каждый вызов sljit_emit_enter и sljit_set_context перезаписывает предыдущий context.

</details>

<details>
<summary>Реализация C — варианты исходников (11)</summary>

- [sljitNativeALPHA_64.c:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-835)
- [sljitNativeARM_32.c:1464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-1464)
- [sljitNativeARM_64.c:1456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1456)
- [sljitNativeARM_T2_32.c:1646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1646)
- [sljitNativeLOONGARCH_64.c:1021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-1021)
- [sljitNativeMIPS_common.c:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-1189)
- [sljitNativePPC_common.c:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1012)
- [sljitNativeRISCV_common.c:1310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1310)
- [sljitNativeS390X.c:1794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1794)
- [sljitNativeX86_32.c:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-540)
- [sljitNativeX86_64.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-641)

</details>

Источник: [sljitLir.h:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-941) · [Адаптер LMX: code.lm2:1210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1210) · [sljitLir.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-954) · [Адаптер LMX: code.lm2:1210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1210)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:954 (sljit: sljit_set_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-954) · [Адаптер LMX: code.lm2:1210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1210)


<a id="method-capi_bfc39a8d1d233241"></a>
## `sljit_set_current_flags`

Определите доступные на данный момент flag состояния CPU. Обычно он используется после операций sljit_emit_label или sljit_emit_op_custom, чтобы определить, какие flag состояния CPU доступны.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `current_flags` | `sljit_s32` | Описание текущих флагов условий после пользовательских либо отдельно отслеживаемых инструкций. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_current_flags ( struct sljit_compiler * compiler , sljit_s32 current_flags )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_set_current_flags`](../code.lm2#L940):**

```lm2
code\jit\sljit\sljit_set_current_flags(input_compiler input_current_flags)
```

<details>
<summary>Подробности из документации библиотеки</summary>

current_flags должен быть допустимой комбинацией констант SLJIT_SET_* и SLJIT_CURRENT_FLAGS_*.

</details>

**Реализация C:** [sljitLir.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-650)

Источник: [sljitLir.h:2558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2558) · [Адаптер LMX: code.lm2:930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-930) · [sljitLir.h:2565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2565) · [Адаптер LMX: code.lm2:930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-930)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2565 (sljit: sljit_set_current_flags)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2565) · [Адаптер LMX: code.lm2:930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-930)


<a id="method-capi_97843b57a7cf1127"></a>
## `sljit_set_function_context`

Заполните argument context, используя адрес и function. Если func_ptr равен NULL, он не будет установлен в адрес context. Если addr равен NULL, адрес function также берется из pointer function.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `func_ptr` | `@@` | Принимает вызываемый указатель функции, основанный на переданном описателе контекста. † |
| `context` | `@struct_sljit_function_context` | Описатель контекста функции для адреса входа и архитектурных регистров контекста. † |
| `addr` | `sljit_uw` | Адрес входа созданного кода для помещения в описатель функции. † |
| `func` | `sljit_set_function_context_func_callback` | Существующая функция, предоставляющая архитектурный контекст исполнения. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_function_context ( void * * func_ptr , struct sljit_function_context * context , sljit_uw addr , void ( * func ) ( void ) )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_set_function_context`](../code.lm2#L866):**

```lm2
code\jit\sljit\sljit_set_function_context(input_func_ptr input_context input_addr input_func)
```

<details>
<summary>Подробности из документации библиотеки</summary>

сдвиг > 0

</details>

**Реализация C:** [sljitNativePPC_common.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-295)

Источник: [sljitNativePPC_common.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-270) · [sljitLir.h:2768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2768) · [Адаптер LMX: code.lm2:852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-852) · [sljitLir.h:2771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2771) · [Адаптер LMX: code.lm2:852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-852)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2771 (sljit: sljit_set_function_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2771) · [Адаптер LMX: code.lm2:852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-852)


<a id="method-capi_47e5e6375a190554"></a>
## `sljit_set_jump_addr`

Для выполнения динамических модификаций кода требуются только адрес и исполняемое offset. См. function sljit_get_executable_offset.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `addr` | `sljit_uw` | Адрес места изменения созданного перехода либо вызова. † |
| `new_target` | `sljit_uw` | Новый целевой адрес перехода либо вызова. † |
| `executable_offset` | `sljit_sw` | Разность адресов отображений созданного кода для записи и исполнения. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_jump_addr ( sljit_uw addr , sljit_uw new_target , sljit_sw executable_offset )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_set_jump_addr`](../code.lm2#L1877):**

```lm2
code\jit\sljit\sljit_set_jump_addr(input_addr input_new_target input_executable_offset)
```

<details>
<summary>Реализация C — варианты исходников (13)</summary>

- [sljitNativeALPHA_64.c:3614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3614)
- [sljitNativeARM_32.c:4928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4928)
- [sljitNativeARM_64.c:3800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3800)
- [sljitNativeARM_T2_32.c:4589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4589)
- [sljitNativeLOONGARCH_64.c:3970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3970)
- [sljitNativeMIPS_32.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=ru#line-184)
- [sljitNativeMIPS_64.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=ru#line-199)
- [sljitNativePPC_32.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_32.c&lang=ru#line-473)
- [sljitNativePPC_64.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_64.c&lang=ru#line-706)
- [sljitNativeRISCV_32.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_32.c&lang=ru#line-135)
- [sljitNativeRISCV_64.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_64.c&lang=ru#line-263)
- [sljitNativeS390X.c:4717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4717)
- [sljitNativeX86_common.c:5405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5405)

</details>

Источник: [sljitLir.h:2490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2490) · [Адаптер LMX: code.lm2:1866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1866) · [sljitLir.h:2492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2492) · [Адаптер LMX: code.lm2:1866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1866)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2492 (sljit: sljit_set_jump_addr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2492) · [Адаптер LMX: code.lm2:1866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1866)


<a id="method-capi_4c91f95f854e2630"></a>
## `sljit_set_label`

Установите пункт назначения перехода на эту метку.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Сгенерированный переход или вызов, для которого задаётся цель. † |
| `label` | `@struct_sljit_label` | Метка позиции в сгенерированном потоке инструкций. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_label ( struct sljit_jump * jump , struct sljit_label * label )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_set_label`](../code.lm2#L1786):**

```lm2
code\jit\sljit\sljit_set_label(input_jump input_label)
```

**Реализация C:** [sljitLir.c:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-631)

Источник: [sljitLir.h:1916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1916) · [Адаптер LMX: code.lm2:1778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1778) · [sljitLir.h:1917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1917) · [Адаптер LMX: code.lm2:1778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1778)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1917 (sljit: sljit_set_label)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1917) · [Адаптер LMX: code.lm2:1778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1778)


<a id="method-capi_d811d6781fc64e0e"></a>
## `sljit_set_target`

Установите адрес назначения перехода на эту метку.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Сгенерированный переход или вызов, для которого задаётся цель. † |
| `target` | `sljit_uw` | Абсолютный целевой адрес, назначаемый созданному переходу либо ссылке на адрес. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_target ( struct sljit_jump * jump , sljit_uw target )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_set_target`](../code.lm2#L1799):**

```lm2
code\jit\sljit\sljit_set_target(input_jump input_target)
```

**Реализация C:** [sljitLir.c:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-639)

Источник: [sljitLir.h:1918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1918) · [Адаптер LMX: code.lm2:1791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1791) · [sljitLir.h:1919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1919) · [Адаптер LMX: code.lm2:1791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1791)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1919 (sljit: sljit_set_target)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1919) · [Адаптер LMX: code.lm2:1791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1791)


<a id="method-capi_118ab28167165076"></a>
## `sljit_stack_resize`

Может использоваться для увеличения (расширения) или уменьшения (сжатия) области стековой memory. Новое начальное местоположение внутри области memory stack передается в argument new_start. Если операция прошла успешно, возвращаемое значение содержит начальное местоположение. Это значение также устанавливается в стартовом field object stack. В случае ошибки object stack не изменяется, и возвращается значение NULL. function всегда завершается с ошибкой, если new_start меньше min_start или больше конечных field object stack.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `stack` | `@struct_sljit_stack` | Описатель расширяемого стека с текущим и зарезервированным диапазонами адресов. † |
| `new_start` | `@sljit_u8` | Требуемый новый нижний адрес обеспеченной памятью области стека. † |
| `extra_allocation` | `sljit_uw` | Дополнительные байты для выделения сверх запрошенного минимума при расширении стека. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_u8_ptr_SLJIT_FUNC`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_u8 * SLJIT_FUNC sljit_stack_resize ( struct sljit_stack * stack , sljit_u8 * new_start , sljit_uw extra_allocation )
```

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_u8 * SLJIT_FUNC`.

**Форма вызова [`sljit_stack_resize`](../code.lm2#L1829):**

```lm2
code\jit\sljit\sljit_stack_resize(input_stack input_new_start input_extra_allocation)
```

<a id="worked-capi_118ab28167165076"></a>
**Пример на LMX · `sljit_stack_resize`**

Соберём входные данные для `sljit_stack_resize` в одном описании метода.

```lm2
ReadSljitStackResize:
    @code\jit\sljit\struct_sljit_stack: stack
    @code\jit\sljit\sljit_u8: new_start
    code\jit\sljit\sljit_uw: extra_allocation
    return: code\jit\sljit\SLJIT_API_FUNC_ATTRIBUTE_sljit_u8_ptr_SLJIT_FUNC
    run:
        return: code\jit\sljit\sljit_stack_resize(stack new_start extra_allocation)
```

При вызове `run` получим значение типа `SLJIT_API_FUNC_ATTRIBUTE_sljit_u8_ptr_SLJIT_FUNC`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

Когда extra_allocation равен 0:
Возвращаемое значение всегда равно new_start, если операция прошла успешно.

Когда extra_allocation больше, чем 0:
Возвращает новое место начала stack, если операция прошла успешно. Начальное местоположение вычисляется с использованием значения alignment, зависящего от allocator. Значение alignment всегда является степенью 2 (обычно равно размеру страницы операционной системы).

alignUp(x): возвращает ((x + (alignment - 1)) & ~(alignment - 1))
alignDown(x): возвращает (x & ~(alignment - 1))
start_location: max(alignDown(alignUp(new_start) - extra_allocation), min_start)

Примечание: min_start <= start_location <= new_start)

</details>

**Реализация C — варианты исходников:** [sljitUtils.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-227) · [sljitUtils.c:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-328)

Источник: [sljitLir.h:2719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2719) · [Адаптер LMX: code.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1816) · [sljitLir.h:2743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2743) · [Адаптер LMX: code.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1816)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2743 (sljit: sljit_stack_resize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2743) · [Адаптер LMX: code.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1816)
