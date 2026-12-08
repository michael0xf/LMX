# base:sljit — справка по методам

Закреплённая версия исходников: `0.95 header API; untagged snapshot`. Лицензия: BSD-2-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_e89b0a52ecf8cbb8"></a>
## `sljit_alloc_memory`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `size` | `sljit_s32` | Число вспомогательных байтов для выделения на время жизни компилятора. † |

**Тип результата LMX:** `@SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void * sljit_alloc_memory ( struct sljit_compiler * compiler , sljit_s32 size )
```

Выделите небольшой объем memory. Размер должен быть <= 64 byte для битовой архитектуры 32 и <= 128 byte для битовой архитектуры 64. Область memory принадлежит compiler и освобождается sljit_free_compiler. Возвращаемый pointer выравнивается по sizeof(sljit_sw). Отлично подходит для выделения небольших блоков во время компиляции и не нужно беспокоиться об их освобождении. Размера достаточно, чтобы вместить не более pointer 16. Если размер находится за пределами диапазона, function вернет значение NULL. Однако это return value не указывает на то, что memory больше нет (не устанавливает текущий error code compiler в состояние нехватки memory).

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void *`.

**Форма вызова [`sljit_alloc_memory`](../code.lm2#L895):**

```lm2
code\jit\sljit\sljit_alloc_memory(input_compiler input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sljitLir.c:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-715)

Источник: [sljitLir.h:690](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L690) · [sljitLir.h:699](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L699)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_alloc_memory](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L699)


<a id="method-capi_c0d0ccc561e36951"></a>
## `sljit_allocate_stack`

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

Выделяет новый stack. Возвращает NULL в случае неудачи. Примечание: см. sljit_create_compiler для объяснения allocator_data.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_stack * SLJIT_FUNC`.

**Форма вызова [`sljit_allocate_stack`](../code.lm2#L1843):**

```lm2
code\jit\sljit\sljit_allocate_stack(input_start_size input_max_size input_allocator_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitUtils.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-190) · [sljitUtils.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-267)

Источник: [sljitLir.h:2714](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2714) · [sljitLir.h:2716](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2716)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_allocate_stack](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2716)


<a id="method-capi_242972bdfcc2c16c"></a>
## `sljit_cmp_info`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `sljit_s32` | Условие сравнения, для которого запрашивается поддержка процессором либо свойства эмуляции. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_cmp_info ( sljit_s32 type )
```

Если type находится между SLJIT_ORDERED_EQUAL и SLJIT_ORDERED_LESS_EQUAL, sljit_cmp_info , возвращается: ноль — если процессор поддерживает type сравнения с плавающей запятой один — если для сравнения требуется две машинные инструкции два — если для сравнения требуется более двух машинных инструкций

Если результат ненулевой, рекомендуется избегать использования указанного type сравнения, если это легко сделать.

В противном случае он возвращает ноль.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_cmp_info`](../code.lm2#L2237):**

```lm2
code\jit\sljit\sljit_cmp_info(input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitLir.c:3652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3652) · [sljitNativeALPHA_64.c:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-608) · [sljitNativeARM_64.c:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-667) · [sljitNativeLOONGARCH_64.c:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-860) · [sljitNativeMIPS_common.c:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-921) · [sljitNativePPC_common.c:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-805) · [sljitNativeRISCV_common.c:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1113) · [sljitNativeS390X.c:1681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1681) · [sljitNativeX86_common.c:1103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-1103)

Источник: [sljitLir.h:818](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L818) · [sljitLir.h:828](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L828)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_cmp_info](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L828)


<a id="method-capi_fe7cf6c412eca20e"></a>
## `sljit_compiler_get_allocator_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |

**Тип результата LMX:** `@`.

```c
static SLJIT_INLINE void * sljit_compiler_get_allocator_data ( struct sljit_compiler * compiler )
```

Возвращает данные allocator, переданные в sljit_create_compiler.

**Нативный результат:** `SLJIT_INLINE void *`.

**Форма вызова [`sljit_compiler_get_allocator_data`](../code.lm2#L1976):**

```lm2
code\jit\sljit\sljit_compiler_get_allocator_data(input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sljitLir.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-702)

Источник: [sljitLir.h:701](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L701) · [sljitLir.h:702](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L702)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_compiler_get_allocator_data](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L702)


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

**Форма вызова [`sljit_compiler_get_user_data`](../code.lm2#L1981):**

```lm2
code\jit\sljit\sljit_compiler_get_user_data(input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sljitLir.h:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-705)

Источник: [sljitLir.h:705](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L705)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_compiler_get_user_data](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L705)


<a id="method-capi_48c07dc146d75ffa"></a>
## `sljit_compiler_set_user_data`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `user_data` | `@` | Заданный приложением контекст, связанный с операцией или объектом. † |

```c
static SLJIT_INLINE void sljit_compiler_set_user_data ( struct sljit_compiler * compiler , void * user_data )
```

Устанавливает/получает пользовательские данные для compiler.

**Нативный результат:** `SLJIT_INLINE void`.

**Форма вызова [`sljit_compiler_set_user_data`](../code.lm2#L824):**

```lm2
code\jit\sljit\sljit_compiler_set_user_data(input_compiler input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sljitLir.h:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-704)

Источник: [sljitLir.h:703](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L703) · [sljitLir.h:704](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L704)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_compiler_set_user_data](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L704)


<a id="method-capi_06b5b0ec035a99da"></a>
## `sljit_compiler_verbose`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `verbose` | `@FILE` | Файловый поток C, используемый операцией. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_compiler_verbose ( struct sljit_compiler * compiler , FILE * verbose )
```

Передача NULL отключает подробную информацию.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_compiler_verbose`](../code.lm2#L837):**

```lm2
code\jit\sljit\sljit_compiler_verbose(input_compiler input_verbose)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sljitLir.c:1168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-1168)

Источник: [sljitLir.h:708](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L708) · [sljitLir.h:709](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L709)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_compiler_verbose](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L709)


<a id="method-capi_a4af95035a7ed909"></a>
## `sljit_create_compiler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `allocator_data` | `@` | Пользовательский контекст, передаваемый настроенному выделителю памяти компилятора либо стека. † |

**Тип результата LMX:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_compiler`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_compiler * sljit_create_compiler ( void * allocator_data )
```

Создает compiler SLJIT. allocator_data требуется некоторым специальным менеджерам memory. Этот pointer передается макросам SLJIT_MALLOC и SLJIT_FREE. Большинство allocator (в том числе и по умолчанию) игнорируют это значение, и рекомендуется передавать NULL в качестве фиктивного значения для allocator_data.

Возвращает NULL в случае неудачи.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_compiler *`.

**Форма вызова [`sljit_create_compiler`](../code.lm2#L1922):**

```lm2
code\jit\sljit\sljit_create_compiler(input_allocator_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sljitLir.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-486)

Источник: [sljitLir.h:663](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L663) · [sljitLir.h:670](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L670)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_create_compiler](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L670)


<a id="method-capi_872a5a2a475c00bb"></a>
## `sljit_deserialize_compiler`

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

Создайте новый instance compiler из buffer, созданного sljit_serialize_compiler(). Если операция прошла успешно, возвращается новый instance compiler. В противном случае возвращаемое значение — NULL.

buffer указывает на данные memory, выровненные по словам, которые были созданы с помощью sljit_serialize_compiler(). Размер — это размер в byte. Опции buffer должны быть 0
allocator_data . укажите данные, специфичные для allocator, дополнительные сведения см. в sljit_create_compiler().

Примечания:
— Метки, назначенные переходам, восстанавливаются с соответствующей меткой в наборе меток, созданном десериализатором. Целевые address, присвоенные переходам, также восстанавливаются. Неинициализированные прыжки остаются неинициализированными.
- После десериализации sljit_generate_code() выполняет
не обязательно должна быть следующей операцией над возвращенным compiler, генерацию кода можно продолжить.
Даже sljit_serialize_compiler() можно вызвать снова.
— Если отладка включена, buffer без отладочной информации не могут быть десериализованы.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_compiler *`.

**Форма вызова [`sljit_deserialize_compiler`](../code.lm2#L812):**

```lm2
code\jit\sljit\sljit_deserialize_compiler(input_buffer input_size input_options input_allocator_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sljitSerialize.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-323)

Источник: [sljitLir.h:2637](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2637) · [sljitLir.h:2661](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2661)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_deserialize_compiler](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2661)


<a id="method-capi_296c709d002e404d"></a>
## `sljit_emit_aligned_label`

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

Создает метку, адрес которой соответствует степени значения 2. Когда для выравнивания метки необходимо добавить дополнительное пространство, оно заполняется инструкциями SLJIT_NOP. Эти метки обычно обозначают конец блока компиляции, а за ним следуют новая function или некоторые данные, доступные read-only (например, таблица переходов). В этих типичных случаях SLJIT_NOPs никогда не выполняется.

При желании с помощью этой операции можно выделить buffer для хранения данных или кода, доступных read-only. buffer передаются в виде цепочного списка, и для каждого элемента списка выделяется отдельная область memory. Все buffer выравниваются по размеру инструкции SLJIT_NOP, а их начальный адрес возвращается в виде метки. Для получения реального адреса можно использовать function sljit_get_label_abs_addr или операцию SLJIT_MOV_ABS_ADDR. Метка первого buffer всегда совпадает с возвращаемой меткой. buffer изначально инициализируются инструкциями SLJIT_NOP. alignment buffer можно управлять по их начальному адресу и размерам. Если начальный адрес выровнен по N, а размер также делится на N, следующий buffer выравнивается по N. Т.е. если buffer выровнен по byte 16 и его размер делится на 4, следующий buffer выравнивается по byte 4. Примечание. Если buffer выровнен по N (>=2) byte, он также выровнен по N/2 по byte.

align представляет alignment, и его значение может быть указано константами SLJIT_LABEL_*.

buffers — это список buffer, доступных read-only, хранящихся в цепном списке.
После вызова sljit_generate_code эти buffer можно изменить с помощью function sljit_read_only_buffer_start_writing() /
sljit_read_only_buffer_end_writing() .

Примечание: пул констант (если имеется) может храниться перед меткой.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_label *`.

**Форма вызова [`sljit_emit_aligned_label`](../code.lm2#L959):**

```lm2
code\jit\sljit\sljit_emit_aligned_label(input_compiler input_alignment input_buffers)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2739) · [sljitNativeARM_32.c:3225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3225) · [sljitNativeARM_64.c:2473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2473) · [sljitNativeARM_T2_32.c:2790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2790) · [sljitNativeLOONGARCH_64.c:2751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2751) · [sljitNativeMIPS_common.c:3401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3401) · [sljitNativePPC_common.c:2522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2522) · [sljitNativeRISCV_common.c:3388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3388) · [sljitNativeS390X.c:3697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3697) · [sljitNativeX86_common.c:3590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3590)

Источник: [sljitLir.h:1681](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1681) · [sljitLir.h:1711](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1711)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_aligned_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1711)


<a id="method-capi_6aa5a5f908f7baf1"></a>
## `sljit_emit_atomic_load`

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

Пара операций sljit_emit_atomic_load и sljit_emit_atomic_store может выполнять atomic операцию чтения-изменения-записи. Сначала необходимо загрузить unsigned значение из memory с помощью sljit_emit_atomic_load. Затем обновленное значение должно быть записано обратно в ту же ячейку memory с помощью sljit_emit_atomic_store. thread может выполнять только одну atomic операцию за раз.

Следующие условия должны быть удовлетворены, иначе операция не определена:
- адрес, указанный в mem_reg, должен быть кратен размеру значения (поддерживаются только обновления с естественным выравниванием)
- между операциями загрузки и сохранения не допускаются никакие операции с memory
- операция с memory (op) и базовый адрес (хранящийся в mem_reg), передаваемые операциям загрузки/сохранения, должны быть одинаковыми (mem_reg может быть другим регистром, только его значение должно быть одинаковым)
— магазин всегда должен следить за загрузкой одной и той же транзакции.

op должен быть между SLJIT_MOV и SLJIT_MOV_P
dst_reg  — это регистр, куда будут загружаться данные, в mem_reg — базовый адрес загрузки memory (это не может быть SLJIT_SP или виртуальный регистр на x86-32)

flag: - (не изменяет flag)

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_atomic_load`](../code.lm2#L1025):**

```lm2
code\jit\sljit\sljit_emit_atomic_load(input_compiler input_op input_dst_reg input_mem_reg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:3464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3464) · [sljitNativeARM_32.c:4765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4765) · [sljitNativeARM_64.c:3518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3518) · [sljitNativeARM_T2_32.c:4442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4442) · [sljitNativeLOONGARCH_64.c:3811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3811) · [sljitNativeMIPS_common.c:4436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4436) · [sljitNativePPC_common.c:3310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3310) · [sljitNativeRISCV_common.c:4143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4143) · [sljitNativeS390X.c:4604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4604) · [sljitNativeX86_common.c:5067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5067)

Источник: [sljitLir.h:2378](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2378) · [sljitLir.h:2401](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2401)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_atomic_load](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2401)


<a id="method-capi_22365a0f0e1ca400"></a>
## `sljit_emit_atomic_store`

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

Операции sljit_emit_atomic_load и sljit_emit_atomic_store позволяют выполнять atomic операции чтения-изменения-записи. См. описание sljit_emit_atomic_load.

op должен находиться между SLJIT_MOV и SLJIT_MOV_P
src_reg  — это регистр, значение которого сохраняется в memory. mem_reg — базовый адрес хранилища memory (это не может быть SLJIT_SP или виртуальный регистр на x86 — 32)
temp_reg  — это рабочий регистр, который должен быть инициализирован значением, загруженным в dst_reg во время соответствующей операции sljit_emit_atomic_load, или операция не определена.
Регистр temp_reg сохраняет свое значение, если сохранение в memory прошло успешно. В противном случае его значение не определено.

flag: ATOMIC_STORED, если установлен flag ATOMIC_STORED, это означает, что memory обновляется новым значением. В противном случае memory не изменяется.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_atomic_store`](../code.lm2#L1130):**

```lm2
code\jit\sljit\sljit_emit_atomic_store(input_compiler input_op input_src_reg input_mem_reg input_temp_reg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:3495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3495) · [sljitNativeARM_32.c:4800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4800) · [sljitNativeARM_64.c:3579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3579) · [sljitNativeARM_T2_32.c:4477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4477) · [sljitNativeLOONGARCH_64.c:3876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3876) · [sljitNativeMIPS_common.c:4470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4470) · [sljitNativePPC_common.c:3344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3344) · [sljitNativeRISCV_common.c:4177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4177) · [sljitNativeS390X.c:4629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4629) · [sljitNativeX86_common.c:5084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5084)

Источник: [sljitLir.h:2405](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2405) · [sljitLir.h:2422](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2422)

**По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_atomic_store](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2422)


<a id="method-capi_6b9ddf9c8f47f674"></a>
## `sljit_emit_call`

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

Вызов function, совместимой с compiler C (ABI). type должен быть SLJIT_CALL или SLJIT_CALL_REG_ARG. type можно комбинировать (или редактировать) с SLJIT_REWRITABLE_JUMP и/или SLJIT_CALL_RETURN arg_types , можно указать с помощью макроса SLJIT_ARGSx (SLJIT_ARG_RETURN / SLJIT_ARG_VALUE) .

flag: уничтожить все flag.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Форма вызова [`sljit_emit_call`](../code.lm2#L1005):**

```lm2
code\jit\sljit\sljit_emit_call(input_compiler input_type input_arg_types)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2904) · [sljitNativeARM_32.c:3503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3503) · [sljitNativeARM_64.c:2553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2553) · [sljitNativeARM_T2_32.c:3055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3055) · [sljitNativeLOONGARCH_64.c:2891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2891) · [sljitNativeMIPS_32.c:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=ru#line-338) · [sljitNativeMIPS_64.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=ru#line-288) · [sljitNativePPC_common.c:2697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2697) · [sljitNativeRISCV_common.c:3545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3545) · [sljitNativeS390X.c:3775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3775) · [sljitNativeX86_32.c:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1039) · [sljitNativeX86_64.c:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-897)

Источник: [sljitLir.h:1858](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1858) · [sljitLir.h:1864](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1864)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_call](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1864)


<a id="method-capi_bf11b4c3cd5e9b56"></a>
## `sljit_emit_cmp`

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

Операция integer сравнения. В большинстве архитектур это реализовано как операция сравнения (sljit_emit_op2u с SLJIT_SUB), за которой следует sljit_emit_jump. Однако некоторые архитектуры (например, ARM64 или RISCV) могут дополнительно оптимизировать сгенерированный код. При необходимости рекомендуется использовать эту форму сравнения. type должен быть между SLJIT_EQUAL и SLJIT_SIG_LESS_EQUAL. type можно комбинировать (или редактировать) с SLJIT_32 или SLJIT_REWRITABLE_JUMP.

flag: может уничтожать flag.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Форма вызова [`sljit_emit_cmp`](../code.lm2#L1590):**

```lm2
code\jit\sljit\sljit_emit_cmp(input_compiler input_type input_src1 input_src1w input_src2 input_src2w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitLir.c:3572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3572) · [sljitNativeLOONGARCH_64.c:2907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2907) · [sljitNativeMIPS_common.c:3611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3611) · [sljitNativeRISCV_common.c:3561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3561)

Источник: [sljitLir.h:1866](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1866) · [sljitLir.h:1875](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1875)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_cmp](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1875)


<a id="method-capi_f8269fd3ab88345d"></a>
## `sljit_emit_const`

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

Сохраните значение, которое можно изменить во время выполнения. Константой можно управлять с помощью sljit_get_const_addr и sljit_set_const.

op должен быть SLJIT_MOV, SLJIT_MOV32, SLJIT_MOV_S32,
SLJIT_MOV_U8, SLJIT_MOV32_U8

Примечание: когда используется SLJIT_MOV_U8, а dst является регистром, init_value поддерживает значение 9 со знаком bit между [-256..255]

Flags: - (не изменяет flag)

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_const *`.

**Форма вызова [`sljit_emit_const`](../code.lm2#L1717):**

```lm2
code\jit\sljit\sljit_emit_const(input_compiler input_op input_dst input_dstw input_init_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:3531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3531) · [sljitNativeARM_32.c:4846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4846) · [sljitNativeARM_64.c:3715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3715) · [sljitNativeARM_T2_32.c:4520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4520) · [sljitNativeLOONGARCH_64.c:3998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3998) · [sljitNativeMIPS_common.c:4510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4510) · [sljitNativePPC_common.c:3382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3382) · [sljitNativeRISCV_common.c:4729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4729) · [sljitNativeS390X.c:4667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4667) · [sljitNativeX86_common.c:5255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5255)

Источник: [sljitLir.h:2440](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2440) · [sljitLir.h:2450](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2450)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_const](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2450)


<a id="method-capi_b9e11618c06dbbf5"></a>
## `sljit_emit_enter`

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

local_size должен быть >= 0 и <= SLJIT_MAX_LOCAL_SIZE.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_enter`](../code.lm2#L1169):**

```lm2
code\jit\sljit\sljit_emit_enter(input_compiler input_options input_arg_types input_scratches input_saveds input_local_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-736) · [sljitNativeARM_32.c:1292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-1292) · [sljitNativeARM_64.c:1274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1274) · [sljitNativeARM_T2_32.c:1429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1429) · [sljitNativeLOONGARCH_64.c:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-931) · [sljitNativeMIPS_common.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-976) · [sljitNativePPC_common.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-891) · [sljitNativeRISCV_common.c:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1186) · [sljitNativeS390X.c:1691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1691) · [sljitNativeX86_32.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-313) · [sljitNativeX86_64.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-456)

Источник: [sljitLir.h:934](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L934) · [sljitLir.h:937](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L937)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_enter](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L937)


<a id="method-capi_e0c4f88879c156c9"></a>
## `sljit_emit_fcmp`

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

Операция сравнения с плавающей запятой. В большинстве архитектур это реализовано как операция SLJIT_CMP_F32/64  (установка соответствующих flag), за которой следует sljit_emit_jump. Однако некоторые архитектуры (например: MIPS) могут дополнительно оптимизировать сгенерированный код. При необходимости рекомендуется использовать эту форму сравнения. type должен быть между SLJIT_F_EQUAL и SLJIT_ORDERED_LESS_EQUAL. type можно комбинировать (или редактировать) с SLJIT_32 или SLJIT_REWRITABLE_JUMP.

flag: уничтожить flag.
Примечание. Если какой-либо операнд имеет значение NaN, поведение зависит от type сравнения.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Форма вызова [`sljit_emit_fcmp`](../code.lm2#L1604):**

```lm2
code\jit\sljit\sljit_emit_fcmp(input_compiler input_type input_src1 input_src1w input_src2 input_src2w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sljitLir.c:3665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3665)

Источник: [sljitLir.h:1879](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1879) · [sljitLir.h:1889](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1889)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_fcmp](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1889)


<a id="method-capi_57c4dfc0095f6ae5"></a>
## `sljit_emit_fcopy`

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

Специальное копирование данных, включающее регистры с плавающей запятой.

op должен быть между SLJIT_COPY_TO_F64 и SLJIT_COPY32_FROM_F32 freg должен быть регистром с плавающей запятой reg должен быть регистром или парой регистров

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_fcopy`](../code.lm2#L1041):**

```lm2
code\jit\sljit\sljit_emit_fcopy(input_compiler input_op input_freg input_reg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2707) · [sljitNativeARM_32.c:3089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3089) · [sljitNativeARM_64.c:2345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2345) · [sljitNativeARM_T2_32.c:2654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2654) · [sljitNativeLOONGARCH_64.c:2716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2716) · [sljitNativeMIPS_32.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=ru#line-128) · [sljitNativeMIPS_64.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=ru#line-177) · [sljitNativePPC_32.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_32.c&lang=ru#line-431) · [sljitNativePPC_64.c:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_64.c&lang=ru#line-691) · [sljitNativeRISCV_32.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_32.c&lang=ru#line-81) · [sljitNativeRISCV_64.c:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_64.c&lang=ru#line-221) · [sljitNativeS390X.c:3650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3650) · [sljitNativeX86_32.c:1609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1609) · [sljitNativeX86_64.c:1378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-1378)

Источник: [sljitLir.h:1656](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1656) · [sljitLir.h:1662](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1662)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_fcopy](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1662)


<a id="method-capi_12710799cc4f94d4"></a>
## `sljit_emit_fmem`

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

То же, что sljit_emit_mem, за исключением следующего:

Загрузка или сохранение пары регистров не поддерживается.

type должен быть SLJIT_MOV_F64 или SLJIT_MOV_F32 и может комбинироваться (или редактироваться) с flag SLJIT_MEM_*.
freg — это исходный или целевой регистр операции с плавающей запятой. mem должен быть операндом memory.

flag: - (не изменяет flag)

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_fmem`](../code.lm2#L1265):**

```lm2
code\jit\sljit\sljit_emit_fmem(input_compiler input_type input_freg input_mem input_memw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitLir.c:3745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3745) · [sljitNativeALPHA_64.c:3386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3386) · [sljitNativeARM_32.c:4041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4041) · [sljitNativeARM_T2_32.c:3718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3718) · [sljitNativeMIPS_common.c:4330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4330)

Источник: [sljitLir.h:2104](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2104) · [sljitLir.h:2116](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2116)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_fmem](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2116)


<a id="method-capi_58369f4d532d513e"></a>
## `sljit_emit_fmem_update`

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

То же, что sljit_emit_mem_update, за исключением следующего:

type должен быть SLJIT_MOV_F64 или SLJIT_MOV_F32 и может комбинироваться (или редактироваться) с flag SLJIT_MEM_*. freg — это исходный или целевой регистр операции с плавающей запятой. mem должен быть операндом memory.

flag: - (не изменяет flag)

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_fmem_update`](../code.lm2#L1275):**

```lm2
code\jit\sljit\sljit_emit_fmem_update(input_compiler input_type input_freg input_mem input_memw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitLir.c:3760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3760) · [sljitNativeARM_64.c:2909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2909) · [sljitNativePPC_common.c:3271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3271)

Источник: [sljitLir.h:2120](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2120) · [sljitLir.h:2130](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2130)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_fmem_update](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2130)


<a id="method-capi_83b455229edfb9da"></a>
## `sljit_emit_fop1`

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

flag: - (может уничтожить flag)

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_fop1`](../code.lm2#L1534):**

```lm2
code\jit\sljit\sljit_emit_fop1(input_compiler input_op input_dst input_dstw input_src input_srcw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2548) · [sljitNativeARM_32.c:2919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2919) · [sljitNativeARM_64.c:2195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2195) · [sljitNativeARM_T2_32.c:2488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2488) · [sljitNativeLOONGARCH_64.c:2527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2527) · [sljitNativeMIPS_common.c:3234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3234) · [sljitNativePPC_common.c:2369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2369) · [sljitNativeRISCV_common.c:3218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3218) · [sljitNativeS390X.c:3466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3466) · [sljitNativeX86_common.c:3384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3384)

Источник: [sljitLir.h:1578](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1578) · [sljitLir.h:1582](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1582)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_fop1](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1582)


<a id="method-capi_b340ec0317bbb8ec"></a>
## `sljit_emit_fop2`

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

flag: - (может уничтожить flag)

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_fop2`](../code.lm2#L1656):**

```lm2
code\jit\sljit\sljit_emit_fop2(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2595) · [sljitNativeARM_32.c:2966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2966) · [sljitNativeARM_64.c:2240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2240) · [sljitNativeARM_T2_32.c:2535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2535) · [sljitNativeLOONGARCH_64.c:2577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2577) · [sljitNativeMIPS_common.c:3284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3284) · [sljitNativePPC_common.c:2419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2419) · [sljitNativeRISCV_common.c:3268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3268) · [sljitNativeS390X.c:3522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3522) · [sljitNativeX86_common.c:3466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3466)

Источник: [sljitLir.h:1598](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1598) · [sljitLir.h:1602](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1602)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_fop2](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1602)


<a id="method-capi_b9f62ba062960d38"></a>
## `sljit_emit_fop2r`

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

Аналогично sljit_emit_fop2, за исключением того, что местом назначения всегда является регистр.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_fop2r`](../code.lm2#L1064):**

```lm2
code\jit\sljit\sljit_emit_fop2r(input_compiler input_op input_dst_freg input_src1 input_src1w input_src2 input_src2w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitLir.c:3552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3552) · [sljitNativeLOONGARCH_64.c:2650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2650) · [sljitNativeS390X.c:3590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3590) · [sljitNativeX86_common.c:3525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3525)

Источник: [sljitLir.h:1614](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1614) · [sljitLir.h:1615](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1615)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_fop2r](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1615)


<a id="method-capi_731e65a0d6314bfa"></a>
## `sljit_emit_fselect`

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

Выдайте команду условного выбора с плавающей запятой, которая перемещает src1 в dst_reg, если установлен условный flag, или src2_reg в dst_reg в противном случае. Условный flag должен быть установлен перед выполнением инструкции выбора.

type должен быть между SLJIT_EQUAL и SLJIT_ORDERED_LESS_EQUAL. type можно комбинировать (или редактировать) с SLJIT_32 для перемещения битовых значений 32 с плавающей запятой вместо битовых значений 64. dst_freg и src2_freg должны быть действительными. Регистры с плавающей запятой src1 должны быть действительными. операнд

Примечание. Если src1 является операндом memory, его значение может быть загружено, даже если условие ложно.

flag: - (не изменяет flag)

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_fselect`](../code.lm2#L1393):**

```lm2
code\jit\sljit\sljit_emit_fselect(input_compiler input_type input_dst_freg input_src1 input_src1w input_src2_freg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:3141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3141) · [sljitNativeARM_32.c:3813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3813) · [sljitNativeARM_64.c:2762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2762) · [sljitNativeARM_T2_32.c:3394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3394) · [sljitNativeLOONGARCH_64.c:3245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3245) · [sljitNativeMIPS_common.c:4052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4052) · [sljitNativePPC_common.c:3056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3056) · [sljitNativeRISCV_common.c:4043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4043) · [sljitNativeS390X.c:4042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4042) · [sljitNativeX86_common.c:3864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3864)

Источник: [sljitLir.h:2000](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2000) · [sljitLir.h:2015](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2015)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_fselect](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2015)


<a id="method-capi_a9ad0efac3ae5827"></a>
## `sljit_emit_fset32`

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

Устанавливает в регистр с плавающей запятой немедленное значение.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_fset32`](../code.lm2#L974):**

```lm2
code\jit\sljit\sljit_emit_fset32(input_compiler input_freg input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2667) · [sljitNativeARM_32.c:3021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3021) · [sljitNativeARM_64.c:2289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2289) · [sljitNativeARM_T2_32.c:2586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2586) · [sljitNativeLOONGARCH_64.c:2676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2676) · [sljitNativeMIPS_common.c:3360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3360) · [sljitNativePPC_common.c:2482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2482) · [sljitNativeRISCV_common.c:3348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3348) · [sljitNativeS390X.c:3616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3616) · [sljitNativeX86_32.c:1507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1507) · [sljitNativeX86_64.c:1336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-1336)

Источник: [sljitLir.h:1620](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1620) · [sljitLir.h:1622](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1622)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_fset32](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1622)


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

**Форма вызова [`sljit_emit_fset64`](../code.lm2#L988):**

```lm2
code\jit\sljit\sljit_emit_fset64(input_compiler input_freg input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2687) · [sljitNativeARM_32.c:3053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3053) · [sljitNativeARM_64.c:2317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2317) · [sljitNativeARM_T2_32.c:2618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2618) · [sljitNativeLOONGARCH_64.c:2696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2696) · [sljitNativeMIPS_32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=ru#line-88) · [sljitNativeMIPS_64.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=ru#line-148) · [sljitNativePPC_32.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_32.c&lang=ru#line-407) · [sljitNativePPC_64.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_64.c&lang=ru#line-671) · [sljitNativeRISCV_32.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_32.c&lang=ru#line-56) · [sljitNativeRISCV_64.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_64.c&lang=ru#line-201) · [sljitNativeS390X.c:3633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3633) · [sljitNativeX86_32.c:1542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1542) · [sljitNativeX86_64.c:1357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-1357)

Источник: [sljitLir.h:1624](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1624)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_fset64](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1624)


<a id="method-capi_49bae83f20a9a67e"></a>
## `sljit_emit_icall`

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

Вызов function, совместимой с compiler C (ABI). Прямая форма: установите src в SLJIT_IMM() и srcw в адрес Косвенная форма: любой другой допустимый type режима адресации должен быть SLJIT_CALL или SLJIT_CALL_REG_ARG. type можно комбинировать (или редактировать) с SLJIT_CALL_RETURN arg_types может быть указан с помощью макроса SLJIT_ARGSx (SLJIT_ARG_RETURN / SLJIT_ARG_VALUE) .

flag: уничтожить все flag.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_icall`](../code.lm2#L1247):**

```lm2
code\jit\sljit\sljit_emit_icall(input_compiler input_type input_arg_types input_src input_srcw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2953) · [sljitNativeARM_32.c:3603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3603) · [sljitNativeARM_64.c:2634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2634) · [sljitNativeARM_T2_32.c:3145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3145) · [sljitNativeLOONGARCH_64.c:3037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3037) · [sljitNativeMIPS_32.c:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=ru#line-394) · [sljitNativeMIPS_64.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=ru#line-330) · [sljitNativePPC_common.c:2767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2767) · [sljitNativeRISCV_common.c:3725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3725) · [sljitNativeS390X.c:3825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3825) · [sljitNativeX86_32.c:1089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1089) · [sljitNativeX86_64.c:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-917)

Источник: [sljitLir.h:1929](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1929) · [sljitLir.h:1937](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1937)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_icall](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1937)


<a id="method-capi_749a507ea3af7d07"></a>
## `sljit_emit_ijump`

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

Выполните непрямой прыжок или быстрый вызов. Прямая форма: установите для src значение SLJIT_IMM() и для srcw адрес. Косвенная форма: любой другой допустимый type режима адресации должен находиться между SLJIT_JUMP и SLJIT_FAST_CALL.

flag: не изменяет flag.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_ijump`](../code.lm2#L1492):**

```lm2
code\jit\sljit\sljit_emit_ijump(input_compiler input_type input_src input_srcw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2922) · [sljitNativeARM_32.c:3559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3559) · [sljitNativeARM_64.c:2606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2606) · [sljitNativeARM_T2_32.c:3112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3112) · [sljitNativeLOONGARCH_64.c:3006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3006) · [sljitNativeMIPS_common.c:3750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3750) · [sljitNativePPC_common.c:2719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2719) · [sljitNativeRISCV_common.c:3691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3691) · [sljitNativeS390X.c:3791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3791) · [sljitNativeX86_common.c:3689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3689)

Источник: [sljitLir.h:1921](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1921) · [sljitLir.h:1927](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1927)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_ijump](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1927)


<a id="method-capi_13cfe4257a58a99d"></a>
## `sljit_emit_jump`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `type` | `sljit_s32` | Условие перехода либо выбора вместе с поддерживаемыми флагами этой операции. † |

**Тип результата LMX:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_jump`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_jump ( struct sljit_compiler * compiler , sljit_s32 type )
```

Выдать команду перехода. Пункт назначения не задан, только type прыжка. type должен быть между SLJIT_JUMP и SLJIT_FAST_CALL. type можно комбинировать (или редактировать) с SLJIT_REWRITABLE_JUMP.

flag: не изменяет flag.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Форма вызова [`sljit_emit_jump`](../code.lm2#L908):**

```lm2
code\jit\sljit\sljit_emit_jump(input_compiler input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2844) · [sljitNativeARM_32.c:3284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3284) · [sljitNativeARM_64.c:2527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2527) · [sljitNativeARM_T2_32.c:2844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2844) · [sljitNativeLOONGARCH_64.c:2856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2856) · [sljitNativeMIPS_common.c:3495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3495) · [sljitNativePPC_common.c:2661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2661) · [sljitNativeRISCV_common.c:3513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3513) · [sljitNativeS390X.c:3751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3751) · [sljitNativeX86_common.c:3666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3666)

Источник: [sljitLir.h:1851](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1851) · [sljitLir.h:1856](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1856)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_jump](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1856)


<a id="method-capi_d88ccb833f6ff19b"></a>
## `sljit_emit_label`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |

**Тип результата LMX:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_label`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_label * sljit_emit_label ( struct sljit_compiler * compiler )
```

Создает метку, которая может быть целью инструкций перехода / mov_addr.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_label *`.

**Форма вызова [`sljit_emit_label`](../code.lm2#L1991):**

```lm2
code\jit\sljit\sljit_emit_label(input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2723) · [sljitNativeARM_32.c:3209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3209) · [sljitNativeARM_64.c:2457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2457) · [sljitNativeARM_T2_32.c:2774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2774) · [sljitNativeLOONGARCH_64.c:2735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2735) · [sljitNativeMIPS_common.c:3384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3384) · [sljitNativePPC_common.c:2506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2506) · [sljitNativeRISCV_common.c:3372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3372) · [sljitNativeS390X.c:3681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3681) · [sljitNativeX86_common.c:3568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3568)

Источник: [sljitLir.h:1667](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1667) · [sljitLir.h:1669](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1669)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1669)


<a id="method-capi_ddc85f4a8ee2b31e"></a>
## `sljit_emit_mem`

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

sljit_emit_mem выдает инструкции для различных операций с memory:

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

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_mem`](../code.lm2#L1293):**

```lm2
code\jit\sljit\sljit_emit_mem(input_compiler input_type input_reg input_mem input_memw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:3307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3307) · [sljitNativeARM_32.c:3909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3909) · [sljitNativeARM_64.c:2784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2784) · [sljitNativeARM_T2_32.c:3424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3424) · [sljitNativeLOONGARCH_64.c:3281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3281) · [sljitNativeMIPS_common.c:4177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4177) · [sljitNativePPC_common.c:3110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3110) · [sljitNativeRISCV_common.c:4087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4087) · [sljitNativeS390X.c:4085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4085) · [sljitNativeX86_32.c:1333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1333) · [sljitNativeX86_64.c:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-1082)

Источник: [sljitLir.h:2051](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2051) · [sljitLir.h:2079](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2079)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_mem](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2079)


<a id="method-capi_e53b20a91e5cd4b5"></a>
## `sljit_emit_mem_update`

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

Выполните одну загрузку или сохранение memory с помощью инструкции обновления. Если запрошенная форма инструкции не поддерживается CPU, она возвращает SLJIT_ERR_UNSUPPORTED вместо эмуляции инструкции. Это позволяет специализировать жесткие циклы на основе поддерживаемых форм инструкций (см. flag SLJIT_MEM_SUPP). Формы абсолютного адреса (SLJIT_MEM0) никогда не поддерживаются, а базовый (первый) регистр, указанный argument mem, не должен быть SLJIT_SP, а также должен отличаться от регистра, указанного argument reg.

type должен находиться между SLJIT_MOV и SLJIT_MOV_P и может комбинироваться (или редактироваться) с flag SLJIT_MEM_*. reg — это регистр источника или назначения операции. mem должен быть операндом memory.

flag: - (не изменяет flag)

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_mem_update`](../code.lm2#L1305):**

```lm2
code\jit\sljit\sljit_emit_mem_update(input_compiler input_type input_reg input_mem input_memw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitLir.c:3725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3725) · [sljitNativeARM_32.c:3940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3940) · [sljitNativeARM_64.c:2855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2855) · [sljitNativeARM_T2_32.c:3599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3599) · [sljitNativePPC_common.c:3175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3175)

Источник: [sljitLir.h:2083](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2083) · [sljitLir.h:2100](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2100)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_mem_update](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2100)


<a id="method-capi_3d0c4359f8810532"></a>
## `sljit_emit_op0`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `op` | `sljit_s32` | Код операции SLJIT вместе с поддерживаемыми модификаторами разрядности операндов и флагов результата. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op0 ( struct sljit_compiler * compiler , sljit_s32 op )
```

flag: - (может уничтожить flag) Пропускать stack frame перед возвратом, если включена технология Intel Control-flow Enforcement (CET). Для других архитектур инструкции не выдаются.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_op0`](../code.lm2#L880):**

```lm2
code\jit\sljit\sljit_emit_op0(input_compiler input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:1912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-1912) · [sljitNativeARM_32.c:2376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2376) · [sljitNativeARM_64.c:1607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1607) · [sljitNativeARM_T2_32.c:1894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1894) · [sljitNativeLOONGARCH_64.c:1910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-1910) · [sljitNativeMIPS_common.c:2447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2447) · [sljitNativePPC_common.c:1413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1413) · [sljitNativeRISCV_common.c:2596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2596) · [sljitNativeS390X.c:1918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1918) · [sljitNativeX86_common.c:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-1420)

Источник: [sljitLir.h:1224](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1224) · [sljitLir.h:1230](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1230)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op0](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1230)


<a id="method-capi_e9f435b919df9c97"></a>
## `sljit_emit_op1`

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

Следующие унарные операции поддерживаются с помощью sljit_emit_op2: - двоичное not: SLJIT_XOR с немедленным -1 в качестве src1 или src2 - отрицание: SLJIT_SUB с немедленным 0 в качестве src1 Примечание: эти операции оптимизируются compiler, если цель CPU имеет для них специальные формы инструкций.

LEVAL будет определен позже с другими parameter по мере необходимости.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_op1`](../code.lm2#L1547):**

```lm2
code\jit\sljit\sljit_emit_op1(input_compiler input_op input_dst input_dstw input_src input_srcw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:1953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-1953) · [sljitNativeARM_32.c:2458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2458) · [sljitNativeARM_64.c:1644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1644) · [sljitNativeARM_T2_32.c:1990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1990) · [sljitNativeLOONGARCH_64.c:1951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-1951) · [sljitNativeMIPS_common.c:2595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2595) · [sljitNativePPC_common.c:1622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1622) · [sljitNativeRISCV_common.c:2646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2646) · [sljitNativeS390X.c:2121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-2121) · [sljitNativeX86_common.c:1899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-1899)

Источник: [sljitNativeS390X.c:2118](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitNativeS390X.c#L2118) · [sljitLir.h:1313](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1313) · [sljitLir.h:1319](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1319)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op1](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1319)


<a id="method-capi_cee8276803d6605e"></a>
## `sljit_emit_op2`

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

flag: - (может уничтожить flag) Пусть bit_length будет длиной операции поворота: 32 или 64. Второй операнд всегда маскируется (bit_length - 1).

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_op2`](../code.lm2#L1670):**

```lm2
code\jit\sljit\sljit_emit_op2(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2009) · [sljitNativeARM_32.c:2502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2502) · [sljitNativeARM_64.c:1751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1751) · [sljitNativeARM_T2_32.c:2075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2075) · [sljitNativeLOONGARCH_64.c:2008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2008) · [sljitNativeMIPS_common.c:2660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2660) · [sljitNativePPC_common.c:1765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1765) · [sljitNativeRISCV_common.c:2712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2712) · [sljitNativeS390X.c:2929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-2929) · [sljitNativeX86_common.c:2691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-2691)

Источник: [sljitLir.h:1394](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1394) · [sljitLir.h:1400](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1400)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op2](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1400)


<a id="method-capi_cd75c21c3dc411b2"></a>
## `sljit_emit_op2_shift`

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

Выполняет операцию сложения, при которой второй argument сдвигается на значение.

op должен быть SLJIT_ADD | SLJIT_SHL_IMM, , где непосредственное значение хранится в shift_arg.

flag: - (может уничтожить flag)

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_op2_shift`](../code.lm2#L1631):**

```lm2
code\jit\sljit\sljit_emit_op2_shift(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w input_shift_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2195) · [sljitNativeARM_32.c:2636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2636) · [sljitNativeARM_64.c:1900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1900) · [sljitNativeARM_T2_32.c:2203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2203) · [sljitNativeLOONGARCH_64.c:2177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2177) · [sljitNativeMIPS_common.c:2848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2848) · [sljitNativePPC_common.c:2128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2128) · [sljitNativeRISCV_common.c:2899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2899) · [sljitNativeS390X.c:3148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3148) · [sljitNativeX86_common.c:3031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3031)

Источник: [sljitLir.h:1477](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1477) · [sljitLir.h:1482](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1482)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op2_shift](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1482)


<a id="method-capi_6544ad6fbf9e7e21"></a>
## `sljit_emit_op2cmpz`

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

Выполните integer арифметическую операцию, затем ее результат сравнивается с нулем. В большинстве архитектур он реализуется как sljit_emit_op2, за которым следует sljit_emit_jump. Однако некоторые архитектуры (например: RISCV) могут дополнительно оптимизировать сгенерированный код. Рекомендуется использовать эту форму операции, когда это необходимо (например, для циклов со счетчиками).

op должна быть операцией sljit_emit_op2, где может быть установлен нулевой flag, op можно комбинировать с установками flag состояния SLJIT_SET_*, за исключением bit опции SLJIT_SET_Z, SLJIT_REWRITABLE_JUMP  или SLJIT_JUMP_IF_*.

Примечание. SLJIT_JUMP_IF_NON_ZERO является операцией по умолчанию, если не указан ни SLJIT_JUMP_IF_ZERO, ни SLJIT_JUMP_IF_NON_ZERO.
flag: устанавливает flag переменной в зависимости от argument операции, нулевой flag не определен.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Форма вызова [`sljit_emit_op2cmpz`](../code.lm2#L1697):**

```lm2
code\jit\sljit\sljit_emit_op2cmpz(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitLir.c:3683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3683) · [sljitLir.c:3700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3700)

Источник: [sljitLir.h:1897](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1897) · [sljitLir.h:1911](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1911)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op2cmpz](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1911)


<a id="method-capi_e65778ab4885b559"></a>
## `sljit_emit_op2r`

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

Аналогично sljit_emit_fop2, за исключением того, что местом назначения всегда является регистр.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_op2r`](../code.lm2#L1086):**

```lm2
code\jit\sljit\sljit_emit_op2r(input_compiler input_op input_dst_reg input_src1 input_src1w input_src2 input_src2w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2082) · [sljitNativeARM_32.c:2569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2569) · [sljitNativeARM_64.c:1814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1814) · [sljitNativeARM_T2_32.c:2129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2129) · [sljitNativeLOONGARCH_64.c:2083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2083) · [sljitNativeMIPS_common.c:2750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2750) · [sljitNativePPC_common.c:2022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2022) · [sljitNativeRISCV_common.c:2792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2792) · [sljitNativeS390X.c:3012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3012) · [sljitNativeX86_common.c:2808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-2808)

Источник: [sljitLir.h:1419](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1419) · [sljitLir.h:1420](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1420)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op2r](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1420)


<a id="method-capi_7c9af844d1b221d1"></a>
## `sljit_emit_op2u`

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

function sljit_emit_op2u аналогична sljit_emit_op2, за исключением того, что результат отбрасывается.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_op2u`](../code.lm2#L1567):**

```lm2
code\jit\sljit\sljit_emit_op2u(input_compiler input_op input_src1 input_src1w input_src2 input_src2w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2071) · [sljitNativeARM_32.c:2558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2558) · [sljitNativeARM_64.c:1803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1803) · [sljitNativeARM_T2_32.c:2118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2118) · [sljitNativeLOONGARCH_64.c:2072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2072) · [sljitNativeMIPS_common.c:2733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2733) · [sljitNativePPC_common.c:2007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2007) · [sljitNativeRISCV_common.c:2781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2781) · [sljitNativeS390X.c:2999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-2999) · [sljitNativeX86_common.c:2779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-2779)

Источник: [sljitLir.h:1405](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1405) · [sljitLir.h:1408](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1408)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op2u](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1408)


<a id="method-capi_b5375daf8329889f"></a>
## `sljit_emit_op_addr`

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

Сохраните значение метки (см.: sljit_set_label / sljit_set_target) Flags: - (не изменяет flag)

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Форма вызова [`sljit_emit_op_addr`](../code.lm2#L1449):**

```lm2
code\jit\sljit\sljit_emit_op_addr(input_compiler input_op input_dst input_dstw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:3577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3577) · [sljitNativeARM_32.c:4883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4883) · [sljitNativeARM_64.c:3761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3761) · [sljitNativeARM_T2_32.c:4550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4550) · [sljitNativeLOONGARCH_64.c:4046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-4046) · [sljitNativeMIPS_common.c:4560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4560) · [sljitNativePPC_common.c:3432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3432) · [sljitNativeRISCV_common.c:4782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4782) · [sljitNativeS390X.c:4777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4777) · [sljitNativeX86_common.c:5342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5342)

Источник: [sljitLir.h:2463](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2463) · [sljitLir.h:2465](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2465)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2465)


<a id="method-capi_bada82f2c1c0695b"></a>
## `sljit_emit_op_custom`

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

Любая инструкция может быть вставлена в stream команд с помощью sljit_emit_op_custom. Он имеет ту же цель, что и встроенная сборка. parameter size должен соответствовать размеру инструкции целевой архитектуры:

x86: 0 < размер <= 15, argument инструкции может быть выровнен по byte.
Thumb2: если размер == 2, argument инструкции должен быть выровнен по byte 2.
если размер == 4, argument инструкции должен быть выровнен по byte 4.
s390x: размер может быть 2, 4,  или 6, argument инструкции может быть выровнен по byte.
В противном случае: размер должен быть 4, а argument инструкции должен быть выровнен по byte 4.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_op_custom`](../code.lm2#L853):**

```lm2
code\jit\sljit\sljit_emit_op_custom(input_compiler input_instruction input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2337) · [sljitNativeARM_32.c:2774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2774) · [sljitNativeARM_64.c:2031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2031) · [sljitNativeARM_T2_32.c:2340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2340) · [sljitNativeLOONGARCH_64.c:2312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2312) · [sljitNativeMIPS_common.c:2982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2982) · [sljitNativePPC_common.c:2269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2269) · [sljitNativeRISCV_common.c:3041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3041) · [sljitNativeS390X.c:3299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3299) · [sljitNativeX86_common.c:3214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3214)

Источник: [sljitLir.h:2529](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2529) · [sljitLir.h:2540](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2540)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op_custom](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2540)


<a id="method-capi_505ea03dc1f47d16"></a>
## `sljit_emit_op_dst`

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

Копирует обратный адрес в dst. Адрес возврата — это адрес, по которому выполнение продолжается после возврата вызванной function (см.: sljit_emit_return / sljit_emit_return_void). Flags: — (не изменяет flag)

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_op_dst`](../code.lm2#L1433):**

```lm2
code\jit\sljit\sljit_emit_op_dst(input_compiler input_op input_dst input_dstw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2299) · [sljitNativeARM_32.c:2715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2715) · [sljitNativeARM_64.c:1989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1989) · [sljitNativeARM_T2_32.c:2281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2281) · [sljitNativeLOONGARCH_64.c:2268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2268) · [sljitNativeMIPS_common.c:2936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2936) · [sljitNativePPC_common.c:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2228) · [sljitNativeRISCV_common.c:2997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2997) · [sljitNativeS390X.c:3252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3252) · [sljitNativeX86_common.c:3177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3177)

Источник: [sljitLir.h:1532](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1532) · [sljitLir.h:1538](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1538)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op_dst](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1538)


<a id="method-capi_74952049f64c7b61"></a>
## `sljit_emit_op_flags`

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

Выполните операцию, используя условные flag в качестве второго argument. type всегда должен находиться в диапазоне от SLJIT_EQUAL до SLJIT_ORDERED_LESS_EQUAL. Значение, представленное type, равно 1, если условие, представленное type, выполнено, и 0 в противном случае.

Когда op — SLJIT_MOV или SLJIT_MOV32:
Установите для dst значение, представленное type (0 или 1).
flag: - (не изменяет flag) Если op равен SLJIT_AND, SLJIT_AND32, SLJIT_OR, SLJIT_OR32, SLJIT_XOR,  или SLJIT_XOR32. Выполняет двоичную операцию, используя dst в качестве первого argument и значение, представленное type, в качестве второго argument. Результат записывается в dst.
flag: Z (может уничтожить flag)

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_op_flags`](../code.lm2#L1513):**

```lm2
code\jit\sljit\sljit_emit_op_flags(input_compiler input_op input_dst input_dstw input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2983) · [sljitNativeARM_32.c:3692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3692) · [sljitNativeARM_64.c:2662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2662) · [sljitNativeARM_T2_32.c:3235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3235) · [sljitNativeLOONGARCH_64.c:3065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3065) · [sljitNativeMIPS_common.c:3792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3792) · [sljitNativePPC_common.c:2801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2801) · [sljitNativeRISCV_common.c:3753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3753) · [sljitNativeS390X.c:3858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3858) · [sljitNativeX86_common.c:3726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3726)

Источник: [sljitLir.h:1939](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1939) · [sljitLir.h:1951](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1951)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op_flags](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1951)


<a id="method-capi_b018c06c5401ee25"></a>
## `sljit_emit_op_src`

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

Предварительная выборка значения, которое используется только один раз (и может быть впоследствии удалено). Примечание: то же, что и SLJIT_PREFETCH_L1, если целевой CPU не поддерживает эту форму инструкции. Примечание: эта инструкция никогда не дает сбоя, даже если адрес memory недействителен. flag: - (не изменяет flag)

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_op_src`](../code.lm2#L1467):**

```lm2
code\jit\sljit\sljit_emit_op_src(input_compiler input_op input_src input_srcw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2245) · [sljitNativeARM_32.c:2684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2684) · [sljitNativeARM_64.c:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1948) · [sljitNativeARM_T2_32.c:2251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2251) · [sljitNativeLOONGARCH_64.c:2226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2226) · [sljitNativeMIPS_common.c:2903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2903) · [sljitNativePPC_common.c:2199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2199) · [sljitNativeRISCV_common.c:2969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2969) · [sljitNativeS390X.c:3217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3217) · [sljitNativeX86_common.c:3150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3150)

Источник: [sljitLir.h:1518](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1518) · [sljitLir.h:1525](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1525)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op_src](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1525)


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

**Форма вызова [`sljit_emit_return`](../code.lm2#L1475):**

```lm2
code\jit\sljit\sljit_emit_return(input_compiler input_op input_src input_srcw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sljitLir.c:3533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3533)

Источник: [sljitLir.h:967](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L967)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_return](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L967)


<a id="method-capi_37a2c9f6df6f1bf7"></a>
## `sljit_emit_return_to`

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

Восстанавливает сохраненные регистры и освобождает область stack, затем выполнение продолжается с адреса, указанного исходным операндом. Эта операция аналогична sljit_emit_return, но игнорирует обратный адрес. Код, в котором продолжается выполнение, должен использовать тот же context, что и вызывающая function (см. sljit_set_context). Значение слова (pointer) можно передать в регистр SLJIT_RETURN_REG. Эту function можно использовать для перехода к обработчикам исключений.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_return_to`](../code.lm2#L1735):**

```lm2
code\jit\sljit\sljit_emit_return_to(input_compiler input_src input_srcw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-914) · [sljitNativeARM_32.c:1644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-1644) · [sljitNativeARM_64.c:1580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1580) · [sljitNativeARM_T2_32.c:1846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1846) · [sljitNativeLOONGARCH_64.c:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-1105) · [sljitNativeMIPS_common.c:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-1314) · [sljitNativePPC_common.c:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1107) · [sljitNativeRISCV_common.c:1426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1426) · [sljitNativeS390X.c:1891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1891) · [sljitNativeX86_32.c:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-647) · [sljitNativeX86_64.c:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-760)

Источник: [sljitLir.h:970](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L970) · [sljitLir.h:978](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L978)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_return_to](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L978)


<a id="method-capi_f57e898c45e43f9c"></a>
## `sljit_emit_return_void`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_return_void ( struct sljit_compiler * compiler )
```

Вернитесь к вызывающей function. function sljit_emit_return_void не возвращает никакого значения. function sljit_emit_return возвращает одно значение, загруженное из исходного операнда. Операция загрузки может быть между SLJIT_MOV и SLJIT_MOV_P (см. sljit_emit_op1) и SLJIT_MOV_F32/SLJIT_MOV_F64 ( (см. sljit_emit_fop1) в зависимости от return value, указанного sljit_emit_enter/sljit_set_context..

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_return_void`](../code.lm2#L1948):**

```lm2
code\jit\sljit\sljit_emit_return_void(input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-905) · [sljitNativeARM_32.c:1636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-1636) · [sljitNativeARM_64.c:1570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1570) · [sljitNativeARM_T2_32.c:1838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1838) · [sljitNativeLOONGARCH_64.c:1096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-1096) · [sljitNativeMIPS_common.c:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-1301) · [sljitNativePPC_common.c:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1098) · [sljitNativeRISCV_common.c:1417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1417) · [sljitNativeS390X.c:1882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1882) · [sljitNativeX86_32.c:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-634) · [sljitNativeX86_64.c:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-749)

Источник: [sljitLir.h:958](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L958) · [sljitLir.h:965](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L965)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_return_void](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L965)


<a id="method-capi_710286f6686cd228"></a>
## `sljit_emit_select`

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

Выдайте команду условного выбора, которая перемещает src1 в dst_reg, если установлен условный flag, или src2_reg в dst_reg в противном случае. Условный flag должен быть установлен перед выполнением инструкции выбора, если не указан SLJIT_COMPARE_SELECT.

type должен находиться между SLJIT_EQUAL и SLJIT_ORDERED_LESS_EQUAL, если опция SLJIT_COMPARE_SELECT не указана, type должен быть между SLJIT_LESS и SLJIT_SET_SIG_LESS_EQUAL, если указана опция SLJIT_COMPARE_SELECT, type можно комбинировать (или объединять) с SLJIT_32 для перемещения Значения битовых регистров 32 вместо type размером в слово можно объединить (или объединить) с SLJIT_COMPARE_SELECT, который сравнивает src1 и src2_reg перед выполнением выбора. dst_reg и src2_reg должны быть действительными регистрами src1 должен быть допустимым операндом.

Примечание. Если src1 является операндом memory, его значение может быть загружено, даже если условие ложно.

Примечание. Если указан SLJIT_COMPARE_SELECT, bit flag состояния могут не представлять результат обычной операции сравнения, поэтому flag не указываются после операции.

Примечание. Если sljit_has_cpu_feature(SLJIT_HAS_CMOV)  возвращает ненулевое значение:
(a) условное перемещение регистра (dst_reg==src2_reg, src1 — регистр) может быть выполнено с помощью одной инструкции, за исключением RISCV, где необходимы три инструкции.
(b) условный сброс (dst_reg==src2_reg, src1==SLJIT_IMM, src1w==0) может быть выполнен с помощью одной инструкции, за исключением x86, где необходимы две инструкции

flag:
Если SLJIT_COMPARE_SELECT не указан: - (не изменяет flag) Если указан SLJIT_COMPARE_SELECT: - (может уничтожить flag)

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_select`](../code.lm2#L1415):**

```lm2
code\jit\sljit\sljit_emit_select(input_compiler input_type input_dst_reg input_src1 input_src1w input_src2_reg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:3035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3035) · [sljitNativeARM_32.c:3733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3733) · [sljitNativeARM_64.c:2710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2710) · [sljitNativeARM_T2_32.c:3288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3288) · [sljitNativeLOONGARCH_64.c:3154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3154) · [sljitNativeMIPS_common.c:3944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3944) · [sljitNativePPC_common.c:2957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2957) · [sljitNativeRISCV_common.c:3844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3844) · [sljitNativeS390X.c:3929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3929) · [sljitNativeX86_32.c:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1253) · [sljitNativeX86_64.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-1027)

Источник: [sljitLir.h:1961](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1961) · [sljitLir.h:1995](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1995)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_select](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1995)


<a id="method-capi_32703b839d146144"></a>
## `sljit_emit_shift_into`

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

Операнд src3 содержит ненулевое значение. Улучшает сгенерированный код на определенных архитектурах, что обеспечивает небольшое повышение производительности.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_shift_into`](../code.lm2#L1110):**

```lm2
code\jit\sljit\sljit_emit_shift_into(input_compiler input_op input_dst_reg input_src1_reg input_src2_reg input_src3 input_src3w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2101) · [sljitNativeARM_32.c:2587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2587) · [sljitNativeARM_64.c:1831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1831) · [sljitNativeARM_T2_32.c:2146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2146) · [sljitNativeLOONGARCH_64.c:2101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2101) · [sljitNativeMIPS_common.c:2768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2768) · [sljitNativePPC_common.c:2040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2040) · [sljitNativeRISCV_common.c:2816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2816) · [sljitNativeS390X.c:3030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3030) · [sljitNativeX86_common.c:2840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-2840)

Источник: [sljitLir.h:1459](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1459) · [sljitLir.h:1464](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1464)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_shift_into](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1464)


<a id="method-capi_24434f760eb220a0"></a>
## `sljit_emit_simd_extend`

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

Расширяет элементы и сохраняет их в векторном регистре. Операция расширения увеличивает размер элементов (например, с bit 16 до bit 64). Для integer значений расширение может быть подписанным или unsigned.

Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

type должен быть комбинацией опций SLJIT_SIMD_* и SLJIT_SIMD_EXTEND_*, за исключением SLJIT_SIMD_STORE. vreg — векторный регистр назначения операции src, который должен быть операндом memory или векторным регистром.
В последнем случае исходные элементы сохраняются в нижней половине регистра.

flag: - (не изменяет flag)

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_simd_extend`](../code.lm2#L1342):**

```lm2
code\jit\sljit\sljit_emit_simd_extend(input_compiler input_type input_vreg input_src input_srcw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitLir.c:3843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3843) · [sljitNativeARM_32.c:4543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4543) · [sljitNativeARM_64.c:3321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3321) · [sljitNativeARM_T2_32.c:4220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4220) · [sljitNativeLOONGARCH_64.c:3645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3645) · [sljitNativeRISCV_common.c:4569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4569) · [sljitNativeS390X.c:4433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4433) · [sljitNativeX86_common.c:4785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-4785)

Источник: [sljitLir.h:2295](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2295) · [sljitLir.h:2313](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2313)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_simd_extend](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2313)


<a id="method-capi_f4e79027b1601892"></a>
## `sljit_emit_simd_lane_mov`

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

Перемещает данные между дорожкой векторного регистра и регистром или memory. Если argument srcdst является регистром, он должен быть регистром с плавающей запятой, если указан SLJIT_SIMD_FLOAT, или регистром общего назначения в противном случае.

Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

type должен представлять собой комбинацию опций SLJIT_SIMD_*. Дополнительные опции:
SLJIT_32 — когда SLJIT_SIMD_FLOAT не установлен SLJIT_SIMD_LANE_SIGNED — когда SLJIT_SIMD_STORE установлен и SLJIT_SIMD_FLOAT не установлен SLJIT_SIMD_LANE_ZERO — когда указан SLJIT_SIMD_LOAD vreg — векторный регистр источника или назначения операции lane_index — index полосы. srcdst — операнд назначения для загрузки и операнд источника для магазинов.

Примечание:
Размер элемента должен быть меньше размера регистра.

flag: - (не изменяет flag)

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_simd_lane_mov`](../code.lm2#L1225):**

```lm2
code\jit\sljit\sljit_emit_simd_lane_mov(input_compiler input_type input_vreg input_lane_index input_srcdst input_srcdstw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitLir.c:3812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3812) · [sljitNativeARM_32.c:4377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4377) · [sljitNativeARM_64.c:3199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3199) · [sljitNativeARM_T2_32.c:4054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4054) · [sljitNativeLOONGARCH_64.c:3471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3471) · [sljitNativeRISCV_common.c:4436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4436) · [sljitNativeS390X.c:4270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4270) · [sljitNativeX86_common.c:4212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-4212)

Источник: [sljitLir.h:2234](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2234) · [sljitLir.h:2261](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2261)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_simd_lane_mov](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2261)


<a id="method-capi_35d416cd69e0bd0f"></a>
## `sljit_emit_simd_lane_replicate`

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

Реплицирует скалярное значение из дорожки во все дорожки векторного регистра.

Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

type должен представлять собой комбинацию опций SLJIT_SIMD_*, кроме SLJIT_SIMD_STORE.
vreg — векторный регистр назначения операции. src — векторный регистр, дорожка которого реплицируется. src_lane_index — index дорожки регистра src.

flag: - (не изменяет flag)

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_simd_lane_replicate`](../code.lm2#L1148):**

```lm2
code\jit\sljit\sljit_emit_simd_lane_replicate(input_compiler input_type input_vreg input_src input_src_lane_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitLir.c:3828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3828) · [sljitNativeARM_32.c:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4494) · [sljitNativeARM_64.c:3289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3289) · [sljitNativeARM_T2_32.c:4171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4171) · [sljitNativeLOONGARCH_64.c:3612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3612) · [sljitNativeRISCV_common.c:4542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4542) · [sljitNativeS390X.c:4410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4410) · [sljitNativeX86_common.c:4547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-4547)

Источник: [sljitLir.h:2265](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2265) · [sljitLir.h:2280](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2280)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_simd_lane_replicate](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2280)


<a id="method-capi_fe406532e63186fd"></a>
## `sljit_emit_simd_mov`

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

Перемещает данные между векторным регистром и memory.

Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

type должен быть комбинацией опций SLJIT_SIMD_* и SLJIT_SIMD_MEM_*. vreg — векторный регистр источника или назначения операции. srcdst должен быть операндом memory или векторным регистром.

Примечание:
alignment и размер элемента должны быть меньше или равны размеру векторного регистра.

flag: - (не изменяет flag)

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_simd_mov`](../code.lm2#L1370):**

```lm2
code\jit\sljit\sljit_emit_simd_mov(input_compiler input_type input_vreg input_srcdst input_srcdstw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitLir.c:3782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3782) · [sljitNativeARM_32.c:4124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4124) · [sljitNativeARM_64.c:2987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2987) · [sljitNativeARM_T2_32.c:3801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3801) · [sljitNativeLOONGARCH_64.c:3365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3365) · [sljitNativeRISCV_common.c:4309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4309) · [sljitNativeS390X.c:4144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4144) · [sljitNativeX86_common.c:3902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3902)

Источник: [sljitLir.h:2183](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2183) · [sljitLir.h:2201](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2201)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_simd_mov](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2201)


<a id="method-capi_44249766b2c6bf1a"></a>
## `sljit_emit_simd_op2`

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

Выполняйте операции SIMD с использованием векторных регистров.

Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

type должен быть комбинацией опций SLJIT_SIMD_*, SLJIT_SIMD_MEM_*
 и SLJIT_SIMD_OP2_*, за исключением SLJIT_SIMD_LOAD и SLJIT_SIMD_STORE
dst_vreg  — регистр назначения операции. src1_vreg — первый исходный регистр операции. src2 — второй исходный операнд операции.

flag: - (не изменяет flag)

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_simd_op2`](../code.lm2#L1204):**

```lm2
code\jit\sljit\sljit_emit_simd_op2(input_compiler input_type input_dst_vreg input_src1_vreg input_src2 input_src2w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitLir.c:3873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3873) · [sljitNativeARM_32.c:4685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4685) · [sljitNativeARM_64.c:3463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3463) · [sljitNativeARM_T2_32.c:4362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4362) · [sljitNativeLOONGARCH_64.c:3759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3759) · [sljitNativeRISCV_common.c:4666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4666) · [sljitNativeS390X.c:4547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4547) · [sljitNativeX86_common.c:4974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-4974)

Источник: [sljitLir.h:2346](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2346) · [sljitLir.h:2361](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2361)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_simd_op2](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2361)


<a id="method-capi_62fad6277fa678c6"></a>
## `sljit_emit_simd_replicate`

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

Реплицирует скалярное значение на все дорожки векторного регистра.

Если операция не поддерживается, возвращается SLJIT_ERR_UNSUPPORTED. При передаче SLJIT_SIMD_TEST машинные инструкции не генерируются.

type должен быть комбинацией параметров SLJIT_SIMD_*, кроме SLJIT_SIMD_STORE.
vreg — целевой векторный регистр операции.
src — значение для многократного повторения.

Примечание:
Сочетание src == SLJIT_IMM и srcw == 0 можно использовать для обнуления регистра даже при установленном SLJIT_SIMD_FLOAT.

flag: - (не изменяются).

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_simd_replicate`](../code.lm2#L1352):**

```lm2
code\jit\sljit\sljit_emit_simd_replicate(input_compiler input_type input_vreg input_src input_srcw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitLir.c:3797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3797) · [sljitNativeARM_32.c:4277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4277) · [sljitNativeARM_64.c:3135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3135) · [sljitNativeARM_T2_32.c:3954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3954) · [sljitNativeLOONGARCH_64.c:3413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3413) · [sljitNativeRISCV_common.c:4378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4378) · [sljitNativeS390X.c:4188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4188) · [sljitNativeX86_common.c:3961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3961)

Источник: [sljitLir.h:2205](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2205) · [sljitLir.h:2223](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2223)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_simd_replicate](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2223)


<a id="method-capi_df1a6fd74c14c05f"></a>
## `sljit_emit_simd_sign`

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

Извлеките старший bit (обычно знаковый bit) из каждого элемента вектора.

Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

type должен представлять собой комбинацию опций SLJIT_SIMD_* и SLJIT_32, за исключением SLJIT_SIMD_LOAD. vreg — это исходный векторный регистр операции. dst — операнд назначения.

flag: - (не изменяет flag)

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_emit_simd_sign`](../code.lm2#L1323):**

```lm2
code\jit\sljit\sljit_emit_simd_sign(input_compiler input_type input_vreg input_dst input_dstw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitLir.c:3858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3858) · [sljitNativeARM_32.c:4608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4608) · [sljitNativeARM_64.c:3386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3386) · [sljitNativeARM_T2_32.c:4285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4285) · [sljitNativeLOONGARCH_64.c:3712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3712) · [sljitNativeRISCV_common.c:4635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4635) · [sljitNativeS390X.c:4493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4493) · [sljitNativeX86_common.c:4860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-4860)

Источник: [sljitLir.h:2317](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2317) · [sljitLir.h:2331](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2331)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_simd_sign](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2331)


<a id="method-capi_9501204662de9933"></a>
## `sljit_free_code`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `code` | `@` | Блок созданного исполняемого кода для освобождения. † |
| `exec_allocator_data` | `@` | Пользовательский контекст, передаваемый выделителю исполняемой памяти. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_free_code ( void * code , void * exec_allocator_data )
```

Бесплатный исполняемый код.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_free_code`](../code.lm2#L1934):**

```lm2
code\jit\sljit\sljit_free_code(input_code input_exec_allocator_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sljitLir.c:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-624)

Источник: [sljitLir.h:733](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L733) · [sljitLir.h:735](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L735)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_free_code](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L735)


<a id="method-capi_7dfaf473734e3b73"></a>
## `sljit_free_compiler`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_free_compiler ( struct sljit_compiler * compiler )
```

Освобождает все, кроме скомпилированного машинного кода.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_free_compiler`](../code.lm2#L1958):**

```lm2
code\jit\sljit\sljit_free_compiler(input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sljitLir.c:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-591)

Источник: [sljitLir.h:672](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L672) · [sljitLir.h:673](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L673)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_free_compiler](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L673)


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

**Форма вызова [`sljit_free_stack`](../code.lm2#L1792):**

```lm2
code\jit\sljit\sljit_free_stack(input_stack input_allocator_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitUtils.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-220) · [sljitUtils.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-245) · [sljitUtils.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-255)

Источник: [sljitLir.h:2717](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2717)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_free_stack](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2717)


<a id="method-capi_56bef411404977c5"></a>
## `sljit_free_unused_memory_exec`

### Аргументы

Без аргументов.

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_free_unused_memory_exec ( void )
```

Свободная неиспользуемая исполняемая memory. allocator сохраняет некоторую свободную memory, чтобы уменьшить количество выделений memory для исполняемых файлов OS. Это повышает производительность, поскольку такие вызовы являются дорогостоящими. Однако иногда желательно освободить все неиспользуемые области memory, например. до завершения работы приложения.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_free_unused_memory_exec`](../code.lm2#L1899):**

```lm2
code\jit\sljit\sljit_free_unused_memory_exec()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C — варианты исходников:** [sljitExecAllocatorCore.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2Fallocator_src%2FsljitExecAllocatorCore.c&lang=ru#line-297) · [sljitWXExecAllocatorPosix.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2Fallocator_src%2FsljitWXExecAllocatorPosix.c&lang=ru#line-141) · [sljitWXExecAllocatorWindows.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2Fallocator_src%2FsljitWXExecAllocatorWindows.c&lang=ru#line-99)

Источник: [sljitLir.h:2776](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2776) · [sljitLir.h:2781](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2781)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_free_unused_memory_exec](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2781)


<a id="method-capi_19caaac27d8c7c51"></a>
## `sljit_generate_code`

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

Создайте исполняемый код из stream инструкций. Это последний шаг генерации кода, и после этого вызова больше никаких инструкций выдаваться не может.

опции — это комбинация bit SLJIT_GENERATE_CODE_*. exec_allocator_data передается function SLJIT_MALLOC_EXEC и SLJIT_MALLOC_FREE.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void *`.

**Форма вызова [`sljit_generate_code`](../code.lm2#L924):**

```lm2
code\jit\sljit\sljit_generate_code(input_compiler input_options input_exec_allocator_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-440) · [sljitNativeARM_32.c:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-865) · [sljitNativeARM_64.c:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-519) · [sljitNativeARM_T2_32.c:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-611) · [sljitNativeLOONGARCH_64.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-687) · [sljitNativeMIPS_common.c:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-733) · [sljitNativePPC_common.c:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-609) · [sljitNativeRISCV_common.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-911) · [sljitNativeS390X.c:1406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1406) · [sljitNativeX86_common.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-919)

Источник: [sljitLir.h:724](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L724) · [sljitLir.h:731](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L731)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_generate_code](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L731)


<a id="method-capi_b9a63a4225f0c477"></a>
## `sljit_get_compiler_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |

**Тип результата LMX:** `sljit_s32`.

```c
static SLJIT_INLINE sljit_s32 sljit_get_compiler_error ( struct sljit_compiler * compiler )
```

Возвращает текущий error code. Если возникает ошибка, будущие вызовы, использующие тот же argument compiler, возвращаются раньше с тем же error code. Таким образом, нет необходимости проверять ошибку после каждого вызова, достаточно сделать это после компиляции кода. Удаление этих проверок повышает производительность процесса компиляции.

**Нативный результат:** `SLJIT_INLINE sljit_s32`.

**Форма вызова [`sljit_get_compiler_error`](../code.lm2#L2033):**

```lm2
code\jit\sljit\sljit_get_compiler_error(input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sljitLir.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-680)

Источник: [sljitLir.h:675](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L675) · [sljitLir.h:680](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L680)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_compiler_error](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L680)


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

**Форма вызова [`sljit_get_const_addr`](../code.lm2#L2076):**

```lm2
code\jit\sljit\sljit_get_const_addr(input_const_)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sljitLir.h:2488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2488)

Источник: [sljitLir.h:2488](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2488)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_const_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2488)


<a id="method-capi_37f7766a0f632dd7"></a>
## `sljit_get_executable_offset`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |

**Тип результата LMX:** `sljit_sw`.

```c
static SLJIT_INLINE sljit_sw sljit_get_executable_offset ( struct sljit_compiler * compiler )
```

Когда используется защищенный allocator исполняемых файлов, код JIT сопоставляется дважды. Первое сопоставление имеет разрешения на чтение/запись, а второе сопоставление имеет разрешения на чтение/исполнение. Эта function возвращает относительное offset исполняемого сопоставления, используя записываемое сопоставление в качестве основы после успешной генерации машинного кода. Возвращаемое значение всегда равно 0 для обычного allocator исполняемых файлов, поскольку он использует только одно сопоставление с разрешениями на чтение/запись/исполнение. Для динамических модификаций кода требуется это значение.

Перед успешной генерацией кода эта function возвращает 0.

**Нативный результат:** `SLJIT_INLINE sljit_sw`.

**Форма вызова [`sljit_get_executable_offset`](../code.lm2#L2046):**

```lm2
code\jit\sljit\sljit_get_executable_offset(input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sljitLir.h:746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-746)

Источник: [sljitLir.h:737](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L737) · [sljitLir.h:746](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L746)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_executable_offset](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L746)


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

**Форма вызова [`sljit_get_first_const`](../code.lm2#L2000):**

```lm2
code\jit\sljit\sljit_get_first_const(input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sljitLir.h:2579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2579)

Источник: [sljitLir.h:2579](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2579)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_first_const](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2579)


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

**Форма вызова [`sljit_get_first_jump`](../code.lm2#L2009):**

```lm2
code\jit\sljit\sljit_get_first_jump(input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sljitLir.h:2578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2578)

Источник: [sljitLir.h:2578](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2578)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_first_jump](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2578)


<a id="method-capi_d095412b00b097f6"></a>
## `sljit_get_first_label`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |

**Тип результата LMX:** `@struct_sljit_label`.

```c
static SLJIT_INLINE struct sljit_label * sljit_get_first_label ( struct sljit_compiler * compiler )
```

function перечисления меток/переходов/констант. Элементы в каждой группе нумеруются в порядке создания. Сериализация/десериализация сохраняет этот порядок для каждой группы. Например, пятая метка после десериализации относится к тому же местоположению машинного кода, что и пятая метка до сериализации.

**Нативный результат:** `SLJIT_INLINE struct sljit_label *`.

**Форма вызова [`sljit_get_first_label`](../code.lm2#L2021):**

```lm2
code\jit\sljit\sljit_get_first_label(input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sljitLir.h:2577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2577)

Источник: [sljitLir.h:2572](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2572) · [sljitLir.h:2577](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2577)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_first_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2577)


<a id="method-capi_406080f344b99a1e"></a>
## `sljit_get_generated_code_size`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |

**Тип результата LMX:** `sljit_uw`.

```c
static SLJIT_INLINE sljit_uw sljit_get_generated_code_size ( struct sljit_compiler * compiler )
```

С помощью этой function можно получить информацию о потреблении исполняемой memory сгенерированного кода. Возвращаемое значение можно использовать в статистических целях.

Перед успешной генерацией кода эта function возвращает 0.

**Нативный результат:** `SLJIT_INLINE sljit_uw`.

**Форма вызова [`sljit_get_generated_code_size`](../code.lm2#L2057):**

```lm2
code\jit\sljit\sljit_get_generated_code_size(input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sljitLir.h:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-752)

Источник: [sljitLir.h:748](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L748) · [sljitLir.h:752](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L752)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_generated_code_size](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L752)


<a id="method-capi_aee8914cb283a0d3"></a>
## `sljit_get_jump_addr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Сгенерированный переход или вызов, для которого задаётся цель. † |

**Тип результата LMX:** `sljit_uw`.

```c
static SLJIT_INLINE sljit_uw sljit_get_jump_addr ( struct sljit_jump * jump )
```

Возвращает address инструкций перехода и константы после вызова sljit_generate_code и до освобождения compiler с помощью sljit_free_compiler. Рекомендуется сохранить эти address в другом месте до вызова sljit_free_compiler.

**Нативный результат:** `SLJIT_INLINE sljit_uw`.

**Форма вызова [`sljit_get_jump_addr`](../code.lm2#L2129):**

```lm2
code\jit\sljit\sljit_get_jump_addr(input_jump)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sljitLir.h:2487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2487)

Источник: [sljitLir.h:2483](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2483) · [sljitLir.h:2487](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2487)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_jump_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2487)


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

**Форма вызова [`sljit_get_label_abs_addr`](../code.lm2#L2165):**

```lm2
code\jit\sljit\sljit_get_label_abs_addr(input_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке — варианты исходников:** [sljitLir.h:2478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2478) · [sljitLir.h:2480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2480)

Источник: [sljitLir.h:2478](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2478)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_label_abs_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2478)


<a id="method-capi_1d168eeab7ab7dd9"></a>
## `sljit_get_label_addr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `label` | `@struct_sljit_label` | Метка позиции в сгенерированном потоке инструкций. † |

**Тип результата LMX:** `sljit_uw`.

```c
static SLJIT_INLINE sljit_uw sljit_get_label_addr ( struct sljit_label * label )
```

Возвращает address метки после вызова sljit_generate_code и до освобождения compiler с помощью sljit_free_compiler. Рекомендуется сохранить эти address в другом месте до вызова sljit_free_compiler.

Адрес, возвращаемый sljit_get_label_addr, подходит для цели перехода/вызова, а адрес, возвращаемый sljit_get_label_abs_addr, подходит для чтения memory.

**Нативный результат:** `SLJIT_INLINE sljit_uw`.

**Форма вызова [`sljit_get_label_addr`](../code.lm2#L2172):**

```lm2
code\jit\sljit\sljit_get_label_addr(input_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sljitLir.h:2476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2476)

Источник: [sljitLir.h:2468](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2468) · [sljitLir.h:2476](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2476)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_label_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2476)


<a id="method-capi_3e1db3cf0361fb88"></a>
## `sljit_get_label_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `label` | `@struct_sljit_label` | Метка позиции в сгенерированном потоке инструкций. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_uw`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_uw sljit_get_label_index ( struct sljit_label * label )
```

Каждой метке присваивается номер, начинающийся с 0, который представляет index ее создания. Первая метка, созданная compiler, имеет index 0, вторая — index 1, третья — index 2 и так далее. Возвращаемое значение не указано после вызова sljit_generate_code().

Рекомендуется использовать эту function для получения index создания метки, поскольку sljit_emit_label() может вернуть последнюю метку, если с момента последнего вызова sljit_emit_label() код не был сгенерирован.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_uw`.

**Форма вызова [`sljit_get_label_index`](../code.lm2#L2156):**

```lm2
code\jit\sljit\sljit_get_label_index(input_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sljitSerialize.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-30)

Источник: [sljitLir.h:2585](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2585) · [sljitLir.h:2594](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2594)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_label_index](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2594)


<a id="method-capi_a59a49327611f990"></a>
## `sljit_get_local_base`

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

Копирует базовый адрес SLJIT_SP + offset в dst. offset может представлять начальный адрес значения в локальных данных (stack). offset не ограничено пределами локальных данных и может иметь любое значение. Например, если в stack хранится array byte со offset 0x40, а R0 содержит offset элемента array плюс 0x120, этот элемент можно изменить двумя инструкциями SLJIT:

sljit_get_local_base(compiler, SLJIT_R1, 0, 0x40 - 0x120); sljit_emit_op1(compiler, SLJIT_MOV_U8, SLJIT_MEM2(SLJIT_R1, SLJIT_R0), 0, SLJIT_IMM, 0x5);

flag: - (может уничтожить flag)

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_get_local_base`](../code.lm2#L1754):**

```lm2
code\jit\sljit\sljit_get_local_base(input_compiler input_dst input_dstw input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitLir.c:3893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3893) · [sljitNativeARM_64.c:3669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3669) · [sljitNativeX86_common.c:5225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5225)

Источник: [sljitLir.h:2427](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2427) · [sljitLir.h:2438](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2438)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_local_base](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2438)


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

**Форма вызова [`sljit_get_next_const`](../code.lm2#L2067):**

```lm2
code\jit\sljit\sljit_get_next_const(input_const_)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sljitLir.h:2583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2583)

Источник: [sljitLir.h:2583](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2583)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_next_const](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2583)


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

**Форма вызова [`sljit_get_next_jump`](../code.lm2#L2086):**

```lm2
code\jit\sljit\sljit_get_next_jump(input_jump)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sljitLir.h:2582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2582)

Источник: [sljitLir.h:2582](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2582)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_next_jump](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2582)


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

**Форма вызова [`sljit_get_next_label`](../code.lm2#L2144):**

```lm2
code\jit\sljit\sljit_get_next_label(input_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sljitLir.h:2581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2581)

Источник: [sljitLir.h:2581](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2581)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_next_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2581)


<a id="method-capi_33ffb3378d7e33f7"></a>
## `sljit_get_platform_name`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@SLJIT_API_FUNC_ATTRIBUTE_const_char`.

```c
SLJIT_API_FUNC_ATTRIBUTE const char * sljit_get_platform_name ( void )
```

Получите удобочитаемое имя платформы. Может быть полезно на таких платформах, как ARM, где function ARM и Thumb2 могут быть смешаны, и полезно знать type генератора кода.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE const char *`.

**Форма вызова [`sljit_get_platform_name`](../code.lm2#L1909):**

```lm2
code\jit\sljit\sljit_get_platform_name()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-33) · [sljitNativeARM_32.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-33) · [sljitNativeARM_64.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-33) · [sljitNativeARM_T2_32.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-27) · [sljitNativeLOONGARCH_64.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-27) · [sljitNativeMIPS_common.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-38) · [sljitNativePPC_common.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-27) · [sljitNativeRISCV_common.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-157) · [sljitNativeS390X.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-36) · [sljitNativeX86_common.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-27)

Источник: [sljitLir.h:2668](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2668) · [sljitLir.h:2671](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2671)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_platform_name](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2671)


<a id="method-capi_c1043f8d4f46cc27"></a>
## `sljit_get_register_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `type` | `sljit_s32` | Класс регистра: общего назначения, с плавающей точкой либо поддерживаемой ширины SIMD. † |
| `reg` | `sljit_s32` | Абстрактный идентификатор регистра SLJIT для преобразования в номер машинного регистра. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_get_register_index ( sljit_s32 type , sljit_s32 reg )
```

Следующая function является вспомогательной для sljit_emit_op_custom. Он возвращает реальный index регистра машины ( >=0 ) всех регистров.

Если type SLJIT_GP_REGISTER:
reg должен быть регистром SLJIT_R(i), SLJIT_S(i) или SLJIT_SP.

Если type SLJIT_FLOAT_REGISTER:
reg должен быть регистром SLJIT_FR(i) или SLJIT_FS(i)

Если type SLJIT_SIMD_REG_64 / 128 / 256 / 512 :
reg, это должен быть регистр SLJIT_FR(i) или SLJIT_FS(i).

Примечание. Он возвращает -1 для неизвестных регистров, таких как виртуальные регистры на x86-32 или неподдерживаемые регистры SIMD.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_get_register_index`](../code.lm2#L2225):**

```lm2
code\jit\sljit\sljit_get_register_index(input_type input_reg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2327) · [sljitNativeARM_32.c:2758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2758) · [sljitNativeARM_64.c:2018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2018) · [sljitNativeARM_T2_32.c:2324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2324) · [sljitNativeLOONGARCH_64.c:2299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2299) · [sljitNativeMIPS_common.c:2969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2969) · [sljitNativePPC_common.c:2256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2256) · [sljitNativeRISCV_common.c:3028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3028) · [sljitNativeS390X.c:3286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3286) · [sljitNativeX86_common.c:3196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3196)

Источник: [sljitLir.h:2512](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2512) · [sljitLir.h:2527](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2527)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_register_index](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2527)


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

**Форма вызова [`sljit_has_cpu_feature`](../code.lm2#L2212):**

```lm2
code\jit\sljit\sljit_has_cpu_feature(input_feature_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-574) · [sljitNativeARM_32.c:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-1164) · [sljitNativeARM_64.c:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-638) · [sljitNativeARM_T2_32.c:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-733) · [sljitNativeLOONGARCH_64.c:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-826) · [sljitNativeMIPS_common.c:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-880) · [sljitNativePPC_common.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-772) · [sljitNativeRISCV_common.c:1079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1079) · [sljitNativeS390X.c:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1650) · [sljitNativeX86_common.c:1032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-1032)

Источник: [sljitLir.h:816](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L816)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_has_cpu_feature](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L816)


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

**Форма вызова [`sljit_jump_get_label`](../code.lm2#L2117):**

```lm2
code\jit\sljit\sljit_jump_get_label(input_jump)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sljitLir.h:2601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2601)

Источник: [sljitLir.h:2601](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2601)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_jump_get_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2601)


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

**Форма вызова [`sljit_jump_get_target`](../code.lm2#L2134):**

```lm2
code\jit\sljit\sljit_jump_get_target(input_jump)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация в заголовке:** [sljitLir.h:2603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2603)

Источник: [sljitLir.h:2603](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2603)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_jump_get_target](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2603)


<a id="method-capi_2fd3eb74e4e623bc"></a>
## `sljit_jump_has_label`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Сгенерированный переход или вызов, для которого задаётся цель. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_jump_has_label ( struct sljit_jump * jump )
```

function sljit_jump_has_label() и sljit_jump_has_target() возвращают ненулевое значение, если для перехода установлена метка или цель соответственно. Оба могут вернуться с нулевым значением. Две другие function возвращают значение, присвоенное переходу.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_jump_has_label`](../code.lm2#L2098):**

```lm2
code\jit\sljit\sljit_jump_has_label(input_jump)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sljitSerialize.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-35)

Источник: [sljitLir.h:2596](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2596) · [sljitLir.h:2600](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2600)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_jump_has_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2600)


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

**Форма вызова [`sljit_jump_has_target`](../code.lm2#L2103):**

```lm2
code\jit\sljit\sljit_jump_has_target(input_jump)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sljitSerialize.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-40)

Источник: [sljitLir.h:2602](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2602)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_jump_has_target](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2602)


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

**Форма вызова [`sljit_jump_is_mov_addr`](../code.lm2#L2108):**

```lm2
code\jit\sljit\sljit_jump_is_mov_addr(input_jump)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sljitSerialize.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-45)

Источник: [sljitLir.h:2604](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2604)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_jump_is_mov_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2604)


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

**Форма вызова [`sljit_read_only_buffer_end_writing`](../code.lm2#L1872):**

```lm2
code\jit\sljit\sljit_read_only_buffer_end_writing(input_addr input_size input_executable_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sljitLir.c:3918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3918)

Источник: [sljitLir.h:2499](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2499)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_read_only_buffer_end_writing](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2499)


<a id="method-capi_ce2eda03dea317c4"></a>
## `sljit_read_only_buffer_start_writing`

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

Одновременно доступен для записи только один buffer, поэтому sljit_read_only_buffer_end_writing() необходимо вызвать перед повторным вызовом sljit_read_only_buffer_start_writing().

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void *`.

**Форма вызова [`sljit_read_only_buffer_start_writing`](../code.lm2#L1887):**

```lm2
code\jit\sljit\sljit_read_only_buffer_start_writing(input_addr input_size input_executable_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sljitLir.c:3909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3909)

Источник: [sljitLir.h:2496](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2496) · [sljitLir.h:2498](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2498)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_read_only_buffer_start_writing](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2498)


<a id="method-capi_e2201e439a5d8198"></a>
## `sljit_serialize_compiler`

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

Сериализуйте внутреннюю structure compiler в buffer. Если сериализация прошла успешно, возвращаемое значение представляет собой вновь выделенный buffer, который выделяется memory allocator, назначенным compiler. В противном случае возвращаемое значение — NULL. В отличие от sljit_generate_code(), сериализация не изменяет внутреннее состояние compiler, поэтому генерацию кода можно продолжить.

параметры должны быть комбинацией bit параметра SLJIT_SERIALIZE_*. Размер — это выходной argument, который устанавливается в байтовый размер buffer результата, если операция прошла успешно.

Примечания:
- Эта function полезна для предварительной компиляции (AOT).
- Возвращенный buffer должен быть позже освобожден вызывающей стороной.
Для этой цели подходит макрос SLJIT_FREE():
SLJIT_FREE(returned_buffer, sljit_get_allocator_data(compiler))
- memory, выделенная sljit_alloc_memory(), не сериализуется.
- type возвращаемого buffer — sljit_uw*, чтобы подчеркнуть, что buffer выровнен по словам. Однако выходной argument 'size' содержит размер в byte, поэтому это значение всегда делится на sizeof(sljit_uw).

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_uw *`.

**Форма вызова [`sljit_serialize_compiler`](../code.lm2#L941):**

```lm2
code\jit\sljit\sljit_serialize_compiler(input_compiler input_options input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sljitSerialize.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-129)

Источник: [sljitLir.h:2612](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2612) · [sljitLir.h:2634](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2634)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_serialize_compiler](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2634)


<a id="method-capi_7c032810fffdca05"></a>
## `sljit_set_compiler_memory_error`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_compiler_memory_error ( struct sljit_compiler * compiler )
```

Устанавливает error code compiler SLJIT_ERR_ALLOC_FAILED, за исключением случаев, когда ошибка была обнаружена ранее. После установки error code compiler ведет себя так, как если бы ошибка выделения произошла во время вызова function SLJIT. Это может значительно упростить проверку ошибок, поскольку достаточно проверить состояние compiler после компиляции кода.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_set_compiler_memory_error`](../code.lm2#L1966):**

```lm2
code\jit\sljit\sljit_set_compiler_memory_error(input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sljitLir.c:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-618)

Источник: [sljitLir.h:682](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L682) · [sljitLir.h:688](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L688)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_set_compiler_memory_error](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L688)


<a id="method-capi_2cd05aab0b797262"></a>
## `sljit_set_const`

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

Для кода операции должно быть установлено то же значение, которое было передано в sljit_emit_const.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_set_const`](../code.lm2#L1827):**

```lm2
code\jit\sljit\sljit_set_const(input_addr input_op input_new_constant input_executable_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:3639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3639) · [sljitNativeARM_32.c:4933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4933) · [sljitNativeARM_64.c:3820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3820) · [sljitNativeARM_T2_32.c:4601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4601) · [sljitNativeLOONGARCH_64.c:4085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-4085) · [sljitNativeMIPS_common.c:4602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4602) · [sljitNativePPC_common.c:3474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3474) · [sljitNativeRISCV_common.c:4824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4824) · [sljitNativeS390X.c:4729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4729) · [sljitNativeX86_common.c:5418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5418)

Источник: [sljitLir.h:2493](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2493) · [sljitLir.h:2494](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2494)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_set_const](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2494)


<a id="method-capi_0e16c90d30ed64b3"></a>
## `sljit_set_context`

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

compiler SLJIT имеет текущий context (который содержит размер локального стекового пространства, количество используемых регистров и т. д.), который инициализируется sljit_emit_enter. Некоторым function (например, sljit_emit_return) требуется этот context, чтобы иметь возможность генерировать соответствующий код. Однако некоторые фрагменты кода (скомпилированные отдельно) могут не иметь нормальной точки входа, поэтому их context неизвестен compiler.

sljit_set_context и sljit_emit_enter имеют одинаковые argument, но sljit_set_context не генерирует никакого машинного кода.

Примечание. Каждый вызов sljit_emit_enter и sljit_set_context перезаписывает предыдущий context.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова [`sljit_set_context`](../code.lm2#L1183):**

```lm2
code\jit\sljit\sljit_set_context(input_compiler input_options input_arg_types input_scratches input_saveds input_local_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-835) · [sljitNativeARM_32.c:1464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-1464) · [sljitNativeARM_64.c:1456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1456) · [sljitNativeARM_T2_32.c:1646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1646) · [sljitNativeLOONGARCH_64.c:1021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-1021) · [sljitNativeMIPS_common.c:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-1189) · [sljitNativePPC_common.c:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1012) · [sljitNativeRISCV_common.c:1310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1310) · [sljitNativeS390X.c:1794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1794) · [sljitNativeX86_32.c:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-540) · [sljitNativeX86_64.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-641)

Источник: [sljitLir.h:941](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L941) · [sljitLir.h:954](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L954)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_set_context](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L954)


<a id="method-capi_bfc39a8d1d233241"></a>
## `sljit_set_current_flags`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | Контекст генерации JIT-кода для построения потока инструкций. † |
| `current_flags` | `sljit_s32` | Описание текущих флагов условий после пользовательских либо отдельно отслеживаемых инструкций. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_current_flags ( struct sljit_compiler * compiler , sljit_s32 current_flags )
```

Определите доступные на данный момент flag состояния CPU. Обычно он используется после операций sljit_emit_label или sljit_emit_op_custom, чтобы определить, какие flag состояния CPU доступны.

current_flags должен быть допустимой комбинацией констант SLJIT_SET_* и SLJIT_CURRENT_FLAGS_*.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_set_current_flags`](../code.lm2#L867):**

```lm2
code\jit\sljit\sljit_set_current_flags(input_compiler input_current_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sljitLir.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-650)

Источник: [sljitLir.h:2558](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2558) · [sljitLir.h:2565](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2565)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_set_current_flags](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2565)


<a id="method-capi_97843b57a7cf1127"></a>
## `sljit_set_function_context`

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

Заполните argument context, используя адрес и function. Если func_ptr равен NULL, он не будет установлен в адрес context. Если addr равен NULL, адрес function также берется из pointer function.

сдвиг > 0

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_set_function_context`](../code.lm2#L794):**

```lm2
code\jit\sljit\sljit_set_function_context(input_func_ptr input_context input_addr input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sljitNativePPC_common.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-295)

Источник: [sljitNativePPC_common.c:270](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitNativePPC_common.c#L270) · [sljitLir.h:2768](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2768) · [sljitLir.h:2771](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2771)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_set_function_context](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2771)


<a id="method-capi_47e5e6375a190554"></a>
## `sljit_set_jump_addr`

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

Для выполнения динамических модификаций кода требуются только адрес и исполняемое offset. См. function sljit_get_executable_offset.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_set_jump_addr`](../code.lm2#L1859):**

```lm2
code\jit\sljit\sljit_set_jump_addr(input_addr input_new_target input_executable_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:3614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3614) · [sljitNativeARM_32.c:4928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4928) · [sljitNativeARM_64.c:3800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3800) · [sljitNativeARM_T2_32.c:4589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4589) · [sljitNativeLOONGARCH_64.c:3970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3970) · [sljitNativeMIPS_32.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=ru#line-184) · [sljitNativeMIPS_64.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=ru#line-199) · [sljitNativePPC_32.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_32.c&lang=ru#line-473) · [sljitNativePPC_64.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_64.c&lang=ru#line-706) · [sljitNativeRISCV_32.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_32.c&lang=ru#line-135) · [sljitNativeRISCV_64.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_64.c&lang=ru#line-263) · [sljitNativeS390X.c:4717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4717) · [sljitNativeX86_common.c:5405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5405)

Источник: [sljitLir.h:2490](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2490) · [sljitLir.h:2492](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2492)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_set_jump_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2492)


<a id="method-capi_4c91f95f854e2630"></a>
## `sljit_set_label`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Сгенерированный переход или вызов, для которого задаётся цель. † |
| `label` | `@struct_sljit_label` | Метка позиции в сгенерированном потоке инструкций. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_label ( struct sljit_jump * jump , struct sljit_label * label )
```

Установите пункт назначения перехода на эту метку.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_set_label`](../code.lm2#L1767):**

```lm2
code\jit\sljit\sljit_set_label(input_jump input_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sljitLir.c:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-631)

Источник: [sljitLir.h:1916](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1916) · [sljitLir.h:1917](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1917)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_set_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1917)


<a id="method-capi_d811d6781fc64e0e"></a>
## `sljit_set_target`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Сгенерированный переход или вызов, для которого задаётся цель. † |
| `target` | `sljit_uw` | Абсолютный целевой адрес, назначаемый созданному переходу либо ссылке на адрес. † |

**Тип результата LMX:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_target ( struct sljit_jump * jump , sljit_uw target )
```

Установите адрес назначения перехода на эту метку.

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова [`sljit_set_target`](../code.lm2#L1780):**

```lm2
code\jit\sljit\sljit_set_target(input_jump input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [sljitLir.c:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-639)

Источник: [sljitLir.h:1918](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1918) · [sljitLir.h:1919](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1919)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_set_target](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1919)


<a id="method-capi_118ab28167165076"></a>
## `sljit_stack_resize`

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

Может использоваться для увеличения (расширения) или уменьшения (сжатия) области стековой memory. Новое начальное местоположение внутри области memory stack передается в argument new_start. Если операция прошла успешно, возвращаемое значение содержит начальное местоположение. Это значение также устанавливается в стартовом field object stack. В случае ошибки object stack не изменяется, и возвращается значение NULL. function всегда завершается с ошибкой, если new_start меньше min_start или больше конечных field object stack.

Когда extra_allocation равен 0:
Возвращаемое значение всегда равно new_start, если операция прошла успешно.

Когда extra_allocation больше, чем 0:
Возвращает новое место начала stack, если операция прошла успешно. Начальное местоположение вычисляется с использованием значения alignment, зависящего от allocator. Значение alignment всегда является степенью 2 (обычно равно размеру страницы операционной системы).

alignUp(x): возвращает ((x + (alignment - 1)) & ~(alignment - 1))
alignDown(x): возвращает (x & ~(alignment - 1))
start_location: max(alignDown(alignUp(new_start) - extra_allocation), min_start)

Примечание: min_start <= start_location <= new_start)

**Нативный результат:** `SLJIT_API_FUNC_ATTRIBUTE sljit_u8 * SLJIT_FUNC`.

**Форма вызова [`sljit_stack_resize`](../code.lm2#L1810):**

```lm2
code\jit\sljit\sljit_stack_resize(input_stack input_new_start input_extra_allocation)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C — варианты исходников:** [sljitUtils.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-227) · [sljitUtils.c:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-328)

Источник: [sljitLir.h:2719](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2719) · [sljitLir.h:2743](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2743)

**По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_stack_resize](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2743)
