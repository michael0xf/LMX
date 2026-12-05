# Генерация машинного кода

Генерация машинного кода — библиотека SLJIT.

[Все группы операторов](../operators.ru.md)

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

- `code\jit\sljit_emit_aligned_label`
- `code\jit\sljit_jump_is_mov_addr`

### SIMD и атомарный доступ

SIMD обрабатывает несколько элементов регистра, а атомарные формы задают отдельные операции доступа к памяти.

- `code\jit\sljit_emit_atomic_load`
- `code\jit\sljit_emit_atomic_store`
- `code\jit\sljit_emit_simd_extend`
- `code\jit\sljit_emit_simd_lane_mov`
- `code\jit\sljit_emit_simd_lane_replicate`
- `code\jit\sljit_emit_simd_mov`
- `code\jit\sljit_emit_simd_op2`
- `code\jit\sljit_emit_simd_replicate`
- `code\jit\sljit_emit_simd_sign`

### Целочисленные инструкции

Семейство задаёт операции над регистрами, непосредственными значениями и операндами памяти.

- `code\jit\sljit_emit_cmp`
- `code\jit\sljit_emit_mem`
- `code\jit\sljit_emit_mem_update`
- `code\jit\sljit_emit_op0`
- `code\jit\sljit_emit_op1`
- `code\jit\sljit_emit_op2`
- `code\jit\sljit_emit_op2_shift`
- `code\jit\sljit_emit_op2cmpz`
- `code\jit\sljit_emit_op2r`
- `code\jit\sljit_emit_op2u`
- `code\jit\sljit_emit_op_addr`
- `code\jit\sljit_emit_op_custom`
- `code\jit\sljit_emit_op_dst`
- `code\jit\sljit_emit_op_flags`
- `code\jit\sljit_emit_op_src`
- `code\jit\sljit_emit_select`
- `code\jit\sljit_emit_shift_into`

### Вещественные инструкции

Эти варианты используют вещественные регистры, значения и сравнения.

- `code\jit\sljit_emit_fcmp`
- `code\jit\sljit_emit_fcopy`
- `code\jit\sljit_emit_fmem`
- `code\jit\sljit_emit_fmem_update`
- `code\jit\sljit_emit_fop1`
- `code\jit\sljit_emit_fop2`
- `code\jit\sljit_emit_fop2r`
- `code\jit\sljit_emit_fselect`

<a id="purpose-flow"></a>
## Переходы, вызовы и метки

Метка фиксирует позицию кода, а переход или вызов связывается с ней либо с адресом назначения.

Переходы связываются с метками или адресами; return завершает сгенерированный вызов.

- `code\jit\sljit_get_first_jump`
- `code\jit\sljit_get_first_label`
- `code\jit\sljit_get_jump_addr`
- `code\jit\sljit_get_label_abs_addr`
- `code\jit\sljit_get_label_addr`
- `code\jit\sljit_get_label_index`
- `code\jit\sljit_get_next_jump`
- `code\jit\sljit_get_next_label`
- `code\jit\sljit_jump_get_label`
- `code\jit\sljit_jump_get_target`
- `code\jit\sljit_jump_has_label`
- `code\jit\sljit_jump_has_target`
- `code\jit\sljit_set_jump_addr`
- `code\jit\sljit_set_label`
- `code\jit\sljit_emit_call`
- `code\jit\sljit_emit_icall`
- `code\jit\sljit_emit_ijump`
- `code\jit\sljit_emit_jump`
- `code\jit\sljit_emit_label`
- `code\jit\sljit_emit_return`
- `code\jit\sljit_emit_return_to`
- `code\jit\sljit_emit_return_void`

<a id="purpose-registers"></a>
## Регистры, стек и константы

Контекст вызова задаёт доступные регистры и стек, а константы и адреса передают необходимые значения в код.

- `code\jit\sljit_allocate_stack`
- `code\jit\sljit_free_stack`
- `code\jit\sljit_get_const_addr`
- `code\jit\sljit_get_first_const`
- `code\jit\sljit_get_local_base`
- `code\jit\sljit_get_next_const`
- `code\jit\sljit_get_register_index`
- `code\jit\sljit_set_const`
- `code\jit\sljit_set_context`
- `code\jit\sljit_set_function_context`
- `code\jit\sljit_set_target`
- `code\jit\sljit_stack_resize`
- `code\jit\sljit_emit_const`
- `code\jit\sljit_emit_enter`
- `code\jit\sljit_emit_fset32`
- `code\jit\sljit_emit_fset64`

<a id="purpose-code"></a>
## Код, память и исполнение

После добавления инструкций получают исполняемый блок. Его память сохраняют на время вызовов и освобождают отдельно от компилятора.

- `code\jit\sljit_alloc_memory`
- `code\jit\sljit_compiler_get_allocator_data`
- `code\jit\sljit_compiler_get_user_data`
- `code\jit\sljit_compiler_set_user_data`
- `code\jit\sljit_compiler_verbose`
- `code\jit\sljit_create_compiler`
- `code\jit\sljit_deserialize_compiler`
- `code\jit\sljit_free_code`
- `code\jit\sljit_free_compiler`
- `code\jit\sljit_free_unused_memory_exec`
- `code\jit\sljit_generate_code`
- `code\jit\sljit_get_compiler_error`
- `code\jit\sljit_get_executable_offset`
- `code\jit\sljit_get_generated_code_size`
- `code\jit\sljit_serialize_compiler`
- `code\jit\sljit_set_compiler_memory_error`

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

- `code\jit\sljit_cmp_info`
- `code\jit\sljit_get_platform_name`
- `code\jit\sljit_has_cpu_feature`
- `code\jit\sljit_read_only_buffer_end_writing`
- `code\jit\sljit_read_only_buffer_start_writing`
- `code\jit\sljit_set_current_flags`

[Все группы операторов](../operators.ru.md)
