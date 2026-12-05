# Генерация машинного кода

Генерация машинного кода — библиотека SLJIT.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `code\jit`.

JIT строит машинный код во время работы программы. Создайте объект компилятора, задайте входы и рабочие регистры, добавьте инструкции и переходы, затем получите готовый код. Память компилятора и память готового кода освобождаются отдельно.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SLJIT | [Справка](../../docs/core_catalog/bindings/base_sljit.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/code.lm2#L763) | Переносимая низкоуровневая JIT-генерация через объект компилятора. |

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

- [`code\jit\sljit_emit_aligned_label`](../../docs/core_catalog/bindings/code.lm2#L1373)
- [`code\jit\sljit_jump_is_mov_addr`](../../docs/core_catalog/bindings/code.lm2#L1684)

### SIMD и атомарный доступ

SIMD обрабатывает несколько элементов регистра, а атомарные формы задают отдельные операции доступа к памяти.

| Аргументы | Назначение и применение |
| --- | --- |
| `compiler` | Построитель, в который добавляется машинная инструкция. |
| `op`, `type` | Код операции и флаги `SLJIT_*`: вид инструкции, разрядность и выбранный режим. |
| `src`, `srcw`, `srcdst`, `srcdstw`, `src2`, `src2w`, `dst`, `dstw` | Пары `src/srcw`, `dst/dstw` и аналогичные задают регистр, адрес памяти либо непосредственное значение. Дополнительное слово хранит значение или смещение; назначение выбирается среди допустимых для инструкции регистров и адресов. |
| `dst_reg`, `mem_reg`, `src_reg`, `temp_reg` | В атомарных операциях `mem_reg` содержит адрес памяти, `dst_reg` получает прочитанное значение; `src_reg` задаёт записываемое, `temp_reg` — временный регистр. |
| `vreg`, `dst_vreg`, `src1_vreg`, `lane_index`, `src_lane_index` | Векторные регистры источника/назначения и индексы их элементов. Флаги SIMD задают размер регистра и элемента; у `lane_mov` флаг STORE выбирает передачу из векторного регистра. |

- [`code\jit\sljit_emit_atomic_load`](../../docs/core_catalog/bindings/code.lm2#L1096)
- [`code\jit\sljit_emit_atomic_store`](../../docs/core_catalog/bindings/code.lm2#L938)
- [`code\jit\sljit_emit_simd_extend`](../../docs/core_catalog/bindings/code.lm2#L1032)
- [`code\jit\sljit_emit_simd_lane_mov`](../../docs/core_catalog/bindings/code.lm2#L1290)
- [`code\jit\sljit_emit_simd_lane_replicate`](../../docs/core_catalog/bindings/code.lm2#L1018)
- [`code\jit\sljit_emit_simd_mov`](../../docs/core_catalog/bindings/code.lm2#L1051)
- [`code\jit\sljit_emit_simd_op2`](../../docs/core_catalog/bindings/code.lm2#L1255)
- [`code\jit\sljit_emit_simd_replicate`](../../docs/core_catalog/bindings/code.lm2#L1037)
- [`code\jit\sljit_emit_simd_sign`](../../docs/core_catalog/bindings/code.lm2#L1004)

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

- [`code\jit\sljit_emit_cmp`](../../docs/core_catalog/bindings/code.lm2#L1270)
- [`code\jit\sljit_emit_mem`](../../docs/core_catalog/bindings/code.lm2#L985)
- [`code\jit\sljit_emit_mem_update`](../../docs/core_catalog/bindings/code.lm2#L990)
- [`code\jit\sljit_emit_op0`](../../docs/core_catalog/bindings/code.lm2#L794)
- [`code\jit\sljit_emit_op1`](../../docs/core_catalog/bindings/code.lm2#L1175)
- [`code\jit\sljit_emit_op2`](../../docs/core_catalog/bindings/code.lm2#L1313)
- [`code\jit\sljit_emit_op2_shift`](../../docs/core_catalog/bindings/code.lm2#L846)
- [`code\jit\sljit_emit_op2cmpz`](../../docs/core_catalog/bindings/code.lm2#L1318)
- [`code\jit\sljit_emit_op2r`](../../docs/core_catalog/bindings/code.lm2#L879)
- [`code\jit\sljit_emit_op2u`](../../docs/core_catalog/bindings/code.lm2#L1190)
- [`code\jit\sljit_emit_op_addr`](../../docs/core_catalog/bindings/code.lm2#L1078)
- [`code\jit\sljit_emit_op_custom`](../../docs/core_catalog/bindings/code.lm2#L1410)
- [`code\jit\sljit_emit_op_dst`](../../docs/core_catalog/bindings/code.lm2#L1083)
- [`code\jit\sljit_emit_op_flags`](../../docs/core_catalog/bindings/code.lm2#L924)
- [`code\jit\sljit_emit_op_src`](../../docs/core_catalog/bindings/code.lm2#L1122)
- [`code\jit\sljit_emit_select`](../../docs/core_catalog/bindings/code.lm2#L1240)
- [`code\jit\sljit_emit_shift_into`](../../docs/core_catalog/bindings/code.lm2#L895)

### Вещественные инструкции

Эти варианты используют вещественные регистры, значения и сравнения.

| Аргументы | Назначение и применение |
| --- | --- |
| `compiler` | Построитель, в который добавляется машинная инструкция. |
| `op`, `type` | Код операции и флаги `SLJIT_*`: вид инструкции, разрядность и выбранный режим. |
| `src`, `srcw`, `src1`, `src1w`, `src2`, `src2w`, `dst`, `dstw`, `mem`, `memw` | Пары `src/srcw`, `dst/dstw` и аналогичные задают регистр, адрес памяти либо непосредственное значение. Дополнительное слово хранит значение или смещение; назначение выбирается среди допустимых для инструкции регистров и адресов. |
| `freg`, `dst_freg`, `src2_freg`, `reg` | Вещественные регистры и целочисленный регистр для копирования представления; `dst_freg` получает результат. В загрузке/записи направление выбирается флагами операции. |

- [`code\jit\sljit_emit_fcmp`](../../docs/core_catalog/bindings/code.lm2#L1275)
- [`code\jit\sljit_emit_fcopy`](../../docs/core_catalog/bindings/code.lm2#L1109)
- [`code\jit\sljit_emit_fmem`](../../docs/core_catalog/bindings/code.lm2#L966)
- [`code\jit\sljit_emit_fmem_update`](../../docs/core_catalog/bindings/code.lm2#L971)
- [`code\jit\sljit_emit_fop1`](../../docs/core_catalog/bindings/code.lm2#L1170)
- [`code\jit\sljit_emit_fop2`](../../docs/core_catalog/bindings/code.lm2#L1308)
- [`code\jit\sljit_emit_fop2r`](../../docs/core_catalog/bindings/code.lm2#L863)
- [`code\jit\sljit_emit_fselect`](../../docs/core_catalog/bindings/code.lm2#L1225)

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

- [`code\jit\sljit_get_first_jump`](../../docs/core_catalog/bindings/code.lm2#L1592)
- [`code\jit\sljit_get_first_label`](../../docs/core_catalog/bindings/code.lm2#L1597)
- [`code\jit\sljit_get_jump_addr`](../../docs/core_catalog/bindings/code.lm2#L1654)
- [`code\jit\sljit_get_label_abs_addr`](../../docs/core_catalog/bindings/code.lm2#L1705)
- [`code\jit\sljit_get_label_addr`](../../docs/core_catalog/bindings/code.lm2#L1710)
- [`code\jit\sljit_get_label_index`](../../docs/core_catalog/bindings/code.lm2#L1715)
- [`code\jit\sljit_get_next_jump`](../../docs/core_catalog/bindings/code.lm2#L1659)
- [`code\jit\sljit_get_next_label`](../../docs/core_catalog/bindings/code.lm2#L1720)
- [`code\jit\sljit_jump_get_label`](../../docs/core_catalog/bindings/code.lm2#L1664)
- [`code\jit\sljit_jump_get_target`](../../docs/core_catalog/bindings/code.lm2#L1669)
- [`code\jit\sljit_jump_has_label`](../../docs/core_catalog/bindings/code.lm2#L1674)
- [`code\jit\sljit_jump_has_target`](../../docs/core_catalog/bindings/code.lm2#L1679)
- [`code\jit\sljit_set_jump_addr`](../../docs/core_catalog/bindings/code.lm2#L1459)
- [`code\jit\sljit_set_label`](../../docs/core_catalog/bindings/code.lm2#L1695)
- [`code\jit\sljit_emit_call`](../../docs/core_catalog/bindings/code.lm2#L1360)
- [`code\jit\sljit_emit_icall`](../../docs/core_catalog/bindings/code.lm2#L952)
- [`code\jit\sljit_emit_ijump`](../../docs/core_catalog/bindings/code.lm2#L1140)
- [`code\jit\sljit_emit_jump`](../../docs/core_catalog/bindings/code.lm2#L816)
- [`code\jit\sljit_emit_label`](../../docs/core_catalog/bindings/code.lm2#L1562)
- [`code\jit\sljit_emit_return`](../../docs/core_catalog/bindings/code.lm2#L1127)
- [`code\jit\sljit_emit_return_to`](../../docs/core_catalog/bindings/code.lm2#L1348)
- [`code\jit\sljit_emit_return_void`](../../docs/core_catalog/bindings/code.lm2#L1567)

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

- [`code\jit\sljit_allocate_stack`](../../docs/core_catalog/bindings/code.lm2#L771)
- [`code\jit\sljit_free_stack`](../../docs/core_catalog/bindings/code.lm2#L1731)
- [`code\jit\sljit_get_const_addr`](../../docs/core_catalog/bindings/code.lm2#L1639)
- [`code\jit\sljit_get_first_const`](../../docs/core_catalog/bindings/code.lm2#L1587)
- [`code\jit\sljit_get_local_base`](../../docs/core_catalog/bindings/code.lm2#L1065)
- [`code\jit\sljit_get_next_const`](../../docs/core_catalog/bindings/code.lm2#L1644)
- [`code\jit\sljit_get_register_index`](../../docs/core_catalog/bindings/code.lm2#L1520)
- [`code\jit\sljit_set_const`](../../docs/core_catalog/bindings/code.lm2#L1472)
- [`code\jit\sljit_set_context`](../../docs/core_catalog/bindings/code.lm2#L1210)
- [`code\jit\sljit_set_function_context`](../../docs/core_catalog/bindings/code.lm2#L1436)
- [`code\jit\sljit_set_target`](../../docs/core_catalog/bindings/code.lm2#L827)
- [`code\jit\sljit_stack_resize`](../../docs/core_catalog/bindings/code.lm2#L1422)
- [`code\jit\sljit_emit_const`](../../docs/core_catalog/bindings/code.lm2#L910)
- [`code\jit\sljit_emit_enter`](../../docs/core_catalog/bindings/code.lm2#L1205)
- [`code\jit\sljit_emit_fset32`](../../docs/core_catalog/bindings/code.lm2#L1331)
- [`code\jit\sljit_emit_fset64`](../../docs/core_catalog/bindings/code.lm2#L1336)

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

- [`code\jit\sljit_alloc_memory`](../../docs/core_catalog/bindings/code.lm2#L805)
- [`code\jit\sljit_compiler_get_allocator_data`](../../docs/core_catalog/bindings/code.lm2#L1552)
- [`code\jit\sljit_compiler_get_user_data`](../../docs/core_catalog/bindings/code.lm2#L1557)
- [`code\jit\sljit_compiler_set_user_data`](../../docs/core_catalog/bindings/code.lm2#L1618)
- [`code\jit\sljit_compiler_verbose`](../../docs/core_catalog/bindings/code.lm2#L1629)
- [`code\jit\sljit_create_compiler`](../../docs/core_catalog/bindings/code.lm2#L1531)
- [`code\jit\sljit_deserialize_compiler`](../../docs/core_catalog/bindings/code.lm2#L1154)
- [`code\jit\sljit_free_code`](../../docs/core_catalog/bindings/code.lm2#L1542)
- [`code\jit\sljit_free_compiler`](../../docs/core_catalog/bindings/code.lm2#L1572)
- [`code\jit\sljit_free_unused_memory_exec`](../../docs/core_catalog/bindings/code.lm2#L1739)
- [`code\jit\sljit_generate_code`](../../docs/core_catalog/bindings/code.lm2#L1385)
- [`code\jit\sljit_get_compiler_error`](../../docs/core_catalog/bindings/code.lm2#L1577)
- [`code\jit\sljit_get_executable_offset`](../../docs/core_catalog/bindings/code.lm2#L1582)
- [`code\jit\sljit_get_generated_code_size`](../../docs/core_catalog/bindings/code.lm2#L1602)
- [`code\jit\sljit_serialize_compiler`](../../docs/core_catalog/bindings/code.lm2#L1397)
- [`code\jit\sljit_set_compiler_memory_error`](../../docs/core_catalog/bindings/code.lm2#L1607)

<a id="example-capi_b9a63a4225f0c477"></a>
### Пример: `code\jit\sljit_get_compiler_error`

Проверка нового компилятора до выдачи первой инструкции.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: code\jit\sljit\prepared\sljit_get_compiler_error(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `compiler` | Успешно выделенный `sljit_compiler`, в который ещё не добавлены операции и не внесена ошибка вручную. |

Условия примера:

- Создайте компилятор для поддерживаемого целевого профиля, сохраняйте его до завершения запроса и затем освободите.
- Декодируйте `SLJIT_INLINE sljit_s32` по его знаковому 32-битному ABI. Декоратор объявления не образует новый скалярный тип.

В проверке примера ожидается: `0`.

[Пример на LMX](../../docs/core_catalog/bindings/base_sljit.help.lmx#L52) · [Тест на LMX](../../docs/core_catalog/bindings/base_sljit.help.lmx#L73)


<a id="purpose-configuration"></a>
## Возможности и диагностика

Проверяйте состояние компилятора и поддержку нужных инструкций перед использованием выбранного варианта кода.

| Аргументы | Назначение и применение |
| --- | --- |
| `type`, `feature_type` | `type` выбирает сравнение для cmp_info; `feature_type` — свойство CPU для has_cpu_feature. `get_platform_name` вызывается без аргументов и возвращает имя платформы. |
| `compiler`, `current_flags` | `set_current_flags` сообщает `compiler`, какие flags уже установлены перед следующим использованием. |
| `addr`, `size`, `executable_offset` | Адрес и размер в байтах выбирают буфер только для чтения; `executable_offset` связывает записываемое и исполняемое отображения. Пара start_writing → end_writing разрешает изменение одного буфера за раз. |

- [`code\jit\sljit_cmp_info`](../../docs/core_catalog/bindings/code.lm2#L1509)
- [`code\jit\sljit_get_platform_name`](../../docs/core_catalog/bindings/code.lm2#L1446)
- [`code\jit\sljit_has_cpu_feature`](../../docs/core_catalog/bindings/code.lm2#L1499)
- [`code\jit\sljit_read_only_buffer_end_writing`](../../docs/core_catalog/bindings/code.lm2#L1484)
- [`code\jit\sljit_read_only_buffer_start_writing`](../../docs/core_catalog/bindings/code.lm2#L1489)
- [`code\jit\sljit_set_current_flags`](../../docs/core_catalog/bindings/code.lm2#L783)

[Все группы операторов](../operators.ru.md)
