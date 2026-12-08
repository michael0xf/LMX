# Machine-code generation

Machine-code generation — the SLJIT library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `code\jit`.

A JIT builds machine code while the program runs. Create a compiler, describe its inputs and working registers, emit instructions and branches, then obtain the generated code. The compiler and the generated code have separate lifetimes.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SLJIT | [Help](../../docs/core_catalog/bindings/base_sljit.help.lm2) | [Adapters](../../docs/core_catalog/bindings/code.lm2#L668) | Portable low-level JIT code generation through an owned compiler object. |

## Contents

- [Instruction generation](#purpose-instructions)
- [Branches, calls and labels](#purpose-flow)
- [Registers, stack and constants](#purpose-registers)
- [Code, memory and execution](#purpose-code)
- [Capabilities and diagnostics](#purpose-configuration)

<a id="purpose-instructions"></a>
## Instruction generation

Emit methods append instructions to the current compiler. Choose the form for integer, floating-point, memory or SIMD operands.

### Branches, calls and returns

Branches are bound to labels or addresses; return completes a generated call.

| Arguments | Purpose and use |
| --- | --- |
| `compiler`, `alignment` | Compiler is the code builder. Alignment uses SLJIT_LABEL_ALIGN_*: 0 means one byte, 1 two bytes, and 2 four bytes; the value is a power-of-two exponent. |
| `buffers` | An optional linked chain of buffer descriptions is placed after the label; each receives its own allocation and address label. |
| `jump` | Jump is an existing jump descriptor; jump_is_mov_addr checks whether it was created by a mov_addr operation. |

- [`code\jit\sljit_emit_aligned_label`](../../docs/core_catalog/bindings/code.lm2#L959)

  Emits a label which address is aligned to a power of 2 value. When some extra space needs to be added to align the label, that space is filled with SLJIT_NOP instructions. These labels usually represent the end of a compilation block, and a new function or some read-only data (e.g. a jump table) follows it. In these typical cases the SLJIT_NOPs are never executed.

  **Call shape [`sljit_emit_aligned_label`](../../docs/core_catalog/bindings/code.lm2#L959):**

  ```lm2
  code\jit\sljit\sljit_emit_aligned_label(input_compiler input_alignment input_buffers)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1681](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1681) · [sljitLir.h:1711](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1711)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_296c709d002e404d).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_aligned_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1711)

- [`code\jit\sljit_jump_is_mov_addr`](../../docs/core_catalog/bindings/code.lm2#L2108)

  **Call shape [`sljit_jump_is_mov_addr`](../../docs/core_catalog/bindings/code.lm2#L2108):**

  ```lm2
  code\jit\sljit\sljit_jump_is_mov_addr(input_jump)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2604](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2604)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_2d956b71920baa4d).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_jump_is_mov_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2604)

### SIMD and atomic access

SIMD processes multiple register elements, while atomic forms provide specific memory-access operations.

| Arguments | Meaning and use |
| --- | --- |
| `compiler` | Compiler object receiving the emitted machine instruction. |
| `op`, `type` | Operation and `SLJIT_*` flags: instruction kind, width and selected mode. |
| `src`, `srcw`, `srcdst`, `srcdstw`, `src2`, `src2w`, `dst`, `dstw` | Pairs such as `src/srcw` and `dst/dstw` specify a register, memory address or immediate. The extra word carries a value or displacement; destinations use register/address forms supported by the instruction. |
| `dst_reg`, `mem_reg`, `src_reg`, `temp_reg` | In atomic operations, `mem_reg` holds the memory address, `dst_reg` receives the loaded value, `src_reg` supplies the stored value and `temp_reg` is a temporary register. |
| `vreg`, `dst_vreg`, `src1_vreg`, `lane_index`, `src_lane_index` | Source/destination vector registers and lane indices. SIMD flags specify register and element widths; the STORE flag of `lane_mov` selects transfer out of the vector register. |

- [`code\jit\sljit_emit_atomic_load`](../../docs/core_catalog/bindings/code.lm2#L1025)

  The sljit_emit_atomic_load and sljit_emit_atomic_store operation pair can perform an atomic read-modify-write operation. First, an unsigned value must be loaded from memory using sljit_emit_atomic_load. Then, the updated value must be written back to the same memory location by sljit_emit_atomic_store. A thread can only perform a single atomic operation at a time.

  **Call shape [`sljit_emit_atomic_load`](../../docs/core_catalog/bindings/code.lm2#L1025):**

  ```lm2
  code\jit\sljit\sljit_emit_atomic_load(input_compiler input_op input_dst_reg input_mem_reg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2378](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2378) · [sljitLir.h:2401](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2401)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_6aa5a5f908f7baf1).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_atomic_load](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2401)

- [`code\jit\sljit_emit_atomic_store`](../../docs/core_catalog/bindings/code.lm2#L1130)

  The sljit_emit_atomic_load and sljit_emit_atomic_store operations allows performing an atomic read-modify-write operation. See the description of sljit_emit_atomic_load.

  **Call shape [`sljit_emit_atomic_store`](../../docs/core_catalog/bindings/code.lm2#L1130):**

  ```lm2
  code\jit\sljit\sljit_emit_atomic_store(input_compiler input_op input_src_reg input_mem_reg input_temp_reg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2405](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2405) · [sljitLir.h:2422](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2422)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_22365a0f0e1ca400).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_atomic_store](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2422)

- [`code\jit\sljit_emit_simd_extend`](../../docs/core_catalog/bindings/code.lm2#L1342)

  Extend elements and stores them in a vector register. The extension operation increases the size of the elements (e.g. from 16 bit to 64 bit). For integer values, the extension can be signed or unsigned.

  **Call shape [`sljit_emit_simd_extend`](../../docs/core_catalog/bindings/code.lm2#L1342):**

  ```lm2
  code\jit\sljit\sljit_emit_simd_extend(input_compiler input_type input_vreg input_src input_srcw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2295](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2295) · [sljitLir.h:2313](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2313)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_24434f760eb220a0).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_simd_extend](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2313)

- [`code\jit\sljit_emit_simd_lane_mov`](../../docs/core_catalog/bindings/code.lm2#L1225)

  Moves data between a vector register lane and a register or memory. If the srcdst argument is a register, it must be a floating point register when SLJIT_SIMD_FLOAT is specified, or a general purpose register otherwise.

  **Call shape [`sljit_emit_simd_lane_mov`](../../docs/core_catalog/bindings/code.lm2#L1225):**

  ```lm2
  code\jit\sljit\sljit_emit_simd_lane_mov(input_compiler input_type input_vreg input_lane_index input_srcdst input_srcdstw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2234](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2234) · [sljitLir.h:2261](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2261)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_f4e79027b1601892).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_simd_lane_mov](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2261)

- [`code\jit\sljit_emit_simd_lane_replicate`](../../docs/core_catalog/bindings/code.lm2#L1148)

  Replicates a scalar value from a lane to all lanes of a vector register.

  **Call shape [`sljit_emit_simd_lane_replicate`](../../docs/core_catalog/bindings/code.lm2#L1148):**

  ```lm2
  code\jit\sljit\sljit_emit_simd_lane_replicate(input_compiler input_type input_vreg input_src input_src_lane_index)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2265](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2265) · [sljitLir.h:2280](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2280)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_35d416cd69e0bd0f).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_simd_lane_replicate](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2280)

- [`code\jit\sljit_emit_simd_mov`](../../docs/core_catalog/bindings/code.lm2#L1370)

  Moves data between a vector register and memory.

  **Call shape [`sljit_emit_simd_mov`](../../docs/core_catalog/bindings/code.lm2#L1370):**

  ```lm2
  code\jit\sljit\sljit_emit_simd_mov(input_compiler input_type input_vreg input_srcdst input_srcdstw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2183](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2183) · [sljitLir.h:2201](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2201)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_fe406532e63186fd).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_simd_mov](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2201)

- [`code\jit\sljit_emit_simd_op2`](../../docs/core_catalog/bindings/code.lm2#L1204)

  Perform simd operations using vector registers.

  **Call shape [`sljit_emit_simd_op2`](../../docs/core_catalog/bindings/code.lm2#L1204):**

  ```lm2
  code\jit\sljit\sljit_emit_simd_op2(input_compiler input_type input_dst_vreg input_src1_vreg input_src2 input_src2w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2346](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2346) · [sljitLir.h:2361](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2361)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_44249766b2c6bf1a).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_simd_op2](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2361)

- [`code\jit\sljit_emit_simd_replicate`](../../docs/core_catalog/bindings/code.lm2#L1352)

  Replicates a scalar value to all lanes of a vector register.

  **Call shape [`sljit_emit_simd_replicate`](../../docs/core_catalog/bindings/code.lm2#L1352):**

  ```lm2
  code\jit\sljit\sljit_emit_simd_replicate(input_compiler input_type input_vreg input_src input_srcw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2205](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2205) · [sljitLir.h:2223](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2223)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_62fad6277fa678c6).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_simd_replicate](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2223)

- [`code\jit\sljit_emit_simd_sign`](../../docs/core_catalog/bindings/code.lm2#L1323)

  Extract the highest bit (usually the sign bit) from each elements of a vector.

  **Call shape [`sljit_emit_simd_sign`](../../docs/core_catalog/bindings/code.lm2#L1323):**

  ```lm2
  code\jit\sljit\sljit_emit_simd_sign(input_compiler input_type input_vreg input_dst input_dstw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2317](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2317) · [sljitLir.h:2331](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2331)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_df1a6fd74c14c05f).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_simd_sign](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2331)

### Integer instructions

This family specifies operations on registers, immediate values and memory operands.

| Arguments | Meaning and use |
| --- | --- |
| `compiler` | Compiler object receiving the emitted machine instruction. |
| `op`, `type` | Operation and `SLJIT_*` flags: instruction kind, width and selected mode. |
| `src`, `srcw`, `src1`, `src1w`, `src2`, `src2w`, `src3`, `src3w`, `dst`, `dstw`, `mem`, `memw` | Pairs such as `src/srcw` and `dst/dstw` specify a register, memory address or immediate. The extra word carries a value or displacement; destinations use register/address forms supported by the instruction. |
| `reg`, `dst_reg`, `src1_reg`, `src2_reg` | Registers read or written by the selected instruction; `dst_reg` is the destination. |
| `shift_arg` | Left-shift bit count for the second operand in `sljit_emit_op2_shift`: adds `src1` and `src2 << shift_arg`. |
| `instruction`, `size` | Encoded native instruction and byte length for `emit_op_custom`. |

- [`code\jit\sljit_emit_cmp`](../../docs/core_catalog/bindings/code.lm2#L1590)

  Integer comparison operation. In most architectures it is implemented as a compare (sljit_emit_op2u with SLJIT_SUB) operation followed by an sljit_emit_jump. However, some architectures (e.g: ARM64 or RISCV) may optimize the generated code further. It is suggested to use this comparison form when appropriate. type must be between SLJIT_EQUAL and SLJIT_SIG_LESS_EQUAL type can be combined (or'ed) with SLJIT_32 or SLJIT_REWRITABLE_JUMP

  **Call shape [`sljit_emit_cmp`](../../docs/core_catalog/bindings/code.lm2#L1590):**

  ```lm2
  code\jit\sljit\sljit_emit_cmp(input_compiler input_type input_src1 input_src1w input_src2 input_src2w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1866](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1866) · [sljitLir.h:1875](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1875)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_bf11b4c3cd5e9b56).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_cmp](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1875)

- [`code\jit\sljit_emit_mem`](../../docs/core_catalog/bindings/code.lm2#L1293)

  The sljit_emit_mem emits instructions for various memory operations:

  **Call shape [`sljit_emit_mem`](../../docs/core_catalog/bindings/code.lm2#L1293):**

  ```lm2
  code\jit\sljit\sljit_emit_mem(input_compiler input_type input_reg input_mem input_memw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2051](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2051) · [sljitLir.h:2079](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2079)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_ddc85f4a8ee2b31e).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_mem](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2079)

- [`code\jit\sljit_emit_mem_update`](../../docs/core_catalog/bindings/code.lm2#L1305)

  Emit a single memory load or store with update instruction. When the requested instruction form is not supported by the CPU, it returns with SLJIT_ERR_UNSUPPORTED instead of emulating the instruction. This allows specializing tight loops based on the supported instruction forms (see SLJIT_MEM_SUPP flag). Absolute address (SLJIT_MEM0) forms are never supported and the base (first) register specified by the mem argument must not be SLJIT_SP and must also be different from the register specified by the reg argument.

  **Call shape [`sljit_emit_mem_update`](../../docs/core_catalog/bindings/code.lm2#L1305):**

  ```lm2
  code\jit\sljit\sljit_emit_mem_update(input_compiler input_type input_reg input_mem input_memw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2083](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2083) · [sljitLir.h:2100](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2100)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_e53b20a91e5cd4b5).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_mem_update](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2100)

- [`code\jit\sljit_emit_op0`](../../docs/core_catalog/bindings/code.lm2#L880)

  Flags: - (may destroy flags) Skip stack frames before return when Intel Control-flow Enforcement Technology (CET) is enabled. No instructions are emitted for other architectures.

  **Call shape [`sljit_emit_op0`](../../docs/core_catalog/bindings/code.lm2#L880):**

  ```lm2
  code\jit\sljit\sljit_emit_op0(input_compiler input_op)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1224](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1224) · [sljitLir.h:1230](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1230)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_3d0c4359f8810532).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op0](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1230)

- [`code\jit\sljit_emit_op1`](../../docs/core_catalog/bindings/code.lm2#L1547)

  The following unary operations are supported by using sljit_emit_op2: - binary not: SLJIT_XOR with immedate -1 as src1 or src2 - negate: SLJIT_SUB with immedate 0 as src1 Note: these operations are optimized by the compiler if the target CPU has specialized instruction forms for them.

  **Call shape [`sljit_emit_op1`](../../docs/core_catalog/bindings/code.lm2#L1547):**

  ```lm2
  code\jit\sljit\sljit_emit_op1(input_compiler input_op input_dst input_dstw input_src input_srcw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitNativeS390X.c:2118](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitNativeS390X.c#L2118) · [sljitLir.h:1313](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1313)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_e9f435b919df9c97).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op1](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1319)

- [`code\jit\sljit_emit_op2`](../../docs/core_catalog/bindings/code.lm2#L1670)

  Flags: - (may destroy flags) Let bit_length be the length of the rotate operation: 32 or 64. The second operand is always masked by (bit_length - 1).

  **Call shape [`sljit_emit_op2`](../../docs/core_catalog/bindings/code.lm2#L1670):**

  ```lm2
  code\jit\sljit\sljit_emit_op2(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1394](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1394) · [sljitLir.h:1400](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1400)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_cee8276803d6605e).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op2](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1400)

- [`code\jit\sljit_emit_op2_shift`](../../docs/core_catalog/bindings/code.lm2#L1631)

  Emits an addition operation, where the second argument is shifted by a value.

  **Call shape [`sljit_emit_op2_shift`](../../docs/core_catalog/bindings/code.lm2#L1631):**

  ```lm2
  code\jit\sljit\sljit_emit_op2_shift(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w input_shift_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1477](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1477) · [sljitLir.h:1482](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1482)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_cd75c21c3dc411b2).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op2_shift](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1482)

- [`code\jit\sljit_emit_op2cmpz`](../../docs/core_catalog/bindings/code.lm2#L1697)

  Perform an integer arithmetic operation, then its result is compared to zero. In most architectures it is implemented as an sljit_emit_op2 followed by an sljit_emit_jump. However, some architectures (e.g: RISCV) may optimize the generated code further. It is suggested to use this operation form when appropriate (e.g. for loops with counters).

  **Call shape [`sljit_emit_op2cmpz`](../../docs/core_catalog/bindings/code.lm2#L1697):**

  ```lm2
  code\jit\sljit\sljit_emit_op2cmpz(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1897](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1897) · [sljitLir.h:1911](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1911)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_6544ad6fbf9e7e21).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op2cmpz](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1911)

- [`code\jit\sljit_emit_op2r`](../../docs/core_catalog/bindings/code.lm2#L1086)

  Similar to sljit_emit_fop2, except the destination is always a register.

  **Call shape [`sljit_emit_op2r`](../../docs/core_catalog/bindings/code.lm2#L1086):**

  ```lm2
  code\jit\sljit\sljit_emit_op2r(input_compiler input_op input_dst_reg input_src1 input_src1w input_src2 input_src2w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1419](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1419) · [sljitLir.h:1420](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1420)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_e65778ab4885b559).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op2r](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1420)

- [`code\jit\sljit_emit_op2u`](../../docs/core_catalog/bindings/code.lm2#L1567)

  The sljit_emit_op2u function is the same as sljit_emit_op2 except the result is discarded.

  **Call shape [`sljit_emit_op2u`](../../docs/core_catalog/bindings/code.lm2#L1567):**

  ```lm2
  code\jit\sljit\sljit_emit_op2u(input_compiler input_op input_src1 input_src1w input_src2 input_src2w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1405](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1405) · [sljitLir.h:1408](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1408)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_7c9af844d1b221d1).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op2u](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1408)

- [`code\jit\sljit_emit_op_addr`](../../docs/core_catalog/bindings/code.lm2#L1449)

  Store the value of a label (see: sljit_set_label / sljit_set_target) Flags: - (does not modify flags)

  **Call shape [`sljit_emit_op_addr`](../../docs/core_catalog/bindings/code.lm2#L1449):**

  ```lm2
  code\jit\sljit\sljit_emit_op_addr(input_compiler input_op input_dst input_dstw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2463](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2463) · [sljitLir.h:2465](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2465)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_b5375daf8329889f).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2465)

- [`code\jit\sljit_emit_op_custom`](../../docs/core_catalog/bindings/code.lm2#L853)

  Any instruction can be inserted into the instruction stream by sljit_emit_op_custom. It has a similar purpose as inline assembly. The size parameter must match to the instruction size of the target architecture:

  **Call shape [`sljit_emit_op_custom`](../../docs/core_catalog/bindings/code.lm2#L853):**

  ```lm2
  code\jit\sljit\sljit_emit_op_custom(input_compiler input_instruction input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2529](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2529) · [sljitLir.h:2540](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2540)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_bada82f2c1c0695b).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op_custom](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2540)

- [`code\jit\sljit_emit_op_dst`](../../docs/core_catalog/bindings/code.lm2#L1433)

  Copies the return address into dst. The return address is the address where the execution continues after the called function returns (see: sljit_emit_return / sljit_emit_return_void). Flags: - (does not modify flags)

  **Call shape [`sljit_emit_op_dst`](../../docs/core_catalog/bindings/code.lm2#L1433):**

  ```lm2
  code\jit\sljit\sljit_emit_op_dst(input_compiler input_op input_dst input_dstw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1532](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1532) · [sljitLir.h:1538](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1538)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_505ea03dc1f47d16).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op_dst](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1538)

- [`code\jit\sljit_emit_op_flags`](../../docs/core_catalog/bindings/code.lm2#L1513)

  Perform an operation using the conditional flags as the second argument. Type must always be between SLJIT_EQUAL and SLJIT_ORDERED_LESS_EQUAL. The value represented by the type is 1, if the condition represented by type is fulfilled, and 0 otherwise.

  **Call shape [`sljit_emit_op_flags`](../../docs/core_catalog/bindings/code.lm2#L1513):**

  ```lm2
  code\jit\sljit\sljit_emit_op_flags(input_compiler input_op input_dst input_dstw input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1939](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1939) · [sljitLir.h:1951](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1951)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_74952049f64c7b61).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op_flags](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1951)

- [`code\jit\sljit_emit_op_src`](../../docs/core_catalog/bindings/code.lm2#L1467)

  Prefetch a value which is only used once (and can be discarded afterwards) Note: same as SLJIT_PREFETCH_L1 if the target CPU does not support this instruction form. Note: this instruction never fails, even if the memory address is invalid. Flags: - (does not modify flags)

  **Call shape [`sljit_emit_op_src`](../../docs/core_catalog/bindings/code.lm2#L1467):**

  ```lm2
  code\jit\sljit\sljit_emit_op_src(input_compiler input_op input_src input_srcw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1518](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1518) · [sljitLir.h:1525](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1525)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_b018c06c5401ee25).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op_src](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1525)

- [`code\jit\sljit_emit_select`](../../docs/core_catalog/bindings/code.lm2#L1415)

  Emit a conditional select instruction which moves src1 to dst_reg, if the conditional flag is set, or src2_reg to dst_reg otherwise. The conditional flag should be set before executing the select instruction unless SLJIT_COMPARE_SELECT is specified.

  **Call shape [`sljit_emit_select`](../../docs/core_catalog/bindings/code.lm2#L1415):**

  ```lm2
  code\jit\sljit\sljit_emit_select(input_compiler input_type input_dst_reg input_src1 input_src1w input_src2_reg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1961](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1961) · [sljitLir.h:1995](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1995)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_710286f6686cd228).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_select](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1995)

- [`code\jit\sljit_emit_shift_into`](../../docs/core_catalog/bindings/code.lm2#L1110)

  The src3 operand contains a non-zero value. Improves the generated code on certain architectures, which provides a small performance improvement.

  **Call shape [`sljit_emit_shift_into`](../../docs/core_catalog/bindings/code.lm2#L1110):**

  ```lm2
  code\jit\sljit\sljit_emit_shift_into(input_compiler input_op input_dst_reg input_src1_reg input_src2_reg input_src3 input_src3w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1459](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1459) · [sljitLir.h:1464](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1464)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_32703b839d146144).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_shift_into](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1464)

### Floating-point instructions

These variants use floating-point registers, values and comparisons.

| Arguments | Meaning and use |
| --- | --- |
| `compiler` | Compiler object receiving the emitted machine instruction. |
| `op`, `type` | Operation and `SLJIT_*` flags: instruction kind, width and selected mode. |
| `src`, `srcw`, `src1`, `src1w`, `src2`, `src2w`, `dst`, `dstw`, `mem`, `memw` | Pairs such as `src/srcw` and `dst/dstw` specify a register, memory address or immediate. The extra word carries a value or displacement; destinations use register/address forms supported by the instruction. |
| `freg`, `dst_freg`, `src2_freg`, `reg` | Floating-point registers and an integer register for copying representations; `dst_freg` receives the result. Memory-transfer flags select load/store direction. |

- [`code\jit\sljit_emit_fcmp`](../../docs/core_catalog/bindings/code.lm2#L1604)

  Floating point comparison operation. In most architectures it is implemented as a SLJIT_CMP_F32/64 operation (setting appropriate flags) followed by a sljit_emit_jump. However, some architectures (e.g: MIPS) may optimize the generated code further. It is suggested to use this comparison form when appropriate. type must be between SLJIT_F_EQUAL and SLJIT_ORDERED_LESS_EQUAL type can be combined (or'ed) with SLJIT_32 or SLJIT_REWRITABLE_JUMP

  **Call shape [`sljit_emit_fcmp`](../../docs/core_catalog/bindings/code.lm2#L1604):**

  ```lm2
  code\jit\sljit\sljit_emit_fcmp(input_compiler input_type input_src1 input_src1w input_src2 input_src2w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1879](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1879) · [sljitLir.h:1889](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1889)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_e0c4f88879c156c9).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_fcmp](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1889)

- [`code\jit\sljit_emit_fcopy`](../../docs/core_catalog/bindings/code.lm2#L1041)

  Special data copy which involves floating point registers.

  **Call shape [`sljit_emit_fcopy`](../../docs/core_catalog/bindings/code.lm2#L1041):**

  ```lm2
  code\jit\sljit\sljit_emit_fcopy(input_compiler input_op input_freg input_reg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1656](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1656) · [sljitLir.h:1662](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1662)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_57c4dfc0095f6ae5).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_fcopy](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1662)

- [`code\jit\sljit_emit_fmem`](../../docs/core_catalog/bindings/code.lm2#L1265)

  Same as sljit_emit_mem except the followings:

  **Call shape [`sljit_emit_fmem`](../../docs/core_catalog/bindings/code.lm2#L1265):**

  ```lm2
  code\jit\sljit\sljit_emit_fmem(input_compiler input_type input_freg input_mem input_memw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2104](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2104) · [sljitLir.h:2116](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2116)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_12710799cc4f94d4).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_fmem](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2116)

- [`code\jit\sljit_emit_fmem_update`](../../docs/core_catalog/bindings/code.lm2#L1275)

  Same as sljit_emit_mem_update except the followings:

  **Call shape [`sljit_emit_fmem_update`](../../docs/core_catalog/bindings/code.lm2#L1275):**

  ```lm2
  code\jit\sljit\sljit_emit_fmem_update(input_compiler input_type input_freg input_mem input_memw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2120](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2120) · [sljitLir.h:2130](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2130)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_58369f4d532d513e).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_fmem_update](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2130)

- [`code\jit\sljit_emit_fop1`](../../docs/core_catalog/bindings/code.lm2#L1534)

  Flags: - (may destroy flags)

  **Call shape [`sljit_emit_fop1`](../../docs/core_catalog/bindings/code.lm2#L1534):**

  ```lm2
  code\jit\sljit\sljit_emit_fop1(input_compiler input_op input_dst input_dstw input_src input_srcw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1578](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1578) · [sljitLir.h:1582](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1582)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_83b455229edfb9da).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_fop1](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1582)

- [`code\jit\sljit_emit_fop2`](../../docs/core_catalog/bindings/code.lm2#L1656)

  Flags: - (may destroy flags)

  **Call shape [`sljit_emit_fop2`](../../docs/core_catalog/bindings/code.lm2#L1656):**

  ```lm2
  code\jit\sljit\sljit_emit_fop2(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1598](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1598) · [sljitLir.h:1602](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1602)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_b340ec0317bbb8ec).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_fop2](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1602)

- [`code\jit\sljit_emit_fop2r`](../../docs/core_catalog/bindings/code.lm2#L1064)

  Similar to sljit_emit_fop2, except the destination is always a register.

  **Call shape [`sljit_emit_fop2r`](../../docs/core_catalog/bindings/code.lm2#L1064):**

  ```lm2
  code\jit\sljit\sljit_emit_fop2r(input_compiler input_op input_dst_freg input_src1 input_src1w input_src2 input_src2w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1614](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1614) · [sljitLir.h:1615](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1615)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_b9f62ba062960d38).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_fop2r](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1615)

- [`code\jit\sljit_emit_fselect`](../../docs/core_catalog/bindings/code.lm2#L1393)

  Emit a conditional floating point select instruction which moves src1 to dst_reg, if the conditional flag is set, or src2_reg to dst_reg otherwise. The conditional flag should be set before executing the select instruction.

  **Call shape [`sljit_emit_fselect`](../../docs/core_catalog/bindings/code.lm2#L1393):**

  ```lm2
  code\jit\sljit\sljit_emit_fselect(input_compiler input_type input_dst_freg input_src1 input_src1w input_src2_freg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2000](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2000) · [sljitLir.h:2015](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2015)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_731e65a0d6314bfa).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_fselect](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2015)

<a id="purpose-flow"></a>
## Branches, calls and labels

A label records a code position; a branch or call is associated with it or with a target address.

Branches are bound to labels or addresses; return completes a generated call.

| Arguments | Meaning and use |
| --- | --- |
| `compiler` | Compiler object receiving the emitted machine instruction. |
| `op`, `type` | Operation and `SLJIT_*` flags: instruction kind, width and selected mode. |
| `src`, `srcw` | Indirect call/jump target register/address or return value; `srcw` supplements its addressing mode. |
| `jump`, `label` | Jump descriptor and label in the generated code. `set_label` connects them; `get_next_*` traverses descriptors. |
| `addr`, `new_target`, `executable_offset` | Address of the jump to patch, new target address and offset between executable and writable mappings. |
| `arg_types` | Call signature: return and argument types encoded with `SLJIT_ARGS*`. |

- [`code\jit\sljit_get_first_jump`](../../docs/core_catalog/bindings/code.lm2#L2009)

  **Call shape [`sljit_get_first_jump`](../../docs/core_catalog/bindings/code.lm2#L2009):**

  ```lm2
  code\jit\sljit\sljit_get_first_jump(input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2578](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2578)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_5a839b5f4ebd55b6).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_first_jump](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2578)

- [`code\jit\sljit_get_first_label`](../../docs/core_catalog/bindings/code.lm2#L2021)

  Label/jump/const enumeration functions. The items in each group are enumerated in creation order. Serialization / deserialization preserves this order for each group. For example the fifth label after deserialization refers to the same machine code location as the fifth label before the serialization.

  **Call shape [`sljit_get_first_label`](../../docs/core_catalog/bindings/code.lm2#L2021):**

  ```lm2
  code\jit\sljit\sljit_get_first_label(input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2572](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2572) · [sljitLir.h:2577](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2577)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_d095412b00b097f6).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_first_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2577)

- [`code\jit\sljit_get_jump_addr`](../../docs/core_catalog/bindings/code.lm2#L2129)

  Returns the address of jump and const instructions after sljit_generate_code is called, and before the compiler is freed by sljit_free_compiler. It is recommended to save these addresses elsewhere before sljit_free_compiler is called.

  **Call shape [`sljit_get_jump_addr`](../../docs/core_catalog/bindings/code.lm2#L2129):**

  ```lm2
  code\jit\sljit\sljit_get_jump_addr(input_jump)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2483](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2483) · [sljitLir.h:2487](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2487)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_aee8914cb283a0d3).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_jump_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2487)

- [`code\jit\sljit_get_label_abs_addr`](../../docs/core_catalog/bindings/code.lm2#L2165)

  **Call shape [`sljit_get_label_abs_addr`](../../docs/core_catalog/bindings/code.lm2#L2165):**

  ```lm2
  code\jit\sljit\sljit_get_label_abs_addr(input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2478](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2478)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_0f1a0192338594a0).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_label_abs_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2478)

- [`code\jit\sljit_get_label_addr`](../../docs/core_catalog/bindings/code.lm2#L2172)

  Returns the address of a label after sljit_generate_code is called, and before the compiler is freed by sljit_free_compiler. It is recommended to save these addresses elsewhere before sljit_free_compiler is called.

  **Call shape [`sljit_get_label_addr`](../../docs/core_catalog/bindings/code.lm2#L2172):**

  ```lm2
  code\jit\sljit\sljit_get_label_addr(input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2468](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2468) · [sljitLir.h:2476](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2476)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_1d168eeab7ab7dd9).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_label_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2476)

- [`code\jit\sljit_get_label_index`](../../docs/core_catalog/bindings/code.lm2#L2156)

  A number starting from 0 is assigned to each label, which represents its creation index. The first label created by the compiler has index 0, the second one has index 1, the third one has index 2, and so on. The returned value is unspecified after sljit_generate_code() is called.

  **Call shape [`sljit_get_label_index`](../../docs/core_catalog/bindings/code.lm2#L2156):**

  ```lm2
  code\jit\sljit\sljit_get_label_index(input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2585](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2585) · [sljitLir.h:2594](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2594)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_3e1db3cf0361fb88).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_label_index](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2594)

- [`code\jit\sljit_get_next_jump`](../../docs/core_catalog/bindings/code.lm2#L2086)

  **Call shape [`sljit_get_next_jump`](../../docs/core_catalog/bindings/code.lm2#L2086):**

  ```lm2
  code\jit\sljit\sljit_get_next_jump(input_jump)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2582](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2582)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_2f7cc0cfca1c0862).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_next_jump](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2582)

- [`code\jit\sljit_get_next_label`](../../docs/core_catalog/bindings/code.lm2#L2144)

  **Call shape [`sljit_get_next_label`](../../docs/core_catalog/bindings/code.lm2#L2144):**

  ```lm2
  code\jit\sljit\sljit_get_next_label(input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2581](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2581)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_0f5e97140ac38178).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_next_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2581)

- [`code\jit\sljit_jump_get_label`](../../docs/core_catalog/bindings/code.lm2#L2117)

  **Call shape [`sljit_jump_get_label`](../../docs/core_catalog/bindings/code.lm2#L2117):**

  ```lm2
  code\jit\sljit\sljit_jump_get_label(input_jump)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2601](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2601)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_20f5537baa7c3a08).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_jump_get_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2601)

- [`code\jit\sljit_jump_get_target`](../../docs/core_catalog/bindings/code.lm2#L2134)

  **Call shape [`sljit_jump_get_target`](../../docs/core_catalog/bindings/code.lm2#L2134):**

  ```lm2
  code\jit\sljit\sljit_jump_get_target(input_jump)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2603](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2603)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_b4def31a1a0d27b6).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_jump_get_target](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2603)

- [`code\jit\sljit_jump_has_label`](../../docs/core_catalog/bindings/code.lm2#L2098)

  The sljit_jump_has_label() and sljit_jump_has_target() functions returns non-zero value if a label or target is set for the jump respectively. Both may return with a zero value. The other two functions return the value assigned to the jump.

  **Call shape [`sljit_jump_has_label`](../../docs/core_catalog/bindings/code.lm2#L2098):**

  ```lm2
  code\jit\sljit\sljit_jump_has_label(input_jump)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2596](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2596) · [sljitLir.h:2600](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2600)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_2fd3eb74e4e623bc).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_jump_has_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2600)

- [`code\jit\sljit_jump_has_target`](../../docs/core_catalog/bindings/code.lm2#L2103)

  **Call shape [`sljit_jump_has_target`](../../docs/core_catalog/bindings/code.lm2#L2103):**

  ```lm2
  code\jit\sljit\sljit_jump_has_target(input_jump)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2602](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2602)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_32cc30e5e6f91921).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_jump_has_target](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2602)

- [`code\jit\sljit_set_jump_addr`](../../docs/core_catalog/bindings/code.lm2#L1859)

  Only the address and executable offset are required to perform dynamic code modifications. See sljit_get_executable_offset function.

  **Call shape [`sljit_set_jump_addr`](../../docs/core_catalog/bindings/code.lm2#L1859):**

  ```lm2
  code\jit\sljit\sljit_set_jump_addr(input_addr input_new_target input_executable_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2490](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2490) · [sljitLir.h:2492](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2492)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_47e5e6375a190554).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_set_jump_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2492)

- [`code\jit\sljit_set_label`](../../docs/core_catalog/bindings/code.lm2#L1767)

  Set the destination of the jump to this label.

  **Call shape [`sljit_set_label`](../../docs/core_catalog/bindings/code.lm2#L1767):**

  ```lm2
  code\jit\sljit\sljit_set_label(input_jump input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1916](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1916) · [sljitLir.h:1917](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1917)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_4c91f95f854e2630).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_set_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1917)

- [`code\jit\sljit_emit_call`](../../docs/core_catalog/bindings/code.lm2#L1005)

  Emit a C compiler (ABI) compatible function call. type must be SLJIT_CALL or SLJIT_CALL_REG_ARG type can be combined (or'ed) with SLJIT_REWRITABLE_JUMP and/or SLJIT_CALL_RETURN arg_types can be specified by SLJIT_ARGSx (SLJIT_ARG_RETURN / SLJIT_ARG_VALUE) macros

  **Call shape [`sljit_emit_call`](../../docs/core_catalog/bindings/code.lm2#L1005):**

  ```lm2
  code\jit\sljit\sljit_emit_call(input_compiler input_type input_arg_types)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1858](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1858) · [sljitLir.h:1864](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1864)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_6b9ddf9c8f47f674).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_call](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1864)

- [`code\jit\sljit_emit_icall`](../../docs/core_catalog/bindings/code.lm2#L1247)

  Emit a C compiler (ABI) compatible function call. Direct form: set src to SLJIT_IMM() and srcw to the address Indirect form: any other valid addressing mode type must be SLJIT_CALL or SLJIT_CALL_REG_ARG type can be combined (or'ed) with SLJIT_CALL_RETURN arg_types can be specified by SLJIT_ARGSx (SLJIT_ARG_RETURN / SLJIT_ARG_VALUE) macros

  **Call shape [`sljit_emit_icall`](../../docs/core_catalog/bindings/code.lm2#L1247):**

  ```lm2
  code\jit\sljit\sljit_emit_icall(input_compiler input_type input_arg_types input_src input_srcw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1929](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1929) · [sljitLir.h:1937](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1937)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_49bae83f20a9a67e).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_icall](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1937)

- [`code\jit\sljit_emit_ijump`](../../docs/core_catalog/bindings/code.lm2#L1492)

  Emit an indirect jump or fast call. Direct form: set src to SLJIT_IMM() and srcw to the address Indirect form: any other valid addressing mode type must be between SLJIT_JUMP and SLJIT_FAST_CALL

  **Call shape [`sljit_emit_ijump`](../../docs/core_catalog/bindings/code.lm2#L1492):**

  ```lm2
  code\jit\sljit\sljit_emit_ijump(input_compiler input_type input_src input_srcw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1921](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1921) · [sljitLir.h:1927](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1927)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_749a507ea3af7d07).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_ijump](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1927)

- [`code\jit\sljit_emit_jump`](../../docs/core_catalog/bindings/code.lm2#L908)

  Emit a jump instruction. The destination is not set, only the type of the jump. type must be between SLJIT_JUMP and SLJIT_FAST_CALL type can be combined (or'ed) with SLJIT_REWRITABLE_JUMP

  **Call shape [`sljit_emit_jump`](../../docs/core_catalog/bindings/code.lm2#L908):**

  ```lm2
  code\jit\sljit\sljit_emit_jump(input_compiler input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1851](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1851) · [sljitLir.h:1856](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1856)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_13cfe4257a58a99d).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_jump](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1856)

- [`code\jit\sljit_emit_label`](../../docs/core_catalog/bindings/code.lm2#L1991)

  Emits a label which can be the target of jump / mov_addr instructions.

  **Call shape [`sljit_emit_label`](../../docs/core_catalog/bindings/code.lm2#L1991):**

  ```lm2
  code\jit\sljit\sljit_emit_label(input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1667](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1667) · [sljitLir.h:1669](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1669)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_d88ccb833f6ff19b).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1669)

- [`code\jit\sljit_emit_return`](../../docs/core_catalog/bindings/code.lm2#L1475)

  **Call shape [`sljit_emit_return`](../../docs/core_catalog/bindings/code.lm2#L1475):**

  ```lm2
  code\jit\sljit\sljit_emit_return(input_compiler input_op input_src input_srcw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:967](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L967)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_27c67c56ff6514d4).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_return](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L967)

- [`code\jit\sljit_emit_return_to`](../../docs/core_catalog/bindings/code.lm2#L1735)

  Restores the saved registers and free the stack area, then the execution continues from the address specified by the source operand. This operation is similar to sljit_emit_return, but it ignores the return address. The code where the exection continues should use the same context as the caller function (see sljit_set_context). A word (pointer) value can be passed in the SLJIT_RETURN_REG register. This function can be used to jump to exception handlers.

  **Call shape [`sljit_emit_return_to`](../../docs/core_catalog/bindings/code.lm2#L1735):**

  ```lm2
  code\jit\sljit\sljit_emit_return_to(input_compiler input_src input_srcw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:970](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L970) · [sljitLir.h:978](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L978)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_37a2c9f6df6f1bf7).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_return_to](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L978)

- [`code\jit\sljit_emit_return_void`](../../docs/core_catalog/bindings/code.lm2#L1948)

  Return to the caller function. The sljit_emit_return_void function does not return with any value. The sljit_emit_return function returns with a single value loaded from its source operand. The load operation can be between SLJIT_MOV and SLJIT_MOV_P (see sljit_emit_op1) and SLJIT_MOV_F32/SLJIT_MOV_F64 (see sljit_emit_fop1) depending on the return value specified by sljit_emit_enter/sljit_set_context.

  **Call shape [`sljit_emit_return_void`](../../docs/core_catalog/bindings/code.lm2#L1948):**

  ```lm2
  code\jit\sljit\sljit_emit_return_void(input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:958](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L958) · [sljitLir.h:965](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L965)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_f57e898c45e43f9c).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_return_void](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L965)

<a id="purpose-registers"></a>
## Registers, stack and constants

The call context defines available registers and stack space, while constants and addresses supply values to the code.

| Arguments | Meaning and use |
| --- | --- |
| `compiler` | Compiler object receiving the emitted machine instruction. |
| `op`, `type`, `options` | Operation and `SLJIT_*` flags: instruction kind, width and selected mode. |
| `dst`, `dstw`, `reg`, `freg`, `value` | Destination and registers; `value` supplies the floating constant for `emit_fset32/64`. `dstw` supplements destination addressing. |
| `const_`, `addr`, `new_constant`, `executable_offset`, `jump`, `target`, `init_value` | Constant/jump descriptor or address and the new value/target. `executable_offset` connects writable and executable mappings. |
| `arg_types`, `scratches`, `saveds`, `local_size`, `offset` | Function signature, scratch/saved register counts and local byte size; `get_local_base` uses `offset` within that area. |
| `stack`, `start_size`, `max_size`, `new_start`, `extra_allocation`, `allocator_data` | SLJIT stack, initial/maximum sizes and extra allocation in bytes, and new start boundary for resize; `allocator_data` is forwarded to the allocator. |
| `func_ptr`, `context`, `func` | `set_function_context` fills `context` from `addr` and `func`; when supplied, `func_ptr` receives the descriptor address. |

- [`code\jit\sljit_allocate_stack`](../../docs/core_catalog/bindings/code.lm2#L1843)

  Allocates a new stack. Returns NULL if unsuccessful. Note: see sljit_create_compiler for the explanation of allocator_data.

  **Call shape [`sljit_allocate_stack`](../../docs/core_catalog/bindings/code.lm2#L1843):**

  ```lm2
  code\jit\sljit\sljit_allocate_stack(input_start_size input_max_size input_allocator_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2714](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2714) · [sljitLir.h:2716](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2716)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_c0d0ccc561e36951).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_allocate_stack](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2716)

- [`code\jit\sljit_free_stack`](../../docs/core_catalog/bindings/code.lm2#L1792)

  **Call shape [`sljit_free_stack`](../../docs/core_catalog/bindings/code.lm2#L1792):**

  ```lm2
  code\jit\sljit\sljit_free_stack(input_stack input_allocator_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2717](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2717)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_4f0fb179182bcbb8).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_free_stack](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2717)

- [`code\jit\sljit_get_const_addr`](../../docs/core_catalog/bindings/code.lm2#L2076)

  **Call shape [`sljit_get_const_addr`](../../docs/core_catalog/bindings/code.lm2#L2076):**

  ```lm2
  code\jit\sljit\sljit_get_const_addr(input_const_)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2488](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2488)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_15d73ba7aaf58862).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_const_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2488)

- [`code\jit\sljit_get_first_const`](../../docs/core_catalog/bindings/code.lm2#L2000)

  **Call shape [`sljit_get_first_const`](../../docs/core_catalog/bindings/code.lm2#L2000):**

  ```lm2
  code\jit\sljit\sljit_get_first_const(input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2579](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2579)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_46300508dc8ab139).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_first_const](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2579)

- [`code\jit\sljit_get_local_base`](../../docs/core_catalog/bindings/code.lm2#L1754)

  Copies the base address of SLJIT_SP + offset to dst. The offset can represent the starting address of a value in the local data (stack). The offset is not limited by the local data limits, it can be any value. For example if an array of bytes are stored on the stack from offset 0x40, and R0 contains the offset of an array item plus 0x120, this item can be changed by two SLJIT instructions:

  **Call shape [`sljit_get_local_base`](../../docs/core_catalog/bindings/code.lm2#L1754):**

  ```lm2
  code\jit\sljit\sljit_get_local_base(input_compiler input_dst input_dstw input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2427](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2427) · [sljitLir.h:2438](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2438)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_a59a49327611f990).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_local_base](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2438)

- [`code\jit\sljit_get_next_const`](../../docs/core_catalog/bindings/code.lm2#L2067)

  **Call shape [`sljit_get_next_const`](../../docs/core_catalog/bindings/code.lm2#L2067):**

  ```lm2
  code\jit\sljit\sljit_get_next_const(input_const_)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2583](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2583)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_15e35a565499d4c7).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_next_const](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2583)

- [`code\jit\sljit_get_register_index`](../../docs/core_catalog/bindings/code.lm2#L2225)

  The following function is a helper function for sljit_emit_op_custom. It returns with the real machine register index ( >=0 ) of any registers.

  **Call shape [`sljit_get_register_index`](../../docs/core_catalog/bindings/code.lm2#L2225):**

  ```lm2
  code\jit\sljit\sljit_get_register_index(input_type input_reg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2512](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2512) · [sljitLir.h:2527](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2527)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_c1043f8d4f46cc27).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_register_index](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2527)

- [`code\jit\sljit_set_const`](../../docs/core_catalog/bindings/code.lm2#L1827)

  The op opcode must be set to the same value that was passed to sljit_emit_const.

  **Call shape [`sljit_set_const`](../../docs/core_catalog/bindings/code.lm2#L1827):**

  ```lm2
  code\jit\sljit\sljit_set_const(input_addr input_op input_new_constant input_executable_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2493](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2493) · [sljitLir.h:2494](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2494)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_2cd05aab0b797262).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_set_const](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2494)

- [`code\jit\sljit_set_context`](../../docs/core_catalog/bindings/code.lm2#L1183)

  The SLJIT compiler has a current context (which contains the local stack space size, number of used registers, etc.) which is initialized by sljit_emit_enter. Several functions (such as sljit_emit_return) requires this context to be able to generate the appropriate code. However, some code fragments (compiled separately) may have no normal entry point so their context is unknown to the compiler.

  **Call shape [`sljit_set_context`](../../docs/core_catalog/bindings/code.lm2#L1183):**

  ```lm2
  code\jit\sljit\sljit_set_context(input_compiler input_options input_arg_types input_scratches input_saveds input_local_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:941](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L941) · [sljitLir.h:954](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L954)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_0e16c90d30ed64b3).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_set_context](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L954)

- [`code\jit\sljit_set_function_context`](../../docs/core_catalog/bindings/code.lm2#L794)

  Fill the context arguments using the addr and the function. If func_ptr is NULL, it will not be set to the address of context If addr is NULL, the function address also comes from the func pointer.

  **Call shape [`sljit_set_function_context`](../../docs/core_catalog/bindings/code.lm2#L794):**

  ```lm2
  code\jit\sljit\sljit_set_function_context(input_func_ptr input_context input_addr input_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitNativePPC_common.c:270](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitNativePPC_common.c#L270) · [sljitLir.h:2768](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2768)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_97843b57a7cf1127).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_set_function_context](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2771)

- [`code\jit\sljit_set_target`](../../docs/core_catalog/bindings/code.lm2#L1780)

  Set the destination address of the jump to this label.

  **Call shape [`sljit_set_target`](../../docs/core_catalog/bindings/code.lm2#L1780):**

  ```lm2
  code\jit\sljit\sljit_set_target(input_jump input_target)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1918](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1918) · [sljitLir.h:1919](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1919)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_d811d6781fc64e0e).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_set_target](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1919)

- [`code\jit\sljit_stack_resize`](../../docs/core_catalog/bindings/code.lm2#L1810)

  Can be used to increase (extend) or decrease (shrink) the stack memory area. The new start location inside the stack memory area is passed in the new_start argument. If the operation is successful, the returned value contains the start location. The start field of the stack object is also set to this value. In case of an error, the stack object is not changed, and the returned value is NULL. The function always fails if new_start is less than min_start or greater than end fields of the stack object.

  **Call shape [`sljit_stack_resize`](../../docs/core_catalog/bindings/code.lm2#L1810):**

  ```lm2
  code\jit\sljit\sljit_stack_resize(input_stack input_new_start input_extra_allocation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2719](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2719) · [sljitLir.h:2743](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2743)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_118ab28167165076).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_stack_resize](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2743)

- [`code\jit\sljit_emit_const`](../../docs/core_catalog/bindings/code.lm2#L1717)

  Store a value that can be changed at runtime. The constant can be managed by sljit_get_const_addr and sljit_set_const.

  **Call shape [`sljit_emit_const`](../../docs/core_catalog/bindings/code.lm2#L1717):**

  ```lm2
  code\jit\sljit\sljit_emit_const(input_compiler input_op input_dst input_dstw input_init_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2440](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2440) · [sljitLir.h:2450](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2450)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_f8269fd3ab88345d).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_const](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2450)

- [`code\jit\sljit_emit_enter`](../../docs/core_catalog/bindings/code.lm2#L1169)

  The local_size must be >= 0 and <= SLJIT_MAX_LOCAL_SIZE.

  **Call shape [`sljit_emit_enter`](../../docs/core_catalog/bindings/code.lm2#L1169):**

  ```lm2
  code\jit\sljit\sljit_emit_enter(input_compiler input_options input_arg_types input_scratches input_saveds input_local_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:934](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L934) · [sljitLir.h:937](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L937)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_b9e11618c06dbbf5).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_enter](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L937)

- [`code\jit\sljit_emit_fset32`](../../docs/core_catalog/bindings/code.lm2#L974)

  Sets a floating point register to an immediate value.

  **Call shape [`sljit_emit_fset32`](../../docs/core_catalog/bindings/code.lm2#L974):**

  ```lm2
  code\jit\sljit\sljit_emit_fset32(input_compiler input_freg input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1620](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1620) · [sljitLir.h:1622](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1622)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_a9ad0efac3ae5827).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_fset32](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1622)

- [`code\jit\sljit_emit_fset64`](../../docs/core_catalog/bindings/code.lm2#L988)

  **Call shape [`sljit_emit_fset64`](../../docs/core_catalog/bindings/code.lm2#L988):**

  ```lm2
  code\jit\sljit\sljit_emit_fset64(input_compiler input_freg input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:1624](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1624)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_6da5fc994adf04f6).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_fset64](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1624)

<a id="purpose-code"></a>
## Code, memory and execution

After emitting instructions, obtain an executable block. Retain its memory during calls and release it separately from the compiler.

| Arguments | Purpose and use |
| --- | --- |
| `compiler`, `allocator_data`, `user_data` | Compiler holds code under construction; allocator_data is passed to its allocator, while user_data is separate application data. Free_compiler releases the compiler. |
| `size` | In alloc_memory this is the byte size: at most 64 on a 32-bit system and 128 on a 64-bit system. The allocated memory belongs to the compiler. |
| `buffer`, `size`, `options` | Serialize returns a new buffer and writes its byte size through size; options uses SLJIT_SERIALIZE_*. Deserialize reads that buffer of the supplied byte size and requires options = 0. |
| `code`, `exec_allocator_data` | Generate_code returns executable code; options selects SLJIT_GENERATE_CODE_*. Exec_allocator_data belongs to the executable-memory allocator and is also passed to free_code. |
| `verbose` | A FILE stream for diagnostic output; NULL disables output. |

- [`code\jit\sljit_alloc_memory`](../../docs/core_catalog/bindings/code.lm2#L895)

  Allocate a small amount of memory. The size must be <= 64 bytes on 32 bit, and <= 128 bytes on 64 bit architectures. The memory area is owned by the compiler, and freed by sljit_free_compiler. The returned pointer is sizeof(sljit_sw) aligned. Excellent for allocating small blocks during compiling, and no need to worry about freeing them. The size is enough to contain at most 16 pointers. If the size is outside of the range, the function will return with NULL. However, this return value does not indicate that there is no more memory (does not set the current error code of the compiler to out-of-memory status).

  **Call shape [`sljit_alloc_memory`](../../docs/core_catalog/bindings/code.lm2#L895):**

  ```lm2
  code\jit\sljit\sljit_alloc_memory(input_compiler input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:690](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L690) · [sljitLir.h:699](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L699)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_e89b0a52ecf8cbb8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_alloc_memory](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L699)

- [`code\jit\sljit_compiler_get_allocator_data`](../../docs/core_catalog/bindings/code.lm2#L1976)

  Returns the allocator data passed to sljit_create_compiler.

  **Call shape [`sljit_compiler_get_allocator_data`](../../docs/core_catalog/bindings/code.lm2#L1976):**

  ```lm2
  code\jit\sljit\sljit_compiler_get_allocator_data(input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:701](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L701) · [sljitLir.h:702](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L702)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_fe7cf6c412eca20e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_compiler_get_allocator_data](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L702)

- [`code\jit\sljit_compiler_get_user_data`](../../docs/core_catalog/bindings/code.lm2#L1981)

  **Call shape [`sljit_compiler_get_user_data`](../../docs/core_catalog/bindings/code.lm2#L1981):**

  ```lm2
  code\jit\sljit\sljit_compiler_get_user_data(input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:705](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L705)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_b1e07e9c1248f388).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_compiler_get_user_data](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L705)

- [`code\jit\sljit_compiler_set_user_data`](../../docs/core_catalog/bindings/code.lm2#L824)

  Sets/get the user data for a compiler.

  **Call shape [`sljit_compiler_set_user_data`](../../docs/core_catalog/bindings/code.lm2#L824):**

  ```lm2
  code\jit\sljit\sljit_compiler_set_user_data(input_compiler input_user_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:703](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L703) · [sljitLir.h:704](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L704)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_48c07dc146d75ffa).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_compiler_set_user_data](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L704)

- [`code\jit\sljit_compiler_verbose`](../../docs/core_catalog/bindings/code.lm2#L837)

  Passing NULL disables verbose.

  **Call shape [`sljit_compiler_verbose`](../../docs/core_catalog/bindings/code.lm2#L837):**

  ```lm2
  code\jit\sljit\sljit_compiler_verbose(input_compiler input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:708](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L708) · [sljitLir.h:709](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L709)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_06b5b0ec035a99da).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_compiler_verbose](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L709)

- [`code\jit\sljit_create_compiler`](../../docs/core_catalog/bindings/code.lm2#L1922)

  Creates an SLJIT compiler. The allocator_data is required by some custom memory managers. This pointer is passed to SLJIT_MALLOC and SLJIT_FREE macros. Most allocators (including the default one) ignores this value, and it is recommended to pass NULL as a dummy value for allocator_data.

  **Call shape [`sljit_create_compiler`](../../docs/core_catalog/bindings/code.lm2#L1922):**

  ```lm2
  code\jit\sljit\sljit_create_compiler(input_allocator_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:663](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L663) · [sljitLir.h:670](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L670)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_a4af95035a7ed909).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_create_compiler](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L670)

- [`code\jit\sljit_deserialize_compiler`](../../docs/core_catalog/bindings/code.lm2#L812)

  Construct a new compiler instance from a buffer produced by sljit_serialize_compiler(). If the operation is successful, the new compiler instance is returned. Otherwise the returned value is NULL.

  **Call shape [`sljit_deserialize_compiler`](../../docs/core_catalog/bindings/code.lm2#L812):**

  ```lm2
  code\jit\sljit\sljit_deserialize_compiler(input_buffer input_size input_options input_allocator_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2637](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2637) · [sljitLir.h:2661](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2661)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_872a5a2a475c00bb).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_deserialize_compiler](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2661)

- [`code\jit\sljit_free_code`](../../docs/core_catalog/bindings/code.lm2#L1934)

  Free executable code.

  **Call shape [`sljit_free_code`](../../docs/core_catalog/bindings/code.lm2#L1934):**

  ```lm2
  code\jit\sljit\sljit_free_code(input_code input_exec_allocator_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:733](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L733) · [sljitLir.h:735](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L735)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_9501204662de9933).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_free_code](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L735)

- [`code\jit\sljit_free_compiler`](../../docs/core_catalog/bindings/code.lm2#L1958)

  Frees everything except the compiled machine code.

  **Call shape [`sljit_free_compiler`](../../docs/core_catalog/bindings/code.lm2#L1958):**

  ```lm2
  code\jit\sljit\sljit_free_compiler(input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:672](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L672) · [sljitLir.h:673](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L673)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_7dfaf473734e3b73).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_free_compiler](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L673)

- [`code\jit\sljit_free_unused_memory_exec`](../../docs/core_catalog/bindings/code.lm2#L1899)

  Free unused executable memory. The allocator keeps some free memory around to reduce the number of OS executable memory allocations. This improves performance since these calls are costly. However it is sometimes desired to free all unused memory regions, e.g. before the application terminates.

  **Call shape [`sljit_free_unused_memory_exec`](../../docs/core_catalog/bindings/code.lm2#L1899):**

  ```lm2
  code\jit\sljit\sljit_free_unused_memory_exec()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sljitLir.h:2776](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2776) · [sljitLir.h:2781](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2781)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_56bef411404977c5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_free_unused_memory_exec](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2781)

- [`code\jit\sljit_generate_code`](../../docs/core_catalog/bindings/code.lm2#L924)

  Create executable code from the instruction stream. This is the final step of the code generation, and no more instructions can be emitted after this call.

  **Call shape [`sljit_generate_code`](../../docs/core_catalog/bindings/code.lm2#L924):**

  ```lm2
  code\jit\sljit\sljit_generate_code(input_compiler input_options input_exec_allocator_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:724](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L724) · [sljitLir.h:731](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L731)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_19caaac27d8c7c51).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_generate_code](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L731)

- [`code\jit\sljit_get_compiler_error`](../../docs/core_catalog/bindings/code.lm2#L2033)

  Returns the current error code. If an error occurres, future calls which uses the same compiler argument returns early with the same error code. Thus there is no need for checking the error after every call, it is enough to do it after the code is compiled. Removing these checks increases the performance of the compiling process.

  **Call shape [`sljit_get_compiler_error`](../../docs/core_catalog/bindings/code.lm2#L2033):**

  ```lm2
  code\jit\sljit\sljit_get_compiler_error(input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:675](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L675) · [sljitLir.h:680](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L680)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_b9a63a4225f0c477).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_compiler_error](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L680)

- [`code\jit\sljit_get_executable_offset`](../../docs/core_catalog/bindings/code.lm2#L2046)

  When the protected executable allocator is used the JIT code is mapped twice. The first mapping has read/write and the second mapping has read/exec permissions. This function returns with the relative offset of the executable mapping using the writable mapping as the base after the machine code is successfully generated. The returned value is always 0 for the normal executable allocator, since it uses only one mapping with read/write/exec permissions. Dynamic code modifications requires this value.

  **Call shape [`sljit_get_executable_offset`](../../docs/core_catalog/bindings/code.lm2#L2046):**

  ```lm2
  code\jit\sljit\sljit_get_executable_offset(input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:737](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L737) · [sljitLir.h:746](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L746)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_37f7766a0f632dd7).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_executable_offset](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L746)

- [`code\jit\sljit_get_generated_code_size`](../../docs/core_catalog/bindings/code.lm2#L2057)

  The executable memory consumption of the generated code can be retrieved by this function. The returned value can be used for statistical purposes.

  **Call shape [`sljit_get_generated_code_size`](../../docs/core_catalog/bindings/code.lm2#L2057):**

  ```lm2
  code\jit\sljit\sljit_get_generated_code_size(input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:748](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L748) · [sljitLir.h:752](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L752)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_406080f344b99a1e).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_generated_code_size](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L752)

- [`code\jit\sljit_serialize_compiler`](../../docs/core_catalog/bindings/code.lm2#L941)

  Serialize the internal structure of the compiler into a buffer. If the serialization is successful, the returned value is a newly allocated buffer which is allocated by the memory allocator assigned to the compiler. Otherwise the returned value is NULL. Unlike sljit_generate_code(), serialization does not modify the internal state of the compiler, so the code generation can be continued.

  **Call shape [`sljit_serialize_compiler`](../../docs/core_catalog/bindings/code.lm2#L941):**

  ```lm2
  code\jit\sljit\sljit_serialize_compiler(input_compiler input_options input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2612](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2612) · [sljitLir.h:2634](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2634)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_e2201e439a5d8198).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_serialize_compiler](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2634)

- [`code\jit\sljit_set_compiler_memory_error`](../../docs/core_catalog/bindings/code.lm2#L1966)

  Sets the compiler error code to SLJIT_ERR_ALLOC_FAILED except if an error was detected before. After the error code is set the compiler behaves as if the allocation failure happened during an SLJIT function call. This can greatly simplify error checking, since it is enough to check the compiler status after the code is compiled.

  **Call shape [`sljit_set_compiler_memory_error`](../../docs/core_catalog/bindings/code.lm2#L1966):**

  ```lm2
  code\jit\sljit\sljit_set_compiler_memory_error(input_compiler)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:682](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L682) · [sljitLir.h:688](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L688)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_7c032810fffdca05).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_set_compiler_memory_error](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L688)

<a id="example-capi_b9a63a4225f0c477"></a>
### Call template: `code\jit\sljit_get_compiler_error`

Inspect a freshly created compiler before emitting any instructions.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @code\jit\sljit\struct_sljit_compiler: compiler
        return: code\jit\sljit\sljit_s32
        run:
            return: code\jit\sljit_get_compiler_error(compiler)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `compiler` | A successfully allocated sljit_compiler with no emitted operations and no manually injected error. |

Conditions of this example:

- Create the compiler using the supported target profile and keep it alive; free it after the query.
- Decode SLJIT_INLINE sljit_s32 as its admitted signed 32-bit ABI rather than treating the declaration decoration as a new scalar type.

The check expects the native result: `0`.

[LMX example](../../docs/core_catalog/bindings/base_sljit.help.lm2#L48) · [LMX test](../../docs/core_catalog/bindings/base_sljit.help.lm2#L61)

Test execution status: `NOT_RUN`.

<a id="purpose-configuration"></a>
## Capabilities and diagnostics

Check compiler state and required instruction support before using a code variant.

| Arguments | Purpose and use |
| --- | --- |
| `type`, `feature_type` | Type selects a comparison for cmp_info; feature_type selects a CPU feature for has_cpu_feature. Get_platform_name takes no arguments and returns the platform name. |
| `compiler`, `current_flags` | Set_current_flags tells the compiler which flags are already set before their next use. |
| `addr`, `size`, `executable_offset` | The address and byte size select a read-only buffer; executable_offset relates its writable and executable mappings. A start_writing → end_writing pair permits changing one buffer at a time. |

- [`code\jit\sljit_cmp_info`](../../docs/core_catalog/bindings/code.lm2#L2237)

  If type is between SLJIT_ORDERED_EQUAL and SLJIT_ORDERED_LESS_EQUAL, sljit_cmp_info returns with: zero - if the cpu supports the floating point comparison type one - if the comparison requires two machine instructions two - if the comparison requires more than two machine instructions

  **Call shape [`sljit_cmp_info`](../../docs/core_catalog/bindings/code.lm2#L2237):**

  ```lm2
  code\jit\sljit\sljit_cmp_info(input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:818](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L818) · [sljitLir.h:828](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L828)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_242972bdfcc2c16c).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_cmp_info](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L828)

- [`code\jit\sljit_get_platform_name`](../../docs/core_catalog/bindings/code.lm2#L1909)

  Get the human readable name of the platform. Can be useful on platforms like ARM, where ARM and Thumb2 functions can be mixed, and it is useful to know the type of the code generator.

  **Call shape [`sljit_get_platform_name`](../../docs/core_catalog/bindings/code.lm2#L1909):**

  ```lm2
  code\jit\sljit\sljit_get_platform_name()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [sljitLir.h:2668](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2668) · [sljitLir.h:2671](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2671)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_33ffb3378d7e33f7).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_platform_name](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2671)

- [`code\jit\sljit_has_cpu_feature`](../../docs/core_catalog/bindings/code.lm2#L2212)

  **Call shape [`sljit_has_cpu_feature`](../../docs/core_catalog/bindings/code.lm2#L2212):**

  ```lm2
  code\jit\sljit\sljit_has_cpu_feature(input_feature_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:816](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L816)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_fa5718aae5b7d38b).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_has_cpu_feature](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L816)

- [`code\jit\sljit_read_only_buffer_end_writing`](../../docs/core_catalog/bindings/code.lm2#L1872)

  **Call shape [`sljit_read_only_buffer_end_writing`](../../docs/core_catalog/bindings/code.lm2#L1872):**

  ```lm2
  code\jit\sljit\sljit_read_only_buffer_end_writing(input_addr input_size input_executable_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2499](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2499)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_a79ca1cd787517cf).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_read_only_buffer_end_writing](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2499)

- [`code\jit\sljit_read_only_buffer_start_writing`](../../docs/core_catalog/bindings/code.lm2#L1887)

  Only a single buffer is writable at a time, so sljit_read_only_buffer_end_writing() must be called before sljit_read_only_buffer_start_writing() is called again.

  **Call shape [`sljit_read_only_buffer_start_writing`](../../docs/core_catalog/bindings/code.lm2#L1887):**

  ```lm2
  code\jit\sljit\sljit_read_only_buffer_start_writing(input_addr input_size input_executable_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2496](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2496) · [sljitLir.h:2498](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2498)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_ce2eda03dea317c4).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_read_only_buffer_start_writing](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2498)

- [`code\jit\sljit_set_current_flags`](../../docs/core_catalog/bindings/code.lm2#L867)

  Define the currently available CPU status flags. It is usually used after an sljit_emit_label or sljit_emit_op_custom operations to define which CPU status flags are available.

  **Call shape [`sljit_set_current_flags`](../../docs/core_catalog/bindings/code.lm2#L867):**

  ```lm2
  code\jit\sljit\sljit_set_current_flags(input_compiler input_current_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [sljitLir.h:2558](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2558) · [sljitLir.h:2565](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2565)

  [Full method reference](../../docs/core_catalog/bindings/help/base_sljit.md#method-capi_bfc39a8d1d233241).

  **Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_set_current_flags](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2565)

[All operator groups](../operators.en.md)
