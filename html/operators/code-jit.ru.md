# Генерация машинного кода

Генерация машинного кода — библиотека SLJIT.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `code\jit`.

JIT строит машинный код во время работы программы. Создайте объект компилятора, задайте входы и рабочие регистры, добавьте инструкции и переходы, затем получите готовый код. Память компилятора и память готового кода освобождаются отдельно.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SLJIT | [Справка](../../docs/core_catalog/bindings/base_sljit.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/code.lm2#L618) | Переносимая низкоуровневая JIT-генерация через объект компилятора. |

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

- [`code\jit\sljit_emit_aligned_label`](../../docs/core_catalog/bindings/code.lm2#L1263)

  Emits a label which address is aligned to a power of 2 value. When some extra space needs to be added to align the label, that space is filled with SLJIT_NOP instructions. These labels usually represent the end of a compilation block, and a new function or some read-only data (e.g. a jump table) follows it. In these typical cases the SLJIT_NOPs are never executed.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_aligned_label(compiler := input_compiler; alignment := input_alignment; buffers := input_buffers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1681](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1681) · [sljitLir.h:1711](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1711)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_296c709d002e404d).

- [`code\jit\sljit_jump_is_mov_addr`](../../docs/core_catalog/bindings/code.lm2#L781)

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_jump_is_mov_addr(jump := input_jump)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2604](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2604)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_2d956b71920baa4d).

### SIMD и атомарный доступ

SIMD обрабатывает несколько элементов регистра, а атомарные формы задают отдельные операции доступа к памяти.

| Аргументы | Назначение и применение |
| --- | --- |
| `compiler` | Построитель, в который добавляется машинная инструкция. |
| `op`, `type` | Код операции и флаги `SLJIT_*`: вид инструкции, разрядность и выбранный режим. |
| `src`, `srcw`, `srcdst`, `srcdstw`, `src2`, `src2w`, `dst`, `dstw` | Пары `src/srcw`, `dst/dstw` и аналогичные задают регистр, адрес памяти либо непосредственное значение. Дополнительное слово хранит значение или смещение; назначение выбирается среди допустимых для инструкции регистров и адресов. |
| `dst_reg`, `mem_reg`, `src_reg`, `temp_reg` | В атомарных операциях `mem_reg` содержит адрес памяти, `dst_reg` получает прочитанное значение; `src_reg` задаёт записываемое, `temp_reg` — временный регистр. |
| `vreg`, `dst_vreg`, `src1_vreg`, `lane_index`, `src_lane_index` | Векторные регистры источника/назначения и индексы их элементов. Флаги SIMD задают размер регистра и элемента; у `lane_mov` флаг STORE выбирает передачу из векторного регистра. |

- [`code\jit\sljit_emit_atomic_load`](../../docs/core_catalog/bindings/code.lm2#L1167)

  The sljit_emit_atomic_load and sljit_emit_atomic_store operation pair can perform an atomic read-modify-write operation. First, an unsigned value must be loaded from memory using sljit_emit_atomic_load. Then, the updated value must be written back to the same memory location by sljit_emit_atomic_store. A thread can only perform a single atomic operation at a time.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_atomic_load(compiler := input_compiler; op := input_op; dst_reg := input_dst_reg; mem_reg := input_mem_reg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2378](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2378) · [sljitLir.h:2401](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2401)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_6aa5a5f908f7baf1).

- [`code\jit\sljit_emit_atomic_store`](../../docs/core_catalog/bindings/code.lm2#L1715)

  The sljit_emit_atomic_load and sljit_emit_atomic_store operations allows performing an atomic read-modify-write operation. See the description of sljit_emit_atomic_load.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_atomic_store(compiler := input_compiler; op := input_op; src_reg := input_src_reg; mem_reg := input_mem_reg; temp_reg := input_temp_reg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2405](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2405) · [sljitLir.h:2422](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2422)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_22365a0f0e1ca400).

- [`code\jit\sljit_emit_simd_extend`](../../docs/core_catalog/bindings/code.lm2#L1667)

  Extend elements and stores them in a vector register. The extension operation increases the size of the elements (e.g. from 16 bit to 64 bit). For integer values, the extension can be signed or unsigned.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_simd_extend(compiler := input_compiler; type := input_type; vreg := input_vreg; src := input_src; srcw := input_srcw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2295](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2295) · [sljitLir.h:2313](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2313)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_24434f760eb220a0).

- [`code\jit\sljit_emit_simd_lane_mov`](../../docs/core_catalog/bindings/code.lm2#L986)

  Moves data between a vector register lane and a register or memory. If the srcdst argument is a register, it must be a floating point register when SLJIT_SIMD_FLOAT is specified, or a general purpose register otherwise.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_simd_lane_mov(compiler := input_compiler; type := input_type; vreg := input_vreg; lane_index := input_lane_index; srcdst := input_srcdst; srcdstw := input_srcdstw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2234](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2234) · [sljitLir.h:2261](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2261)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_f4e79027b1601892).

- [`code\jit\sljit_emit_simd_lane_replicate`](../../docs/core_catalog/bindings/code.lm2#L1733)

  Replicates a scalar value from a lane to all lanes of a vector register.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_simd_lane_replicate(compiler := input_compiler; type := input_type; vreg := input_vreg; src := input_src; src_lane_index := input_src_lane_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2265](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2265) · [sljitLir.h:2280](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2280)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_35d416cd69e0bd0f).

- [`code\jit\sljit_emit_simd_mov`](../../docs/core_catalog/bindings/code.lm2#L1695)

  Moves data between a vector register and memory.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_simd_mov(compiler := input_compiler; type := input_type; vreg := input_vreg; srcdst := input_srcdst; srcdstw := input_srcdstw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2183](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2183) · [sljitLir.h:2201](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2201)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_fe406532e63186fd).

- [`code\jit\sljit_emit_simd_op2`](../../docs/core_catalog/bindings/code.lm2#L965)

  Perform simd operations using vector registers.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_simd_op2(compiler := input_compiler; type := input_type; dst_vreg := input_dst_vreg; src1_vreg := input_src1_vreg; src2 := input_src2; src2w := input_src2w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2346](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2346) · [sljitLir.h:2361](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2361)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_44249766b2c6bf1a).

- [`code\jit\sljit_emit_simd_replicate`](../../docs/core_catalog/bindings/code.lm2#L1677)

  Replicates a scalar value to all lanes of a vector register.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_simd_replicate(compiler := input_compiler; type := input_type; vreg := input_vreg; src := input_src; srcw := input_srcw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2205](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2205) · [sljitLir.h:2223](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2223)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_62fad6277fa678c6).

- [`code\jit\sljit_emit_simd_sign`](../../docs/core_catalog/bindings/code.lm2#L1648)

  Extract the highest bit (usually the sign bit) from each elements of a vector.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_simd_sign(compiler := input_compiler; type := input_type; vreg := input_vreg; dst := input_dst; dstw := input_dstw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2317](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2317) · [sljitLir.h:2331](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2331)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_df1a6fd74c14c05f).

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

- [`code\jit\sljit_emit_cmp`](../../docs/core_catalog/bindings/code.lm2#L1406)

  Integer comparison operation. In most architectures it is implemented as a compare (sljit_emit_op2u with SLJIT_SUB) operation followed by an sljit_emit_jump. However, some architectures (e.g: ARM64 or RISCV) may optimize the generated code further. It is suggested to use this comparison form when appropriate. type must be between SLJIT_EQUAL and SLJIT_SIG_LESS_EQUAL type can be combined (or'ed) with SLJIT_32 or SLJIT_REWRITABLE_JUMP

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_cmp(compiler := input_compiler; type := input_type; src1 := input_src1; src1w := input_src1w; src2 := input_src2; src2w := input_src2w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1866](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1866) · [sljitLir.h:1875](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1875)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_bf11b4c3cd5e9b56).

- [`code\jit\sljit_emit_mem`](../../docs/core_catalog/bindings/code.lm2#L1618)

  The sljit_emit_mem emits instructions for various memory operations:

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_mem(compiler := input_compiler; type := input_type; reg := input_reg; mem := input_mem; memw := input_memw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2051](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2051) · [sljitLir.h:2079](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2079)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_ddc85f4a8ee2b31e).

- [`code\jit\sljit_emit_mem_update`](../../docs/core_catalog/bindings/code.lm2#L1630)

  Emit a single memory load or store with update instruction. When the requested instruction form is not supported by the CPU, it returns with SLJIT_ERR_UNSUPPORTED instead of emulating the instruction. This allows specializing tight loops based on the supported instruction forms (see SLJIT_MEM_SUPP flag). Absolute address (SLJIT_MEM0) forms are never supported and the base (first) register specified by the mem argument must not be SLJIT_SP and must also be different from the register specified by the reg argument.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_mem_update(compiler := input_compiler; type := input_type; reg := input_reg; mem := input_mem; memw := input_memw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2083](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2083) · [sljitLir.h:2100](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2100)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_e53b20a91e5cd4b5).

- [`code\jit\sljit_emit_op0`](../../docs/core_catalog/bindings/code.lm2#L916)

  Flags: - (may destroy flags) Skip stack frames before return when Intel Control-flow Enforcement Technology (CET) is enabled. No instructions are emitted for other architectures.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_op0(compiler := input_compiler; op := input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1224](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1224) · [sljitLir.h:1230](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1230)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_3d0c4359f8810532).

- [`code\jit\sljit_emit_op1`](../../docs/core_catalog/bindings/code.lm2#L1363)

  The following unary operations are supported by using sljit_emit_op2: - binary not: SLJIT_XOR with immedate -1 as src1 or src2 - negate: SLJIT_SUB with immedate 0 as src1 Note: these operations are optimized by the compiler if the target CPU has specialized instruction forms for them.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_op1(compiler := input_compiler; op := input_op; dst := input_dst; dstw := input_dstw; src := input_src; srcw := input_srcw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitNativeS390X.c:2118](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitNativeS390X.c#L2118) · [sljitLir.h:1313](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1313)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_e9f435b919df9c97).

- [`code\jit\sljit_emit_op2`](../../docs/core_catalog/bindings/code.lm2#L1550)

  Flags: - (may destroy flags) Let bit_length be the length of the rotate operation: 32 or 64. The second operand is always masked by (bit_length - 1).

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_op2(compiler := input_compiler; op := input_op; dst := input_dst; dstw := input_dstw; src1 := input_src1; src1w := input_src1w; src2 := input_src2; src2w := input_src2w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1394](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1394) · [sljitLir.h:1400](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1400)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_cee8276803d6605e).

- [`code\jit\sljit_emit_op2_shift`](../../docs/core_catalog/bindings/code.lm2#L1245)

  Emits an addition operation, where the second argument is shifted by a value.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_op2_shift(compiler := input_compiler; op := input_op; dst := input_dst; dstw := input_dstw; src1 := input_src1; src1w := input_src1w; src2 := input_src2; src2w := input_src2w; shift_arg := input_shift_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1477](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1477) · [sljitLir.h:1482](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1482)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_cd75c21c3dc411b2).

- [`code\jit\sljit_emit_op2cmpz`](../../docs/core_catalog/bindings/code.lm2#L1512)

  Perform an integer arithmetic operation, then its result is compared to zero. In most architectures it is implemented as an sljit_emit_op2 followed by an sljit_emit_jump. However, some architectures (e.g: RISCV) may optimize the generated code further. It is suggested to use this operation form when appropriate (e.g. for loops with counters).

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_op2cmpz(compiler := input_compiler; op := input_op; dst := input_dst; dstw := input_dstw; src1 := input_src1; src1w := input_src1w; src2 := input_src2; src2w := input_src2w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1897](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1897) · [sljitLir.h:1911](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1911)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_6544ad6fbf9e7e21).

- [`code\jit\sljit_emit_op2r`](../../docs/core_catalog/bindings/code.lm2#L1070)

  Similar to sljit_emit_fop2, except the destination is always a register.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_op2r(compiler := input_compiler; op := input_op; dst_reg := input_dst_reg; src1 := input_src1; src1w := input_src1w; src2 := input_src2; src2w := input_src2w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1419](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1419) · [sljitLir.h:1420](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1420)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_e65778ab4885b559).

- [`code\jit\sljit_emit_op2u`](../../docs/core_catalog/bindings/code.lm2#L1383)

  The sljit_emit_op2u function is the same as sljit_emit_op2 except the result is discarded.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_op2u(compiler := input_compiler; op := input_op; src1 := input_src1; src1w := input_src1w; src2 := input_src2; src2w := input_src2w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1405](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1405) · [sljitLir.h:1408](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1408)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_7c9af844d1b221d1).

- [`code\jit\sljit_emit_op_addr`](../../docs/core_catalog/bindings/code.lm2#L1104)

  Store the value of a label (see: sljit_set_label / sljit_set_target) Flags: - (does not modify flags)

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_op_addr(compiler := input_compiler; op := input_op; dst := input_dst; dstw := input_dstw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2463](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2463) · [sljitLir.h:2465](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2465)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_b5375daf8329889f).

- [`code\jit\sljit_emit_op_custom`](../../docs/core_catalog/bindings/code.lm2#L1818)

  Any instruction can be inserted into the instruction stream by sljit_emit_op_custom. It has a similar purpose as inline assembly. The size parameter must match to the instruction size of the target architecture:

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_op_custom(compiler := input_compiler; instruction := input_instruction; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2529](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2529) · [sljitLir.h:2540](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2540)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_bada82f2c1c0695b).

- [`code\jit\sljit_emit_op_dst`](../../docs/core_catalog/bindings/code.lm2#L1088)

  Copies the return address into dst. The return address is the address where the execution continues after the called function returns (see: sljit_emit_return / sljit_emit_return_void). Flags: - (does not modify flags)

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_op_dst(compiler := input_compiler; op := input_op; dst := input_dst; dstw := input_dstw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1532](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1532) · [sljitLir.h:1538](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1538)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_505ea03dc1f47d16).

- [`code\jit\sljit_emit_op_flags`](../../docs/core_catalog/bindings/code.lm2#L1329)

  Perform an operation using the conditional flags as the second argument. Type must always be between SLJIT_EQUAL and SLJIT_ORDERED_LESS_EQUAL. The value represented by the type is 1, if the condition represented by type is fulfilled, and 0 otherwise.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_op_flags(compiler := input_compiler; op := input_op; dst := input_dst; dstw := input_dstw; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1939](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1939) · [sljitLir.h:1951](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1951)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_74952049f64c7b61).

- [`code\jit\sljit_emit_op_src`](../../docs/core_catalog/bindings/code.lm2#L1122)

  Prefetch a value which is only used once (and can be discarded afterwards) Note: same as SLJIT_PREFETCH_L1 if the target CPU does not support this instruction form. Note: this instruction never fails, even if the memory address is invalid. Flags: - (does not modify flags)

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_op_src(compiler := input_compiler; op := input_op; src := input_src; srcw := input_srcw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1518](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1518) · [sljitLir.h:1525](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1525)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_b018c06c5401ee25).

- [`code\jit\sljit_emit_select`](../../docs/core_catalog/bindings/code.lm2#L1308)

  Emit a conditional select instruction which moves src1 to dst_reg, if the conditional flag is set, or src2_reg to dst_reg otherwise. The conditional flag should be set before executing the select instruction unless SLJIT_COMPARE_SELECT is specified.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_select(compiler := input_compiler; type := input_type; dst_reg := input_dst_reg; src1 := input_src1; src1w := input_src1w; src2_reg := input_src2_reg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1961](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1961) · [sljitLir.h:1995](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1995)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_710286f6686cd228).

- [`code\jit\sljit_emit_shift_into`](../../docs/core_catalog/bindings/code.lm2#L1757)

  The src3 operand contains a non-zero value. Improves the generated code on certain architectures, which provides a small performance improvement.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_shift_into(compiler := input_compiler; op := input_op; dst_reg := input_dst_reg; src1_reg := input_src1_reg; src2_reg := input_src2_reg; src3 := input_src3; src3w := input_src3w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1459](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1459) · [sljitLir.h:1464](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1464)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_32703b839d146144).

### Вещественные инструкции

Эти варианты используют вещественные регистры, значения и сравнения.

| Аргументы | Назначение и применение |
| --- | --- |
| `compiler` | Построитель, в который добавляется машинная инструкция. |
| `op`, `type` | Код операции и флаги `SLJIT_*`: вид инструкции, разрядность и выбранный режим. |
| `src`, `srcw`, `src1`, `src1w`, `src2`, `src2w`, `dst`, `dstw`, `mem`, `memw` | Пары `src/srcw`, `dst/dstw` и аналогичные задают регистр, адрес памяти либо непосредственное значение. Дополнительное слово хранит значение или смещение; назначение выбирается среди допустимых для инструкции регистров и адресов. |
| `freg`, `dst_freg`, `src2_freg`, `reg` | Вещественные регистры и целочисленный регистр для копирования представления; `dst_freg` получает результат. В загрузке/записи направление выбирается флагами операции. |

- [`code\jit\sljit_emit_fcmp`](../../docs/core_catalog/bindings/code.lm2#L1420)

  Floating point comparison operation. In most architectures it is implemented as a SLJIT_CMP_F32/64 operation (setting appropriate flags) followed by a sljit_emit_jump. However, some architectures (e.g: MIPS) may optimize the generated code further. It is suggested to use this comparison form when appropriate. type must be between SLJIT_F_EQUAL and SLJIT_ORDERED_LESS_EQUAL type can be combined (or'ed) with SLJIT_32 or SLJIT_REWRITABLE_JUMP

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_fcmp(compiler := input_compiler; type := input_type; src1 := input_src1; src1w := input_src1w; src2 := input_src2; src2w := input_src2w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1879](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1879) · [sljitLir.h:1889](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1889)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_e0c4f88879c156c9).

- [`code\jit\sljit_emit_fcopy`](../../docs/core_catalog/bindings/code.lm2#L1183)

  Special data copy which involves floating point registers.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_fcopy(compiler := input_compiler; op := input_op; freg := input_freg; reg := input_reg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1656](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1656) · [sljitLir.h:1662](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1662)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_57c4dfc0095f6ae5).

- [`code\jit\sljit_emit_fmem`](../../docs/core_catalog/bindings/code.lm2#L1590)

  Same as sljit_emit_mem except the followings:

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_fmem(compiler := input_compiler; type := input_type; freg := input_freg; mem := input_mem; memw := input_memw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2104](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2104) · [sljitLir.h:2116](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2116)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_12710799cc4f94d4).

- [`code\jit\sljit_emit_fmem_update`](../../docs/core_catalog/bindings/code.lm2#L1600)

  Same as sljit_emit_mem_update except the followings:

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_fmem_update(compiler := input_compiler; type := input_type; freg := input_freg; mem := input_mem; memw := input_memw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2120](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2120) · [sljitLir.h:2130](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2130)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_58369f4d532d513e).

- [`code\jit\sljit_emit_fop1`](../../docs/core_catalog/bindings/code.lm2#L1350)

  Flags: - (may destroy flags)

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_fop1(compiler := input_compiler; op := input_op; dst := input_dst; dstw := input_dstw; src := input_src; srcw := input_srcw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1578](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1578) · [sljitLir.h:1582](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1582)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_83b455229edfb9da).

- [`code\jit\sljit_emit_fop2`](../../docs/core_catalog/bindings/code.lm2#L1536)

  Flags: - (may destroy flags)

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_fop2(compiler := input_compiler; op := input_op; dst := input_dst; dstw := input_dstw; src1 := input_src1; src1w := input_src1w; src2 := input_src2; src2w := input_src2w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1598](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1598) · [sljitLir.h:1602](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1602)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_b340ec0317bbb8ec).

- [`code\jit\sljit_emit_fop2r`](../../docs/core_catalog/bindings/code.lm2#L1048)

  Similar to sljit_emit_fop2, except the destination is always a register.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_fop2r(compiler := input_compiler; op := input_op; dst_freg := input_dst_freg; src1 := input_src1; src1w := input_src1w; src2 := input_src2; src2w := input_src2w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1614](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1614) · [sljitLir.h:1615](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1615)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_b9f62ba062960d38).

- [`code\jit\sljit_emit_fselect`](../../docs/core_catalog/bindings/code.lm2#L1286)

  Emit a conditional floating point select instruction which moves src1 to dst_reg, if the conditional flag is set, or src2_reg to dst_reg otherwise. The conditional flag should be set before executing the select instruction.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_fselect(compiler := input_compiler; type := input_type; dst_freg := input_dst_freg; src1 := input_src1; src1w := input_src1w; src2_freg := input_src2_freg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2000](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2000) · [sljitLir.h:2015](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2015)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_731e65a0d6314bfa).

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

- [`code\jit\sljit_get_first_jump`](../../docs/core_catalog/bindings/code.lm2#L676)

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_get_first_jump(compiler := input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2578](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2578)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_5a839b5f4ebd55b6).

- [`code\jit\sljit_get_first_label`](../../docs/core_catalog/bindings/code.lm2#L688)

  Label/jump/const enumeration functions. The items in each group are enumerated in creation order. Serialization / deserialization preserves this order for each group. For example the fifth label after deserialization refers to the same machine code location as the fifth label before the serialization.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_get_first_label(compiler := input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2572](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2572) · [sljitLir.h:2577](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2577)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_d095412b00b097f6).

- [`code\jit\sljit_get_jump_addr`](../../docs/core_catalog/bindings/code.lm2#L811)

  Returns the address of jump and const instructions after sljit_generate_code is called, and before the compiler is freed by sljit_free_compiler. It is recommended to save these addresses elsewhere before sljit_free_compiler is called.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_get_jump_addr(jump := input_jump)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2483](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2483) · [sljitLir.h:2487](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2487)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_aee8914cb283a0d3).

- [`code\jit\sljit_get_label_abs_addr`](../../docs/core_catalog/bindings/code.lm2#L847)

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_get_label_abs_addr(label := input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2478](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2478)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_0f1a0192338594a0).

- [`code\jit\sljit_get_label_addr`](../../docs/core_catalog/bindings/code.lm2#L854)

  Returns the address of a label after sljit_generate_code is called, and before the compiler is freed by sljit_free_compiler. It is recommended to save these addresses elsewhere before sljit_free_compiler is called.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_get_label_addr(label := input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2468](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2468) · [sljitLir.h:2476](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2476)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_1d168eeab7ab7dd9).

- [`code\jit\sljit_get_label_index`](../../docs/core_catalog/bindings/code.lm2#L829)

  A number starting from 0 is assigned to each label, which represents its creation index. The first label created by the compiler has index 0, the second one has index 1, the third one has index 2, and so on. The returned value is unspecified after sljit_generate_code() is called.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_get_label_index(label := input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2585](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2585) · [sljitLir.h:2594](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2594)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_3e1db3cf0361fb88).

- [`code\jit\sljit_get_next_jump`](../../docs/core_catalog/bindings/code.lm2#L790)

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_get_next_jump(jump := input_jump)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2582](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2582)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_2f7cc0cfca1c0862).

- [`code\jit\sljit_get_next_label`](../../docs/core_catalog/bindings/code.lm2#L838)

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_get_next_label(label := input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2581](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2581)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_0f5e97140ac38178).

- [`code\jit\sljit_jump_get_label`](../../docs/core_catalog/bindings/code.lm2#L799)

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_jump_get_label(jump := input_jump)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2601](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2601)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_20f5537baa7c3a08).

- [`code\jit\sljit_jump_get_target`](../../docs/core_catalog/bindings/code.lm2#L816)

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_jump_get_target(jump := input_jump)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2603](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2603)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_b4def31a1a0d27b6).

- [`code\jit\sljit_jump_has_label`](../../docs/core_catalog/bindings/code.lm2#L771)

  The sljit_jump_has_label() and sljit_jump_has_target() functions returns non-zero value if a label or target is set for the jump respectively. Both may return with a zero value. The other two functions return the value assigned to the jump.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_jump_has_label(jump := input_jump)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2596](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2596) · [sljitLir.h:2600](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2600)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_2fd3eb74e4e623bc).

- [`code\jit\sljit_jump_has_target`](../../docs/core_catalog/bindings/code.lm2#L776)

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_jump_has_target(jump := input_jump)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2602](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2602)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_32cc30e5e6f91921).

- [`code\jit\sljit_set_jump_addr`](../../docs/core_catalog/bindings/code.lm2#L1920)

  Only the address and executable offset are required to perform dynamic code modifications. See sljit_get_executable_offset function.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_set_jump_addr(addr := input_addr; new_target := input_new_target; executable_offset := input_executable_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2490](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2490) · [sljitLir.h:2492](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_47e5e6375a190554).

- [`code\jit\sljit_set_label`](../../docs/core_catalog/bindings/code.lm2#L1844)

  Set the destination of the jump to this label.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_set_label(jump := input_jump; label := input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1916](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1916) · [sljitLir.h:1917](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1917)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_4c91f95f854e2630).

- [`code\jit\sljit_emit_call`](../../docs/core_catalog/bindings/code.lm2#L1466)

  Emit a C compiler (ABI) compatible function call. type must be SLJIT_CALL or SLJIT_CALL_REG_ARG type can be combined (or'ed) with SLJIT_REWRITABLE_JUMP and/or SLJIT_CALL_RETURN arg_types can be specified by SLJIT_ARGSx (SLJIT_ARG_RETURN / SLJIT_ARG_VALUE) macros

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_call(compiler := input_compiler; type := input_type; arg_types := input_arg_types)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1858](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1858) · [sljitLir.h:1864](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1864)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_6b9ddf9c8f47f674).

- [`code\jit\sljit_emit_icall`](../../docs/core_catalog/bindings/code.lm2#L1572)

  Emit a C compiler (ABI) compatible function call. Direct form: set src to SLJIT_IMM() and srcw to the address Indirect form: any other valid addressing mode type must be SLJIT_CALL or SLJIT_CALL_REG_ARG type can be combined (or'ed) with SLJIT_CALL_RETURN arg_types can be specified by SLJIT_ARGSx (SLJIT_ARG_RETURN / SLJIT_ARG_VALUE) macros

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_icall(compiler := input_compiler; type := input_type; arg_types := input_arg_types; src := input_src; srcw := input_srcw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1929](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1929) · [sljitLir.h:1937](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1937)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_49bae83f20a9a67e).

- [`code\jit\sljit_emit_ijump`](../../docs/core_catalog/bindings/code.lm2#L1147)

  Emit an indirect jump or fast call. Direct form: set src to SLJIT_IMM() and srcw to the address Indirect form: any other valid addressing mode type must be between SLJIT_JUMP and SLJIT_FAST_CALL

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_ijump(compiler := input_compiler; type := input_type; src := input_src; srcw := input_srcw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1921](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1921) · [sljitLir.h:1927](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1927)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_749a507ea3af7d07).

- [`code\jit\sljit_emit_jump`](../../docs/core_catalog/bindings/code.lm2#L944)

  Emit a jump instruction. The destination is not set, only the type of the jump. type must be between SLJIT_JUMP and SLJIT_FAST_CALL type can be combined (or'ed) with SLJIT_REWRITABLE_JUMP

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_jump(compiler := input_compiler; type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1851](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1851) · [sljitLir.h:1856](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1856)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_13cfe4257a58a99d).

- [`code\jit\sljit_emit_label`](../../docs/core_catalog/bindings/code.lm2#L640)

  Emits a label which can be the target of jump / mov_addr instructions.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_label(compiler := input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1667](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1667) · [sljitLir.h:1669](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1669)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_d88ccb833f6ff19b).

- [`code\jit\sljit_emit_return`](../../docs/core_catalog/bindings/code.lm2#L1130)

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_return(compiler := input_compiler; op := input_op; src := input_src; srcw := input_srcw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:967](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L967)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_27c67c56ff6514d4).

- [`code\jit\sljit_emit_return_to`](../../docs/core_catalog/bindings/code.lm2#L1484)

  Restores the saved registers and free the stack area, then the execution continues from the address specified by the source operand. This operation is similar to sljit_emit_return, but it ignores the return address. The code where the exection continues should use the same context as the caller function (see sljit_set_context). A word (pointer) value can be passed in the SLJIT_RETURN_REG register. This function can be used to jump to exception handlers.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_return_to(compiler := input_compiler; src := input_src; srcw := input_srcw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:970](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L970) · [sljitLir.h:978](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L978)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_37a2c9f6df6f1bf7).

- [`code\jit\sljit_emit_return_void`](../../docs/core_catalog/bindings/code.lm2#L630)

  Return to the caller function. The sljit_emit_return_void function does not return with any value. The sljit_emit_return function returns with a single value loaded from its source operand. The load operation can be between SLJIT_MOV and SLJIT_MOV_P (see sljit_emit_op1) and SLJIT_MOV_F32/SLJIT_MOV_F64 (see sljit_emit_fop1) depending on the return value specified by sljit_emit_enter/sljit_set_context.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_return_void(compiler := input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:958](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L958) · [sljitLir.h:965](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L965)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_f57e898c45e43f9c).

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

- [`code\jit\sljit_allocate_stack`](../../docs/core_catalog/bindings/code.lm2#L1964)

  Allocates a new stack. Returns NULL if unsuccessful. Note: see sljit_create_compiler for the explanation of allocator_data.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_allocate_stack(start_size := input_start_size; max_size := input_max_size; allocator_data := input_allocator_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2714](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2714) · [sljitLir.h:2716](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2716)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_c0d0ccc561e36951).

- [`code\jit\sljit_free_stack`](../../docs/core_catalog/bindings/code.lm2#L1869)

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_free_stack(stack := input_stack; allocator_data := input_allocator_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2717](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2717)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_4f0fb179182bcbb8).

- [`code\jit\sljit_get_const_addr`](../../docs/core_catalog/bindings/code.lm2#L758)

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_get_const_addr(const_ := input_const_)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2488](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2488)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_15d73ba7aaf58862).

- [`code\jit\sljit_get_first_const`](../../docs/core_catalog/bindings/code.lm2#L667)

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_get_first_const(compiler := input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2579](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2579)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_46300508dc8ab139).

- [`code\jit\sljit_get_local_base`](../../docs/core_catalog/bindings/code.lm2#L1025)

  Copies the base address of SLJIT_SP + offset to dst. The offset can represent the starting address of a value in the local data (stack). The offset is not limited by the local data limits, it can be any value. For example if an array of bytes are stored on the stack from offset 0x40, and R0 contains the offset of an array item plus 0x120, this item can be changed by two SLJIT instructions:

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_get_local_base(compiler := input_compiler; dst := input_dst; dstw := input_dstw; offset := input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2427](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2427) · [sljitLir.h:2438](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2438)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_a59a49327611f990).

- [`code\jit\sljit_get_next_const`](../../docs/core_catalog/bindings/code.lm2#L749)

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_get_next_const(const_ := input_const_)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2583](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2583)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_15e35a565499d4c7).

- [`code\jit\sljit_get_register_index`](../../docs/core_catalog/bindings/code.lm2#L877)

  The following function is a helper function for sljit_emit_op_custom. It returns with the real machine register index ( >=0 ) of any registers.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_get_register_index(type := input_type; reg := input_reg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2512](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2512) · [sljitLir.h:2527](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2527)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_c1043f8d4f46cc27).

- [`code\jit\sljit_set_const`](../../docs/core_catalog/bindings/code.lm2#L1904)

  The op opcode must be set to the same value that was passed to sljit_emit_const.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_set_const(addr := input_addr; op := input_op; new_constant := input_new_constant; executable_offset := input_executable_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2493](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2493) · [sljitLir.h:2494](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2494)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_2cd05aab0b797262).

- [`code\jit\sljit_set_context`](../../docs/core_catalog/bindings/code.lm2#L1218)

  The SLJIT compiler has a current context (which contains the local stack space size, number of used registers, etc.) which is initialized by sljit_emit_enter. Several functions (such as sljit_emit_return) requires this context to be able to generate the appropriate code. However, some code fragments (compiled separately) may have no normal entry point so their context is unknown to the compiler.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_set_context(compiler := input_compiler; options := input_options; arg_types := input_arg_types; scratches := input_scratches; saveds := input_saveds; local_size := input_local_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:941](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L941) · [sljitLir.h:954](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L954)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_0e16c90d30ed64b3).

- [`code\jit\sljit_set_function_context`](../../docs/core_catalog/bindings/code.lm2#L2000)

  Fill the context arguments using the addr and the function. If func_ptr is NULL, it will not be set to the address of context If addr is NULL, the function address also comes from the func pointer.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_set_function_context(func_ptr := input_func_ptr; context := input_context; addr := input_addr; func := input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitNativePPC_common.c:270](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitNativePPC_common.c#L270) · [sljitLir.h:2768](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2768)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_97843b57a7cf1127).

- [`code\jit\sljit_set_target`](../../docs/core_catalog/bindings/code.lm2#L1857)

  Set the destination address of the jump to this label.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_set_target(jump := input_jump; target := input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1918](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1918) · [sljitLir.h:1919](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1919)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_d811d6781fc64e0e).

- [`code\jit\sljit_stack_resize`](../../docs/core_catalog/bindings/code.lm2#L1887)

  Can be used to increase (extend) or decrease (shrink) the stack memory area. The new start location inside the stack memory area is passed in the new_start argument. If the operation is successful, the returned value contains the start location. The start field of the stack object is also set to this value. In case of an error, the stack object is not changed, and the returned value is NULL. The function always fails if new_start is less than min_start or greater than end fields of the stack object.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_stack_resize(stack := input_stack; new_start := input_new_start; extra_allocation := input_extra_allocation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2719](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2719) · [sljitLir.h:2743](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2743)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_118ab28167165076).

- [`code\jit\sljit_emit_const`](../../docs/core_catalog/bindings/code.lm2#L1006)

  Store a value that can be changed at runtime. The constant can be managed by sljit_get_const_addr and sljit_set_const.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_const(compiler := input_compiler; op := input_op; dst := input_dst; dstw := input_dstw; init_value := input_init_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2440](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2440) · [sljitLir.h:2450](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2450)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_f8269fd3ab88345d).

- [`code\jit\sljit_emit_enter`](../../docs/core_catalog/bindings/code.lm2#L1204)

  The local_size must be >= 0 and <= SLJIT_MAX_LOCAL_SIZE.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_enter(compiler := input_compiler; options := input_options; arg_types := input_arg_types; scratches := input_scratches; saveds := input_saveds; local_size := input_local_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:934](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L934) · [sljitLir.h:937](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L937)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_b9e11618c06dbbf5).

- [`code\jit\sljit_emit_fset32`](../../docs/core_catalog/bindings/code.lm2#L1435)

  Sets a floating point register to an immediate value.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_fset32(compiler := input_compiler; freg := input_freg; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1620](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1620) · [sljitLir.h:1622](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1622)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_a9ad0efac3ae5827).

- [`code\jit\sljit_emit_fset64`](../../docs/core_catalog/bindings/code.lm2#L1449)

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_emit_fset64(compiler := input_compiler; freg := input_freg; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:1624](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1624)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_6da5fc994adf04f6).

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

- [`code\jit\sljit_alloc_memory`](../../docs/core_catalog/bindings/code.lm2#L931)

  Allocate a small amount of memory. The size must be <= 64 bytes on 32 bit, and <= 128 bytes on 64 bit architectures. The memory area is owned by the compiler, and freed by sljit_free_compiler. The returned pointer is sizeof(sljit_sw) aligned. Excellent for allocating small blocks during compiling, and no need to worry about freeing them. The size is enough to contain at most 16 pointers. If the size is outside of the range, the function will return with NULL. However, this return value does not indicate that there is no more memory (does not set the current error code of the compiler to out-of-memory status).

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_alloc_memory(compiler := input_compiler; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:690](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L690) · [sljitLir.h:699](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L699)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_e89b0a52ecf8cbb8).

- [`code\jit\sljit_compiler_get_allocator_data`](../../docs/core_catalog/bindings/code.lm2#L734)

  Returns the allocator data passed to sljit_create_compiler.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_compiler_get_allocator_data(compiler := input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:701](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L701) · [sljitLir.h:702](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L702)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_fe7cf6c412eca20e).

- [`code\jit\sljit_compiler_get_user_data`](../../docs/core_catalog/bindings/code.lm2#L739)

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_compiler_get_user_data(compiler := input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:705](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L705)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_b1e07e9c1248f388).

- [`code\jit\sljit_compiler_set_user_data`](../../docs/core_catalog/bindings/code.lm2#L1802)

  Sets/get the user data for a compiler.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_compiler_set_user_data(compiler := input_compiler; user_data := input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:703](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L703) · [sljitLir.h:704](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L704)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_48c07dc146d75ffa).

- [`code\jit\sljit_compiler_verbose`](../../docs/core_catalog/bindings/code.lm2#L1831)

  Passing NULL disables verbose.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_compiler_verbose(compiler := input_compiler; verbose := input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:708](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L708) · [sljitLir.h:709](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L709)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_06b5b0ec035a99da).

- [`code\jit\sljit_create_compiler`](../../docs/core_catalog/bindings/code.lm2#L2035)

  Creates an SLJIT compiler. The allocator_data is required by some custom memory managers. This pointer is passed to SLJIT_MALLOC and SLJIT_FREE macros. Most allocators (including the default one) ignores this value, and it is recommended to pass NULL as a dummy value for allocator_data.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_create_compiler(allocator_data := input_allocator_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:663](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L663) · [sljitLir.h:670](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L670)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_a4af95035a7ed909).

- [`code\jit\sljit_deserialize_compiler`](../../docs/core_catalog/bindings/code.lm2#L1982)

  Construct a new compiler instance from a buffer produced by sljit_serialize_compiler(). If the operation is successful, the new compiler instance is returned. Otherwise the returned value is NULL.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_deserialize_compiler(buffer := input_buffer; size := input_size; options := input_options; allocator_data := input_allocator_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2637](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2637) · [sljitLir.h:2661](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2661)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_872a5a2a475c00bb).

- [`code\jit\sljit_free_code`](../../docs/core_catalog/bindings/code.lm2#L2047)

  Free executable code.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_free_code(code := input_code; exec_allocator_data := input_exec_allocator_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:733](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L733) · [sljitLir.h:735](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L735)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_9501204662de9933).

- [`code\jit\sljit_free_compiler`](../../docs/core_catalog/bindings/code.lm2#L650)

  Frees everything except the compiled machine code.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_free_compiler(compiler := input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:672](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L672) · [sljitLir.h:673](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L673)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_7dfaf473734e3b73).

- [`code\jit\sljit_free_unused_memory_exec`](../../docs/core_catalog/bindings/code.lm2#L2022)

  Free unused executable memory. The allocator keeps some free memory around to reduce the number of OS executable memory allocations. This improves performance since these calls are costly. However it is sometimes desired to free all unused memory regions, e.g. before the application terminates.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_free_unused_memory_exec()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [sljitLir.h:2776](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2776) · [sljitLir.h:2781](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2781)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_56bef411404977c5).

- [`code\jit\sljit_generate_code`](../../docs/core_catalog/bindings/code.lm2#L1773)

  Create executable code from the instruction stream. This is the final step of the code generation, and no more instructions can be emitted after this call.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_generate_code(compiler := input_compiler; options := input_options; exec_allocator_data := input_exec_allocator_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:724](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L724) · [sljitLir.h:731](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L731)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_19caaac27d8c7c51).

- [`code\jit\sljit_get_compiler_error`](../../docs/core_catalog/bindings/code.lm2#L700)

  Returns the current error code. If an error occurres, future calls which uses the same compiler argument returns early with the same error code. Thus there is no need for checking the error after every call, it is enough to do it after the code is compiled. Removing these checks increases the performance of the compiling process.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_get_compiler_error(compiler := input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:675](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L675) · [sljitLir.h:680](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L680)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_b9a63a4225f0c477).

- [`code\jit\sljit_get_executable_offset`](../../docs/core_catalog/bindings/code.lm2#L713)

  When the protected executable allocator is used the JIT code is mapped twice. The first mapping has read/write and the second mapping has read/exec permissions. This function returns with the relative offset of the executable mapping using the writable mapping as the base after the machine code is successfully generated. The returned value is always 0 for the normal executable allocator, since it uses only one mapping with read/write/exec permissions. Dynamic code modifications requires this value.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_get_executable_offset(compiler := input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:737](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L737) · [sljitLir.h:746](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L746)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_37f7766a0f632dd7).

- [`code\jit\sljit_get_generated_code_size`](../../docs/core_catalog/bindings/code.lm2#L724)

  The executable memory consumption of the generated code can be retrieved by this function. The returned value can be used for statistical purposes.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_get_generated_code_size(compiler := input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:748](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L748) · [sljitLir.h:752](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L752)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_406080f344b99a1e).

- [`code\jit\sljit_serialize_compiler`](../../docs/core_catalog/bindings/code.lm2#L1790)

  Serialize the internal structure of the compiler into a buffer. If the serialization is successful, the returned value is a newly allocated buffer which is allocated by the memory allocator assigned to the compiler. Otherwise the returned value is NULL. Unlike sljit_generate_code(), serialization does not modify the internal state of the compiler, so the code generation can be continued.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_serialize_compiler(compiler := input_compiler; options := input_options; size := input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2612](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2612) · [sljitLir.h:2634](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2634)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_e2201e439a5d8198).

- [`code\jit\sljit_set_compiler_memory_error`](../../docs/core_catalog/bindings/code.lm2#L658)

  Sets the compiler error code to SLJIT_ERR_ALLOC_FAILED except if an error was detected before. After the error code is set the compiler behaves as if the allocation failure happened during an SLJIT function call. This can greatly simplify error checking, since it is enough to check the compiler status after the code is compiled.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_set_compiler_memory_error(compiler := input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:682](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L682) · [sljitLir.h:688](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L688)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_7c032810fffdca05).

<a id="example-capi_b9a63a4225f0c477"></a>
### Шаблон вызова: `code\jit\sljit_get_compiler_error`

Проверка нового компилятора до выдачи первой инструкции.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_base_sljit_struct_sljit_compiler_781c7a28b8: compiler
        return: c.sljit_s32
        run:
            return: code\jit\sljit_get_compiler_error(compiler := compiler)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `compiler` | A successfully allocated sljit_compiler with no emitted operations and no manually injected error. |

Условия этого примера:

- Create the compiler using the supported target profile and keep it alive; free it after the query.
- Decode SLJIT_INLINE sljit_s32 as its admitted signed 32-bit ABI rather than treating the declaration decoration as a new scalar type.

Проверка ожидает нативный результат: `0`.

[Пример LMX](../../docs/core_catalog/bindings/base_sljit.help.lm2#L47) · [Проверка LMX](../../docs/core_catalog/bindings/base_sljit.help.lm2#L60)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-configuration"></a>
## Возможности и диагностика

Проверяйте состояние компилятора и поддержку нужных инструкций перед использованием выбранного варианта кода.

| Аргументы | Назначение и применение |
| --- | --- |
| `type`, `feature_type` | `type` выбирает сравнение для cmp_info; `feature_type` — свойство CPU для has_cpu_feature. `get_platform_name` вызывается без аргументов и возвращает имя платформы. |
| `compiler`, `current_flags` | `set_current_flags` сообщает `compiler`, какие flags уже установлены перед следующим использованием. |
| `addr`, `size`, `executable_offset` | Адрес и размер в байтах выбирают буфер только для чтения; `executable_offset` связывает записываемое и исполняемое отображения. Пара start_writing → end_writing разрешает изменение одного буфера за раз. |

- [`code\jit\sljit_cmp_info`](../../docs/core_catalog/bindings/code.lm2#L889)

  If type is between SLJIT_ORDERED_EQUAL and SLJIT_ORDERED_LESS_EQUAL, sljit_cmp_info returns with: zero - if the cpu supports the floating point comparison type one - if the comparison requires two machine instructions two - if the comparison requires more than two machine instructions

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_cmp_info(type := input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:818](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L818) · [sljitLir.h:828](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L828)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_242972bdfcc2c16c).

- [`code\jit\sljit_get_platform_name`](../../docs/core_catalog/bindings/code.lm2#L2011)

  Get the human readable name of the platform. Can be useful on platforms like ARM, where ARM and Thumb2 functions can be mixed, and it is useful to know the type of the code generator.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_get_platform_name()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [sljitLir.h:2668](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2668) · [sljitLir.h:2671](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2671)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_33ffb3378d7e33f7).

- [`code\jit\sljit_has_cpu_feature`](../../docs/core_catalog/bindings/code.lm2#L864)

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_has_cpu_feature(feature_type := input_feature_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:816](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L816)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_fa5718aae5b7d38b).

- [`code\jit\sljit_read_only_buffer_end_writing`](../../docs/core_catalog/bindings/code.lm2#L1948)

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_read_only_buffer_end_writing(addr := input_addr; size := input_size; executable_offset := input_executable_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2499](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2499)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_a79ca1cd787517cf).

- [`code\jit\sljit_read_only_buffer_start_writing`](../../docs/core_catalog/bindings/code.lm2#L1935)

  Only a single buffer is writable at a time, so sljit_read_only_buffer_end_writing() must be called before sljit_read_only_buffer_start_writing() is called again.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_read_only_buffer_start_writing(addr := input_addr; size := input_size; executable_offset := input_executable_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2496](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2496) · [sljitLir.h:2498](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2498)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_ce2eda03dea317c4).

- [`code\jit\sljit_set_current_flags`](../../docs/core_catalog/bindings/code.lm2#L903)

  Define the currently available CPU status flags. It is usually used after an sljit_emit_label or sljit_emit_op_custom operations to define which CPU status flags are available.

  **Форма вызова:**

  ```lm2
  code\jit\sljit\sljit_set_current_flags(compiler := input_compiler; current_flags := input_current_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [sljitLir.h:2558](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2558) · [sljitLir.h:2565](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2565)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_bfc39a8d1d233241).

[Все группы операторов](../operators.ru.md)
