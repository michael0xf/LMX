# Machine-code generation

Machine-code generation — the SLJIT library.

[All operator groups](../operators.en.md)

Group: `code\jit`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| SLJIT | [Help](../../docs/core_catalog/bindings/base_sljit.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_sljit.lm3) | [Catalog](../../docs/core_catalog/catalog/base_sljit.lmx) |

## Contents

- [Instruction generation](#purpose-instructions)
- [Branches, calls and labels](#purpose-flow)
- [Registers, stack and constants](#purpose-registers)
- [Code, memory and execution](#purpose-code)
- [Capabilities and diagnostics](#purpose-configuration)

<a id="purpose-instructions"></a>
## Instruction generation

- [`code\jit\sljit_emit_aligned_label`](../../docs/core_catalog/catalog/base_sljit.lmx#L99)
- [`code\jit\sljit_emit_atomic_load`](../../docs/core_catalog/catalog/base_sljit.lmx#L100)
- [`code\jit\sljit_emit_atomic_store`](../../docs/core_catalog/catalog/base_sljit.lmx#L101)
- [`code\jit\sljit_emit_call`](../../docs/core_catalog/catalog/base_sljit.lmx#L102)
- [`code\jit\sljit_emit_cmp`](../../docs/core_catalog/catalog/base_sljit.lmx#L103)
- [`code\jit\sljit_emit_const`](../../docs/core_catalog/catalog/base_sljit.lmx#L104)
- [`code\jit\sljit_emit_enter`](../../docs/core_catalog/catalog/base_sljit.lmx#L105)
- [`code\jit\sljit_emit_fcmp`](../../docs/core_catalog/catalog/base_sljit.lmx#L106)
- [`code\jit\sljit_emit_fcopy`](../../docs/core_catalog/catalog/base_sljit.lmx#L107)
- [`code\jit\sljit_emit_fmem`](../../docs/core_catalog/catalog/base_sljit.lmx#L108)
- [`code\jit\sljit_emit_fmem_update`](../../docs/core_catalog/catalog/base_sljit.lmx#L109)
- [`code\jit\sljit_emit_fop1`](../../docs/core_catalog/catalog/base_sljit.lmx#L110)
- [`code\jit\sljit_emit_fop2`](../../docs/core_catalog/catalog/base_sljit.lmx#L111)
- [`code\jit\sljit_emit_fop2r`](../../docs/core_catalog/catalog/base_sljit.lmx#L112)
- [`code\jit\sljit_emit_fselect`](../../docs/core_catalog/catalog/base_sljit.lmx#L113)
- [`code\jit\sljit_emit_fset32`](../../docs/core_catalog/catalog/base_sljit.lmx#L114)
- [`code\jit\sljit_emit_fset64`](../../docs/core_catalog/catalog/base_sljit.lmx#L115)
- [`code\jit\sljit_emit_icall`](../../docs/core_catalog/catalog/base_sljit.lmx#L116)
- [`code\jit\sljit_emit_ijump`](../../docs/core_catalog/catalog/base_sljit.lmx#L117)
- [`code\jit\sljit_emit_jump`](../../docs/core_catalog/catalog/base_sljit.lmx#L118)
- [`code\jit\sljit_emit_label`](../../docs/core_catalog/catalog/base_sljit.lmx#L119)
- [`code\jit\sljit_emit_mem`](../../docs/core_catalog/catalog/base_sljit.lmx#L120)
- [`code\jit\sljit_emit_mem_update`](../../docs/core_catalog/catalog/base_sljit.lmx#L121)
- [`code\jit\sljit_emit_op0`](../../docs/core_catalog/catalog/base_sljit.lmx#L122)
- [`code\jit\sljit_emit_op1`](../../docs/core_catalog/catalog/base_sljit.lmx#L123)
- [`code\jit\sljit_emit_op2`](../../docs/core_catalog/catalog/base_sljit.lmx#L124)
- [`code\jit\sljit_emit_op2_shift`](../../docs/core_catalog/catalog/base_sljit.lmx#L125)
- [`code\jit\sljit_emit_op2cmpz`](../../docs/core_catalog/catalog/base_sljit.lmx#L126)
- [`code\jit\sljit_emit_op2r`](../../docs/core_catalog/catalog/base_sljit.lmx#L127)
- [`code\jit\sljit_emit_op2u`](../../docs/core_catalog/catalog/base_sljit.lmx#L128)
- [`code\jit\sljit_emit_op_addr`](../../docs/core_catalog/catalog/base_sljit.lmx#L129)
- [`code\jit\sljit_emit_op_custom`](../../docs/core_catalog/catalog/base_sljit.lmx#L130)
- [`code\jit\sljit_emit_op_dst`](../../docs/core_catalog/catalog/base_sljit.lmx#L131)
- [`code\jit\sljit_emit_op_flags`](../../docs/core_catalog/catalog/base_sljit.lmx#L132)
- [`code\jit\sljit_emit_op_src`](../../docs/core_catalog/catalog/base_sljit.lmx#L133)
- [`code\jit\sljit_emit_return`](../../docs/core_catalog/catalog/base_sljit.lmx#L134)
- [`code\jit\sljit_emit_return_to`](../../docs/core_catalog/catalog/base_sljit.lmx#L135)
- [`code\jit\sljit_emit_return_void`](../../docs/core_catalog/catalog/base_sljit.lmx#L136)
- [`code\jit\sljit_emit_select`](../../docs/core_catalog/catalog/base_sljit.lmx#L137)
- [`code\jit\sljit_emit_shift_into`](../../docs/core_catalog/catalog/base_sljit.lmx#L138)
- [`code\jit\sljit_emit_simd_extend`](../../docs/core_catalog/catalog/base_sljit.lmx#L139)
- [`code\jit\sljit_emit_simd_lane_mov`](../../docs/core_catalog/catalog/base_sljit.lmx#L140)
- [`code\jit\sljit_emit_simd_lane_replicate`](../../docs/core_catalog/catalog/base_sljit.lmx#L141)
- [`code\jit\sljit_emit_simd_mov`](../../docs/core_catalog/catalog/base_sljit.lmx#L142)
- [`code\jit\sljit_emit_simd_op2`](../../docs/core_catalog/catalog/base_sljit.lmx#L143)
- [`code\jit\sljit_emit_simd_replicate`](../../docs/core_catalog/catalog/base_sljit.lmx#L144)
- [`code\jit\sljit_emit_simd_sign`](../../docs/core_catalog/catalog/base_sljit.lmx#L145)
- [`code\jit\sljit_jump_is_mov_addr`](../../docs/core_catalog/catalog/base_sljit.lmx#L173)

<a id="purpose-flow"></a>
## Branches, calls and labels

- [`code\jit\sljit_get_first_jump`](../../docs/core_catalog/catalog/base_sljit.lmx#L155)
- [`code\jit\sljit_get_first_label`](../../docs/core_catalog/catalog/base_sljit.lmx#L156)
- [`code\jit\sljit_get_jump_addr`](../../docs/core_catalog/catalog/base_sljit.lmx#L158)
- [`code\jit\sljit_get_label_abs_addr`](../../docs/core_catalog/catalog/base_sljit.lmx#L159)
- [`code\jit\sljit_get_label_addr`](../../docs/core_catalog/catalog/base_sljit.lmx#L160)
- [`code\jit\sljit_get_label_index`](../../docs/core_catalog/catalog/base_sljit.lmx#L161)
- [`code\jit\sljit_get_next_jump`](../../docs/core_catalog/catalog/base_sljit.lmx#L164)
- [`code\jit\sljit_get_next_label`](../../docs/core_catalog/catalog/base_sljit.lmx#L165)
- [`code\jit\sljit_jump_get_label`](../../docs/core_catalog/catalog/base_sljit.lmx#L169)
- [`code\jit\sljit_jump_get_target`](../../docs/core_catalog/catalog/base_sljit.lmx#L170)
- [`code\jit\sljit_jump_has_label`](../../docs/core_catalog/catalog/base_sljit.lmx#L171)
- [`code\jit\sljit_jump_has_target`](../../docs/core_catalog/catalog/base_sljit.lmx#L172)
- [`code\jit\sljit_set_jump_addr`](../../docs/core_catalog/catalog/base_sljit.lmx#L182)
- [`code\jit\sljit_set_label`](../../docs/core_catalog/catalog/base_sljit.lmx#L183)

<a id="purpose-registers"></a>
## Registers, stack and constants

- [`code\jit\sljit_allocate_stack`](../../docs/core_catalog/catalog/base_sljit.lmx#L91)
- [`code\jit\sljit_free_stack`](../../docs/core_catalog/catalog/base_sljit.lmx#L148)
- [`code\jit\sljit_get_const_addr`](../../docs/core_catalog/catalog/base_sljit.lmx#L152)
- [`code\jit\sljit_get_first_const`](../../docs/core_catalog/catalog/base_sljit.lmx#L154)
- [`code\jit\sljit_get_local_base`](../../docs/core_catalog/catalog/base_sljit.lmx#L162)
- [`code\jit\sljit_get_next_const`](../../docs/core_catalog/catalog/base_sljit.lmx#L163)
- [`code\jit\sljit_get_register_index`](../../docs/core_catalog/catalog/base_sljit.lmx#L167)
- [`code\jit\sljit_set_const`](../../docs/core_catalog/catalog/base_sljit.lmx#L178)
- [`code\jit\sljit_set_context`](../../docs/core_catalog/catalog/base_sljit.lmx#L179)
- [`code\jit\sljit_set_function_context`](../../docs/core_catalog/catalog/base_sljit.lmx#L181)
- [`code\jit\sljit_set_target`](../../docs/core_catalog/catalog/base_sljit.lmx#L184)
- [`code\jit\sljit_stack_resize`](../../docs/core_catalog/catalog/base_sljit.lmx#L185)

<a id="purpose-code"></a>
## Code, memory and execution

- [`code\jit\sljit_alloc_memory`](../../docs/core_catalog/catalog/base_sljit.lmx#L90)
- [`code\jit\sljit_compiler_get_allocator_data`](../../docs/core_catalog/catalog/base_sljit.lmx#L93)
- [`code\jit\sljit_compiler_get_user_data`](../../docs/core_catalog/catalog/base_sljit.lmx#L94)
- [`code\jit\sljit_compiler_set_user_data`](../../docs/core_catalog/catalog/base_sljit.lmx#L95)
- [`code\jit\sljit_compiler_verbose`](../../docs/core_catalog/catalog/base_sljit.lmx#L96)
- [`code\jit\sljit_create_compiler`](../../docs/core_catalog/catalog/base_sljit.lmx#L97)
- [`code\jit\sljit_deserialize_compiler`](../../docs/core_catalog/catalog/base_sljit.lmx#L98)
- [`code\jit\sljit_free_code`](../../docs/core_catalog/catalog/base_sljit.lmx#L146)
- [`code\jit\sljit_free_compiler`](../../docs/core_catalog/catalog/base_sljit.lmx#L147)
- [`code\jit\sljit_free_unused_memory_exec`](../../docs/core_catalog/catalog/base_sljit.lmx#L149)
- [`code\jit\sljit_generate_code`](../../docs/core_catalog/catalog/base_sljit.lmx#L150)
- [`code\jit\sljit_get_compiler_error`](../../docs/core_catalog/catalog/base_sljit.lmx#L151)
- [`code\jit\sljit_get_executable_offset`](../../docs/core_catalog/catalog/base_sljit.lmx#L153)
- [`code\jit\sljit_get_generated_code_size`](../../docs/core_catalog/catalog/base_sljit.lmx#L157)
- [`code\jit\sljit_serialize_compiler`](../../docs/core_catalog/catalog/base_sljit.lmx#L176)
- [`code\jit\sljit_set_compiler_memory_error`](../../docs/core_catalog/catalog/base_sljit.lmx#L177)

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

[Example and result check](../../docs/core_catalog/bindings/base_sljit.help.lmx)

<a id="purpose-configuration"></a>
## Capabilities and diagnostics

- [`code\jit\sljit_cmp_info`](../../docs/core_catalog/catalog/base_sljit.lmx#L92)
- [`code\jit\sljit_get_platform_name`](../../docs/core_catalog/catalog/base_sljit.lmx#L166)
- [`code\jit\sljit_has_cpu_feature`](../../docs/core_catalog/catalog/base_sljit.lmx#L168)
- [`code\jit\sljit_read_only_buffer_end_writing`](../../docs/core_catalog/catalog/base_sljit.lmx#L174)
- [`code\jit\sljit_read_only_buffer_start_writing`](../../docs/core_catalog/catalog/base_sljit.lmx#L175)
- [`code\jit\sljit_set_current_flags`](../../docs/core_catalog/catalog/base_sljit.lmx#L180)

[All operator groups](../operators.en.md)
