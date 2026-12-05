# Machine-code generation

Machine-code generation — the SLJIT library.

[All operator groups](../operators.en.md)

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

- `code\jit\sljit_emit_aligned_label`
- `code\jit\sljit_jump_is_mov_addr`

### SIMD and atomic access

SIMD processes multiple register elements, while atomic forms provide specific memory-access operations.

- `code\jit\sljit_emit_atomic_load`
- `code\jit\sljit_emit_atomic_store`
- `code\jit\sljit_emit_simd_extend`
- `code\jit\sljit_emit_simd_lane_mov`
- `code\jit\sljit_emit_simd_lane_replicate`
- `code\jit\sljit_emit_simd_mov`
- `code\jit\sljit_emit_simd_op2`
- `code\jit\sljit_emit_simd_replicate`
- `code\jit\sljit_emit_simd_sign`

### Integer instructions

This family specifies operations on registers, immediate values and memory operands.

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

### Floating-point instructions

These variants use floating-point registers, values and comparisons.

- `code\jit\sljit_emit_fcmp`
- `code\jit\sljit_emit_fcopy`
- `code\jit\sljit_emit_fmem`
- `code\jit\sljit_emit_fmem_update`
- `code\jit\sljit_emit_fop1`
- `code\jit\sljit_emit_fop2`
- `code\jit\sljit_emit_fop2r`
- `code\jit\sljit_emit_fselect`

<a id="purpose-flow"></a>
## Branches, calls and labels

A label records a code position; a branch or call is associated with it or with a target address.

Branches are bound to labels or addresses; return completes a generated call.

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
## Registers, stack and constants

The call context defines available registers and stack space, while constants and addresses supply values to the code.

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
## Code, memory and execution

After emitting instructions, obtain an executable block. Retain its memory during calls and release it separately from the compiler.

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

- `code\jit\sljit_cmp_info`
- `code\jit\sljit_get_platform_name`
- `code\jit\sljit_has_cpu_feature`
- `code\jit\sljit_read_only_buffer_end_writing`
- `code\jit\sljit_read_only_buffer_start_writing`
- `code\jit\sljit_set_current_flags`

[All operator groups](../operators.en.md)
