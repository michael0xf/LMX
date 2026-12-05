# Генерация машинного кода

Генерация машинного кода — библиотека SLJIT.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `code\jit`.

JIT строит машинный код во время работы программы. Создайте объект компилятора, задайте входы и рабочие регистры, добавьте инструкции и переходы, затем получите готовый код. Память компилятора и память готового кода освобождаются отдельно.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SLJIT | [Справка](../../docs/core_catalog/bindings/base_sljit.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_sljit.lm3) | Переносимая низкоуровневая JIT-генерация через объект компилятора. |

## Содержание

- [Генерация инструкций](#purpose-instructions)
- [Переходы, вызовы и метки](#purpose-flow)
- [Регистры, стек и константы](#purpose-registers)
- [Код, память и исполнение](#purpose-code)
- [Возможности и диагностика](#purpose-configuration)

<a id="purpose-instructions"></a>
## Генерация инструкций

Emit-методы добавляют инструкции в текущий компилятор. Выберите форму по виду операндов: целые, вещественные, память или SIMD.

### Переходы, вызовы и возврат

Переходы связываются с метками или адресами; return завершает сгенерированный вызов.

| Аргументы | Назначение и применение |
| --- | --- |
| `compiler`, `alignment` | `compiler` — построитель кода. `alignment` задаётся SLJIT_LABEL_ALIGN_*: значение 0 соответствует одному байту, 1 — двум, 2 — четырём; это показатель степени 2. |
| `buffers` | Необязательная связная цепочка описаний буферов размещается после метки; каждый получает отдельный участок и метку адреса. |
| `jump` | `jump` — ранее созданное описание перехода; jump_is_mov_addr проверяет, создано ли оно операцией mov_addr. |

- [`code\jit\sljit_emit_aligned_label`](../../docs/core_catalog/bindings/base_sljit.lm3#L988)
- [`code\jit\sljit_jump_is_mov_addr`](../../docs/core_catalog/bindings/base_sljit.lm3#L2055)

### SIMD и атомарный доступ

SIMD обрабатывает несколько элементов регистра, а атомарные формы задают отдельные операции доступа к памяти.

| Аргументы | Назначение и применение |
| --- | --- |
| `compiler` | Построитель, в который добавляется машинная инструкция. |
| `op`, `type` | Код операции и флаги `SLJIT_*`: вид инструкции, разрядность и выбранный режим. |
| `src`, `srcw`, `srcdst`, `srcdstw`, `src2`, `src2w`, `dst`, `dstw` | Пары `src/srcw`, `dst/dstw` и аналогичные задают регистр, адрес памяти либо непосредственное значение. Дополнительное слово хранит значение или смещение; назначение выбирается среди допустимых для инструкции регистров и адресов. |
| `dst_reg`, `mem_reg`, `src_reg`, `temp_reg` | В атомарных операциях `mem_reg` содержит адрес памяти, `dst_reg` получает прочитанное значение; `src_reg` задаёт записываемое, `temp_reg` — временный регистр. |
| `vreg`, `dst_vreg`, `src1_vreg`, `lane_index`, `src_lane_index` | Векторные регистры источника/назначения и индексы их элементов. Флаги SIMD задают размер регистра и элемента; у `lane_mov` флаг STORE выбирает передачу из векторного регистра. |

- [`code\jit\sljit_emit_atomic_load`](../../docs/core_catalog/bindings/base_sljit.lm3#L1002)
- [`code\jit\sljit_emit_atomic_store`](../../docs/core_catalog/bindings/base_sljit.lm3#L1017)
- [`code\jit\sljit_emit_simd_extend`](../../docs/core_catalog/bindings/base_sljit.lm3#L1622)
- [`code\jit\sljit_emit_simd_lane_mov`](../../docs/core_catalog/bindings/base_sljit.lm3#L1638)
- [`code\jit\sljit_emit_simd_lane_replicate`](../../docs/core_catalog/bindings/base_sljit.lm3#L1655)
- [`code\jit\sljit_emit_simd_mov`](../../docs/core_catalog/bindings/base_sljit.lm3#L1671)
- [`code\jit\sljit_emit_simd_op2`](../../docs/core_catalog/bindings/base_sljit.lm3#L1687)
- [`code\jit\sljit_emit_simd_replicate`](../../docs/core_catalog/bindings/base_sljit.lm3#L1704)
- [`code\jit\sljit_emit_simd_sign`](../../docs/core_catalog/bindings/base_sljit.lm3#L1720)

### Целочисленные инструкции

Семейство задаёт операции над регистрами, непосредственными значениями и операндами памяти.

| Аргументы | Назначение и применение |
| --- | --- |
| `compiler` | Построитель, в который добавляется машинная инструкция. |
| `op`, `type` | Код операции и флаги `SLJIT_*`: вид инструкции, разрядность и выбранный режим. |
| `src`, `srcw`, `src1`, `src1w`, `src2`, `src2w`, `src3`, `src3w`, `dst`, `dstw`, `mem`, `memw` | Пары `src/srcw`, `dst/dstw` и аналогичные задают регистр, адрес памяти либо непосредственное значение. Дополнительное слово хранит значение или смещение; назначение выбирается среди допустимых для инструкции регистров и адресов. |
| `reg`, `dst_reg`, `src1_reg`, `src2_reg` | Номера регистров, читаемых или записываемых выбранной инструкцией; `dst_reg` — назначение. |
| `shift_arg` | Число битов сдвига второго операнда в `sljit_emit_op2_shift`: складываются `src1` и `src2 << shift_arg`. |
| `instruction`, `size` | Уже закодированная нативная инструкция и её длина в байтах для `emit_op_custom`. |

- [`code\jit\sljit_emit_cmp`](../../docs/core_catalog/bindings/base_sljit.lm3#L1047)
- [`code\jit\sljit_emit_mem`](../../docs/core_catalog/bindings/base_sljit.lm3#L1316)
- [`code\jit\sljit_emit_mem_update`](../../docs/core_catalog/bindings/base_sljit.lm3#L1332)
- [`code\jit\sljit_emit_op0`](../../docs/core_catalog/bindings/base_sljit.lm3#L1348)
- [`code\jit\sljit_emit_op1`](../../docs/core_catalog/bindings/base_sljit.lm3#L1361)
- [`code\jit\sljit_emit_op2`](../../docs/core_catalog/bindings/base_sljit.lm3#L1378)
- [`code\jit\sljit_emit_op2_shift`](../../docs/core_catalog/bindings/base_sljit.lm3#L1397)
- [`code\jit\sljit_emit_op2cmpz`](../../docs/core_catalog/bindings/base_sljit.lm3#L1417)
- [`code\jit\sljit_emit_op2r`](../../docs/core_catalog/bindings/base_sljit.lm3#L1436)
- [`code\jit\sljit_emit_op2u`](../../docs/core_catalog/bindings/base_sljit.lm3#L1454)
- [`code\jit\sljit_emit_op_addr`](../../docs/core_catalog/bindings/base_sljit.lm3#L1471)
- [`code\jit\sljit_emit_op_custom`](../../docs/core_catalog/bindings/base_sljit.lm3#L1486)
- [`code\jit\sljit_emit_op_dst`](../../docs/core_catalog/bindings/base_sljit.lm3#L1500)
- [`code\jit\sljit_emit_op_flags`](../../docs/core_catalog/bindings/base_sljit.lm3#L1515)
- [`code\jit\sljit_emit_op_src`](../../docs/core_catalog/bindings/base_sljit.lm3#L1531)
- [`code\jit\sljit_emit_select`](../../docs/core_catalog/bindings/base_sljit.lm3#L1587)
- [`code\jit\sljit_emit_shift_into`](../../docs/core_catalog/bindings/base_sljit.lm3#L1604)

### Вещественные инструкции

Эти варианты используют вещественные регистры, значения и сравнения.

| Аргументы | Назначение и применение |
| --- | --- |
| `compiler` | Построитель, в который добавляется машинная инструкция. |
| `op`, `type` | Код операции и флаги `SLJIT_*`: вид инструкции, разрядность и выбранный режим. |
| `src`, `srcw`, `src1`, `src1w`, `src2`, `src2w`, `dst`, `dstw`, `mem`, `memw` | Пары `src/srcw`, `dst/dstw` и аналогичные задают регистр, адрес памяти либо непосредственное значение. Дополнительное слово хранит значение или смещение; назначение выбирается среди допустимых для инструкции регистров и адресов. |
| `freg`, `dst_freg`, `src2_freg`, `reg` | Вещественные регистры и целочисленный регистр для копирования представления; `dst_freg` получает результат. В загрузке/записи направление выбирается флагами операции. |

- [`code\jit\sljit_emit_fcmp`](../../docs/core_catalog/bindings/base_sljit.lm3#L1097)
- [`code\jit\sljit_emit_fcopy`](../../docs/core_catalog/bindings/base_sljit.lm3#L1114)
- [`code\jit\sljit_emit_fmem`](../../docs/core_catalog/bindings/base_sljit.lm3#L1129)
- [`code\jit\sljit_emit_fmem_update`](../../docs/core_catalog/bindings/base_sljit.lm3#L1145)
- [`code\jit\sljit_emit_fop1`](../../docs/core_catalog/bindings/base_sljit.lm3#L1161)
- [`code\jit\sljit_emit_fop2`](../../docs/core_catalog/bindings/base_sljit.lm3#L1178)
- [`code\jit\sljit_emit_fop2r`](../../docs/core_catalog/bindings/base_sljit.lm3#L1197)
- [`code\jit\sljit_emit_fselect`](../../docs/core_catalog/bindings/base_sljit.lm3#L1215)

<a id="purpose-flow"></a>
## Переходы, вызовы и метки

Метка фиксирует позицию кода, а переход или вызов связывается с ней либо с адресом назначения.

Переходы связываются с метками или адресами; return завершает сгенерированный вызов.

| Аргументы | Назначение и применение |
| --- | --- |
| `compiler` | Построитель, в который добавляется машинная инструкция. |
| `op`, `type` | Код операции и флаги `SLJIT_*`: вид инструкции, разрядность и выбранный режим. |
| `src`, `srcw` | Регистр/адрес цели косвенного вызова или перехода либо возвращаемое значение; `srcw` дополняет выбранную адресацию. |
| `jump`, `label` | Описание перехода и метка внутри строящегося кода. `set_label` связывает их; функции `get_next_*` обходят описания. |
| `addr`, `new_target`, `executable_offset` | Адрес изменяемого перехода, новый адрес цели и смещение исполняемого отображения относительно доступного для записи. |
| `arg_types` | Сигнатура вызова: тип результата и типы аргументов, закодированные через `SLJIT_ARGS*`. |

- [`code\jit\sljit_get_first_jump`](../../docs/core_catalog/bindings/base_sljit.lm3#L1836)
- [`code\jit\sljit_get_first_label`](../../docs/core_catalog/bindings/base_sljit.lm3#L1848)
- [`code\jit\sljit_get_jump_addr`](../../docs/core_catalog/bindings/base_sljit.lm3#L1872)
- [`code\jit\sljit_get_label_abs_addr`](../../docs/core_catalog/bindings/base_sljit.lm3#L1884)
- [`code\jit\sljit_get_label_addr`](../../docs/core_catalog/bindings/base_sljit.lm3#L1896)
- [`code\jit\sljit_get_label_index`](../../docs/core_catalog/bindings/base_sljit.lm3#L1908)
- [`code\jit\sljit_get_next_jump`](../../docs/core_catalog/bindings/base_sljit.lm3#L1947)
- [`code\jit\sljit_get_next_label`](../../docs/core_catalog/bindings/base_sljit.lm3#L1959)
- [`code\jit\sljit_jump_get_label`](../../docs/core_catalog/bindings/base_sljit.lm3#L2007)
- [`code\jit\sljit_jump_get_target`](../../docs/core_catalog/bindings/base_sljit.lm3#L2019)
- [`code\jit\sljit_jump_has_label`](../../docs/core_catalog/bindings/base_sljit.lm3#L2031)
- [`code\jit\sljit_jump_has_target`](../../docs/core_catalog/bindings/base_sljit.lm3#L2043)
- [`code\jit\sljit_set_jump_addr`](../../docs/core_catalog/bindings/base_sljit.lm3#L2181)
- [`code\jit\sljit_set_label`](../../docs/core_catalog/bindings/base_sljit.lm3#L2195)
- [`code\jit\sljit_emit_call`](../../docs/core_catalog/bindings/base_sljit.lm3#L1033)
- [`code\jit\sljit_emit_icall`](../../docs/core_catalog/bindings/base_sljit.lm3#L1260)
- [`code\jit\sljit_emit_ijump`](../../docs/core_catalog/bindings/base_sljit.lm3#L1276)
- [`code\jit\sljit_emit_jump`](../../docs/core_catalog/bindings/base_sljit.lm3#L1291)
- [`code\jit\sljit_emit_label`](../../docs/core_catalog/bindings/base_sljit.lm3#L1304)
- [`code\jit\sljit_emit_return`](../../docs/core_catalog/bindings/base_sljit.lm3#L1546)
- [`code\jit\sljit_emit_return_to`](../../docs/core_catalog/bindings/base_sljit.lm3#L1561)
- [`code\jit\sljit_emit_return_void`](../../docs/core_catalog/bindings/base_sljit.lm3#L1575)

<a id="purpose-registers"></a>
## Регистры, стек и константы

Контекст вызова задаёт доступные регистры и стек, а константы и адреса передают необходимые значения в код.

| Аргументы | Назначение и применение |
| --- | --- |
| `compiler` | Построитель, в который добавляется машинная инструкция. |
| `op`, `type`, `options` | Код операции и флаги `SLJIT_*`: вид инструкции, разрядность и выбранный режим. |
| `dst`, `dstw`, `reg`, `freg`, `value` | Назначение и регистры; `value` задаёт вещественную константу для `emit_fset32/64`. `dstw` дополняет адресацию назначения. |
| `const_`, `addr`, `new_constant`, `executable_offset`, `jump`, `target`, `init_value` | Описание или адрес константы/перехода и записываемое значение/цель. `executable_offset` связывает доступное для записи и исполняемое отображения. |
| `arg_types`, `scratches`, `saveds`, `local_size`, `offset` | Сигнатура функции, числа рабочих и сохраняемых регистров, размер локальной области в байтах; `offset` в `get_local_base` — смещение внутри этой области. |
| `stack`, `start_size`, `max_size`, `new_start`, `extra_allocation`, `allocator_data` | Стек SLJIT, начальный/предельный размеры и резерв в байтах, новая начальная граница при resize; `allocator_data` передаётся выделителю. |
| `func_ptr`, `context`, `func` | `set_function_context` заполняет `context` по адресу `addr` и функции `func`; `func_ptr`, если передан, получает адрес этого описания. |

- [`code\jit\sljit_allocate_stack`](../../docs/core_catalog/bindings/base_sljit.lm3#L885)
- [`code\jit\sljit_free_stack`](../../docs/core_catalog/bindings/base_sljit.lm3#L1761)
- [`code\jit\sljit_get_const_addr`](../../docs/core_catalog/bindings/base_sljit.lm3#L1800)
- [`code\jit\sljit_get_first_const`](../../docs/core_catalog/bindings/base_sljit.lm3#L1824)
- [`code\jit\sljit_get_local_base`](../../docs/core_catalog/bindings/base_sljit.lm3#L1920)
- [`code\jit\sljit_get_next_const`](../../docs/core_catalog/bindings/base_sljit.lm3#L1935)
- [`code\jit\sljit_get_register_index`](../../docs/core_catalog/bindings/base_sljit.lm3#L1982)
- [`code\jit\sljit_set_const`](../../docs/core_catalog/bindings/base_sljit.lm3#L2121)
- [`code\jit\sljit_set_context`](../../docs/core_catalog/bindings/base_sljit.lm3#L2136)
- [`code\jit\sljit_set_function_context`](../../docs/core_catalog/bindings/base_sljit.lm3#L2166)
- [`code\jit\sljit_set_target`](../../docs/core_catalog/bindings/base_sljit.lm3#L2208)
- [`code\jit\sljit_stack_resize`](../../docs/core_catalog/bindings/base_sljit.lm3#L2221)
- [`code\jit\sljit_emit_const`](../../docs/core_catalog/bindings/base_sljit.lm3#L1064)
- [`code\jit\sljit_emit_enter`](../../docs/core_catalog/bindings/base_sljit.lm3#L1080)
- [`code\jit\sljit_emit_fset32`](../../docs/core_catalog/bindings/base_sljit.lm3#L1232)
- [`code\jit\sljit_emit_fset64`](../../docs/core_catalog/bindings/base_sljit.lm3#L1246)

<a id="purpose-code"></a>
## Код, память и исполнение

После добавления инструкций получают исполняемый блок. Его память сохраняют на время вызовов и освобождают отдельно от компилятора.

| Аргументы | Назначение и применение |
| --- | --- |
| `compiler`, `allocator_data`, `user_data` | `compiler` хранит строящийся код; `allocator_data` передаётся его allocator, `user_data` — отдельные данные приложения. `free_compiler` освобождает `compiler`. |
| `size` | В alloc_memory это размер в байтах: до 64 на 32-битной системе и до 128 на 64-битной. Полученная память принадлежит `compiler`. |
| `buffer`, `size`, `options` | Serialize возвращает новый буфер и записывает размер в байтах через `size`; `options` — SLJIT_SERIALIZE_*. Deserialize читает этот `buffer` заданного размер в байтах и требует `options` = 0. |
| `code`, `exec_allocator_data` | `generate_code` возвращает исполняемый код; `options` выбирает SLJIT_GENERATE_CODE_*. `exec_allocator_data` относится к allocator исполняемой памяти и передаётся также в free_code. |
| `verbose` | Поток FILE для диагностического вывода; NULL отключает вывод. |

- [`code\jit\sljit_alloc_memory`](../../docs/core_catalog/bindings/base_sljit.lm3#L872)
- [`code\jit\sljit_compiler_get_allocator_data`](../../docs/core_catalog/bindings/base_sljit.lm3#L911)
- [`code\jit\sljit_compiler_get_user_data`](../../docs/core_catalog/bindings/base_sljit.lm3#L923)
- [`code\jit\sljit_compiler_set_user_data`](../../docs/core_catalog/bindings/base_sljit.lm3#L935)
- [`code\jit\sljit_compiler_verbose`](../../docs/core_catalog/bindings/base_sljit.lm3#L948)
- [`code\jit\sljit_create_compiler`](../../docs/core_catalog/bindings/base_sljit.lm3#L961)
- [`code\jit\sljit_deserialize_compiler`](../../docs/core_catalog/bindings/base_sljit.lm3#L973)
- [`code\jit\sljit_free_code`](../../docs/core_catalog/bindings/base_sljit.lm3#L1736)
- [`code\jit\sljit_free_compiler`](../../docs/core_catalog/bindings/base_sljit.lm3#L1749)
- [`code\jit\sljit_free_unused_memory_exec`](../../docs/core_catalog/bindings/base_sljit.lm3#L865)
- [`code\jit\sljit_generate_code`](../../docs/core_catalog/bindings/base_sljit.lm3#L1774)
- [`code\jit\sljit_get_compiler_error`](../../docs/core_catalog/bindings/base_sljit.lm3#L1788)
- [`code\jit\sljit_get_executable_offset`](../../docs/core_catalog/bindings/base_sljit.lm3#L1812)
- [`code\jit\sljit_get_generated_code_size`](../../docs/core_catalog/bindings/base_sljit.lm3#L1860)
- [`code\jit\sljit_serialize_compiler`](../../docs/core_catalog/bindings/base_sljit.lm3#L2095)
- [`code\jit\sljit_set_compiler_memory_error`](../../docs/core_catalog/bindings/base_sljit.lm3#L2109)

<a id="example-capi_b9a63a4225f0c477"></a>
### Пример: `code\jit\sljit_get_compiler_error`

Проверка нового компилятора до выдачи первой инструкции.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_sljit\capi_b9a63a4225f0c477(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `compiler` | Успешно выделенный `sljit_compiler`, в который ещё не добавлены операции и не внесена ошибка вручную. |

Условия примера:

- Создайте компилятор для поддерживаемого целевого профиля, сохраняйте его до завершения запроса и затем освободите.
- Декодируйте `SLJIT_INLINE sljit_s32` по его знаковому 32-битному ABI. Декоратор объявления не образует новый скалярный тип.

В проверке примера ожидается: `0`.

[Пример на LMX](../../docs/core_catalog/bindings/base_sljit.help.lmx#L50) · [Тест на LMX](../../docs/core_catalog/bindings/base_sljit.help.lmx#L72)


<a id="purpose-configuration"></a>
## Возможности и диагностика

Проверяйте состояние компилятора и поддержку нужных инструкций перед использованием выбранного варианта кода.

| Аргументы | Назначение и применение |
| --- | --- |
| `type`, `feature_type` | `type` выбирает сравнение для cmp_info; `feature_type` — свойство CPU для has_cpu_feature. `get_platform_name` вызывается без аргументов и возвращает имя платформы. |
| `compiler`, `current_flags` | `set_current_flags` сообщает `compiler`, какие flags уже установлены перед следующим использованием. |
| `addr`, `size`, `executable_offset` | Адрес и размер в байтах выбирают буфер только для чтения; `executable_offset` связывает записываемое и исполняемое отображения. Пара start_writing → end_writing разрешает изменение одного буфера за раз. |

- [`code\jit\sljit_cmp_info`](../../docs/core_catalog/bindings/base_sljit.lm3#L899)
- [`code\jit\sljit_get_platform_name`](../../docs/core_catalog/bindings/base_sljit.lm3#L1971)
- [`code\jit\sljit_has_cpu_feature`](../../docs/core_catalog/bindings/base_sljit.lm3#L1995)
- [`code\jit\sljit_read_only_buffer_end_writing`](../../docs/core_catalog/bindings/base_sljit.lm3#L2067)
- [`code\jit\sljit_read_only_buffer_start_writing`](../../docs/core_catalog/bindings/base_sljit.lm3#L2081)
- [`code\jit\sljit_set_current_flags`](../../docs/core_catalog/bindings/base_sljit.lm3#L2153)

[Все группы операторов](../operators.ru.md)
