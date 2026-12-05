# Machine-code generation

Machine-code generation — the SLJIT library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `code\jit`.

A JIT builds machine code while the program runs. Create a compiler, describe its inputs and working registers, emit instructions and branches, then obtain the generated code. The compiler and the generated code have separate lifetimes.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| SLJIT | [Help](../../docs/core_catalog/bindings/base_sljit.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_sljit.lm3) | Portable low-level JIT code generation through an owned compiler object. |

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

- [`code\jit\sljit_emit_aligned_label`](../../docs/core_catalog/bindings/base_sljit.lm3#L988)
- [`code\jit\sljit_jump_is_mov_addr`](../../docs/core_catalog/bindings/base_sljit.lm3#L2055)

### SIMD and atomic access

SIMD processes multiple register elements, while atomic forms provide specific memory-access operations.

| Arguments | Meaning and use |
| --- | --- |
| `compiler` | Compiler object receiving the emitted machine instruction. |
| `op`, `type` | Operation and `SLJIT_*` flags: instruction kind, width and selected mode. |
| `src`, `srcw`, `srcdst`, `srcdstw`, `src2`, `src2w`, `dst`, `dstw` | Pairs such as `src/srcw` and `dst/dstw` specify a register, memory address or immediate. The extra word carries a value or displacement; destinations use register/address forms supported by the instruction. |
| `dst_reg`, `mem_reg`, `src_reg`, `temp_reg` | In atomic operations, `mem_reg` holds the memory address, `dst_reg` receives the loaded value, `src_reg` supplies the stored value and `temp_reg` is a temporary register. |
| `vreg`, `dst_vreg`, `src1_vreg`, `lane_index`, `src_lane_index` | Source/destination vector registers and lane indices. SIMD flags specify register and element widths; the STORE flag of `lane_mov` selects transfer out of the vector register. |

- [`code\jit\sljit_emit_atomic_load`](../../docs/core_catalog/bindings/base_sljit.lm3#L1002)
- [`code\jit\sljit_emit_atomic_store`](../../docs/core_catalog/bindings/base_sljit.lm3#L1017)
- [`code\jit\sljit_emit_simd_extend`](../../docs/core_catalog/bindings/base_sljit.lm3#L1622)
- [`code\jit\sljit_emit_simd_lane_mov`](../../docs/core_catalog/bindings/base_sljit.lm3#L1638)
- [`code\jit\sljit_emit_simd_lane_replicate`](../../docs/core_catalog/bindings/base_sljit.lm3#L1655)
- [`code\jit\sljit_emit_simd_mov`](../../docs/core_catalog/bindings/base_sljit.lm3#L1671)
- [`code\jit\sljit_emit_simd_op2`](../../docs/core_catalog/bindings/base_sljit.lm3#L1687)
- [`code\jit\sljit_emit_simd_replicate`](../../docs/core_catalog/bindings/base_sljit.lm3#L1704)
- [`code\jit\sljit_emit_simd_sign`](../../docs/core_catalog/bindings/base_sljit.lm3#L1720)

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

### Floating-point instructions

These variants use floating-point registers, values and comparisons.

| Arguments | Meaning and use |
| --- | --- |
| `compiler` | Compiler object receiving the emitted machine instruction. |
| `op`, `type` | Operation and `SLJIT_*` flags: instruction kind, width and selected mode. |
| `src`, `srcw`, `src1`, `src1w`, `src2`, `src2w`, `dst`, `dstw`, `mem`, `memw` | Pairs such as `src/srcw` and `dst/dstw` specify a register, memory address or immediate. The extra word carries a value or displacement; destinations use register/address forms supported by the instruction. |
| `freg`, `dst_freg`, `src2_freg`, `reg` | Floating-point registers and an integer register for copying representations; `dst_freg` receives the result. Memory-transfer flags select load/store direction. |

- [`code\jit\sljit_emit_fcmp`](../../docs/core_catalog/bindings/base_sljit.lm3#L1097)
- [`code\jit\sljit_emit_fcopy`](../../docs/core_catalog/bindings/base_sljit.lm3#L1114)
- [`code\jit\sljit_emit_fmem`](../../docs/core_catalog/bindings/base_sljit.lm3#L1129)
- [`code\jit\sljit_emit_fmem_update`](../../docs/core_catalog/bindings/base_sljit.lm3#L1145)
- [`code\jit\sljit_emit_fop1`](../../docs/core_catalog/bindings/base_sljit.lm3#L1161)
- [`code\jit\sljit_emit_fop2`](../../docs/core_catalog/bindings/base_sljit.lm3#L1178)
- [`code\jit\sljit_emit_fop2r`](../../docs/core_catalog/bindings/base_sljit.lm3#L1197)
- [`code\jit\sljit_emit_fselect`](../../docs/core_catalog/bindings/base_sljit.lm3#L1215)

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
## Code, memory and execution

After emitting instructions, obtain an executable block. Retain its memory during calls and release it separately from the compiler.

| Arguments | Purpose and use |
| --- | --- |
| `compiler`, `allocator_data`, `user_data` | Compiler holds code under construction; allocator_data is passed to its allocator, while user_data is separate application data. Free_compiler releases the compiler. |
| `size` | In alloc_memory this is the byte size: at most 64 on a 32-bit system and 128 on a 64-bit system. The allocated memory belongs to the compiler. |
| `buffer`, `size`, `options` | Serialize returns a new buffer and writes its byte size through size; options uses SLJIT_SERIALIZE_*. Deserialize reads that buffer of the supplied byte size and requires options = 0. |
| `code`, `exec_allocator_data` | Generate_code returns executable code; options selects SLJIT_GENERATE_CODE_*. Exec_allocator_data belongs to the executable-memory allocator and is also passed to free_code. |
| `verbose` | A FILE stream for diagnostic output; NULL disables output. |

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
### Example: `code\jit\sljit_get_compiler_error`

Inspect a freshly created compiler before emitting any instructions.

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

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `compiler` | A successfully allocated sljit_compiler with no emitted operations and no manually injected error. |

Conditions of this example:

- Create the compiler using the supported target profile and keep it alive; free it after the query.
- Decode SLJIT_INLINE sljit_s32 as its admitted signed 32-bit ABI rather than treating the declaration decoration as a new scalar type.

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/base_sljit.help.lmx#L50) · [LMX test](../../docs/core_catalog/bindings/base_sljit.help.lmx#L72)


<a id="purpose-configuration"></a>
## Capabilities and diagnostics

Check compiler state and required instruction support before using a code variant.

| Arguments | Purpose and use |
| --- | --- |
| `type`, `feature_type` | Type selects a comparison for cmp_info; feature_type selects a CPU feature for has_cpu_feature. Get_platform_name takes no arguments and returns the platform name. |
| `compiler`, `current_flags` | Set_current_flags tells the compiler which flags are already set before their next use. |
| `addr`, `size`, `executable_offset` | The address and byte size select a read-only buffer; executable_offset relates its writable and executable mappings. A start_writing → end_writing pair permits changing one buffer at a time. |

- [`code\jit\sljit_cmp_info`](../../docs/core_catalog/bindings/base_sljit.lm3#L899)
- [`code\jit\sljit_get_platform_name`](../../docs/core_catalog/bindings/base_sljit.lm3#L1971)
- [`code\jit\sljit_has_cpu_feature`](../../docs/core_catalog/bindings/base_sljit.lm3#L1995)
- [`code\jit\sljit_read_only_buffer_end_writing`](../../docs/core_catalog/bindings/base_sljit.lm3#L2067)
- [`code\jit\sljit_read_only_buffer_start_writing`](../../docs/core_catalog/bindings/base_sljit.lm3#L2081)
- [`code\jit\sljit_set_current_flags`](../../docs/core_catalog/bindings/base_sljit.lm3#L2153)

[All operator groups](../operators.en.md)
