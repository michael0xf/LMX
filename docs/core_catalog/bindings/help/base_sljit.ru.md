# base:sljit — справка по методам

Закреплённая версия исходников: `0.95 header API; untagged snapshot`. Лицензия: BSD-2-Clause.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_e89b0a52ecf8cbb8"></a>
## `sljit_alloc_memory`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `size` | `sljit_s32` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE void * sljit_alloc_memory ( struct sljit_compiler * compiler , sljit_s32 size )
```

Выделите небольшой объем memory. Размер должен быть <= 64 byte для битовой архитектуры 32 и <= 128 byte для битовой архитектуры 64. Область memory принадлежит compiler и освобождается sljit_free_compiler. Возвращаемый pointer выравнивается по sizeof(sljit_sw). Отлично подходит для выделения небольших блоков во время компиляции и не нужно беспокоиться об их освобождении. Размера достаточно, чтобы вместить не более pointer 16. Если размер находится за пределами диапазона, function вернет значение NULL. Однако это return value не указывает на то, что memory больше нет (не устанавливает текущий error code compiler в состояние нехватки memory).

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_alloc_memory(compiler := input_compiler; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:690](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L690) · [sljitLir.h:699](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L699)


<a id="method-capi_c0d0ccc561e36951"></a>
## `sljit_allocate_stack`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `start_size` | `sljit_uw` | Параметр исходного C-объявления. |
| `max_size` | `sljit_uw` | Параметр исходного C-объявления. |
| `allocator_data` | `void *` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_stack * SLJIT_FUNC sljit_allocate_stack ( sljit_uw start_size , sljit_uw max_size , void * allocator_data )
```

Выделяет новый stack. Возвращает NULL в случае неудачи. Примечание: см. sljit_create_compiler для объяснения allocator_data.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_stack * SLJIT_FUNC`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_allocate_stack(start_size := input_start_size; max_size := input_max_size; allocator_data := input_allocator_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2714](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2714) · [sljitLir.h:2716](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2716)


<a id="method-capi_242972bdfcc2c16c"></a>
## `sljit_cmp_info`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `type` | `sljit_s32` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_cmp_info ( sljit_s32 type )
```

Если type находится между SLJIT_ORDERED_EQUAL и SLJIT_ORDERED_LESS_EQUAL, sljit_cmp_info , возвращается: ноль — если процессор поддерживает type сравнения с плавающей запятой один — если для сравнения требуется две машинные инструкции два — если для сравнения требуется более двух машинных инструкций

Если результат ненулевой, рекомендуется избегать использования указанного type сравнения, если это легко сделать.

В противном случае он возвращает ноль.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_cmp_info(type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:818](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L818) · [sljitLir.h:828](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L828)


<a id="method-capi_fe7cf6c412eca20e"></a>
## `sljit_compiler_get_allocator_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |

```c
static SLJIT_INLINE void * sljit_compiler_get_allocator_data ( struct sljit_compiler * compiler )
```

Возвращает данные allocator, переданные в sljit_create_compiler.

**Native result:** `SLJIT_INLINE void *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_compiler_get_allocator_data(compiler := input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:701](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L701) · [sljitLir.h:702](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L702)


<a id="method-capi_b1e07e9c1248f388"></a>
## `sljit_compiler_get_user_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |

```c
static SLJIT_INLINE void * sljit_compiler_get_user_data ( struct sljit_compiler * compiler )
```

**Native result:** `SLJIT_INLINE void *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_compiler_get_user_data(compiler := input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:705](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L705)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_48c07dc146d75ffa"></a>
## `sljit_compiler_set_user_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `user_data` | `void *` | Параметр исходного C-объявления. |

```c
static SLJIT_INLINE void sljit_compiler_set_user_data ( struct sljit_compiler * compiler , void * user_data )
```

Устанавливает/получает пользовательские данные для compiler.

**Native result:** `SLJIT_INLINE void`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_compiler_set_user_data(compiler := input_compiler; user_data := input_user_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:703](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L703) · [sljitLir.h:704](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L704)


<a id="method-capi_06b5b0ec035a99da"></a>
## `sljit_compiler_verbose`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `verbose` | `FILE *` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_compiler_verbose ( struct sljit_compiler * compiler , FILE * verbose )
```

Передача NULL отключает подробную информацию.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_compiler_verbose(compiler := input_compiler; verbose := input_verbose)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:708](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L708) · [sljitLir.h:709](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L709)


<a id="method-capi_a4af95035a7ed909"></a>
## `sljit_create_compiler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `allocator_data` | `void *` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_compiler * sljit_create_compiler ( void * allocator_data )
```

Создает compiler SLJIT. allocator_data требуется некоторым специальным менеджерам memory. Этот pointer передается макросам SLJIT_MALLOC и SLJIT_FREE. Большинство allocator (в том числе и по умолчанию) игнорируют это значение, и рекомендуется передавать NULL в качестве фиктивного значения для allocator_data.

Возвращает NULL в случае неудачи.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_compiler *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_create_compiler(allocator_data := input_allocator_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:663](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L663) · [sljitLir.h:670](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L670)


<a id="method-capi_872a5a2a475c00bb"></a>
## `sljit_deserialize_compiler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `sljit_uw *` | Параметр исходного C-объявления. |
| `size` | `sljit_uw` | Параметр исходного C-объявления. |
| `options` | `sljit_s32` | Параметр исходного C-объявления. |
| `allocator_data` | `void *` | Параметр исходного C-объявления. |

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

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_compiler *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_deserialize_compiler(buffer := input_buffer; size := input_size; options := input_options; allocator_data := input_allocator_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2637](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2637) · [sljitLir.h:2661](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2661)


<a id="method-capi_296c709d002e404d"></a>
## `sljit_emit_aligned_label`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `alignment` | `sljit_s32` | Параметр исходного C-объявления. |
| `buffers` | `struct sljit_read_only_buffer *` | Параметр исходного C-объявления. |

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

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_label *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_aligned_label(compiler := input_compiler; alignment := input_alignment; buffers := input_buffers)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1681](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1681) · [sljitLir.h:1711](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1711)


<a id="method-capi_6aa5a5f908f7baf1"></a>
## `sljit_emit_atomic_load`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `op` | `sljit_s32` | Параметр исходного C-объявления. |
| `dst_reg` | `sljit_s32` | Параметр исходного C-объявления. |
| `mem_reg` | `sljit_s32` | Параметр исходного C-объявления. |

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

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_atomic_load(compiler := input_compiler; op := input_op; dst_reg := input_dst_reg; mem_reg := input_mem_reg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2378](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2378) · [sljitLir.h:2401](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2401)


<a id="method-capi_22365a0f0e1ca400"></a>
## `sljit_emit_atomic_store`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `op` | `sljit_s32` | Параметр исходного C-объявления. |
| `src_reg` | `sljit_s32` | Параметр исходного C-объявления. |
| `mem_reg` | `sljit_s32` | Параметр исходного C-объявления. |
| `temp_reg` | `sljit_s32` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_atomic_store ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 src_reg , sljit_s32 mem_reg , sljit_s32 temp_reg )
```

Операции sljit_emit_atomic_load и sljit_emit_atomic_store позволяют выполнять atomic операции чтения-изменения-записи. См. описание sljit_emit_atomic_load.

op должен находиться между SLJIT_MOV и SLJIT_MOV_P
src_reg  — это регистр, значение которого сохраняется в memory. mem_reg — базовый адрес хранилища memory (это не может быть SLJIT_SP или виртуальный регистр на x86 — 32)
temp_reg  — это рабочий регистр, который должен быть инициализирован значением, загруженным в dst_reg во время соответствующей операции sljit_emit_atomic_load, или операция не определена.
Регистр temp_reg сохраняет свое значение, если сохранение в memory прошло успешно. В противном случае его значение не определено.

flag: ATOMIC_STORED, если установлен flag ATOMIC_STORED, это означает, что memory обновляется новым значением. В противном случае memory не изменяется.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_atomic_store(compiler := input_compiler; op := input_op; src_reg := input_src_reg; mem_reg := input_mem_reg; temp_reg := input_temp_reg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2405](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2405) · [sljitLir.h:2422](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2422)


<a id="method-capi_6b9ddf9c8f47f674"></a>
## `sljit_emit_call`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `type` | `sljit_s32` | Параметр исходного C-объявления. |
| `arg_types` | `sljit_s32` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_call ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 arg_types )
```

Вызов function, совместимой с compiler C (ABI). type должен быть SLJIT_CALL или SLJIT_CALL_REG_ARG. type можно комбинировать (или редактировать) с SLJIT_REWRITABLE_JUMP и/или SLJIT_CALL_RETURN arg_types , можно указать с помощью макроса SLJIT_ARGSx (SLJIT_ARG_RETURN / SLJIT_ARG_VALUE) .

flag: уничтожить все flag.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_call(compiler := input_compiler; type := input_type; arg_types := input_arg_types)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1858](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1858) · [sljitLir.h:1864](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1864)


<a id="method-capi_bf11b4c3cd5e9b56"></a>
## `sljit_emit_cmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `type` | `sljit_s32` | Параметр исходного C-объявления. |
| `src1` | `sljit_s32` | Параметр исходного C-объявления. |
| `src1w` | `sljit_sw` | Параметр исходного C-объявления. |
| `src2` | `sljit_s32` | Параметр исходного C-объявления. |
| `src2w` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_cmp ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

Операция integer сравнения. В большинстве архитектур это реализовано как операция сравнения (sljit_emit_op2u с SLJIT_SUB), за которой следует sljit_emit_jump. Однако некоторые архитектуры (например, ARM64 или RISCV) могут дополнительно оптимизировать сгенерированный код. При необходимости рекомендуется использовать эту форму сравнения. type должен быть между SLJIT_EQUAL и SLJIT_SIG_LESS_EQUAL. type можно комбинировать (или редактировать) с SLJIT_32 или SLJIT_REWRITABLE_JUMP.

flag: может уничтожать flag.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_cmp(compiler := input_compiler; type := input_type; src1 := input_src1; src1w := input_src1w; src2 := input_src2; src2w := input_src2w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1866](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1866) · [sljitLir.h:1875](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1875)


<a id="method-capi_f8269fd3ab88345d"></a>
## `sljit_emit_const`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `op` | `sljit_s32` | Параметр исходного C-объявления. |
| `dst` | `sljit_s32` | Параметр исходного C-объявления. |
| `dstw` | `sljit_sw` | Параметр исходного C-объявления. |
| `init_value` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_const * sljit_emit_const ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_sw init_value )
```

Сохраните значение, которое можно изменить во время выполнения. Константой можно управлять с помощью sljit_get_const_addr и sljit_set_const.

op должен быть SLJIT_MOV, SLJIT_MOV32, SLJIT_MOV_S32,
SLJIT_MOV_U8, SLJIT_MOV32_U8

Примечание: когда используется SLJIT_MOV_U8, а dst является регистром, init_value поддерживает значение 9 со знаком bit между [-256..255]

Flags: - (не изменяет flag)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_const *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_const(compiler := input_compiler; op := input_op; dst := input_dst; dstw := input_dstw; init_value := input_init_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2440](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2440) · [sljitLir.h:2450](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2450)


<a id="method-capi_b9e11618c06dbbf5"></a>
## `sljit_emit_enter`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `options` | `sljit_s32` | Параметр исходного C-объявления. |
| `arg_types` | `sljit_s32` | Параметр исходного C-объявления. |
| `scratches` | `sljit_s32` | Параметр исходного C-объявления. |
| `saveds` | `sljit_s32` | Параметр исходного C-объявления. |
| `local_size` | `sljit_s32` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_enter ( struct sljit_compiler * compiler , sljit_s32 options , sljit_s32 arg_types , sljit_s32 scratches , sljit_s32 saveds , sljit_s32 local_size )
```

local_size должен быть >= 0 и <= SLJIT_MAX_LOCAL_SIZE.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_enter(compiler := input_compiler; options := input_options; arg_types := input_arg_types; scratches := input_scratches; saveds := input_saveds; local_size := input_local_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:934](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L934) · [sljitLir.h:937](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L937)


<a id="method-capi_e0c4f88879c156c9"></a>
## `sljit_emit_fcmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `type` | `sljit_s32` | Параметр исходного C-объявления. |
| `src1` | `sljit_s32` | Параметр исходного C-объявления. |
| `src1w` | `sljit_sw` | Параметр исходного C-объявления. |
| `src2` | `sljit_s32` | Параметр исходного C-объявления. |
| `src2w` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_fcmp ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

Операция сравнения с плавающей запятой. В большинстве архитектур это реализовано как операция SLJIT_CMP_F32/64  (установка соответствующих flag), за которой следует sljit_emit_jump. Однако некоторые архитектуры (например: MIPS) могут дополнительно оптимизировать сгенерированный код. При необходимости рекомендуется использовать эту форму сравнения. type должен быть между SLJIT_F_EQUAL и SLJIT_ORDERED_LESS_EQUAL. type можно комбинировать (или редактировать) с SLJIT_32 или SLJIT_REWRITABLE_JUMP.

flag: уничтожить flag.
Примечание. Если какой-либо операнд имеет значение NaN, поведение зависит от type сравнения.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_fcmp(compiler := input_compiler; type := input_type; src1 := input_src1; src1w := input_src1w; src2 := input_src2; src2w := input_src2w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1879](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1879) · [sljitLir.h:1889](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1889)


<a id="method-capi_57c4dfc0095f6ae5"></a>
## `sljit_emit_fcopy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `op` | `sljit_s32` | Параметр исходного C-объявления. |
| `freg` | `sljit_s32` | Параметр исходного C-объявления. |
| `reg` | `sljit_s32` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fcopy ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 freg , sljit_s32 reg )
```

Специальное копирование данных, включающее регистры с плавающей запятой.

op должен быть между SLJIT_COPY_TO_F64 и SLJIT_COPY32_FROM_F32 freg должен быть регистром с плавающей запятой reg должен быть регистром или парой регистров

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_fcopy(compiler := input_compiler; op := input_op; freg := input_freg; reg := input_reg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1656](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1656) · [sljitLir.h:1662](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1662)


<a id="method-capi_12710799cc4f94d4"></a>
## `sljit_emit_fmem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `type` | `sljit_s32` | Параметр исходного C-объявления. |
| `freg` | `sljit_s32` | Параметр исходного C-объявления. |
| `mem` | `sljit_s32` | Параметр исходного C-объявления. |
| `memw` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fmem ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 freg , sljit_s32 mem , sljit_sw memw )
```

То же, что sljit_emit_mem, за исключением следующего:

Загрузка или сохранение пары регистров не поддерживается.

type должен быть SLJIT_MOV_F64 или SLJIT_MOV_F32 и может комбинироваться (или редактироваться) с flag SLJIT_MEM_*.
freg — это исходный или целевой регистр операции с плавающей запятой. mem должен быть операндом memory.

flag: - (не изменяет flag)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_fmem(compiler := input_compiler; type := input_type; freg := input_freg; mem := input_mem; memw := input_memw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2104](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2104) · [sljitLir.h:2116](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2116)


<a id="method-capi_58369f4d532d513e"></a>
## `sljit_emit_fmem_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `type` | `sljit_s32` | Параметр исходного C-объявления. |
| `freg` | `sljit_s32` | Параметр исходного C-объявления. |
| `mem` | `sljit_s32` | Параметр исходного C-объявления. |
| `memw` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fmem_update ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 freg , sljit_s32 mem , sljit_sw memw )
```

То же, что sljit_emit_mem_update, за исключением следующего:

type должен быть SLJIT_MOV_F64 или SLJIT_MOV_F32 и может комбинироваться (или редактироваться) с flag SLJIT_MEM_*. freg — это исходный или целевой регистр операции с плавающей запятой. mem должен быть операндом memory.

flag: - (не изменяет flag)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_fmem_update(compiler := input_compiler; type := input_type; freg := input_freg; mem := input_mem; memw := input_memw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2120](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2120) · [sljitLir.h:2130](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2130)


<a id="method-capi_83b455229edfb9da"></a>
## `sljit_emit_fop1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `op` | `sljit_s32` | Параметр исходного C-объявления. |
| `dst` | `sljit_s32` | Параметр исходного C-объявления. |
| `dstw` | `sljit_sw` | Параметр исходного C-объявления. |
| `src` | `sljit_s32` | Параметр исходного C-объявления. |
| `srcw` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fop1 ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src , sljit_sw srcw )
```

flag: - (может уничтожить flag)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_fop1(compiler := input_compiler; op := input_op; dst := input_dst; dstw := input_dstw; src := input_src; srcw := input_srcw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1578](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1578) · [sljitLir.h:1582](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1582)


<a id="method-capi_b340ec0317bbb8ec"></a>
## `sljit_emit_fop2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `op` | `sljit_s32` | Параметр исходного C-объявления. |
| `dst` | `sljit_s32` | Параметр исходного C-объявления. |
| `dstw` | `sljit_sw` | Параметр исходного C-объявления. |
| `src1` | `sljit_s32` | Параметр исходного C-объявления. |
| `src1w` | `sljit_sw` | Параметр исходного C-объявления. |
| `src2` | `sljit_s32` | Параметр исходного C-объявления. |
| `src2w` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fop2 ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

flag: - (может уничтожить flag)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_fop2(compiler := input_compiler; op := input_op; dst := input_dst; dstw := input_dstw; src1 := input_src1; src1w := input_src1w; src2 := input_src2; src2w := input_src2w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1598](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1598) · [sljitLir.h:1602](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1602)


<a id="method-capi_b9f62ba062960d38"></a>
## `sljit_emit_fop2r`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `op` | `sljit_s32` | Параметр исходного C-объявления. |
| `dst_freg` | `sljit_s32` | Параметр исходного C-объявления. |
| `src1` | `sljit_s32` | Параметр исходного C-объявления. |
| `src1w` | `sljit_sw` | Параметр исходного C-объявления. |
| `src2` | `sljit_s32` | Параметр исходного C-объявления. |
| `src2w` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fop2r ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst_freg , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

Аналогично sljit_emit_fop2, за исключением того, что местом назначения всегда является регистр.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_fop2r(compiler := input_compiler; op := input_op; dst_freg := input_dst_freg; src1 := input_src1; src1w := input_src1w; src2 := input_src2; src2w := input_src2w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1614](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1614) · [sljitLir.h:1615](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1615)


<a id="method-capi_731e65a0d6314bfa"></a>
## `sljit_emit_fselect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `type` | `sljit_s32` | Параметр исходного C-объявления. |
| `dst_freg` | `sljit_s32` | Параметр исходного C-объявления. |
| `src1` | `sljit_s32` | Параметр исходного C-объявления. |
| `src1w` | `sljit_sw` | Параметр исходного C-объявления. |
| `src2_freg` | `sljit_s32` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fselect ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 dst_freg , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2_freg )
```

Выдайте команду условного выбора с плавающей запятой, которая перемещает src1 в dst_reg, если установлен условный flag, или src2_reg в dst_reg в противном случае. Условный flag должен быть установлен перед выполнением инструкции выбора.

type должен быть между SLJIT_EQUAL и SLJIT_ORDERED_LESS_EQUAL. type можно комбинировать (или редактировать) с SLJIT_32 для перемещения битовых значений 32 с плавающей запятой вместо битовых значений 64. dst_freg и src2_freg должны быть действительными. Регистры с плавающей запятой src1 должны быть действительными. операнд

Примечание. Если src1 является операндом memory, его значение может быть загружено, даже если условие ложно.

flag: - (не изменяет flag)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_fselect(compiler := input_compiler; type := input_type; dst_freg := input_dst_freg; src1 := input_src1; src1w := input_src1w; src2_freg := input_src2_freg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2000](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2000) · [sljitLir.h:2015](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2015)


<a id="method-capi_a9ad0efac3ae5827"></a>
## `sljit_emit_fset32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `freg` | `sljit_s32` | Параметр исходного C-объявления. |
| `value` | `sljit_f32` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fset32 ( struct sljit_compiler * compiler , sljit_s32 freg , sljit_f32 value )
```

Устанавливает в регистр с плавающей запятой немедленное значение.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_fset32(compiler := input_compiler; freg := input_freg; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1620](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1620) · [sljitLir.h:1622](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1622)


<a id="method-capi_6da5fc994adf04f6"></a>
## `sljit_emit_fset64`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `freg` | `sljit_s32` | Параметр исходного C-объявления. |
| `value` | `sljit_f64` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fset64 ( struct sljit_compiler * compiler , sljit_s32 freg , sljit_f64 value )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_fset64(compiler := input_compiler; freg := input_freg; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1624](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1624)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_49bae83f20a9a67e"></a>
## `sljit_emit_icall`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `type` | `sljit_s32` | Параметр исходного C-объявления. |
| `arg_types` | `sljit_s32` | Параметр исходного C-объявления. |
| `src` | `sljit_s32` | Параметр исходного C-объявления. |
| `srcw` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_icall ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 arg_types , sljit_s32 src , sljit_sw srcw )
```

Вызов function, совместимой с compiler C (ABI). Прямая форма: установите src в SLJIT_IMM() и srcw в адрес Косвенная форма: любой другой допустимый type режима адресации должен быть SLJIT_CALL или SLJIT_CALL_REG_ARG. type можно комбинировать (или редактировать) с SLJIT_CALL_RETURN arg_types может быть указан с помощью макроса SLJIT_ARGSx (SLJIT_ARG_RETURN / SLJIT_ARG_VALUE) .

flag: уничтожить все flag.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_icall(compiler := input_compiler; type := input_type; arg_types := input_arg_types; src := input_src; srcw := input_srcw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1929](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1929) · [sljitLir.h:1937](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1937)


<a id="method-capi_749a507ea3af7d07"></a>
## `sljit_emit_ijump`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `type` | `sljit_s32` | Параметр исходного C-объявления. |
| `src` | `sljit_s32` | Параметр исходного C-объявления. |
| `srcw` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_ijump ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 src , sljit_sw srcw )
```

Выполните непрямой прыжок или быстрый вызов. Прямая форма: установите для src значение SLJIT_IMM() и для srcw адрес. Косвенная форма: любой другой допустимый type режима адресации должен находиться между SLJIT_JUMP и SLJIT_FAST_CALL.

flag: не изменяет flag.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_ijump(compiler := input_compiler; type := input_type; src := input_src; srcw := input_srcw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1921](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1921) · [sljitLir.h:1927](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1927)


<a id="method-capi_13cfe4257a58a99d"></a>
## `sljit_emit_jump`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `type` | `sljit_s32` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_jump ( struct sljit_compiler * compiler , sljit_s32 type )
```

Выдать команду перехода. Пункт назначения не задан, только type прыжка. type должен быть между SLJIT_JUMP и SLJIT_FAST_CALL. type можно комбинировать (или редактировать) с SLJIT_REWRITABLE_JUMP.

flag: не изменяет flag.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_jump(compiler := input_compiler; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1851](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1851) · [sljitLir.h:1856](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1856)


<a id="method-capi_d88ccb833f6ff19b"></a>
## `sljit_emit_label`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_label * sljit_emit_label ( struct sljit_compiler * compiler )
```

Создает метку, которая может быть целью инструкций перехода / mov_addr.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_label *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_label(compiler := input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1667](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1667) · [sljitLir.h:1669](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1669)


<a id="method-capi_ddc85f4a8ee2b31e"></a>
## `sljit_emit_mem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `type` | `sljit_s32` | Параметр исходного C-объявления. |
| `reg` | `sljit_s32` | Параметр исходного C-объявления. |
| `mem` | `sljit_s32` | Параметр исходного C-объявления. |
| `memw` | `sljit_sw` | Параметр исходного C-объявления. |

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

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_mem(compiler := input_compiler; type := input_type; reg := input_reg; mem := input_mem; memw := input_memw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2051](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2051) · [sljitLir.h:2079](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2079)


<a id="method-capi_e53b20a91e5cd4b5"></a>
## `sljit_emit_mem_update`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `type` | `sljit_s32` | Параметр исходного C-объявления. |
| `reg` | `sljit_s32` | Параметр исходного C-объявления. |
| `mem` | `sljit_s32` | Параметр исходного C-объявления. |
| `memw` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_mem_update ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 reg , sljit_s32 mem , sljit_sw memw )
```

Выполните одну загрузку или сохранение memory с помощью инструкции обновления. Если запрошенная форма инструкции не поддерживается CPU, она возвращает SLJIT_ERR_UNSUPPORTED вместо эмуляции инструкции. Это позволяет специализировать жесткие циклы на основе поддерживаемых форм инструкций (см. flag SLJIT_MEM_SUPP). Формы абсолютного адреса (SLJIT_MEM0) никогда не поддерживаются, а базовый (первый) регистр, указанный argument mem, не должен быть SLJIT_SP, а также должен отличаться от регистра, указанного argument reg.

type должен находиться между SLJIT_MOV и SLJIT_MOV_P и может комбинироваться (или редактироваться) с flag SLJIT_MEM_*. reg — это регистр источника или назначения операции. mem должен быть операндом memory.

flag: - (не изменяет flag)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_mem_update(compiler := input_compiler; type := input_type; reg := input_reg; mem := input_mem; memw := input_memw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2083](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2083) · [sljitLir.h:2100](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2100)


<a id="method-capi_3d0c4359f8810532"></a>
## `sljit_emit_op0`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `op` | `sljit_s32` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op0 ( struct sljit_compiler * compiler , sljit_s32 op )
```

flag: - (может уничтожить flag) Пропускать stack frame перед возвратом, если включена технология Intel Control-flow Enforcement (CET). Для других архитектур инструкции не выдаются.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_op0(compiler := input_compiler; op := input_op)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1224](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1224) · [sljitLir.h:1230](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1230)


<a id="method-capi_e9f435b919df9c97"></a>
## `sljit_emit_op1`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `op` | `sljit_s32` | Параметр исходного C-объявления. |
| `dst` | `sljit_s32` | Параметр исходного C-объявления. |
| `dstw` | `sljit_sw` | Параметр исходного C-объявления. |
| `src` | `sljit_s32` | Параметр исходного C-объявления. |
| `srcw` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op1 ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src , sljit_sw srcw )
```

Следующие унарные операции поддерживаются с помощью sljit_emit_op2: - двоичное not: SLJIT_XOR с немедленным -1 в качестве src1 или src2 - отрицание: SLJIT_SUB с немедленным 0 в качестве src1 Примечание: эти операции оптимизируются compiler, если цель CPU имеет для них специальные формы инструкций.

LEVAL будет определен позже с другими parameter по мере необходимости.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_op1(compiler := input_compiler; op := input_op; dst := input_dst; dstw := input_dstw; src := input_src; srcw := input_srcw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitNativeS390X.c:2118](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitNativeS390X.c#L2118) · [sljitLir.h:1313](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1313) · [sljitLir.h:1319](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1319)


<a id="method-capi_cee8276803d6605e"></a>
## `sljit_emit_op2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `op` | `sljit_s32` | Параметр исходного C-объявления. |
| `dst` | `sljit_s32` | Параметр исходного C-объявления. |
| `dstw` | `sljit_sw` | Параметр исходного C-объявления. |
| `src1` | `sljit_s32` | Параметр исходного C-объявления. |
| `src1w` | `sljit_sw` | Параметр исходного C-объявления. |
| `src2` | `sljit_s32` | Параметр исходного C-объявления. |
| `src2w` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op2 ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

flag: - (может уничтожить flag) Пусть bit_length будет длиной операции поворота: 32 или 64. Второй операнд всегда маскируется (bit_length - 1).

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_op2(compiler := input_compiler; op := input_op; dst := input_dst; dstw := input_dstw; src1 := input_src1; src1w := input_src1w; src2 := input_src2; src2w := input_src2w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1394](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1394) · [sljitLir.h:1400](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1400)


<a id="method-capi_cd75c21c3dc411b2"></a>
## `sljit_emit_op2_shift`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `op` | `sljit_s32` | Параметр исходного C-объявления. |
| `dst` | `sljit_s32` | Параметр исходного C-объявления. |
| `dstw` | `sljit_sw` | Параметр исходного C-объявления. |
| `src1` | `sljit_s32` | Параметр исходного C-объявления. |
| `src1w` | `sljit_sw` | Параметр исходного C-объявления. |
| `src2` | `sljit_s32` | Параметр исходного C-объявления. |
| `src2w` | `sljit_sw` | Параметр исходного C-объявления. |
| `shift_arg` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op2_shift ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w , sljit_sw shift_arg )
```

Выполняет операцию сложения, при которой второй argument сдвигается на значение.

op должен быть SLJIT_ADD | SLJIT_SHL_IMM, , где непосредственное значение хранится в shift_arg.

flag: - (может уничтожить flag)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_op2_shift(compiler := input_compiler; op := input_op; dst := input_dst; dstw := input_dstw; src1 := input_src1; src1w := input_src1w; src2 := input_src2; src2w := input_src2w; shift_arg := input_shift_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1477](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1477) · [sljitLir.h:1482](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1482)


<a id="method-capi_6544ad6fbf9e7e21"></a>
## `sljit_emit_op2cmpz`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `op` | `sljit_s32` | Параметр исходного C-объявления. |
| `dst` | `sljit_s32` | Параметр исходного C-объявления. |
| `dstw` | `sljit_sw` | Параметр исходного C-объявления. |
| `src1` | `sljit_s32` | Параметр исходного C-объявления. |
| `src1w` | `sljit_sw` | Параметр исходного C-объявления. |
| `src2` | `sljit_s32` | Параметр исходного C-объявления. |
| `src2w` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_op2cmpz ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

Выполните integer арифметическую операцию, затем ее результат сравнивается с нулем. В большинстве архитектур он реализуется как sljit_emit_op2, за которым следует sljit_emit_jump. Однако некоторые архитектуры (например: RISCV) могут дополнительно оптимизировать сгенерированный код. Рекомендуется использовать эту форму операции, когда это необходимо (например, для циклов со счетчиками).

op должна быть операцией sljit_emit_op2, где может быть установлен нулевой flag, op можно комбинировать с установками flag состояния SLJIT_SET_*, за исключением bit опции SLJIT_SET_Z, SLJIT_REWRITABLE_JUMP  или SLJIT_JUMP_IF_*.

Примечание. SLJIT_JUMP_IF_NON_ZERO является операцией по умолчанию, если не указан ни SLJIT_JUMP_IF_ZERO, ни SLJIT_JUMP_IF_NON_ZERO.
flag: устанавливает flag переменной в зависимости от argument операции, нулевой flag не определен.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_op2cmpz(compiler := input_compiler; op := input_op; dst := input_dst; dstw := input_dstw; src1 := input_src1; src1w := input_src1w; src2 := input_src2; src2w := input_src2w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1897](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1897) · [sljitLir.h:1911](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1911)


<a id="method-capi_e65778ab4885b559"></a>
## `sljit_emit_op2r`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `op` | `sljit_s32` | Параметр исходного C-объявления. |
| `dst_reg` | `sljit_s32` | Параметр исходного C-объявления. |
| `src1` | `sljit_s32` | Параметр исходного C-объявления. |
| `src1w` | `sljit_sw` | Параметр исходного C-объявления. |
| `src2` | `sljit_s32` | Параметр исходного C-объявления. |
| `src2w` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op2r ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst_reg , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

Аналогично sljit_emit_fop2, за исключением того, что местом назначения всегда является регистр.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_op2r(compiler := input_compiler; op := input_op; dst_reg := input_dst_reg; src1 := input_src1; src1w := input_src1w; src2 := input_src2; src2w := input_src2w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1419](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1419) · [sljitLir.h:1420](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1420)


<a id="method-capi_7c9af844d1b221d1"></a>
## `sljit_emit_op2u`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `op` | `sljit_s32` | Параметр исходного C-объявления. |
| `src1` | `sljit_s32` | Параметр исходного C-объявления. |
| `src1w` | `sljit_sw` | Параметр исходного C-объявления. |
| `src2` | `sljit_s32` | Параметр исходного C-объявления. |
| `src2w` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op2u ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

function sljit_emit_op2u аналогична sljit_emit_op2, за исключением того, что результат отбрасывается.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_op2u(compiler := input_compiler; op := input_op; src1 := input_src1; src1w := input_src1w; src2 := input_src2; src2w := input_src2w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1405](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1405) · [sljitLir.h:1408](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1408)


<a id="method-capi_b5375daf8329889f"></a>
## `sljit_emit_op_addr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `op` | `sljit_s32` | Параметр исходного C-объявления. |
| `dst` | `sljit_s32` | Параметр исходного C-объявления. |
| `dstw` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_op_addr ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw )
```

Сохраните значение метки (см.: sljit_set_label / sljit_set_target) Flags: - (не изменяет flag)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_op_addr(compiler := input_compiler; op := input_op; dst := input_dst; dstw := input_dstw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2463](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2463) · [sljitLir.h:2465](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2465)


<a id="method-capi_bada82f2c1c0695b"></a>
## `sljit_emit_op_custom`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `instruction` | `void *` | Параметр исходного C-объявления. |
| `size` | `sljit_u32` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op_custom ( struct sljit_compiler * compiler , void * instruction , sljit_u32 size )
```

Любая инструкция может быть вставлена в stream команд с помощью sljit_emit_op_custom. Он имеет ту же цель, что и встроенная сборка. parameter size должен соответствовать размеру инструкции целевой архитектуры:

x86: 0 < размер <= 15, argument инструкции может быть выровнен по byte.
Thumb2: если размер == 2, argument инструкции должен быть выровнен по byte 2.
если размер == 4, argument инструкции должен быть выровнен по byte 4.
s390x: размер может быть 2, 4,  или 6, argument инструкции может быть выровнен по byte.
В противном случае: размер должен быть 4, а argument инструкции должен быть выровнен по byte 4.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_op_custom(compiler := input_compiler; instruction := input_instruction; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2529](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2529) · [sljitLir.h:2540](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2540)


<a id="method-capi_505ea03dc1f47d16"></a>
## `sljit_emit_op_dst`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `op` | `sljit_s32` | Параметр исходного C-объявления. |
| `dst` | `sljit_s32` | Параметр исходного C-объявления. |
| `dstw` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op_dst ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw )
```

Копирует обратный адрес в dst. Адрес возврата — это адрес, по которому выполнение продолжается после возврата вызванной function (см.: sljit_emit_return / sljit_emit_return_void). Flags: — (не изменяет flag)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_op_dst(compiler := input_compiler; op := input_op; dst := input_dst; dstw := input_dstw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1532](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1532) · [sljitLir.h:1538](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1538)


<a id="method-capi_74952049f64c7b61"></a>
## `sljit_emit_op_flags`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `op` | `sljit_s32` | Параметр исходного C-объявления. |
| `dst` | `sljit_s32` | Параметр исходного C-объявления. |
| `dstw` | `sljit_sw` | Параметр исходного C-объявления. |
| `type` | `sljit_s32` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op_flags ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 type )
```

Выполните операцию, используя условные flag в качестве второго argument. type всегда должен находиться в диапазоне от SLJIT_EQUAL до SLJIT_ORDERED_LESS_EQUAL. Значение, представленное type, равно 1, если условие, представленное type, выполнено, и 0 в противном случае.

Когда op — SLJIT_MOV или SLJIT_MOV32:
Установите для dst значение, представленное type (0 или 1).
flag: - (не изменяет flag) Если op равен SLJIT_AND, SLJIT_AND32, SLJIT_OR, SLJIT_OR32, SLJIT_XOR,  или SLJIT_XOR32. Выполняет двоичную операцию, используя dst в качестве первого argument и значение, представленное type, в качестве второго argument. Результат записывается в dst.
flag: Z (может уничтожить flag)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_op_flags(compiler := input_compiler; op := input_op; dst := input_dst; dstw := input_dstw; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1939](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1939) · [sljitLir.h:1951](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1951)


<a id="method-capi_b018c06c5401ee25"></a>
## `sljit_emit_op_src`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `op` | `sljit_s32` | Параметр исходного C-объявления. |
| `src` | `sljit_s32` | Параметр исходного C-объявления. |
| `srcw` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op_src ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 src , sljit_sw srcw )
```

Предварительная выборка значения, которое используется только один раз (и может быть впоследствии удалено). Примечание: то же, что и SLJIT_PREFETCH_L1, если целевой CPU не поддерживает эту форму инструкции. Примечание: эта инструкция никогда не дает сбоя, даже если адрес memory недействителен. flag: - (не изменяет flag)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_op_src(compiler := input_compiler; op := input_op; src := input_src; srcw := input_srcw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1518](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1518) · [sljitLir.h:1525](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1525)


<a id="method-capi_27c67c56ff6514d4"></a>
## `sljit_emit_return`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `op` | `sljit_s32` | Параметр исходного C-объявления. |
| `src` | `sljit_s32` | Параметр исходного C-объявления. |
| `srcw` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_return ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 src , sljit_sw srcw )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_return(compiler := input_compiler; op := input_op; src := input_src; srcw := input_srcw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:967](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L967)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_37a2c9f6df6f1bf7"></a>
## `sljit_emit_return_to`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `src` | `sljit_s32` | Параметр исходного C-объявления. |
| `srcw` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_return_to ( struct sljit_compiler * compiler , sljit_s32 src , sljit_sw srcw )
```

Восстанавливает сохраненные регистры и освобождает область stack, затем выполнение продолжается с адреса, указанного исходным операндом. Эта операция аналогична sljit_emit_return, но игнорирует обратный адрес. Код, в котором продолжается выполнение, должен использовать тот же context, что и вызывающая function (см. sljit_set_context). Значение слова (pointer) можно передать в регистр SLJIT_RETURN_REG. Эту function можно использовать для перехода к обработчикам исключений.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_return_to(compiler := input_compiler; src := input_src; srcw := input_srcw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:970](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L970) · [sljitLir.h:978](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L978)


<a id="method-capi_f57e898c45e43f9c"></a>
## `sljit_emit_return_void`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_return_void ( struct sljit_compiler * compiler )
```

Вернитесь к вызывающей function. function sljit_emit_return_void не возвращает никакого значения. function sljit_emit_return возвращает одно значение, загруженное из исходного операнда. Операция загрузки может быть между SLJIT_MOV и SLJIT_MOV_P (см. sljit_emit_op1) и SLJIT_MOV_F32/SLJIT_MOV_F64 ( (см. sljit_emit_fop1) в зависимости от return value, указанного sljit_emit_enter/sljit_set_context..

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_return_void(compiler := input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:958](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L958) · [sljitLir.h:965](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L965)


<a id="method-capi_710286f6686cd228"></a>
## `sljit_emit_select`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `type` | `sljit_s32` | Параметр исходного C-объявления. |
| `dst_reg` | `sljit_s32` | Параметр исходного C-объявления. |
| `src1` | `sljit_s32` | Параметр исходного C-объявления. |
| `src1w` | `sljit_sw` | Параметр исходного C-объявления. |
| `src2_reg` | `sljit_s32` | Параметр исходного C-объявления. |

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

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_select(compiler := input_compiler; type := input_type; dst_reg := input_dst_reg; src1 := input_src1; src1w := input_src1w; src2_reg := input_src2_reg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1961](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1961) · [sljitLir.h:1995](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1995)


<a id="method-capi_32703b839d146144"></a>
## `sljit_emit_shift_into`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `op` | `sljit_s32` | Параметр исходного C-объявления. |
| `dst_reg` | `sljit_s32` | Параметр исходного C-объявления. |
| `src1_reg` | `sljit_s32` | Параметр исходного C-объявления. |
| `src2_reg` | `sljit_s32` | Параметр исходного C-объявления. |
| `src3` | `sljit_s32` | Параметр исходного C-объявления. |
| `src3w` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_shift_into ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst_reg , sljit_s32 src1_reg , sljit_s32 src2_reg , sljit_s32 src3 , sljit_sw src3w )
```

Операнд src3 содержит ненулевое значение. Улучшает сгенерированный код на определенных архитектурах, что обеспечивает небольшое повышение производительности.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_shift_into(compiler := input_compiler; op := input_op; dst_reg := input_dst_reg; src1_reg := input_src1_reg; src2_reg := input_src2_reg; src3 := input_src3; src3w := input_src3w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1459](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1459) · [sljitLir.h:1464](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1464)


<a id="method-capi_24434f760eb220a0"></a>
## `sljit_emit_simd_extend`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `type` | `sljit_s32` | Параметр исходного C-объявления. |
| `vreg` | `sljit_s32` | Параметр исходного C-объявления. |
| `src` | `sljit_s32` | Параметр исходного C-объявления. |
| `srcw` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_extend ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 vreg , sljit_s32 src , sljit_sw srcw )
```

Расширяет элементы и сохраняет их в векторном регистре. Операция расширения увеличивает размер элементов (например, с bit 16 до bit 64). Для integer значений расширение может быть подписанным или unsigned.

Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

type должен быть комбинацией опций SLJIT_SIMD_* и SLJIT_SIMD_EXTEND_*, за исключением SLJIT_SIMD_STORE. vreg — векторный регистр назначения операции src, который должен быть операндом memory или векторным регистром.
В последнем случае исходные элементы сохраняются в нижней половине регистра.

flag: - (не изменяет flag)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_simd_extend(compiler := input_compiler; type := input_type; vreg := input_vreg; src := input_src; srcw := input_srcw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2295](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2295) · [sljitLir.h:2313](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2313)


<a id="method-capi_f4e79027b1601892"></a>
## `sljit_emit_simd_lane_mov`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `type` | `sljit_s32` | Параметр исходного C-объявления. |
| `vreg` | `sljit_s32` | Параметр исходного C-объявления. |
| `lane_index` | `sljit_s32` | Параметр исходного C-объявления. |
| `srcdst` | `sljit_s32` | Параметр исходного C-объявления. |
| `srcdstw` | `sljit_sw` | Параметр исходного C-объявления. |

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

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_simd_lane_mov(compiler := input_compiler; type := input_type; vreg := input_vreg; lane_index := input_lane_index; srcdst := input_srcdst; srcdstw := input_srcdstw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2234](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2234) · [sljitLir.h:2261](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2261)


<a id="method-capi_35d416cd69e0bd0f"></a>
## `sljit_emit_simd_lane_replicate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `type` | `sljit_s32` | Параметр исходного C-объявления. |
| `vreg` | `sljit_s32` | Параметр исходного C-объявления. |
| `src` | `sljit_s32` | Параметр исходного C-объявления. |
| `src_lane_index` | `sljit_s32` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_lane_replicate ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 vreg , sljit_s32 src , sljit_s32 src_lane_index )
```

Реплицирует скалярное значение из дорожки во все дорожки векторного регистра.

Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

type должен представлять собой комбинацию опций SLJIT_SIMD_*, кроме SLJIT_SIMD_STORE.
vreg — векторный регистр назначения операции. src — векторный регистр, дорожка которого реплицируется. src_lane_index — index дорожки регистра src.

flag: - (не изменяет flag)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_simd_lane_replicate(compiler := input_compiler; type := input_type; vreg := input_vreg; src := input_src; src_lane_index := input_src_lane_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2265](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2265) · [sljitLir.h:2280](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2280)


<a id="method-capi_fe406532e63186fd"></a>
## `sljit_emit_simd_mov`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `type` | `sljit_s32` | Параметр исходного C-объявления. |
| `vreg` | `sljit_s32` | Параметр исходного C-объявления. |
| `srcdst` | `sljit_s32` | Параметр исходного C-объявления. |
| `srcdstw` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_mov ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 vreg , sljit_s32 srcdst , sljit_sw srcdstw )
```

Перемещает данные между векторным регистром и memory.

Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

type должен быть комбинацией опций SLJIT_SIMD_* и SLJIT_SIMD_MEM_*. vreg — векторный регистр источника или назначения операции. srcdst должен быть операндом memory или векторным регистром.

Примечание:
alignment и размер элемента должны быть меньше или равны размеру векторного регистра.

flag: - (не изменяет flag)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_simd_mov(compiler := input_compiler; type := input_type; vreg := input_vreg; srcdst := input_srcdst; srcdstw := input_srcdstw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2183](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2183) · [sljitLir.h:2201](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2201)


<a id="method-capi_44249766b2c6bf1a"></a>
## `sljit_emit_simd_op2`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `type` | `sljit_s32` | Параметр исходного C-объявления. |
| `dst_vreg` | `sljit_s32` | Параметр исходного C-объявления. |
| `src1_vreg` | `sljit_s32` | Параметр исходного C-объявления. |
| `src2` | `sljit_s32` | Параметр исходного C-объявления. |
| `src2w` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_op2 ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 dst_vreg , sljit_s32 src1_vreg , sljit_s32 src2 , sljit_sw src2w )
```

Выполняйте операции SIMD с использованием векторных регистров.

Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

type должен быть комбинацией опций SLJIT_SIMD_*, SLJIT_SIMD_MEM_*
 и SLJIT_SIMD_OP2_*, за исключением SLJIT_SIMD_LOAD и SLJIT_SIMD_STORE
dst_vreg  — регистр назначения операции. src1_vreg — первый исходный регистр операции. src2 — второй исходный операнд операции.

flag: - (не изменяет flag)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_simd_op2(compiler := input_compiler; type := input_type; dst_vreg := input_dst_vreg; src1_vreg := input_src1_vreg; src2 := input_src2; src2w := input_src2w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2346](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2346) · [sljitLir.h:2361](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2361)


<a id="method-capi_62fad6277fa678c6"></a>
## `sljit_emit_simd_replicate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `type` | `sljit_s32` | Параметр исходного C-объявления. |
| `vreg` | `sljit_s32` | Параметр исходного C-объявления. |
| `src` | `sljit_s32` | Параметр исходного C-объявления. |
| `srcw` | `sljit_sw` | Параметр исходного C-объявления. |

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

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_simd_replicate(compiler := input_compiler; type := input_type; vreg := input_vreg; src := input_src; srcw := input_srcw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2205](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2205) · [sljitLir.h:2223](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2223)


<a id="method-capi_df1a6fd74c14c05f"></a>
## `sljit_emit_simd_sign`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `type` | `sljit_s32` | Параметр исходного C-объявления. |
| `vreg` | `sljit_s32` | Параметр исходного C-объявления. |
| `dst` | `sljit_s32` | Параметр исходного C-объявления. |
| `dstw` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_sign ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 vreg , sljit_s32 dst , sljit_sw dstw )
```

Извлеките старший bit (обычно знаковый bit) из каждого элемента вектора.

Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

type должен представлять собой комбинацию опций SLJIT_SIMD_* и SLJIT_32, за исключением SLJIT_SIMD_LOAD. vreg — это исходный векторный регистр операции. dst — операнд назначения.

flag: - (не изменяет flag)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_emit_simd_sign(compiler := input_compiler; type := input_type; vreg := input_vreg; dst := input_dst; dstw := input_dstw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2317](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2317) · [sljitLir.h:2331](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2331)


<a id="method-capi_9501204662de9933"></a>
## `sljit_free_code`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `code` | `void *` | Параметр исходного C-объявления. |
| `exec_allocator_data` | `void *` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_free_code ( void * code , void * exec_allocator_data )
```

Бесплатный исполняемый код.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_free_code(code := input_code; exec_allocator_data := input_exec_allocator_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:733](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L733) · [sljitLir.h:735](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L735)


<a id="method-capi_7dfaf473734e3b73"></a>
## `sljit_free_compiler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_free_compiler ( struct sljit_compiler * compiler )
```

Освобождает все, кроме скомпилированного машинного кода.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_free_compiler(compiler := input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:672](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L672) · [sljitLir.h:673](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L673)


<a id="method-capi_4f0fb179182bcbb8"></a>
## `sljit_free_stack`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stack` | `struct sljit_stack *` | Параметр исходного C-объявления. |
| `allocator_data` | `void *` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE void SLJIT_FUNC sljit_free_stack ( struct sljit_stack * stack , void * allocator_data )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void SLJIT_FUNC`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_free_stack(stack := input_stack; allocator_data := input_allocator_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2717](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2717)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_56bef411404977c5"></a>
## `sljit_free_unused_memory_exec`

### Аргументы

Без аргументов.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_free_unused_memory_exec ( void )
```

Свободная неиспользуемая исполняемая memory. allocator сохраняет некоторую свободную memory, чтобы уменьшить количество выделений memory для исполняемых файлов OS. Это повышает производительность, поскольку такие вызовы являются дорогостоящими. Однако иногда желательно освободить все неиспользуемые области memory, например. до завершения работы приложения.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_free_unused_memory_exec()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sljitLir.h:2776](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2776) · [sljitLir.h:2781](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2781)


<a id="method-capi_19caaac27d8c7c51"></a>
## `sljit_generate_code`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `options` | `sljit_s32` | Параметр исходного C-объявления. |
| `exec_allocator_data` | `void *` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE void * sljit_generate_code ( struct sljit_compiler * compiler , sljit_s32 options , void * exec_allocator_data )
```

Создайте исполняемый код из stream инструкций. Это последний шаг генерации кода, и после этого вызова больше никаких инструкций выдаваться не может.

опции — это комбинация bit SLJIT_GENERATE_CODE_*. exec_allocator_data передается function SLJIT_MALLOC_EXEC и SLJIT_MALLOC_FREE.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_generate_code(compiler := input_compiler; options := input_options; exec_allocator_data := input_exec_allocator_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:724](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L724) · [sljitLir.h:731](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L731)


<a id="method-capi_b9a63a4225f0c477"></a>
## `sljit_get_compiler_error`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |

```c
static SLJIT_INLINE sljit_s32 sljit_get_compiler_error ( struct sljit_compiler * compiler )
```

Возвращает текущий error code. Если возникает ошибка, будущие вызовы, использующие тот же argument compiler, возвращаются раньше с тем же error code. Таким образом, нет необходимости проверять ошибку после каждого вызова, достаточно сделать это после компиляции кода. Удаление этих проверок повышает производительность процесса компиляции.

**Native result:** `SLJIT_INLINE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_get_compiler_error(compiler := input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:675](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L675) · [sljitLir.h:680](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L680)


<a id="method-capi_15d73ba7aaf58862"></a>
## `sljit_get_const_addr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `const_` | `struct sljit_const *` | Параметр исходного C-объявления. |

```c
static SLJIT_INLINE sljit_uw sljit_get_const_addr ( struct sljit_const * const_ )
```

**Native result:** `SLJIT_INLINE sljit_uw`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_get_const_addr(const_ := input_const_)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2488](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2488)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_37f7766a0f632dd7"></a>
## `sljit_get_executable_offset`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |

```c
static SLJIT_INLINE sljit_sw sljit_get_executable_offset ( struct sljit_compiler * compiler )
```

Когда используется защищенный allocator исполняемых файлов, код JIT сопоставляется дважды. Первое сопоставление имеет разрешения на чтение/запись, а второе сопоставление имеет разрешения на чтение/исполнение. Эта function возвращает относительное offset исполняемого сопоставления, используя записываемое сопоставление в качестве основы после успешной генерации машинного кода. Возвращаемое значение всегда равно 0 для обычного allocator исполняемых файлов, поскольку он использует только одно сопоставление с разрешениями на чтение/запись/исполнение. Для динамических модификаций кода требуется это значение.

Перед успешной генерацией кода эта function возвращает 0.

**Native result:** `SLJIT_INLINE sljit_sw`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_get_executable_offset(compiler := input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:737](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L737) · [sljitLir.h:746](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L746)


<a id="method-capi_46300508dc8ab139"></a>
## `sljit_get_first_const`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |

```c
static SLJIT_INLINE struct sljit_const * sljit_get_first_const ( struct sljit_compiler * compiler )
```

**Native result:** `SLJIT_INLINE struct sljit_const *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_get_first_const(compiler := input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2579](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2579)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5a839b5f4ebd55b6"></a>
## `sljit_get_first_jump`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |

```c
static SLJIT_INLINE struct sljit_jump * sljit_get_first_jump ( struct sljit_compiler * compiler )
```

**Native result:** `SLJIT_INLINE struct sljit_jump *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_get_first_jump(compiler := input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2578](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2578)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d095412b00b097f6"></a>
## `sljit_get_first_label`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |

```c
static SLJIT_INLINE struct sljit_label * sljit_get_first_label ( struct sljit_compiler * compiler )
```

function перечисления меток/переходов/констант. Элементы в каждой группе нумеруются в порядке создания. Сериализация/десериализация сохраняет этот порядок для каждой группы. Например, пятая метка после десериализации относится к тому же местоположению машинного кода, что и пятая метка до сериализации.

**Native result:** `SLJIT_INLINE struct sljit_label *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_get_first_label(compiler := input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2572](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2572) · [sljitLir.h:2577](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2577)


<a id="method-capi_406080f344b99a1e"></a>
## `sljit_get_generated_code_size`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |

```c
static SLJIT_INLINE sljit_uw sljit_get_generated_code_size ( struct sljit_compiler * compiler )
```

С помощью этой function можно получить информацию о потреблении исполняемой memory сгенерированного кода. Возвращаемое значение можно использовать в статистических целях.

Перед успешной генерацией кода эта function возвращает 0.

**Native result:** `SLJIT_INLINE sljit_uw`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_get_generated_code_size(compiler := input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:748](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L748) · [sljitLir.h:752](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L752)


<a id="method-capi_aee8914cb283a0d3"></a>
## `sljit_get_jump_addr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `jump` | `struct sljit_jump *` | Параметр исходного C-объявления. |

```c
static SLJIT_INLINE sljit_uw sljit_get_jump_addr ( struct sljit_jump * jump )
```

Возвращает address инструкций перехода и константы после вызова sljit_generate_code и до освобождения compiler с помощью sljit_free_compiler. Рекомендуется сохранить эти address в другом месте до вызова sljit_free_compiler.

**Native result:** `SLJIT_INLINE sljit_uw`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_get_jump_addr(jump := input_jump)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2483](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2483) · [sljitLir.h:2487](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2487)


<a id="method-capi_0f1a0192338594a0"></a>
## `sljit_get_label_abs_addr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `label` | `struct sljit_label *` | Параметр исходного C-объявления. |

```c
static SLJIT_INLINE sljit_uw sljit_get_label_abs_addr ( struct sljit_label * label )
```

**Native result:** `SLJIT_INLINE sljit_uw`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_get_label_abs_addr(label := input_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2478](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2478)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1d168eeab7ab7dd9"></a>
## `sljit_get_label_addr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `label` | `struct sljit_label *` | Параметр исходного C-объявления. |

```c
static SLJIT_INLINE sljit_uw sljit_get_label_addr ( struct sljit_label * label )
```

Возвращает address метки после вызова sljit_generate_code и до освобождения compiler с помощью sljit_free_compiler. Рекомендуется сохранить эти address в другом месте до вызова sljit_free_compiler.

Адрес, возвращаемый sljit_get_label_addr, подходит для цели перехода/вызова, а адрес, возвращаемый sljit_get_label_abs_addr, подходит для чтения memory.

**Native result:** `SLJIT_INLINE sljit_uw`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_get_label_addr(label := input_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2468](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2468) · [sljitLir.h:2476](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2476)


<a id="method-capi_3e1db3cf0361fb88"></a>
## `sljit_get_label_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `label` | `struct sljit_label *` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_uw sljit_get_label_index ( struct sljit_label * label )
```

Каждой метке присваивается номер, начинающийся с 0, который представляет index ее создания. Первая метка, созданная compiler, имеет index 0, вторая — index 1, третья — index 2 и так далее. Возвращаемое значение не указано после вызова sljit_generate_code().

Рекомендуется использовать эту function для получения index создания метки, поскольку sljit_emit_label() может вернуть последнюю метку, если с момента последнего вызова sljit_emit_label() код не был сгенерирован.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_uw`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_get_label_index(label := input_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2585](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2585) · [sljitLir.h:2594](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2594)


<a id="method-capi_a59a49327611f990"></a>
## `sljit_get_local_base`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `dst` | `sljit_s32` | Параметр исходного C-объявления. |
| `dstw` | `sljit_sw` | Параметр исходного C-объявления. |
| `offset` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_get_local_base ( struct sljit_compiler * compiler , sljit_s32 dst , sljit_sw dstw , sljit_sw offset )
```

Копирует базовый адрес SLJIT_SP + offset в dst. offset может представлять начальный адрес значения в локальных данных (stack). offset не ограничено пределами локальных данных и может иметь любое значение. Например, если в stack хранится array byte со offset 0x40, а R0 содержит offset элемента array плюс 0x120, этот элемент можно изменить двумя инструкциями SLJIT:

sljit_get_local_base(compiler, SLJIT_R1, 0, 0x40 - 0x120); sljit_emit_op1(compiler, SLJIT_MOV_U8, SLJIT_MEM2(SLJIT_R1, SLJIT_R0), 0, SLJIT_IMM, 0x5);

flag: - (может уничтожить flag)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_get_local_base(compiler := input_compiler; dst := input_dst; dstw := input_dstw; offset := input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2427](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2427) · [sljitLir.h:2438](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2438)


<a id="method-capi_15e35a565499d4c7"></a>
## `sljit_get_next_const`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `const_` | `struct sljit_const *` | Параметр исходного C-объявления. |

```c
static SLJIT_INLINE struct sljit_const * sljit_get_next_const ( struct sljit_const * const_ )
```

**Native result:** `SLJIT_INLINE struct sljit_const *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_get_next_const(const_ := input_const_)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2583](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2583)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2f7cc0cfca1c0862"></a>
## `sljit_get_next_jump`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `jump` | `struct sljit_jump *` | Параметр исходного C-объявления. |

```c
static SLJIT_INLINE struct sljit_jump * sljit_get_next_jump ( struct sljit_jump * jump )
```

**Native result:** `SLJIT_INLINE struct sljit_jump *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_get_next_jump(jump := input_jump)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2582](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2582)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0f5e97140ac38178"></a>
## `sljit_get_next_label`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `label` | `struct sljit_label *` | Параметр исходного C-объявления. |

```c
static SLJIT_INLINE struct sljit_label * sljit_get_next_label ( struct sljit_label * label )
```

**Native result:** `SLJIT_INLINE struct sljit_label *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_get_next_label(label := input_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2581](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2581)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_33ffb3378d7e33f7"></a>
## `sljit_get_platform_name`

### Аргументы

Без аргументов.

```c
SLJIT_API_FUNC_ATTRIBUTE const char * sljit_get_platform_name ( void )
```

Получите удобочитаемое имя платформы. Может быть полезно на таких платформах, как ARM, где function ARM и Thumb2 могут быть смешаны, и полезно знать type генератора кода.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE const char *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_get_platform_name()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sljitLir.h:2668](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2668) · [sljitLir.h:2671](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2671)


<a id="method-capi_c1043f8d4f46cc27"></a>
## `sljit_get_register_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `type` | `sljit_s32` | Параметр исходного C-объявления. |
| `reg` | `sljit_s32` | Параметр исходного C-объявления. |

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

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_get_register_index(type := input_type; reg := input_reg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2512](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2512) · [sljitLir.h:2527](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2527)


<a id="method-capi_fa5718aae5b7d38b"></a>
## `sljit_has_cpu_feature`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `feature_type` | `sljit_s32` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_has_cpu_feature ( sljit_s32 feature_type )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_has_cpu_feature(feature_type := input_feature_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:816](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L816)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_20f5537baa7c3a08"></a>
## `sljit_jump_get_label`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `jump` | `struct sljit_jump *` | Параметр исходного C-объявления. |

```c
static SLJIT_INLINE struct sljit_label * sljit_jump_get_label ( struct sljit_jump * jump )
```

**Native result:** `SLJIT_INLINE struct sljit_label *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_jump_get_label(jump := input_jump)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2601](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2601)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b4def31a1a0d27b6"></a>
## `sljit_jump_get_target`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `jump` | `struct sljit_jump *` | Параметр исходного C-объявления. |

```c
static SLJIT_INLINE sljit_uw sljit_jump_get_target ( struct sljit_jump * jump )
```

**Native result:** `SLJIT_INLINE sljit_uw`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_jump_get_target(jump := input_jump)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2603](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2603)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2fd3eb74e4e623bc"></a>
## `sljit_jump_has_label`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `jump` | `struct sljit_jump *` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_jump_has_label ( struct sljit_jump * jump )
```

function sljit_jump_has_label() и sljit_jump_has_target() возвращают ненулевое значение, если для перехода установлена метка или цель соответственно. Оба могут вернуться с нулевым значением. Две другие function возвращают значение, присвоенное переходу.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_jump_has_label(jump := input_jump)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2596](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2596) · [sljitLir.h:2600](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2600)


<a id="method-capi_32cc30e5e6f91921"></a>
## `sljit_jump_has_target`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `jump` | `struct sljit_jump *` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_jump_has_target ( struct sljit_jump * jump )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_jump_has_target(jump := input_jump)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2602](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2602)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2d956b71920baa4d"></a>
## `sljit_jump_is_mov_addr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `jump` | `struct sljit_jump *` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_jump_is_mov_addr ( struct sljit_jump * jump )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_jump_is_mov_addr(jump := input_jump)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2604](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2604)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a79ca1cd787517cf"></a>
## `sljit_read_only_buffer_end_writing`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `addr` | `sljit_uw` | Параметр исходного C-объявления. |
| `size` | `sljit_uw` | Параметр исходного C-объявления. |
| `executable_offset` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_read_only_buffer_end_writing ( sljit_uw addr , sljit_uw size , sljit_sw executable_offset )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_read_only_buffer_end_writing(addr := input_addr; size := input_size; executable_offset := input_executable_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2499](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2499)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ce2eda03dea317c4"></a>
## `sljit_read_only_buffer_start_writing`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `addr` | `sljit_uw` | Параметр исходного C-объявления. |
| `size` | `sljit_uw` | Параметр исходного C-объявления. |
| `executable_offset` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE void * sljit_read_only_buffer_start_writing ( sljit_uw addr , sljit_uw size , sljit_sw executable_offset )
```

Одновременно доступен для записи только один buffer, поэтому sljit_read_only_buffer_end_writing() необходимо вызвать перед повторным вызовом sljit_read_only_buffer_start_writing().

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_read_only_buffer_start_writing(addr := input_addr; size := input_size; executable_offset := input_executable_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2496](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2496) · [sljitLir.h:2498](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2498)


<a id="method-capi_e2201e439a5d8198"></a>
## `sljit_serialize_compiler`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `options` | `sljit_s32` | Параметр исходного C-объявления. |
| `size` | `sljit_uw *` | Параметр исходного C-объявления. |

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

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_uw *`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_serialize_compiler(compiler := input_compiler; options := input_options; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2612](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2612) · [sljitLir.h:2634](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2634)


<a id="method-capi_7c032810fffdca05"></a>
## `sljit_set_compiler_memory_error`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_compiler_memory_error ( struct sljit_compiler * compiler )
```

Устанавливает error code compiler SLJIT_ERR_ALLOC_FAILED, за исключением случаев, когда ошибка была обнаружена ранее. После установки error code compiler ведет себя так, как если бы ошибка выделения произошла во время вызова function SLJIT. Это может значительно упростить проверку ошибок, поскольку достаточно проверить состояние compiler после компиляции кода.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_set_compiler_memory_error(compiler := input_compiler)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:682](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L682) · [sljitLir.h:688](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L688)


<a id="method-capi_2cd05aab0b797262"></a>
## `sljit_set_const`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `addr` | `sljit_uw` | Параметр исходного C-объявления. |
| `op` | `sljit_s32` | Параметр исходного C-объявления. |
| `new_constant` | `sljit_sw` | Параметр исходного C-объявления. |
| `executable_offset` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_const ( sljit_uw addr , sljit_s32 op , sljit_sw new_constant , sljit_sw executable_offset )
```

Для кода операции должно быть установлено то же значение, которое было передано в sljit_emit_const.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_set_const(addr := input_addr; op := input_op; new_constant := input_new_constant; executable_offset := input_executable_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2493](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2493) · [sljitLir.h:2494](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2494)


<a id="method-capi_0e16c90d30ed64b3"></a>
## `sljit_set_context`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `options` | `sljit_s32` | Параметр исходного C-объявления. |
| `arg_types` | `sljit_s32` | Параметр исходного C-объявления. |
| `scratches` | `sljit_s32` | Параметр исходного C-объявления. |
| `saveds` | `sljit_s32` | Параметр исходного C-объявления. |
| `local_size` | `sljit_s32` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_set_context ( struct sljit_compiler * compiler , sljit_s32 options , sljit_s32 arg_types , sljit_s32 scratches , sljit_s32 saveds , sljit_s32 local_size )
```

compiler SLJIT имеет текущий context (который содержит размер локального стекового пространства, количество используемых регистров и т. д.), который инициализируется sljit_emit_enter. Некоторым function (например, sljit_emit_return) требуется этот context, чтобы иметь возможность генерировать соответствующий код. Однако некоторые фрагменты кода (скомпилированные отдельно) могут не иметь нормальной точки входа, поэтому их context неизвестен compiler.

sljit_set_context и sljit_emit_enter имеют одинаковые argument, но sljit_set_context не генерирует никакого машинного кода.

Примечание. Каждый вызов sljit_emit_enter и sljit_set_context перезаписывает предыдущий context.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_set_context(compiler := input_compiler; options := input_options; arg_types := input_arg_types; scratches := input_scratches; saveds := input_saveds; local_size := input_local_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:941](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L941) · [sljitLir.h:954](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L954)


<a id="method-capi_bfc39a8d1d233241"></a>
## `sljit_set_current_flags`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `compiler` | `struct sljit_compiler *` | Параметр исходного C-объявления. |
| `current_flags` | `sljit_s32` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_current_flags ( struct sljit_compiler * compiler , sljit_s32 current_flags )
```

Определите доступные на данный момент flag состояния CPU. Обычно он используется после операций sljit_emit_label или sljit_emit_op_custom, чтобы определить, какие flag состояния CPU доступны.

current_flags должен быть допустимой комбинацией констант SLJIT_SET_* и SLJIT_CURRENT_FLAGS_*.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_set_current_flags(compiler := input_compiler; current_flags := input_current_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2558](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2558) · [sljitLir.h:2565](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2565)


<a id="method-capi_97843b57a7cf1127"></a>
## `sljit_set_function_context`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `func_ptr` | `void * *` | Параметр исходного C-объявления. |
| `context` | `struct sljit_function_context *` | Параметр исходного C-объявления. |
| `addr` | `sljit_uw` | Параметр исходного C-объявления. |
| `func` | `void ( * ) ( void )` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_function_context ( void * * func_ptr , struct sljit_function_context * context , sljit_uw addr , void ( * func ) ( void ) )
```

Заполните argument context, используя адрес и function. Если func_ptr равен NULL, он не будет установлен в адрес context. Если addr равен NULL, адрес function также берется из pointer function.

сдвиг > 0

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_set_function_context(func_ptr := input_func_ptr; context := input_context; addr := input_addr; func := input_func)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitNativePPC_common.c:270](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitNativePPC_common.c#L270) · [sljitLir.h:2768](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2768) · [sljitLir.h:2771](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2771)


<a id="method-capi_47e5e6375a190554"></a>
## `sljit_set_jump_addr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `addr` | `sljit_uw` | Параметр исходного C-объявления. |
| `new_target` | `sljit_uw` | Параметр исходного C-объявления. |
| `executable_offset` | `sljit_sw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_jump_addr ( sljit_uw addr , sljit_uw new_target , sljit_sw executable_offset )
```

Для выполнения динамических модификаций кода требуются только адрес и исполняемое offset. См. function sljit_get_executable_offset.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_set_jump_addr(addr := input_addr; new_target := input_new_target; executable_offset := input_executable_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2490](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2490) · [sljitLir.h:2492](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2492)


<a id="method-capi_4c91f95f854e2630"></a>
## `sljit_set_label`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `jump` | `struct sljit_jump *` | Параметр исходного C-объявления. |
| `label` | `struct sljit_label *` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_label ( struct sljit_jump * jump , struct sljit_label * label )
```

Установите пункт назначения перехода на эту метку.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_set_label(jump := input_jump; label := input_label)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1916](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1916) · [sljitLir.h:1917](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1917)


<a id="method-capi_d811d6781fc64e0e"></a>
## `sljit_set_target`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `jump` | `struct sljit_jump *` | Параметр исходного C-объявления. |
| `target` | `sljit_uw` | Параметр исходного C-объявления. |

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_target ( struct sljit_jump * jump , sljit_uw target )
```

Установите адрес назначения перехода на эту метку.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_set_target(jump := input_jump; target := input_target)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:1918](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1918) · [sljitLir.h:1919](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1919)


<a id="method-capi_118ab28167165076"></a>
## `sljit_stack_resize`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `stack` | `struct sljit_stack *` | Параметр исходного C-объявления. |
| `new_start` | `sljit_u8 *` | Параметр исходного C-объявления. |
| `extra_allocation` | `sljit_uw` | Параметр исходного C-объявления. |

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

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_u8 * SLJIT_FUNC`.

**Форма вызова:**

```lm2
code\jit\sljit\sljit_stack_resize(stack := input_stack; new_start := input_new_start; extra_allocation := input_extra_allocation)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sljitLir.h:2719](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2719) · [sljitLir.h:2743](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2743)
