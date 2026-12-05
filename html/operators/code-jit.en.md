# Machine-code generation

[All operator groups](../operators.en.md)

Group: `code\jit`.

<a id="library-base-sljit"></a>
## sljit

Portable low-level JIT code generation through an owned compiler object. Generated code and compiler construction storage have separate lifetimes.

[Library help](../../docs/core_catalog/bindings/base_sljit.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/base_sljit.lm3) · [Operation catalog](../../docs/core_catalog/catalog/base_sljit.lmx)

### Example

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
| `compiler` | A successfully allocated sljit\_compiler with no emitted operations and no manually injected error. |

Conditions of this example:

- Create the compiler using the supported target profile and keep it alive; free it after the query.
- Decode SLJIT\_INLINE sljit\_s32 as its admitted signed 32-bit ABI rather than treating the declaration decoration as a new scalar type.

The example check expects: `0`.

[Example, result check and source references](../../docs/core_catalog/bindings/base_sljit.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`code\jit\sljit_alloc_memory`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L699) | `SLJIT_API_FUNC_ATTRIBUTE void * sljit_alloc_memory ( struct sljit_compiler * compiler , sljit_s32 size )` |
| [`code\jit\sljit_allocate_stack`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2716) | `SLJIT_API_FUNC_ATTRIBUTE struct sljit_stack * SLJIT_FUNC sljit_allocate_stack ( sljit_uw start_size , sljit_uw max_size , void * allocator_data )` |
| [`code\jit\sljit_cmp_info`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L828) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_cmp_info ( sljit_s32 type )` |
| [`code\jit\sljit_compiler_get_allocator_data`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L702) | `static SLJIT_INLINE void * sljit_compiler_get_allocator_data ( struct sljit_compiler * compiler )` |
| [`code\jit\sljit_compiler_get_user_data`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L705) | `static SLJIT_INLINE void * sljit_compiler_get_user_data ( struct sljit_compiler * compiler )` |
| [`code\jit\sljit_compiler_set_user_data`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L704) | `static SLJIT_INLINE void sljit_compiler_set_user_data ( struct sljit_compiler * compiler , void * user_data )` |
| [`code\jit\sljit_compiler_verbose`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L709) | `SLJIT_API_FUNC_ATTRIBUTE void sljit_compiler_verbose ( struct sljit_compiler * compiler , FILE * verbose )` |
| [`code\jit\sljit_create_compiler`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L670) | `SLJIT_API_FUNC_ATTRIBUTE struct sljit_compiler * sljit_create_compiler ( void * allocator_data )` |
| [`code\jit\sljit_deserialize_compiler`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2661) | `SLJIT_API_FUNC_ATTRIBUTE struct sljit_compiler * sljit_deserialize_compiler ( sljit_uw * buffer , sljit_uw size , sljit_s32 options , void * allocator_data )` |
| [`code\jit\sljit_emit_aligned_label`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1711) | `SLJIT_API_FUNC_ATTRIBUTE struct sljit_label * sljit_emit_aligned_label ( struct sljit_compiler * compiler , sljit_s32 alignment , struct sljit_read_only_buffer * buffers )` |
| [`code\jit\sljit_emit_atomic_load`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2401) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_atomic_load ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst_reg , sljit_s32 mem_reg )` |
| [`code\jit\sljit_emit_atomic_store`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2422) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_atomic_store ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 src_reg , sljit_s32 mem_reg , sljit_s32 temp_reg )` |
| [`code\jit\sljit_emit_call`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1864) | `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_call ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 arg_types )` |
| [`code\jit\sljit_emit_cmp`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1875) | `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_cmp ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )` |
| [`code\jit\sljit_emit_const`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2450) | `SLJIT_API_FUNC_ATTRIBUTE struct sljit_const * sljit_emit_const ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_sw init_value )` |
| [`code\jit\sljit_emit_enter`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L937) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_enter ( struct sljit_compiler * compiler , sljit_s32 options , sljit_s32 arg_types , sljit_s32 scratches , sljit_s32 saveds , sljit_s32 local_size )` |
| [`code\jit\sljit_emit_fcmp`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1889) | `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_fcmp ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )` |
| [`code\jit\sljit_emit_fcopy`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1662) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fcopy ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 freg , sljit_s32 reg )` |
| [`code\jit\sljit_emit_fmem`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2116) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fmem ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 freg , sljit_s32 mem , sljit_sw memw )` |
| [`code\jit\sljit_emit_fmem_update`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2130) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fmem_update ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 freg , sljit_s32 mem , sljit_sw memw )` |
| [`code\jit\sljit_emit_fop1`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1582) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fop1 ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src , sljit_sw srcw )` |
| [`code\jit\sljit_emit_fop2`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1602) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fop2 ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )` |
| [`code\jit\sljit_emit_fop2r`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1615) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fop2r ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst_freg , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )` |
| [`code\jit\sljit_emit_fselect`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2015) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fselect ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 dst_freg , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2_freg )` |
| [`code\jit\sljit_emit_fset32`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1622) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fset32 ( struct sljit_compiler * compiler , sljit_s32 freg , sljit_f32 value )` |
| [`code\jit\sljit_emit_fset64`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1624) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fset64 ( struct sljit_compiler * compiler , sljit_s32 freg , sljit_f64 value )` |
| [`code\jit\sljit_emit_icall`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1937) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_icall ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 arg_types , sljit_s32 src , sljit_sw srcw )` |
| [`code\jit\sljit_emit_ijump`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1927) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_ijump ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 src , sljit_sw srcw )` |
| [`code\jit\sljit_emit_jump`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1856) | `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_jump ( struct sljit_compiler * compiler , sljit_s32 type )` |
| [`code\jit\sljit_emit_label`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1669) | `SLJIT_API_FUNC_ATTRIBUTE struct sljit_label * sljit_emit_label ( struct sljit_compiler * compiler )` |
| [`code\jit\sljit_emit_mem`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2079) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_mem ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 reg , sljit_s32 mem , sljit_sw memw )` |
| [`code\jit\sljit_emit_mem_update`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2100) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_mem_update ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 reg , sljit_s32 mem , sljit_sw memw )` |
| [`code\jit\sljit_emit_op0`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1230) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op0 ( struct sljit_compiler * compiler , sljit_s32 op )` |
| [`code\jit\sljit_emit_op1`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1319) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op1 ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src , sljit_sw srcw )` |
| [`code\jit\sljit_emit_op2`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1400) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op2 ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )` |
| [`code\jit\sljit_emit_op2_shift`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1482) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op2_shift ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w , sljit_sw shift_arg )` |
| [`code\jit\sljit_emit_op2cmpz`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1911) | `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_op2cmpz ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )` |
| [`code\jit\sljit_emit_op2r`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1420) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op2r ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst_reg , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )` |
| [`code\jit\sljit_emit_op2u`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1408) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op2u ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )` |
| [`code\jit\sljit_emit_op_addr`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2465) | `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_op_addr ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw )` |
| [`code\jit\sljit_emit_op_custom`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2540) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op_custom ( struct sljit_compiler * compiler , void * instruction , sljit_u32 size )` |
| [`code\jit\sljit_emit_op_dst`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1538) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op_dst ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw )` |
| [`code\jit\sljit_emit_op_flags`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1951) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op_flags ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 type )` |
| [`code\jit\sljit_emit_op_src`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1525) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op_src ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 src , sljit_sw srcw )` |
| [`code\jit\sljit_emit_return`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L967) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_return ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 src , sljit_sw srcw )` |
| [`code\jit\sljit_emit_return_to`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L978) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_return_to ( struct sljit_compiler * compiler , sljit_s32 src , sljit_sw srcw )` |
| [`code\jit\sljit_emit_return_void`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L965) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_return_void ( struct sljit_compiler * compiler )` |
| [`code\jit\sljit_emit_select`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1995) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_select ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 dst_reg , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2_reg )` |
| [`code\jit\sljit_emit_shift_into`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1464) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_shift_into ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst_reg , sljit_s32 src1_reg , sljit_s32 src2_reg , sljit_s32 src3 , sljit_sw src3w )` |
| [`code\jit\sljit_emit_simd_extend`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2313) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_extend ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 vreg , sljit_s32 src , sljit_sw srcw )` |
| [`code\jit\sljit_emit_simd_lane_mov`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2261) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_lane_mov ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 vreg , sljit_s32 lane_index , sljit_s32 srcdst , sljit_sw srcdstw )` |
| [`code\jit\sljit_emit_simd_lane_replicate`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2280) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_lane_replicate ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 vreg , sljit_s32 src , sljit_s32 src_lane_index )` |
| [`code\jit\sljit_emit_simd_mov`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2201) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_mov ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 vreg , sljit_s32 srcdst , sljit_sw srcdstw )` |
| [`code\jit\sljit_emit_simd_op2`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2361) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_op2 ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 dst_vreg , sljit_s32 src1_vreg , sljit_s32 src2 , sljit_sw src2w )` |
| [`code\jit\sljit_emit_simd_replicate`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2223) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_replicate ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 vreg , sljit_s32 src , sljit_sw srcw )` |
| [`code\jit\sljit_emit_simd_sign`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2331) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_sign ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 vreg , sljit_s32 dst , sljit_sw dstw )` |
| [`code\jit\sljit_free_code`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L735) | `SLJIT_API_FUNC_ATTRIBUTE void sljit_free_code ( void * code , void * exec_allocator_data )` |
| [`code\jit\sljit_free_compiler`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L673) | `SLJIT_API_FUNC_ATTRIBUTE void sljit_free_compiler ( struct sljit_compiler * compiler )` |
| [`code\jit\sljit_free_stack`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2717) | `SLJIT_API_FUNC_ATTRIBUTE void SLJIT_FUNC sljit_free_stack ( struct sljit_stack * stack , void * allocator_data )` |
| [`code\jit\sljit_free_unused_memory_exec`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2781) | `SLJIT_API_FUNC_ATTRIBUTE void sljit_free_unused_memory_exec ( void )` |
| [`code\jit\sljit_generate_code`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L731) | `SLJIT_API_FUNC_ATTRIBUTE void * sljit_generate_code ( struct sljit_compiler * compiler , sljit_s32 options , void * exec_allocator_data )` |
| [`code\jit\sljit_get_compiler_error`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L680) | `static SLJIT_INLINE sljit_s32 sljit_get_compiler_error ( struct sljit_compiler * compiler )` |
| [`code\jit\sljit_get_const_addr`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2488) | `static SLJIT_INLINE sljit_uw sljit_get_const_addr ( struct sljit_const * const_ )` |
| [`code\jit\sljit_get_executable_offset`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L746) | `static SLJIT_INLINE sljit_sw sljit_get_executable_offset ( struct sljit_compiler * compiler )` |
| [`code\jit\sljit_get_first_const`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2579) | `static SLJIT_INLINE struct sljit_const * sljit_get_first_const ( struct sljit_compiler * compiler )` |
| [`code\jit\sljit_get_first_jump`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2578) | `static SLJIT_INLINE struct sljit_jump * sljit_get_first_jump ( struct sljit_compiler * compiler )` |
| [`code\jit\sljit_get_first_label`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2577) | `static SLJIT_INLINE struct sljit_label * sljit_get_first_label ( struct sljit_compiler * compiler )` |
| [`code\jit\sljit_get_generated_code_size`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L752) | `static SLJIT_INLINE sljit_uw sljit_get_generated_code_size ( struct sljit_compiler * compiler )` |
| [`code\jit\sljit_get_jump_addr`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2487) | `static SLJIT_INLINE sljit_uw sljit_get_jump_addr ( struct sljit_jump * jump )` |
| [`code\jit\sljit_get_label_abs_addr`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2478) | `static SLJIT_INLINE sljit_uw sljit_get_label_abs_addr ( struct sljit_label * label )` |
| [`code\jit\sljit_get_label_addr`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2476) | `static SLJIT_INLINE sljit_uw sljit_get_label_addr ( struct sljit_label * label )` |
| [`code\jit\sljit_get_label_index`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2594) | `SLJIT_API_FUNC_ATTRIBUTE sljit_uw sljit_get_label_index ( struct sljit_label * label )` |
| [`code\jit\sljit_get_local_base`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2438) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_get_local_base ( struct sljit_compiler * compiler , sljit_s32 dst , sljit_sw dstw , sljit_sw offset )` |
| [`code\jit\sljit_get_next_const`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2583) | `static SLJIT_INLINE struct sljit_const * sljit_get_next_const ( struct sljit_const * const_ )` |
| [`code\jit\sljit_get_next_jump`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2582) | `static SLJIT_INLINE struct sljit_jump * sljit_get_next_jump ( struct sljit_jump * jump )` |
| [`code\jit\sljit_get_next_label`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2581) | `static SLJIT_INLINE struct sljit_label * sljit_get_next_label ( struct sljit_label * label )` |
| [`code\jit\sljit_get_platform_name`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2671) | `SLJIT_API_FUNC_ATTRIBUTE const char * sljit_get_platform_name ( void )` |
| [`code\jit\sljit_get_register_index`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2527) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_get_register_index ( sljit_s32 type , sljit_s32 reg )` |
| [`code\jit\sljit_has_cpu_feature`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L816) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_has_cpu_feature ( sljit_s32 feature_type )` |
| [`code\jit\sljit_jump_get_label`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2601) | `static SLJIT_INLINE struct sljit_label * sljit_jump_get_label ( struct sljit_jump * jump )` |
| [`code\jit\sljit_jump_get_target`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2603) | `static SLJIT_INLINE sljit_uw sljit_jump_get_target ( struct sljit_jump * jump )` |
| [`code\jit\sljit_jump_has_label`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2600) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_jump_has_label ( struct sljit_jump * jump )` |
| [`code\jit\sljit_jump_has_target`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2602) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_jump_has_target ( struct sljit_jump * jump )` |
| [`code\jit\sljit_jump_is_mov_addr`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2604) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_jump_is_mov_addr ( struct sljit_jump * jump )` |
| [`code\jit\sljit_read_only_buffer_end_writing`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2499) | `SLJIT_API_FUNC_ATTRIBUTE void sljit_read_only_buffer_end_writing ( sljit_uw addr , sljit_uw size , sljit_sw executable_offset )` |
| [`code\jit\sljit_read_only_buffer_start_writing`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2498) | `SLJIT_API_FUNC_ATTRIBUTE void * sljit_read_only_buffer_start_writing ( sljit_uw addr , sljit_uw size , sljit_sw executable_offset )` |
| [`code\jit\sljit_serialize_compiler`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2634) | `SLJIT_API_FUNC_ATTRIBUTE sljit_uw * sljit_serialize_compiler ( struct sljit_compiler * compiler , sljit_s32 options , sljit_uw * size )` |
| [`code\jit\sljit_set_compiler_memory_error`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L688) | `SLJIT_API_FUNC_ATTRIBUTE void sljit_set_compiler_memory_error ( struct sljit_compiler * compiler )` |
| [`code\jit\sljit_set_const`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2494) | `SLJIT_API_FUNC_ATTRIBUTE void sljit_set_const ( sljit_uw addr , sljit_s32 op , sljit_sw new_constant , sljit_sw executable_offset )` |
| [`code\jit\sljit_set_context`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L954) | `SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_set_context ( struct sljit_compiler * compiler , sljit_s32 options , sljit_s32 arg_types , sljit_s32 scratches , sljit_s32 saveds , sljit_s32 local_size )` |
| [`code\jit\sljit_set_current_flags`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2565) | `SLJIT_API_FUNC_ATTRIBUTE void sljit_set_current_flags ( struct sljit_compiler * compiler , sljit_s32 current_flags )` |
| [`code\jit\sljit_set_function_context`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2771) | `SLJIT_API_FUNC_ATTRIBUTE void sljit_set_function_context ( void * * func_ptr , struct sljit_function_context * context , sljit_uw addr , void ( * func ) ( void ) )` |
| [`code\jit\sljit_set_jump_addr`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2492) | `SLJIT_API_FUNC_ATTRIBUTE void sljit_set_jump_addr ( sljit_uw addr , sljit_uw new_target , sljit_sw executable_offset )` |
| [`code\jit\sljit_set_label`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1917) | `SLJIT_API_FUNC_ATTRIBUTE void sljit_set_label ( struct sljit_jump * jump , struct sljit_label * label )` |
| [`code\jit\sljit_set_target`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L1919) | `SLJIT_API_FUNC_ATTRIBUTE void sljit_set_target ( struct sljit_jump * jump , sljit_uw target )` |
| [`code\jit\sljit_stack_resize`](../../third_party/lmx_c99_compact/vendor/sljit/sljit_src/sljitLir.h#L2743) | `SLJIT_API_FUNC_ATTRIBUTE sljit_u8 * SLJIT_FUNC sljit_stack_resize ( struct sljit_stack * stack , sljit_u8 * new_start , sljit_uw extra_allocation )` |

[All operator groups](../operators.en.md)
