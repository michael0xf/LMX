# base:sljit — method reference

Pinned source version: `0.95 header API; untagged snapshot`. License: BSD-2-Clause.

<a id="example"></a>
## LMX example · `sljit_get_compiler_error`

Create an SLJIT compiler and check that its pointer is valid. Read its error code before emitting the first instruction.

```lm2
ReadyToCompile:
    @code\jit\sljit\struct_sljit_compiler: compiler
    return: int
    run:
        code\jit\sljit\sljit_s32: status := code\jit\sljit\sljit_get_compiler_error(compiler)
        return: status = 0
```

A fresh compiler reports zero. A nonzero code means generation should stop.

[`sljit_get_compiler_error`](#method-capi_b9a63a4225f0c477)

## Practical examples

- [Compile an addition of two arguments in memory](#scenario-more_systems_sljit_sum)

## Function examples

[`sljit_emit_fcopy`](#worked-capi_57c4dfc0095f6ae5) · [`sljit_emit_label`](#worked-capi_d88ccb833f6ff19b) · [`sljit_emit_op0`](#worked-capi_3d0c4359f8810532) · [`sljit_emit_simd_mov`](#worked-capi_fe406532e63186fd)

[`sljit_get_generated_code_size`](#worked-capi_406080f344b99a1e) · [`sljit_has_cpu_feature`](#worked-capi_fa5718aae5b7d38b) · [`sljit_jump_is_mov_addr`](#worked-capi_2d956b71920baa4d) · [`sljit_stack_resize`](#worked-capi_118ab28167165076)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_e89b0a52ecf8cbb8"></a>
## `sljit_alloc_memory`

Allocate a small amount of memory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `size` | `sljit_s32` | Number of auxiliary bytes to allocate with the compiler's lifetime. † |

**LMX result type:** `@SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void * sljit_alloc_memory ( struct sljit_compiler * compiler , sljit_s32 size )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void *`.

**Call shape [`sljit_alloc_memory`](../code.lm2#L968):**

```lm2
code\jit\sljit\sljit_alloc_memory(input_compiler input_size)
```

<details>
<summary>Details from the library documentation</summary>

Allocate a small amount of memory. The size must be <= 64 bytes on 32 bit, and <= 128 bytes on 64 bit architectures. The memory area is owned by the compiler, and freed by sljit_free_compiler. The returned pointer is sizeof(sljit_sw) aligned. Excellent for allocating small blocks during compiling, and no need to worry about freeing them. The size is enough to contain at most 16 pointers. If the size is outside of the range, the function will return with NULL. However, this return value does not indicate that there is no more memory (does not set the current error code of the compiler to out-of-memory status).

</details>

**C implementation:** [sljitLir.c:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-715)

Source: [sljitLir.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-690) · [LMX adapter: code.lm2:957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-957) · [sljitLir.h:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-699) · [LMX adapter: code.lm2:957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-957)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:699 (sljit: sljit_alloc_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-699) · [LMX adapter: code.lm2:957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-957)


<a id="method-capi_c0d0ccc561e36951"></a>
## `sljit_allocate_stack`

Allocates a new stack. Returns NULL if unsuccessful.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `start_size` | `sljit_uw` | Initially committed stack size in bytes. † |
| `max_size` | `sljit_uw` | Maximum reserved stack size in bytes. † |
| `allocator_data` | `@` | Custom context forwarded to the configured compiler or stack memory allocator. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_stack_ptr_SLJIT_FUNC`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_stack * SLJIT_FUNC sljit_allocate_stack ( sljit_uw start_size , sljit_uw max_size , void * allocator_data )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_stack * SLJIT_FUNC`.

**Call shape [`sljit_allocate_stack`](../code.lm2#L1861):**

```lm2
code\jit\sljit\sljit_allocate_stack(input_start_size input_max_size input_allocator_data)
```

<details>
<summary>Details from the library documentation</summary>

Allocates a new stack. Returns NULL if unsuccessful.

Note: see sljit_create_compiler for the explanation of allocator_data.

</details>

**C implementation — source variants:** [sljitUtils.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=en#line-190) · [sljitUtils.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=en#line-267)

Source: [sljitLir.h:2714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2714) · [LMX adapter: code.lm2:1851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1851) · [sljitLir.h:2716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2716) · [LMX adapter: code.lm2:1851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1851)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2716 (sljit: sljit_allocate_stack)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2716) · [LMX adapter: code.lm2:1851](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1851)


<a id="method-capi_242972bdfcc2c16c"></a>
## `sljit_cmp_info`

If type is between SLJIT_ORDERED_EQUAL and SLJIT_ORDERED_LESS_EQUAL, sljit_cmp_info returns with: zero - if the cpu supports the floating point comparison type one - if the comparison requires two machine instructions two - if the comparison requires more than two machine instructions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `sljit_s32` | Comparison condition whose native support or emulation properties are queried. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_cmp_info ( sljit_s32 type )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_cmp_info`](../code.lm2#L2261):**

```lm2
code\jit\sljit\sljit_cmp_info(input_type)
```

<details>
<summary>Details from the library documentation</summary>

When the result is non-zero, it is recommended to avoid
using the specified comparison type if it is easy to do so.

Otherwise it returns zero.

</details>

<details>
<summary>C implementation — source variants (9)</summary>

- [sljitLir.c:3652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3652)
- [sljitNativeALPHA_64.c:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-608)
- [sljitNativeARM_64.c:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-667)
- [sljitNativeLOONGARCH_64.c:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-860)
- [sljitNativeMIPS_common.c:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-921)
- [sljitNativePPC_common.c:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-805)
- [sljitNativeRISCV_common.c:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-1113)
- [sljitNativeS390X.c:1681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-1681)
- [sljitNativeX86_common.c:1103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-1103)

</details>

Source: [sljitLir.h:818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-818) · [LMX adapter: code.lm2:2253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2253) · [sljitLir.h:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-828) · [LMX adapter: code.lm2:2253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2253)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:828 (sljit: sljit_cmp_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-828) · [LMX adapter: code.lm2:2253](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2253)


<a id="method-capi_fe7cf6c412eca20e"></a>
## `sljit_compiler_get_allocator_data`

Returns the allocator data passed to sljit_create_compiler.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |

**LMX result type:** `@`.

```c
static SLJIT_INLINE void * sljit_compiler_get_allocator_data ( struct sljit_compiler * compiler )
```

**Native result:** `SLJIT_INLINE void *`.

**Call shape [`sljit_compiler_get_allocator_data`](../code.lm2#L1993):**

```lm2
code\jit\sljit\sljit_compiler_get_allocator_data(input_compiler)
```

**Implementation in header:** [sljitLir.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-702) · [LMX adapter: code.lm2:1987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1987)

Source: [sljitLir.h:701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-701) · [LMX adapter: code.lm2:1987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1987) · [sljitLir.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-702) · [LMX adapter: code.lm2:1987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1987)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:702 (sljit: sljit_compiler_get_allocator_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-702) · [LMX adapter: code.lm2:1987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1987)


<a id="method-capi_b1e07e9c1248f388"></a>
## `sljit_compiler_get_user_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |

**LMX result type:** `@`.

```c
static SLJIT_INLINE void * sljit_compiler_get_user_data ( struct sljit_compiler * compiler )
```

**Native result:** `SLJIT_INLINE void *`.

**Call shape [`sljit_compiler_get_user_data`](../code.lm2#L1998):**

```lm2
code\jit\sljit\sljit_compiler_get_user_data(input_compiler)
```

**Implementation in header:** [sljitLir.h:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-705) · [LMX adapter: code.lm2:1987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1987)

Source: [sljitLir.h:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-705) · [LMX adapter: code.lm2:1987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1987)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:705 (sljit: sljit_compiler_get_user_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-705) · [LMX adapter: code.lm2:1987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1987)


<a id="method-capi_48c07dc146d75ffa"></a>
## `sljit_compiler_set_user_data`

Sets/get the user data for a compiler.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

```c
static SLJIT_INLINE void sljit_compiler_set_user_data ( struct sljit_compiler * compiler , void * user_data )
```

**Native result:** `SLJIT_INLINE void`.

**Call shape [`sljit_compiler_set_user_data`](../code.lm2#L896):**

```lm2
code\jit\sljit\sljit_compiler_set_user_data(input_compiler input_user_data)
```

**Implementation in header:** [sljitLir.h:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-704) · [LMX adapter: code.lm2:889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-889)

Source: [sljitLir.h:703](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-703) · [LMX adapter: code.lm2:889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-889) · [sljitLir.h:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-704) · [LMX adapter: code.lm2:889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-889)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:704 (sljit: sljit_compiler_set_user_data)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-704) · [LMX adapter: code.lm2:889](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-889)


<a id="method-capi_06b5b0ec035a99da"></a>
## `sljit_compiler_verbose`

Passing NULL disables verbose.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `verbose` | `@FILE` | C file stream used by the operation. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_compiler_verbose ( struct sljit_compiler * compiler , FILE * verbose )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_compiler_verbose`](../code.lm2#L909):**

```lm2
code\jit\sljit\sljit_compiler_verbose(input_compiler input_verbose)
```

**C implementation:** [sljitLir.c:1168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-1168)

Source: [sljitLir.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-708) · [LMX adapter: code.lm2:901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-901) · [sljitLir.h:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-709) · [LMX adapter: code.lm2:901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-901)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:709 (sljit: sljit_compiler_verbose)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-709) · [LMX adapter: code.lm2:901](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-901)


<a id="method-capi_a4af95035a7ed909"></a>
## `sljit_create_compiler`

Creates an SLJIT compiler. The allocator_data is required by some custom memory managers. This pointer is passed to SLJIT_MALLOC and SLJIT_FREE macros. Most allocators (including the default one) ignores this value, and it is recommended to pass NULL as a dummy value for allocator_data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `allocator_data` | `@` | Custom context forwarded to the configured compiler or stack memory allocator. † |

**LMX result type:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_compiler`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_compiler * sljit_create_compiler ( void * allocator_data )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_compiler *`.

**Call shape [`sljit_create_compiler`](../code.lm2#L1940):**

```lm2
code\jit\sljit\sljit_create_compiler(input_allocator_data)
```

<details>
<summary>Details from the library documentation</summary>

Returns NULL if failed.

</details>

**C implementation:** [sljitLir.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-486)

Source: [sljitLir.h:663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-663) · [LMX adapter: code.lm2:1932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1932) · [sljitLir.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-670) · [LMX adapter: code.lm2:1932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1932)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:670 (sljit: sljit_create_compiler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-670) · [LMX adapter: code.lm2:1932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1932)

<a id="scenario-more_systems_sljit_sum"></a>
**Compile an addition of two arguments in memory**

SLJIT produces machine machineCode while the program runs. Describe a function with two integer arguments, an addition and a return value.

```lm3
include: "../bindings/code.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/base_sljit.lm2"

MoreSystemsSljitSum:
    return: int
    run:
        @code\jit\sljit\struct_sljit_compiler: compiler := code\jit\sljit\sljit_create_compiler(0)
        Standard\assert(compiler != 0)
        Standard\assert(code\jit\sljit\sljit_emit_enter(compiler 0 SljitNative\MORE_SYSTEMS_SUM_SIGNATURE() 1 2 0) = SljitNative\SLJIT_SUCCESS())
        Standard\assert(code\jit\sljit\sljit_emit_op2(compiler SljitNative\SLJIT_ADD() SljitNative\SLJIT_R0() 0 SljitNative\SLJIT_S0() 0 SljitNative\SLJIT_S1() 0) = SljitNative\SLJIT_SUCCESS())
        Standard\assert(code\jit\sljit\sljit_emit_return(compiler SljitNative\SLJIT_MOV() SljitNative\SLJIT_R0() 0) = SljitNative\SLJIT_SUCCESS())
        @: machineCode := code\jit\sljit\sljit_generate_code(compiler 0 0)
        Standard\assert(machineCode != 0)
        code\jit\sljit\sljit_free_compiler(compiler)
        Standard\assert(SljitNative\callSum(machineCode 20 22) = 42)
        Standard\assert(SljitNative\callSum(machineCode, -3, 4) = 1)
        code\jit\sljit\sljit_free_code(machineCode 0)
        Standard\puts("JIT sums: 20 + 22 = 42; -3 + 4 = 1")
        return: 0
```

The generated machineCode computes 20 + 22 = 42 and −3 + 4 = 1. Release the compiler and executable machineCode with separate calls.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sljit_sum.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sljit_sum.lm3&lang=en&ref=main#line-1)


<a id="method-capi_872a5a2a475c00bb"></a>
## `sljit_deserialize_compiler`

Construct a new compiler instance from a buffer produced by sljit_serialize_compiler(). If the operation is successful, the new compiler instance is returned. Otherwise the returned value is NULL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@sljit_uw` | Serialized compiler-state bytes to reconstruct into a compiler instance. † |
| `size` | `sljit_uw` | Serialized input buffer length in bytes. † |
| `options` | `sljit_s32` | Deserialization option flags controlling restoration of compiler state. † |
| `allocator_data` | `@` | Custom context forwarded to the configured compiler or stack memory allocator. † |

**LMX result type:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_compiler`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_compiler * sljit_deserialize_compiler ( sljit_uw * buffer , sljit_uw size , sljit_s32 options , void * allocator_data )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_compiler *`.

**Call shape [`sljit_deserialize_compiler`](../code.lm2#L884):**

```lm2
code\jit\sljit\sljit_deserialize_compiler(input_buffer input_size input_options input_allocator_data)
```

<details>
<summary>Details from the library documentation</summary>

buffer points to a word aligned memory data which was
created by sljit_serialize_compiler()
size is the byte size of the buffer
options must be 0
allocator_data specify an allocator specific data, see
sljit_create_compiler() for further details

Notes:
- Labels assigned to jumps are restored with their
corresponding label in the label set created by
the deserializer. Target addresses assigned to
jumps are also restored. Uninitialized jumps
remain uninitialized.
- After the deserialization, sljit_generate_code() does
not need to be the next operation on the returned
compiler, the code generation can be continued.
Even sljit_serialize_compiler() can be called again.
- When debugging is enabled, a buffers without debug
information cannot be deserialized.

</details>

**C implementation:** [sljitSerialize.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=en#line-323)

Source: [sljitLir.h:2637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2637) · [LMX adapter: code.lm2:871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-871) · [sljitLir.h:2661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2661) · [LMX adapter: code.lm2:871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-871)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2661 (sljit: sljit_deserialize_compiler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2661) · [LMX adapter: code.lm2:871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-871)


<a id="method-capi_296c709d002e404d"></a>
## `sljit_emit_aligned_label`

Emits a label which address is aligned to a power of 2 value. When some extra space needs to be added to align the label, that space is filled with SLJIT_NOP instructions. These labels usually represent the end of a compilation block, and a new function or some read-only data (e.g. a jump table) follows it. In these typical cases the SLJIT_NOPs are never executed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `alignment` | `sljit_s32` | Required alignment of the allocated or accessed memory. † |
| `buffers` | `@struct_sljit_read_only_buffer` | Linked descriptors of read-only data blocks placed at the aligned label. † |

**LMX result type:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_label`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_label * sljit_emit_aligned_label ( struct sljit_compiler * compiler , sljit_s32 alignment , struct sljit_read_only_buffer * buffers )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_label *`.

**Call shape [`sljit_emit_aligned_label`](../code.lm2#L1033):**

```lm2
code\jit\sljit\sljit_emit_aligned_label(input_compiler input_alignment input_buffers)
```

<details>
<summary>Details from the library documentation</summary>

Optionally, buffers for storing read-only data or code can be allocated
by this operation. The buffers are passed as a chain list, and a separate
memory area is allocated for each item in the list. All buffers are aligned
to SLJIT_NOP instruction size, and their starting address is returned as
as a label.

The sljit_get_label_abs_addr function or the SLJIT_MOV_ABS_ADDR
operation can be used to get the real address. The label of the first buffer
is always the same as the returned label. The buffers are initially
initialized with SLJIT_NOP instructions.

The alignment of the buffers can
be controlled by their starting address and sizes. If the starting address
is aligned to N, and size is also divisible by N, the next buffer is aligned
to N. I.e. if a buffer is 16 byte aligned, and its size is divisible by 4,
the next buffer is 4 byte aligned.

Note: if a buffer is N (>=2) byte aligned,
it is also N/2 byte aligned.

align represents the alignment, and its value can
be specified by SLJIT_LABEL_* constants

buffers is a list of read-only buffers stored in a chain list.
After calling sljit_generate_code, these buffers can be
modified by sljit_read_only_buffer_start_writing() /
sljit_read_only_buffer_end_writing() functions

Note: the constant pool (if present) may be stored before the label.

</details>

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:2739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2739)
- [sljitNativeARM_32.c:3225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3225)
- [sljitNativeARM_64.c:2473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2473)
- [sljitNativeARM_T2_32.c:2790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2790)
- [sljitNativeLOONGARCH_64.c:2751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2751)
- [sljitNativeMIPS_common.c:3401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-3401)
- [sljitNativePPC_common.c:2522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2522)
- [sljitNativeRISCV_common.c:3388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3388)
- [sljitNativeS390X.c:3697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3697)
- [sljitNativeX86_common.c:3590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3590)

</details>

Source: [sljitLir.h:1681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1681) · [LMX adapter: code.lm2:1019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1019) · [sljitLir.h:1711](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1711) · [LMX adapter: code.lm2:1019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1019)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1711 (sljit: sljit_emit_aligned_label)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1711) · [LMX adapter: code.lm2:1019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1019)


<a id="method-capi_6aa5a5f908f7baf1"></a>
## `sljit_emit_atomic_load`

The sljit_emit_atomic_load and sljit_emit_atomic_store operation pair can perform an atomic read-modify-write operation. First, an unsigned value must be loaded from memory using sljit_emit_atomic_load. Then, the updated value must be written back to the same memory location by sljit_emit_atomic_store. A thread can only perform a single atomic operation at a time.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `op` | `sljit_s32` | SLJIT opcode combined with supported operand-width and result-flag modifiers. † |
| `dst_reg` | `sljit_s32` | General-purpose destination register receiving the operation result. † |
| `mem_reg` | `sljit_s32` | General-purpose register containing the address of the atomically accessed memory. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_atomic_load ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst_reg , sljit_s32 mem_reg )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_atomic_load`](../code.lm2#L1097):**

```lm2
code\jit\sljit\sljit_emit_atomic_load(input_compiler input_op input_dst_reg input_mem_reg)
```

<details>
<summary>Details from the library documentation</summary>

The following conditions must be satisfied, or the operation
is undefined:
- the address provided in mem_reg must be divisible by the size of
the value (only naturally aligned updates are supported)
- no memory operations are allowed between the load and store operations
- the memory operation (op) and the base address (stored in mem_reg)
passed to the load/store operations must be the same (the mem_reg
can be a different register, only its value must be the same)
- a store must always follow a load for the same transaction.

op must be between SLJIT_MOV and SLJIT_MOV_P
dst_reg is the register where the data will be loaded into
mem_reg is the base address of the memory load (it cannot be
SLJIT_SP or a virtual register on x86-32)

Flags: - (does not modify flags)

</details>

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:3464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-3464)
- [sljitNativeARM_32.c:4765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4765)
- [sljitNativeARM_64.c:3518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3518)
- [sljitNativeARM_T2_32.c:4442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-4442)
- [sljitNativeLOONGARCH_64.c:3811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3811)
- [sljitNativeMIPS_common.c:4436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-4436)
- [sljitNativePPC_common.c:3310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-3310)
- [sljitNativeRISCV_common.c:4143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4143)
- [sljitNativeS390X.c:4604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4604)
- [sljitNativeX86_common.c:5067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-5067)

</details>

Source: [sljitLir.h:2378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2378) · [LMX adapter: code.lm2:1084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1084) · [sljitLir.h:2401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2401) · [LMX adapter: code.lm2:1084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1084)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2401 (sljit: sljit_emit_atomic_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2401) · [LMX adapter: code.lm2:1084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1084)


<a id="method-capi_22365a0f0e1ca400"></a>
## `sljit_emit_atomic_store`

The sljit_emit_atomic_load and sljit_emit_atomic_store operations allows performing an atomic read-modify-write operation. See the description of sljit_emit_atomic_load.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `op` | `sljit_s32` | SLJIT opcode combined with supported operand-width and result-flag modifiers. † |
| `src_reg` | `sljit_s32` | Register holding the new value to store atomically. † |
| `mem_reg` | `sljit_s32` | General-purpose register containing the address of the atomically accessed memory. † |
| `temp_reg` | `sljit_s32` | Scratch register initially holding the corresponding atomic-load value for compare-and-swap. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_atomic_store ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 src_reg , sljit_s32 mem_reg , sljit_s32 temp_reg )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_atomic_store`](../code.lm2#L1190):**

```lm2
code\jit\sljit\sljit_emit_atomic_store(input_compiler input_op input_src_reg input_mem_reg input_temp_reg)
```

<details>
<summary>Details from the library documentation</summary>

op must be between SLJIT_MOV and SLJIT_MOV_P
src_reg is the register which value is stored into the memory
mem_reg is the base address of the memory store (it cannot be
SLJIT_SP or a virtual register on x86-32)
temp_reg is a scratch register, which must be initialized with
the value loaded into the dst_reg during the corresponding
sljit_emit_atomic_load operation, or the operation is undefined.
The temp_reg register preserves its value, if the memory store
is successful. Otherwise, its value is undefined.

Flags: ATOMIC_STORED
if ATOMIC_STORED flag is set, it represents that the memory
is updated with a new value. Otherwise the memory is unchanged.

</details>

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:3495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-3495)
- [sljitNativeARM_32.c:4800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4800)
- [sljitNativeARM_64.c:3579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3579)
- [sljitNativeARM_T2_32.c:4477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-4477)
- [sljitNativeLOONGARCH_64.c:3876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3876)
- [sljitNativeMIPS_common.c:4470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-4470)
- [sljitNativePPC_common.c:3344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-3344)
- [sljitNativeRISCV_common.c:4177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4177)
- [sljitNativeS390X.c:4629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4629)
- [sljitNativeX86_common.c:5084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-5084)

</details>

Source: [sljitLir.h:2405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2405) · [LMX adapter: code.lm2:1177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1177) · [sljitLir.h:2422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2422) · [LMX adapter: code.lm2:1177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1177)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2422 (sljit: sljit_emit_atomic_store)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2422) · [LMX adapter: code.lm2:1177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1177)


<a id="method-capi_6b9ddf9c8f47f674"></a>
## `sljit_emit_call`

Emit a C compiler (ABI) compatible function call. type must be SLJIT_CALL or SLJIT_CALL_REG_ARG type can be combined (or'ed) with SLJIT_REWRITABLE_JUMP and/or SLJIT_CALL_RETURN arg_types can be specified by SLJIT_ARGSx (SLJIT_ARG_RETURN / SLJIT_ARG_VALUE) macros

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `type` | `sljit_s32` | Call-convention and call-behaviour flags for the emitted function call. † |
| `arg_types` | `sljit_s32` | Encoded return type and ordered argument types defining the generated function's calling convention. † |

**LMX result type:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_jump`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_call ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 arg_types )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Call shape [`sljit_emit_call`](../code.lm2#L1079):**

```lm2
code\jit\sljit\sljit_emit_call(input_compiler input_type input_arg_types)
```

<details>
<summary>Details from the library documentation</summary>

Flags: destroy all flags.

</details>

<details>
<summary>C implementation — source variants (12)</summary>

- [sljitNativeALPHA_64.c:2904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2904)
- [sljitNativeARM_32.c:3503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3503)
- [sljitNativeARM_64.c:2553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2553)
- [sljitNativeARM_T2_32.c:3055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-3055)
- [sljitNativeLOONGARCH_64.c:2891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2891)
- [sljitNativeMIPS_32.c:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=en#line-338)
- [sljitNativeMIPS_64.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=en#line-288)
- [sljitNativePPC_common.c:2697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2697)
- [sljitNativeRISCV_common.c:3545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3545)
- [sljitNativeS390X.c:3775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3775)
- [sljitNativeX86_32.c:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=en#line-1039)
- [sljitNativeX86_64.c:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=en#line-897)

</details>

Source: [sljitLir.h:1858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1858) · [LMX adapter: code.lm2:1067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1067) · [sljitLir.h:1864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1864) · [LMX adapter: code.lm2:1067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1067)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1864 (sljit: sljit_emit_call)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1864) · [LMX adapter: code.lm2:1067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1067)


<a id="method-capi_bf11b4c3cd5e9b56"></a>
## `sljit_emit_cmp`

Integer comparison operation. In most architectures it is implemented as a compare (sljit_emit_op2u with SLJIT_SUB) operation followed by an sljit_emit_jump. However, some architectures (e.g: ARM64 or RISCV) may optimize the generated code further. It is suggested to use this comparison form when appropriate. type must be between SLJIT_EQUAL and SLJIT_SIG_LESS_EQUAL type can be combined (or'ed) with SLJIT_32 or SLJIT_REWRITABLE_JUMP

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `type` | `sljit_s32` | Branch or selection condition, together with the operation's supported condition flags. † |
| `src1` | `sljit_s32` | First source operand encoding a register, immediate value or memory location. † |
| `src1w` | `sljit_sw` | Immediate value or addressing extension associated with the first source operand. † |
| `src2` | `sljit_s32` | Second source operand encoding a register, immediate value or memory location. † |
| `src2w` | `sljit_sw` | Immediate value or addressing extension associated with the second source operand. † |

**LMX result type:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_jump`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_cmp ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Call shape [`sljit_emit_cmp`](../code.lm2#L1616):**

```lm2
code\jit\sljit\sljit_emit_cmp(input_compiler input_type input_src1 input_src1w input_src2 input_src2w)
```

<details>
<summary>Details from the library documentation</summary>

Flags: may destroy flags.

</details>

**C implementation — source variants:** [sljitLir.c:3572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3572) · [sljitNativeLOONGARCH_64.c:2907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2907) · [sljitNativeMIPS_common.c:3611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-3611) · [sljitNativeRISCV_common.c:3561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3561)

Source: [sljitLir.h:1866](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1866) · [LMX adapter: code.lm2:1598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1598) · [sljitLir.h:1875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1875) · [LMX adapter: code.lm2:1598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1598)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1875 (sljit: sljit_emit_cmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1875) · [LMX adapter: code.lm2:1598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1598)


<a id="method-capi_f8269fd3ab88345d"></a>
## `sljit_emit_const`

Store a value that can be changed at runtime. The constant can be managed by sljit_get_const_addr and sljit_set_const.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `op` | `sljit_s32` | SLJIT opcode combined with supported operand-width and result-flag modifiers. † |
| `dst` | `sljit_s32` | Destination operand encoding a register or memory location. † |
| `dstw` | `sljit_sw` | Address displacement or index shift associated with a memory destination. † |
| `init_value` | `sljit_sw` | Initial value of the emitted constant that can later be patched. † |

**LMX result type:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_const`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_const * sljit_emit_const ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_sw init_value )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_const *`.

**Call shape [`sljit_emit_const`](../code.lm2#L1737):**

```lm2
code\jit\sljit\sljit_emit_const(input_compiler input_op input_dst input_dstw input_init_value)
```

<details>
<summary>Details from the library documentation</summary>

op must be SLJIT_MOV, SLJIT_MOV32, SLJIT_MOV_S32,
SLJIT_MOV_U8, SLJIT_MOV32_U8

Note: when SLJIT_MOV_U8 is used, and dst is a register,
init_value supports a 9 bit signed value between [-256..255]

Flags: - (does not modify flags)

</details>

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:3531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-3531)
- [sljitNativeARM_32.c:4846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4846)
- [sljitNativeARM_64.c:3715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3715)
- [sljitNativeARM_T2_32.c:4520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-4520)
- [sljitNativeLOONGARCH_64.c:3998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3998)
- [sljitNativeMIPS_common.c:4510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-4510)
- [sljitNativePPC_common.c:3382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-3382)
- [sljitNativeRISCV_common.c:4729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4729)
- [sljitNativeS390X.c:4667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4667)
- [sljitNativeX86_common.c:5255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-5255)

</details>

Source: [sljitLir.h:2440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2440) · [LMX adapter: code.lm2:1724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1724) · [sljitLir.h:2450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2450) · [LMX adapter: code.lm2:1724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1724)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2450 (sljit: sljit_emit_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2450) · [LMX adapter: code.lm2:1724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1724)


<a id="method-capi_b9e11618c06dbbf5"></a>
## `sljit_emit_enter`

The local_size must be >= 0 and <= SLJIT_MAX_LOCAL_SIZE.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `options` | `sljit_s32` | Function-context options controlling calling convention, prologue and register handling. † |
| `arg_types` | `sljit_s32` | Encoded return type and ordered argument types defining the generated function's calling convention. † |
| `scratches` | `sljit_s32` | Encoded counts of scratch registers available to the generated function. † |
| `saveds` | `sljit_s32` | Encoded counts of callee-preserved registers used by the generated function. † |
| `local_size` | `sljit_s32` | Number of bytes reserved for local data in the function's stack frame. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_enter ( struct sljit_compiler * compiler , sljit_s32 options , sljit_s32 arg_types , sljit_s32 scratches , sljit_s32 saveds , sljit_s32 local_size )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_enter`](../code.lm2#L1223):**

```lm2
code\jit\sljit\sljit_emit_enter(input_compiler input_options input_arg_types input_scratches input_saveds input_local_size)
```

<details>
<summary>C implementation — source variants (11)</summary>

- [sljitNativeALPHA_64.c:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-736)
- [sljitNativeARM_32.c:1292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-1292)
- [sljitNativeARM_64.c:1274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1274)
- [sljitNativeARM_T2_32.c:1429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-1429)
- [sljitNativeLOONGARCH_64.c:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-931)
- [sljitNativeMIPS_common.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-976)
- [sljitNativePPC_common.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-891)
- [sljitNativeRISCV_common.c:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-1186)
- [sljitNativeS390X.c:1691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-1691)
- [sljitNativeX86_32.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=en#line-313)
- [sljitNativeX86_64.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=en#line-456)

</details>

Source: [sljitLir.h:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-934) · [LMX adapter: code.lm2:1210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1210) · [sljitLir.h:937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-937) · [LMX adapter: code.lm2:1210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1210)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:937 (sljit: sljit_emit_enter)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-937) · [LMX adapter: code.lm2:1210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1210)


<a id="method-capi_e0c4f88879c156c9"></a>
## `sljit_emit_fcmp`

Floating point comparison operation. In most architectures it is implemented as a SLJIT_CMP_F32/64 operation (setting appropriate flags) followed by a sljit_emit_jump. However, some architectures (e.g: MIPS) may optimize the generated code further. It is suggested to use this comparison form when appropriate. type must be between SLJIT_F_EQUAL and SLJIT_ORDERED_LESS_EQUAL type can be combined (or'ed) with SLJIT_32 or SLJIT_REWRITABLE_JUMP

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `type` | `sljit_s32` | Branch or selection condition, together with the operation's supported condition flags. † |
| `src1` | `sljit_s32` | First source operand encoding a register, immediate value or memory location. † |
| `src1w` | `sljit_sw` | Immediate value or addressing extension associated with the first source operand. † |
| `src2` | `sljit_s32` | Second source operand encoding a register, immediate value or memory location. † |
| `src2w` | `sljit_sw` | Immediate value or addressing extension associated with the second source operand. † |

**LMX result type:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_jump`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_fcmp ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Call shape [`sljit_emit_fcmp`](../code.lm2#L1630):**

```lm2
code\jit\sljit\sljit_emit_fcmp(input_compiler input_type input_src1 input_src1w input_src2 input_src2w)
```

<details>
<summary>Details from the library documentation</summary>

Flags: destroy flags.

Note: when any operand is NaN the behaviour depends on the comparison type.

</details>

**C implementation:** [sljitLir.c:3665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3665)

Source: [sljitLir.h:1879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1879) · [LMX adapter: code.lm2:1598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1598) · [sljitLir.h:1889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1889) · [LMX adapter: code.lm2:1598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1598)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1889 (sljit: sljit_emit_fcmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1889) · [LMX adapter: code.lm2:1598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1598)


<a id="method-capi_57c4dfc0095f6ae5"></a>
## `sljit_emit_fcopy`

Special data copy which involves floating point registers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `op` | `sljit_s32` | SLJIT opcode combined with supported operand-width and result-flag modifiers. † |
| `freg` | `sljit_s32` | Floating-point register participating in the bit-preserving transfer. † |
| `reg` | `sljit_s32` | Integer register or register pair participating in the bit-preserving transfer. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fcopy ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 freg , sljit_s32 reg )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_fcopy`](../code.lm2#L1111):**

```lm2
code\jit\sljit\sljit_emit_fcopy(input_compiler input_op input_freg input_reg)
```

<a id="worked-capi_57c4dfc0095f6ae5"></a>
**LMX example · `sljit_emit_fcopy`**

Collect the inputs of `sljit_emit_fcopy` in one method description.

```lm2
ReadSljitEmitFcopy:
    @code\jit\sljit\struct_sljit_compiler: compiler
    code\jit\sljit\sljit_s32: op
    code\jit\sljit\sljit_s32: freg
    code\jit\sljit\sljit_s32: reg
    return: code\jit\sljit\SLJIT_API_FUNC_ATTRIBUTE_sljit_s32
    run:
        return: code\jit\sljit\sljit_emit_fcopy(compiler op freg reg)
```

Calling `run` yields a `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

op must be between SLJIT_COPY_TO_F64 and SLJIT_COPY32_FROM_F32
freg must be a floating point register
reg must be a register or register pair

</details>

<details>
<summary>C implementation — source variants (14)</summary>

- [sljitNativeALPHA_64.c:2707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2707)
- [sljitNativeARM_32.c:3089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3089)
- [sljitNativeARM_64.c:2345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2345)
- [sljitNativeARM_T2_32.c:2654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2654)
- [sljitNativeLOONGARCH_64.c:2716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2716)
- [sljitNativeMIPS_32.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=en#line-128)
- [sljitNativeMIPS_64.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=en#line-177)
- [sljitNativePPC_32.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_32.c&lang=en#line-431)
- [sljitNativePPC_64.c:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_64.c&lang=en#line-691)
- [sljitNativeRISCV_32.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_32.c&lang=en#line-81)
- [sljitNativeRISCV_64.c:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_64.c&lang=en#line-221)
- [sljitNativeS390X.c:3650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3650)
- [sljitNativeX86_32.c:1609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=en#line-1609)
- [sljitNativeX86_64.c:1378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=en#line-1378)

</details>

Source: [sljitLir.h:1656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1656) · [LMX adapter: code.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1101) · [sljitLir.h:1662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1662) · [LMX adapter: code.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1101)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1662 (sljit: sljit_emit_fcopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1662) · [LMX adapter: code.lm2:1101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1101)


<a id="method-capi_12710799cc4f94d4"></a>
## `sljit_emit_fmem`

Same as sljit_emit_mem except the followings:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `type` | `sljit_s32` | Load/store kind, data width and supported memory-address update flags. † |
| `freg` | `sljit_s32` | Register holding the value to store or receiving the value loaded from memory. † |
| `mem` | `sljit_s32` | Memory operand encoding the base register and optional index register. † |
| `memw` | `sljit_sw` | Address displacement or index shift associated with the memory operand. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fmem ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 freg , sljit_s32 mem , sljit_sw memw )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_fmem`](../code.lm2#L1311):**

```lm2
code\jit\sljit\sljit_emit_fmem(input_compiler input_type input_freg input_mem input_memw)
```

<details>
<summary>Details from the library documentation</summary>

Loading or storing a pair of registers is not supported.

type must be SLJIT_MOV_F64 or SLJIT_MOV_F32 and can be
combined (or'ed) with SLJIT_MEM_* flags.
freg is the source or destination floating point register
of the operation
mem must be a memory operand

Flags: - (does not modify flags)

</details>

<details>
<summary>C implementation — source variants (5)</summary>

- [sljitLir.c:3745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3745)
- [sljitNativeALPHA_64.c:3386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-3386)
- [sljitNativeARM_32.c:4041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4041)
- [sljitNativeARM_T2_32.c:3718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-3718)
- [sljitNativeMIPS_common.c:4330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-4330)

</details>

Source: [sljitLir.h:2104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2104) · [LMX adapter: code.lm2:1299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1299) · [sljitLir.h:2116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2116) · [LMX adapter: code.lm2:1299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1299)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2116 (sljit: sljit_emit_fmem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2116) · [LMX adapter: code.lm2:1299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1299)


<a id="method-capi_58369f4d532d513e"></a>
## `sljit_emit_fmem_update`

Same as sljit_emit_mem_update except the followings:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `type` | `sljit_s32` | Load/store kind, data width and supported memory-address update flags. † |
| `freg` | `sljit_s32` | Register holding the value to store or receiving the value loaded from memory. † |
| `mem` | `sljit_s32` | Memory operand encoding the base register and optional index register. † |
| `memw` | `sljit_sw` | Address displacement or index shift associated with the memory operand. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fmem_update ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 freg , sljit_s32 mem , sljit_sw memw )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_fmem_update`](../code.lm2#L1321):**

```lm2
code\jit\sljit\sljit_emit_fmem_update(input_compiler input_type input_freg input_mem input_memw)
```

<details>
<summary>Details from the library documentation</summary>

type must be SLJIT_MOV_F64 or SLJIT_MOV_F32 and can be
combined (or'ed) with SLJIT_MEM_* flags
freg is the source or destination floating point register
of the operation
mem must be a memory operand

Flags: - (does not modify flags)

</details>

**C implementation — source variants:** [sljitLir.c:3760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3760) · [sljitNativeARM_64.c:2909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2909) · [sljitNativePPC_common.c:3271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-3271)

Source: [sljitLir.h:2120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2120) · [LMX adapter: code.lm2:1299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1299) · [sljitLir.h:2130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2130) · [LMX adapter: code.lm2:1299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1299)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2130 (sljit: sljit_emit_fmem_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2130) · [LMX adapter: code.lm2:1299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1299)


<a id="method-capi_83b455229edfb9da"></a>
## `sljit_emit_fop1`

Flags: - (may destroy flags)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `op` | `sljit_s32` | SLJIT opcode combined with supported operand-width and result-flag modifiers. † |
| `dst` | `sljit_s32` | Destination operand encoding a register or memory location. † |
| `dstw` | `sljit_sw` | Address displacement or index shift associated with a memory destination. † |
| `src` | `sljit_s32` | Source operand encoding a register, immediate value or memory location. † |
| `srcw` | `sljit_sw` | Immediate value, memory displacement or index shift associated with src. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fop1 ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src , sljit_sw srcw )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_fop1`](../code.lm2#L1562):**

```lm2
code\jit\sljit\sljit_emit_fop1(input_compiler input_op input_dst input_dstw input_src input_srcw)
```

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:2548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2548)
- [sljitNativeARM_32.c:2919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2919)
- [sljitNativeARM_64.c:2195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2195)
- [sljitNativeARM_T2_32.c:2488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2488)
- [sljitNativeLOONGARCH_64.c:2527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2527)
- [sljitNativeMIPS_common.c:3234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-3234)
- [sljitNativePPC_common.c:2369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2369)
- [sljitNativeRISCV_common.c:3218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3218)
- [sljitNativeS390X.c:3466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3466)
- [sljitNativeX86_common.c:3384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3384)

</details>

Source: [sljitLir.h:1578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1578) · [LMX adapter: code.lm2:1547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1547) · [sljitLir.h:1582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1582) · [LMX adapter: code.lm2:1547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1547)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1582 (sljit: sljit_emit_fop1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1582) · [LMX adapter: code.lm2:1547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1547)


<a id="method-capi_b340ec0317bbb8ec"></a>
## `sljit_emit_fop2`

Flags: - (may destroy flags)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `op` | `sljit_s32` | SLJIT opcode combined with supported operand-width and result-flag modifiers. † |
| `dst` | `sljit_s32` | Destination operand encoding a register or memory location. † |
| `dstw` | `sljit_sw` | Address displacement or index shift associated with a memory destination. † |
| `src1` | `sljit_s32` | First source operand encoding a register, immediate value or memory location. † |
| `src1w` | `sljit_sw` | Immediate value or addressing extension associated with the first source operand. † |
| `src2` | `sljit_s32` | Second source operand encoding a register, immediate value or memory location. † |
| `src2w` | `sljit_sw` | Immediate value or addressing extension associated with the second source operand. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fop2 ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_fop2`](../code.lm2#L1679):**

```lm2
code\jit\sljit\sljit_emit_fop2(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w)
```

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:2595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2595)
- [sljitNativeARM_32.c:2966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2966)
- [sljitNativeARM_64.c:2240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2240)
- [sljitNativeARM_T2_32.c:2535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2535)
- [sljitNativeLOONGARCH_64.c:2577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2577)
- [sljitNativeMIPS_common.c:3284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-3284)
- [sljitNativePPC_common.c:2419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2419)
- [sljitNativeRISCV_common.c:3268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3268)
- [sljitNativeS390X.c:3522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3522)
- [sljitNativeX86_common.c:3466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3466)

</details>

Source: [sljitLir.h:1598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1598) · [LMX adapter: code.lm2:1660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1660) · [sljitLir.h:1602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1602) · [LMX adapter: code.lm2:1660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1660)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1602 (sljit: sljit_emit_fop2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1602) · [LMX adapter: code.lm2:1660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1660)


<a id="method-capi_b9f62ba062960d38"></a>
## `sljit_emit_fop2r`

Similar to sljit_emit_fop2, except the destination is always a register.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `op` | `sljit_s32` | SLJIT opcode combined with supported operand-width and result-flag modifiers. † |
| `dst_freg` | `sljit_s32` | Floating-point destination register receiving the operation result. † |
| `src1` | `sljit_s32` | First source operand encoding a register, immediate value or memory location. † |
| `src1w` | `sljit_sw` | Immediate value or addressing extension associated with the first source operand. † |
| `src2` | `sljit_s32` | Second source operand encoding a register, immediate value or memory location. † |
| `src2w` | `sljit_sw` | Immediate value or addressing extension associated with the second source operand. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fop2r ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst_freg , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_fop2r`](../code.lm2#L1132):**

```lm2
code\jit\sljit\sljit_emit_fop2r(input_compiler input_op input_dst_freg input_src1 input_src1w input_src2 input_src2w)
```

**C implementation — source variants:** [sljitLir.c:3552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3552) · [sljitNativeLOONGARCH_64.c:2650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2650) · [sljitNativeS390X.c:3590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3590) · [sljitNativeX86_common.c:3525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3525)

Source: [sljitLir.h:1614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1614) · [LMX adapter: code.lm2:1116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1116) · [sljitLir.h:1615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1615) · [LMX adapter: code.lm2:1116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1116)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1615 (sljit: sljit_emit_fop2r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1615) · [LMX adapter: code.lm2:1116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1116)


<a id="method-capi_731e65a0d6314bfa"></a>
## `sljit_emit_fselect`

Emit a conditional floating point select instruction which moves src1 to dst_reg, if the conditional flag is set, or src2_reg to dst_reg otherwise. The conditional flag should be set before executing the select instruction.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `type` | `sljit_s32` | Branch or selection condition, together with the operation's supported condition flags. † |
| `dst_freg` | `sljit_s32` | Floating-point destination register receiving the operation result. † |
| `src1` | `sljit_s32` | First source operand encoding a register, immediate value or memory location. † |
| `src1w` | `sljit_sw` | Immediate value or addressing extension associated with the first source operand. † |
| `src2_freg` | `sljit_s32` | Register holding the alternative value selected when the condition is false. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fselect ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 dst_freg , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2_freg )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_fselect`](../code.lm2#L1429):**

```lm2
code\jit\sljit\sljit_emit_fselect(input_compiler input_type input_dst_freg input_src1 input_src1w input_src2_freg)
```

<details>
<summary>Details from the library documentation</summary>

type must be between SLJIT_EQUAL and SLJIT_ORDERED_LESS_EQUAL
type can be combined (or'ed) with SLJIT_32 to move 32 bit
floating point values instead of 64 bit ones
dst_freg and src2_freg must be valid floating point registers
src1 must be valid operand

Note: if src1 is a memory operand, its value
might be loaded even if the condition is false.

Flags: - (does not modify flags)

</details>

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:3141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-3141)
- [sljitNativeARM_32.c:3813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3813)
- [sljitNativeARM_64.c:2762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2762)
- [sljitNativeARM_T2_32.c:3394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-3394)
- [sljitNativeLOONGARCH_64.c:3245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3245)
- [sljitNativeMIPS_common.c:4052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-4052)
- [sljitNativePPC_common.c:3056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-3056)
- [sljitNativeRISCV_common.c:4043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4043)
- [sljitNativeS390X.c:4042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4042)
- [sljitNativeX86_common.c:3864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3864)

</details>

Source: [sljitLir.h:2000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2000) · [LMX adapter: code.lm2:1413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1413) · [sljitLir.h:2015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2015) · [LMX adapter: code.lm2:1413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1413)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2015 (sljit: sljit_emit_fselect)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2015) · [LMX adapter: code.lm2:1413](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1413)


<a id="method-capi_a9ad0efac3ae5827"></a>
## `sljit_emit_fset32`

Sets a floating point register to an immediate value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `freg` | `sljit_s32` | Floating-point destination register receiving the immediate value. † |
| `value` | `sljit_f32` | Floating-point constant to load into the selected register. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fset32 ( struct sljit_compiler * compiler , sljit_s32 freg , sljit_f32 value )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_fset32`](../code.lm2#L1048):**

```lm2
code\jit\sljit\sljit_emit_fset32(input_compiler input_freg input_value)
```

<details>
<summary>C implementation — source variants (11)</summary>

- [sljitNativeALPHA_64.c:2667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2667)
- [sljitNativeARM_32.c:3021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3021)
- [sljitNativeARM_64.c:2289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2289)
- [sljitNativeARM_T2_32.c:2586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2586)
- [sljitNativeLOONGARCH_64.c:2676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2676)
- [sljitNativeMIPS_common.c:3360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-3360)
- [sljitNativePPC_common.c:2482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2482)
- [sljitNativeRISCV_common.c:3348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3348)
- [sljitNativeS390X.c:3616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3616)
- [sljitNativeX86_32.c:1507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=en#line-1507)
- [sljitNativeX86_64.c:1336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=en#line-1336)

</details>

Source: [sljitLir.h:1620](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1620) · [LMX adapter: code.lm2:1038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1038) · [sljitLir.h:1622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1622) · [LMX adapter: code.lm2:1038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1038)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1622 (sljit: sljit_emit_fset32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1622) · [LMX adapter: code.lm2:1038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1038)


<a id="method-capi_6da5fc994adf04f6"></a>
## `sljit_emit_fset64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `freg` | `sljit_s32` | Floating-point destination register receiving the immediate value. † |
| `value` | `sljit_f64` | Floating-point constant to load into the selected register. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_fset64 ( struct sljit_compiler * compiler , sljit_s32 freg , sljit_f64 value )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_fset64`](../code.lm2#L1062):**

```lm2
code\jit\sljit\sljit_emit_fset64(input_compiler input_freg input_value)
```

<details>
<summary>C implementation — source variants (14)</summary>

- [sljitNativeALPHA_64.c:2687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2687)
- [sljitNativeARM_32.c:3053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3053)
- [sljitNativeARM_64.c:2317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2317)
- [sljitNativeARM_T2_32.c:2618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2618)
- [sljitNativeLOONGARCH_64.c:2696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2696)
- [sljitNativeMIPS_32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=en#line-88)
- [sljitNativeMIPS_64.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=en#line-148)
- [sljitNativePPC_32.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_32.c&lang=en#line-407)
- [sljitNativePPC_64.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_64.c&lang=en#line-671)
- [sljitNativeRISCV_32.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_32.c&lang=en#line-56)
- [sljitNativeRISCV_64.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_64.c&lang=en#line-201)
- [sljitNativeS390X.c:3633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3633)
- [sljitNativeX86_32.c:1542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=en#line-1542)
- [sljitNativeX86_64.c:1357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=en#line-1357)

</details>

Source: [sljitLir.h:1624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1624) · [LMX adapter: code.lm2:1053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1053)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1624 (sljit: sljit_emit_fset64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1624) · [LMX adapter: code.lm2:1053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1053)


<a id="method-capi_49bae83f20a9a67e"></a>
## `sljit_emit_icall`

Emit a C compiler (ABI) compatible function call. Direct form: set src to SLJIT_IMM() and srcw to the address Indirect form: any other valid addressing mode type must be SLJIT_CALL or SLJIT_CALL_REG_ARG type can be combined (or'ed) with SLJIT_CALL_RETURN arg_types can be specified by SLJIT_ARGSx (SLJIT_ARG_RETURN / SLJIT_ARG_VALUE) macros

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `type` | `sljit_s32` | Call-convention and call-behaviour flags for the emitted function call. † |
| `arg_types` | `sljit_s32` | Encoded return type and ordered argument types defining the generated function's calling convention. † |
| `src` | `sljit_s32` | Operand selecting the target function or continuation address. † |
| `srcw` | `sljit_sw` | Immediate target address or addressing extension associated with src. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_icall ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 arg_types , sljit_s32 src , sljit_sw srcw )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_icall`](../code.lm2#L1295):**

```lm2
code\jit\sljit\sljit_emit_icall(input_compiler input_type input_arg_types input_src input_srcw)
```

<details>
<summary>Details from the library documentation</summary>

Flags: destroy all flags.

</details>

<details>
<summary>C implementation — source variants (12)</summary>

- [sljitNativeALPHA_64.c:2953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2953)
- [sljitNativeARM_32.c:3603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3603)
- [sljitNativeARM_64.c:2634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2634)
- [sljitNativeARM_T2_32.c:3145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-3145)
- [sljitNativeLOONGARCH_64.c:3037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3037)
- [sljitNativeMIPS_32.c:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=en#line-394)
- [sljitNativeMIPS_64.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=en#line-330)
- [sljitNativePPC_common.c:2767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2767)
- [sljitNativeRISCV_common.c:3725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3725)
- [sljitNativeS390X.c:3825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3825)
- [sljitNativeX86_32.c:1089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=en#line-1089)
- [sljitNativeX86_64.c:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=en#line-917)

</details>

Source: [sljitLir.h:1929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1929) · [LMX adapter: code.lm2:1279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1279) · [sljitLir.h:1937](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1937) · [LMX adapter: code.lm2:1279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1279)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1937 (sljit: sljit_emit_icall)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1937) · [LMX adapter: code.lm2:1279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1279)


<a id="method-capi_749a507ea3af7d07"></a>
## `sljit_emit_ijump`

Emit an indirect jump or fast call. Direct form: set src to SLJIT_IMM() and srcw to the address Indirect form: any other valid addressing mode type must be between SLJIT_JUMP and SLJIT_FAST_CALL

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `type` | `sljit_s32` | Branch or selection condition, together with the operation's supported condition flags. † |
| `src` | `sljit_s32` | Operand selecting the target function or continuation address. † |
| `srcw` | `sljit_sw` | Immediate target address or addressing extension associated with src. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_ijump ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 src , sljit_sw srcw )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_ijump`](../code.lm2#L1522):**

```lm2
code\jit\sljit\sljit_emit_ijump(input_compiler input_type input_src input_srcw)
```

<details>
<summary>Details from the library documentation</summary>

Flags: does not modify flags.

</details>

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:2922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2922)
- [sljitNativeARM_32.c:3559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3559)
- [sljitNativeARM_64.c:2606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2606)
- [sljitNativeARM_T2_32.c:3112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-3112)
- [sljitNativeLOONGARCH_64.c:3006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3006)
- [sljitNativeMIPS_common.c:3750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-3750)
- [sljitNativePPC_common.c:2719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2719)
- [sljitNativeRISCV_common.c:3691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3691)
- [sljitNativeS390X.c:3791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3791)
- [sljitNativeX86_common.c:3689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3689)

</details>

Source: [sljitLir.h:1921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1921) · [LMX adapter: code.lm2:1510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1510) · [sljitLir.h:1927](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1927) · [LMX adapter: code.lm2:1510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1510)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1927 (sljit: sljit_emit_ijump)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1927) · [LMX adapter: code.lm2:1510](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1510)


<a id="method-capi_13cfe4257a58a99d"></a>
## `sljit_emit_jump`

Emit a jump instruction. The destination is not set, only the type of the jump. type must be between SLJIT_JUMP and SLJIT_FAST_CALL type can be combined (or'ed) with SLJIT_REWRITABLE_JUMP

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `type` | `sljit_s32` | Branch or selection condition, together with the operation's supported condition flags. † |

**LMX result type:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_jump`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_jump ( struct sljit_compiler * compiler , sljit_s32 type )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Call shape [`sljit_emit_jump`](../code.lm2#L981):**

```lm2
code\jit\sljit\sljit_emit_jump(input_compiler input_type)
```

<details>
<summary>Details from the library documentation</summary>

Flags: does not modify flags.

</details>

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:2844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2844)
- [sljitNativeARM_32.c:3284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3284)
- [sljitNativeARM_64.c:2527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2527)
- [sljitNativeARM_T2_32.c:2844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2844)
- [sljitNativeLOONGARCH_64.c:2856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2856)
- [sljitNativeMIPS_common.c:3495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-3495)
- [sljitNativePPC_common.c:2661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2661)
- [sljitNativeRISCV_common.c:3513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3513)
- [sljitNativeS390X.c:3751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3751)
- [sljitNativeX86_common.c:3666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3666)

</details>

Source: [sljitLir.h:1851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1851) · [LMX adapter: code.lm2:972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-972) · [sljitLir.h:1856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1856) · [LMX adapter: code.lm2:972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-972)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1856 (sljit: sljit_emit_jump)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1856) · [LMX adapter: code.lm2:972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-972)


<a id="method-capi_d88ccb833f6ff19b"></a>
## `sljit_emit_label`

Emits a label which can be the target of jump / mov_addr instructions.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |

**LMX result type:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_label`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_label * sljit_emit_label ( struct sljit_compiler * compiler )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_label *`.

**Call shape [`sljit_emit_label`](../code.lm2#L2008):**

```lm2
code\jit\sljit\sljit_emit_label(input_compiler)
```

<a id="worked-capi_d88ccb833f6ff19b"></a>
**LMX example · `sljit_emit_label`**

Save the address returned by `sljit_emit_label` and check it before accessing the data.

```lm2
@code\jit\sljit\SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_label: address := code\jit\sljit\sljit_emit_label(compiler)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:2723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2723)
- [sljitNativeARM_32.c:3209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3209)
- [sljitNativeARM_64.c:2457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2457)
- [sljitNativeARM_T2_32.c:2774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2774)
- [sljitNativeLOONGARCH_64.c:2735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2735)
- [sljitNativeMIPS_common.c:3384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-3384)
- [sljitNativePPC_common.c:2506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2506)
- [sljitNativeRISCV_common.c:3372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3372)
- [sljitNativeS390X.c:3681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3681)
- [sljitNativeX86_common.c:3568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3568)

</details>

Source: [sljitLir.h:1667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1667) · [LMX adapter: code.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2002) · [sljitLir.h:1669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1669) · [LMX adapter: code.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2002)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1669 (sljit: sljit_emit_label)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1669) · [LMX adapter: code.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2002)


<a id="method-capi_ddc85f4a8ee2b31e"></a>
## `sljit_emit_mem`

The sljit_emit_mem emits instructions for various memory operations:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `type` | `sljit_s32` | Load/store kind, data width and supported memory-address update flags. † |
| `reg` | `sljit_s32` | Register holding the value to store or receiving the value loaded from memory. † |
| `mem` | `sljit_s32` | Memory operand encoding the base register and optional index register. † |
| `memw` | `sljit_sw` | Address displacement or index shift associated with the memory operand. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_mem ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 reg , sljit_s32 mem , sljit_sw memw )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_mem`](../code.lm2#L1337):**

```lm2
code\jit\sljit\sljit_emit_mem(input_compiler input_type input_reg input_mem input_memw)
```

<details>
<summary>Details from the library documentation</summary>

When SLJIT_MEM_UNALIGNED / SLJIT_MEM_ALIGNED_16 /
SLJIT_MEM_ALIGNED_32 is set in type argument:
Emit instructions for unaligned memory loads or stores. When
SLJIT_UNALIGNED is not defined, the only way to access unaligned
memory data is using sljit_emit_mem. Otherwise all operations (e.g.
sljit_emit_op1/2, or sljit_emit_fop1/2) supports unaligned access.
In general, the performance of unaligned memory accesses are often
lower than aligned and should be avoided.

When a pair of registers is passed in reg argument:
Emit instructions for moving data between a register pair and
memory. The register pair can be specified by the SLJIT_REG_PAIR
macro. The first register is loaded from or stored into the
location specified by the mem/memw arguments, and the end address
of this operation is the starting address of the data transfer
between the second register and memory. The type argument must
be SLJIT_MOV. The SLJIT_MEM_UNALIGNED / SLJIT_MEM_ALIGNED_*
options are allowed for this operation.

type must be between SLJIT_MOV and SLJIT_MOV_P and can be
combined (or'ed) with SLJIT_MEM_* flags
reg is a register or register pair, which is the source or
destination of the operation
mem must be a memory operand

Flags: - (does not modify flags)

</details>

<details>
<summary>C implementation — source variants (11)</summary>

- [sljitNativeALPHA_64.c:3307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-3307)
- [sljitNativeARM_32.c:3909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3909)
- [sljitNativeARM_64.c:2784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2784)
- [sljitNativeARM_T2_32.c:3424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-3424)
- [sljitNativeLOONGARCH_64.c:3281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3281)
- [sljitNativeMIPS_common.c:4177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-4177)
- [sljitNativePPC_common.c:3110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-3110)
- [sljitNativeRISCV_common.c:4087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4087)
- [sljitNativeS390X.c:4085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4085)
- [sljitNativeX86_32.c:1333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=en#line-1333)
- [sljitNativeX86_64.c:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=en#line-1082)

</details>

Source: [sljitLir.h:2051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2051) · [LMX adapter: code.lm2:1325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1325) · [sljitLir.h:2079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2079) · [LMX adapter: code.lm2:1325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1325)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2079 (sljit: sljit_emit_mem)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2079) · [LMX adapter: code.lm2:1325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1325)


<a id="method-capi_e53b20a91e5cd4b5"></a>
## `sljit_emit_mem_update`

Emit a single memory load or store with update instruction. When the requested instruction form is not supported by the CPU, it returns with SLJIT_ERR_UNSUPPORTED instead of emulating the instruction. This allows specializing tight loops based on the supported instruction forms (see SLJIT_MEM_SUPP flag). Absolute address (SLJIT_MEM0) forms are never supported and the base (first) register specified by the mem argument must not be SLJIT_SP and must also be different from the register specified by the reg argument.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `type` | `sljit_s32` | Load/store kind, data width and supported memory-address update flags. † |
| `reg` | `sljit_s32` | Register holding the value to store or receiving the value loaded from memory. † |
| `mem` | `sljit_s32` | Memory operand encoding the base register and optional index register. † |
| `memw` | `sljit_sw` | Address displacement or index shift associated with the memory operand. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_mem_update ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 reg , sljit_s32 mem , sljit_sw memw )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_mem_update`](../code.lm2#L1349):**

```lm2
code\jit\sljit\sljit_emit_mem_update(input_compiler input_type input_reg input_mem input_memw)
```

<details>
<summary>Details from the library documentation</summary>

type must be between SLJIT_MOV and SLJIT_MOV_P and can be
combined (or'ed) with SLJIT_MEM_* flags
reg is the source or destination register of the operation
mem must be a memory operand

Flags: - (does not modify flags)

</details>

<details>
<summary>C implementation — source variants (5)</summary>

- [sljitLir.c:3725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3725)
- [sljitNativeARM_32.c:3940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3940)
- [sljitNativeARM_64.c:2855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2855)
- [sljitNativeARM_T2_32.c:3599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-3599)
- [sljitNativePPC_common.c:3175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-3175)

</details>

Source: [sljitLir.h:2083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2083) · [LMX adapter: code.lm2:1325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1325) · [sljitLir.h:2100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2100) · [LMX adapter: code.lm2:1325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1325)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2100 (sljit: sljit_emit_mem_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2100) · [LMX adapter: code.lm2:1325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1325)


<a id="method-capi_3d0c4359f8810532"></a>
## `sljit_emit_op0`

Flags: - (may destroy flags) Skip stack frames before return when Intel Control-flow Enforcement Technology (CET) is enabled. No instructions are emitted for other architectures.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `op` | `sljit_s32` | SLJIT opcode combined with supported operand-width and result-flag modifiers. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op0 ( struct sljit_compiler * compiler , sljit_s32 op )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_op0`](../code.lm2#L953):**

```lm2
code\jit\sljit\sljit_emit_op0(input_compiler input_op)
```

<a id="worked-capi_3d0c4359f8810532"></a>
**LMX example · `sljit_emit_op0`**

Collect the inputs of `sljit_emit_op0` in one method description.

```lm2
ReadSljitEmitOp0:
    @code\jit\sljit\struct_sljit_compiler: compiler
    code\jit\sljit\sljit_s32: op
    return: code\jit\sljit\SLJIT_API_FUNC_ATTRIBUTE_sljit_s32
    run:
        return: code\jit\sljit\sljit_emit_op0(compiler op)
```

Calling `run` yields a `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32` value that another method of the same input type can receive.

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:1912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-1912)
- [sljitNativeARM_32.c:2376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2376)
- [sljitNativeARM_64.c:1607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1607)
- [sljitNativeARM_T2_32.c:1894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-1894)
- [sljitNativeLOONGARCH_64.c:1910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-1910)
- [sljitNativeMIPS_common.c:2447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-2447)
- [sljitNativePPC_common.c:1413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-1413)
- [sljitNativeRISCV_common.c:2596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-2596)
- [sljitNativeS390X.c:1918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-1918)
- [sljitNativeX86_common.c:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-1420)

</details>

Source: [sljitLir.h:1224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1224) · [LMX adapter: code.lm2:944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-944) · [sljitLir.h:1230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1230) · [LMX adapter: code.lm2:944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-944)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1230 (sljit: sljit_emit_op0)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1230) · [LMX adapter: code.lm2:944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-944)


<a id="method-capi_e9f435b919df9c97"></a>
## `sljit_emit_op1`

The following unary operations are supported by using sljit_emit_op2: - binary not: SLJIT_XOR with immedate -1 as src1 or src2 - negate: SLJIT_SUB with immedate 0 as src1

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `op` | `sljit_s32` | SLJIT opcode combined with supported operand-width and result-flag modifiers. † |
| `dst` | `sljit_s32` | Destination operand encoding a register or memory location. † |
| `dstw` | `sljit_sw` | Address displacement or index shift associated with a memory destination. † |
| `src` | `sljit_s32` | Source operand encoding a register, immediate value or memory location. † |
| `srcw` | `sljit_sw` | Immediate value, memory displacement or index shift associated with src. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op1 ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src , sljit_sw srcw )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_op1`](../code.lm2#L1575):**

```lm2
code\jit\sljit\sljit_emit_op1(input_compiler input_op input_dst input_dstw input_src input_srcw)
```

<details>
<summary>Details from the library documentation</summary>

The following unary operations are supported by using sljit_emit_op2: - binary not: SLJIT_XOR with immedate -1 as src1 or src2 - negate: SLJIT_SUB with immedate 0 as src1

Note: these operations are optimized by the compiler if the target CPU has specialized instruction forms for them.

LEVAL will be defined later with different parameters as needed

</details>

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:1953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-1953)
- [sljitNativeARM_32.c:2458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2458)
- [sljitNativeARM_64.c:1644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1644)
- [sljitNativeARM_T2_32.c:1990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-1990)
- [sljitNativeLOONGARCH_64.c:1951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-1951)
- [sljitNativeMIPS_common.c:2595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-2595)
- [sljitNativePPC_common.c:1622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-1622)
- [sljitNativeRISCV_common.c:2646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-2646)
- [sljitNativeS390X.c:2121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-2121)
- [sljitNativeX86_common.c:1899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-1899)

</details>

Source: [sljitNativeS390X.c:2118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-2118) · [sljitLir.h:1313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1313) · [LMX adapter: code.lm2:1547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1547) · [sljitLir.h:1319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1319) · [LMX adapter: code.lm2:1547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1547)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1319 (sljit: sljit_emit_op1)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1319) · [LMX adapter: code.lm2:1547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1547)


<a id="method-capi_cee8276803d6605e"></a>
## `sljit_emit_op2`

Flags: - (may destroy flags) Let bit_length be the length of the rotate operation: 32 or 64. The second operand is always masked by (bit_length - 1).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `op` | `sljit_s32` | SLJIT opcode combined with supported operand-width and result-flag modifiers. † |
| `dst` | `sljit_s32` | Destination operand encoding a register or memory location. † |
| `dstw` | `sljit_sw` | Address displacement or index shift associated with a memory destination. † |
| `src1` | `sljit_s32` | First source operand encoding a register, immediate value or memory location. † |
| `src1w` | `sljit_sw` | Immediate value or addressing extension associated with the first source operand. † |
| `src2` | `sljit_s32` | Second source operand encoding a register, immediate value or memory location. † |
| `src2w` | `sljit_sw` | Immediate value or addressing extension associated with the second source operand. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op2 ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_op2`](../code.lm2#L1693):**

```lm2
code\jit\sljit\sljit_emit_op2(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w)
```

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:2009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2009)
- [sljitNativeARM_32.c:2502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2502)
- [sljitNativeARM_64.c:1751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1751)
- [sljitNativeARM_T2_32.c:2075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2075)
- [sljitNativeLOONGARCH_64.c:2008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2008)
- [sljitNativeMIPS_common.c:2660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-2660)
- [sljitNativePPC_common.c:1765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-1765)
- [sljitNativeRISCV_common.c:2712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-2712)
- [sljitNativeS390X.c:2929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-2929)
- [sljitNativeX86_common.c:2691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-2691)

</details>

Source: [sljitLir.h:1394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1394) · [LMX adapter: code.lm2:1660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1660) · [sljitLir.h:1400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1400) · [LMX adapter: code.lm2:1660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1660)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1400 (sljit: sljit_emit_op2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1400) · [LMX adapter: code.lm2:1660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1660)


<a id="method-capi_cd75c21c3dc411b2"></a>
## `sljit_emit_op2_shift`

Emits an addition operation, where the second argument is shifted by a value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `op` | `sljit_s32` | SLJIT opcode combined with supported operand-width and result-flag modifiers. † |
| `dst` | `sljit_s32` | Destination operand encoding a register or memory location. † |
| `dstw` | `sljit_sw` | Address displacement or index shift associated with a memory destination. † |
| `src1` | `sljit_s32` | First source operand encoding a register, immediate value or memory location. † |
| `src1w` | `sljit_sw` | Immediate value or addressing extension associated with the first source operand. † |
| `src2` | `sljit_s32` | Second source operand encoding a register, immediate value or memory location. † |
| `src2w` | `sljit_sw` | Immediate value or addressing extension associated with the second source operand. † |
| `shift_arg` | `sljit_sw` | Immediate shift amount applied to the shifted-add operand. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op2_shift ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w , sljit_sw shift_arg )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_op2_shift`](../code.lm2#L1655):**

```lm2
code\jit\sljit\sljit_emit_op2_shift(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w input_shift_arg)
```

<details>
<summary>Details from the library documentation</summary>

op must be SLJIT_ADD | SLJIT_SHL_IMM, where the immedate value is stored in shift_arg

Flags: - (may destroy flags)

</details>

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:2195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2195)
- [sljitNativeARM_32.c:2636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2636)
- [sljitNativeARM_64.c:1900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1900)
- [sljitNativeARM_T2_32.c:2203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2203)
- [sljitNativeLOONGARCH_64.c:2177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2177)
- [sljitNativeMIPS_common.c:2848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-2848)
- [sljitNativePPC_common.c:2128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2128)
- [sljitNativeRISCV_common.c:2899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-2899)
- [sljitNativeS390X.c:3148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3148)
- [sljitNativeX86_common.c:3031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3031)

</details>

Source: [sljitLir.h:1477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1477) · [LMX adapter: code.lm2:1635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1635) · [sljitLir.h:1482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1482) · [LMX adapter: code.lm2:1635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1635)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1482 (sljit: sljit_emit_op2_shift)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1482) · [LMX adapter: code.lm2:1635](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1635)


<a id="method-capi_6544ad6fbf9e7e21"></a>
## `sljit_emit_op2cmpz`

Perform an integer arithmetic operation, then its result is compared to zero. In most architectures it is implemented as an sljit_emit_op2 followed by an sljit_emit_jump. However, some architectures (e.g: RISCV) may optimize the generated code further. It is suggested to use this operation form when appropriate (e.g. for loops with counters).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `op` | `sljit_s32` | SLJIT opcode combined with supported operand-width and result-flag modifiers. † |
| `dst` | `sljit_s32` | Destination operand encoding a register or memory location. † |
| `dstw` | `sljit_sw` | Address displacement or index shift associated with a memory destination. † |
| `src1` | `sljit_s32` | First source operand encoding a register, immediate value or memory location. † |
| `src1w` | `sljit_sw` | Immediate value or addressing extension associated with the first source operand. † |
| `src2` | `sljit_s32` | Second source operand encoding a register, immediate value or memory location. † |
| `src2w` | `sljit_sw` | Immediate value or addressing extension associated with the second source operand. † |

**LMX result type:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_jump`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_op2cmpz ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Call shape [`sljit_emit_op2cmpz`](../code.lm2#L1719):**

```lm2
code\jit\sljit\sljit_emit_op2cmpz(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w)
```

<details>
<summary>Details from the library documentation</summary>

op must be an sljit_emit_op2 operation where zero flag can be set,
op can be combined with SLJIT_SET_* status flag setters except
SLJIT_SET_Z, SLJIT_REWRITABLE_JUMP or SLJIT_JUMP_IF_* option bits.

Note: SLJIT_JUMP_IF_NON_ZERO is the default operation if neither
SLJIT_JUMP_IF_ZERO or SLJIT_JUMP_IF_NON_ZERO is specified.
Flags: sets the variable flag depending on op argument, the
zero flag is undefined.

</details>

**C implementation — source variants:** [sljitLir.c:3683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3683) · [sljitLir.c:3700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3700)

Source: [sljitLir.h:1897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1897) · [LMX adapter: code.lm2:1697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1697) · [sljitLir.h:1911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1911) · [LMX adapter: code.lm2:1697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1697)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1911 (sljit: sljit_emit_op2cmpz)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1911) · [LMX adapter: code.lm2:1697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1697)


<a id="method-capi_e65778ab4885b559"></a>
## `sljit_emit_op2r`

Similar to sljit_emit_fop2, except the destination is always a register.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `op` | `sljit_s32` | SLJIT opcode combined with supported operand-width and result-flag modifiers. † |
| `dst_reg` | `sljit_s32` | General-purpose destination register receiving the operation result. † |
| `src1` | `sljit_s32` | First source operand encoding a register, immediate value or memory location. † |
| `src1w` | `sljit_sw` | Immediate value or addressing extension associated with the first source operand. † |
| `src2` | `sljit_s32` | Second source operand encoding a register, immediate value or memory location. † |
| `src2w` | `sljit_sw` | Immediate value or addressing extension associated with the second source operand. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op2r ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst_reg , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_op2r`](../code.lm2#L1152):**

```lm2
code\jit\sljit\sljit_emit_op2r(input_compiler input_op input_dst_reg input_src1 input_src1w input_src2 input_src2w)
```

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:2082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2082)
- [sljitNativeARM_32.c:2569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2569)
- [sljitNativeARM_64.c:1814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1814)
- [sljitNativeARM_T2_32.c:2129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2129)
- [sljitNativeLOONGARCH_64.c:2083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2083)
- [sljitNativeMIPS_common.c:2750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-2750)
- [sljitNativePPC_common.c:2022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2022)
- [sljitNativeRISCV_common.c:2792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-2792)
- [sljitNativeS390X.c:3012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3012)
- [sljitNativeX86_common.c:2808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-2808)

</details>

Source: [sljitLir.h:1419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1419) · [LMX adapter: code.lm2:1136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1136) · [sljitLir.h:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1420) · [LMX adapter: code.lm2:1136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1136)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1420 (sljit: sljit_emit_op2r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1420) · [LMX adapter: code.lm2:1136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1136)


<a id="method-capi_7c9af844d1b221d1"></a>
## `sljit_emit_op2u`

The sljit_emit_op2u function is the same as sljit_emit_op2 except the result is discarded.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `op` | `sljit_s32` | SLJIT opcode combined with supported operand-width and result-flag modifiers. † |
| `src1` | `sljit_s32` | First source operand encoding a register, immediate value or memory location. † |
| `src1w` | `sljit_sw` | Immediate value or addressing extension associated with the first source operand. † |
| `src2` | `sljit_s32` | Second source operand encoding a register, immediate value or memory location. † |
| `src2w` | `sljit_sw` | Immediate value or addressing extension associated with the second source operand. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op2u ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2 , sljit_sw src2w )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_op2u`](../code.lm2#L1594):**

```lm2
code\jit\sljit\sljit_emit_op2u(input_compiler input_op input_src1 input_src1w input_src2 input_src2w)
```

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:2071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2071)
- [sljitNativeARM_32.c:2558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2558)
- [sljitNativeARM_64.c:1803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1803)
- [sljitNativeARM_T2_32.c:2118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2118)
- [sljitNativeLOONGARCH_64.c:2072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2072)
- [sljitNativeMIPS_common.c:2733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-2733)
- [sljitNativePPC_common.c:2007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2007)
- [sljitNativeRISCV_common.c:2781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-2781)
- [sljitNativeS390X.c:2999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-2999)
- [sljitNativeX86_common.c:2779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-2779)

</details>

Source: [sljitLir.h:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1405) · [LMX adapter: code.lm2:1579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1579) · [sljitLir.h:1408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1408) · [LMX adapter: code.lm2:1579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1579)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1408 (sljit: sljit_emit_op2u)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1408) · [LMX adapter: code.lm2:1579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1579)


<a id="method-capi_b5375daf8329889f"></a>
## `sljit_emit_op_addr`

Store the value of a label (see: sljit_set_label / sljit_set_target) Flags: - (does not modify flags)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `op` | `sljit_s32` | SLJIT opcode combined with supported operand-width and result-flag modifiers. † |
| `dst` | `sljit_s32` | Destination operand encoding a register or memory location. † |
| `dstw` | `sljit_sw` | Address displacement or index shift associated with a memory destination. † |

**LMX result type:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_jump`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_op_addr ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Call shape [`sljit_emit_op_addr`](../code.lm2#L1481):**

```lm2
code\jit\sljit\sljit_emit_op_addr(input_compiler input_op input_dst input_dstw)
```

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:3577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-3577)
- [sljitNativeARM_32.c:4883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4883)
- [sljitNativeARM_64.c:3761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3761)
- [sljitNativeARM_T2_32.c:4550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-4550)
- [sljitNativeLOONGARCH_64.c:4046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-4046)
- [sljitNativeMIPS_common.c:4560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-4560)
- [sljitNativePPC_common.c:3432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-3432)
- [sljitNativeRISCV_common.c:4782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4782)
- [sljitNativeS390X.c:4777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4777)
- [sljitNativeX86_common.c:5342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-5342)

</details>

Source: [sljitLir.h:2463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2463) · [LMX adapter: code.lm2:1470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1470) · [sljitLir.h:2465](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2465) · [LMX adapter: code.lm2:1470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1470)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2465 (sljit: sljit_emit_op_addr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2465) · [LMX adapter: code.lm2:1470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1470)


<a id="method-capi_bada82f2c1c0695b"></a>
## `sljit_emit_op_custom`

Any instruction can be inserted into the instruction stream by sljit_emit_op_custom. It has a similar purpose as inline assembly. The size parameter must match to the instruction size of the target architecture:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `instruction` | `@` | Native instruction bytes to insert into the generated code. † |
| `size` | `sljit_u32` | Number of bytes in the supplied native instruction. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op_custom ( struct sljit_compiler * compiler , void * instruction , sljit_u32 size )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_op_custom`](../code.lm2#L925):**

```lm2
code\jit\sljit\sljit_emit_op_custom(input_compiler input_instruction input_size)
```

<details>
<summary>Details from the library documentation</summary>

x86: 0 < size <= 15, the instruction argument can be byte aligned.
Thumb2: if size == 2, the instruction argument must be 2 byte aligned.
if size == 4, the instruction argument must be 4 byte aligned.
s390x: size can be 2, 4, or 6, the instruction argument can be byte aligned.
Otherwise: size must be 4 and instruction argument must be 4 byte aligned.

</details>

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:2337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2337)
- [sljitNativeARM_32.c:2774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2774)
- [sljitNativeARM_64.c:2031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2031)
- [sljitNativeARM_T2_32.c:2340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2340)
- [sljitNativeLOONGARCH_64.c:2312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2312)
- [sljitNativeMIPS_common.c:2982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-2982)
- [sljitNativePPC_common.c:2269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2269)
- [sljitNativeRISCV_common.c:3041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3041)
- [sljitNativeS390X.c:3299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3299)
- [sljitNativeX86_common.c:3214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3214)

</details>

Source: [sljitLir.h:2529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2529) · [LMX adapter: code.lm2:914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-914) · [sljitLir.h:2540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2540) · [LMX adapter: code.lm2:914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-914)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2540 (sljit: sljit_emit_op_custom)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2540) · [LMX adapter: code.lm2:914](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-914)


<a id="method-capi_505ea03dc1f47d16"></a>
## `sljit_emit_op_dst`

Copies the return address into dst. The return address is the address where the execution continues after the called function returns (see: sljit_emit_return / sljit_emit_return_void). Flags: - (does not modify flags)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `op` | `sljit_s32` | SLJIT opcode combined with supported operand-width and result-flag modifiers. † |
| `dst` | `sljit_s32` | Destination operand encoding a register or memory location. † |
| `dstw` | `sljit_sw` | Address displacement or index shift associated with a memory destination. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op_dst ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_op_dst`](../code.lm2#L1466):**

```lm2
code\jit\sljit\sljit_emit_op_dst(input_compiler input_op input_dst input_dstw)
```

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:2299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2299)
- [sljitNativeARM_32.c:2715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2715)
- [sljitNativeARM_64.c:1989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1989)
- [sljitNativeARM_T2_32.c:2281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2281)
- [sljitNativeLOONGARCH_64.c:2268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2268)
- [sljitNativeMIPS_common.c:2936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-2936)
- [sljitNativePPC_common.c:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2228)
- [sljitNativeRISCV_common.c:2997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-2997)
- [sljitNativeS390X.c:3252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3252)
- [sljitNativeX86_common.c:3177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3177)

</details>

Source: [sljitLir.h:1532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1532) · [LMX adapter: code.lm2:1454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1454) · [sljitLir.h:1538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1538) · [LMX adapter: code.lm2:1454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1454)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1538 (sljit: sljit_emit_op_dst)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1538) · [LMX adapter: code.lm2:1454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1454)


<a id="method-capi_74952049f64c7b61"></a>
## `sljit_emit_op_flags`

Perform an operation using the conditional flags as the second argument. Type must always be between SLJIT_EQUAL and SLJIT_ORDERED_LESS_EQUAL. The value represented by the type is 1, if the condition represented by type is fulfilled, and 0 otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `op` | `sljit_s32` | SLJIT opcode combined with supported operand-width and result-flag modifiers. † |
| `dst` | `sljit_s32` | Destination operand encoding a register or memory location. † |
| `dstw` | `sljit_sw` | Address displacement or index shift associated with a memory destination. † |
| `type` | `sljit_s32` | Branch or selection condition, together with the operation's supported condition flags. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op_flags ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst , sljit_sw dstw , sljit_s32 type )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_op_flags`](../code.lm2#L1542):**

```lm2
code\jit\sljit\sljit_emit_op_flags(input_compiler input_op input_dst input_dstw input_type)
```

<details>
<summary>Details from the library documentation</summary>

When op is SLJIT_MOV or SLJIT_MOV32:
Set dst to the value represented by the type (0 or 1).
Flags: - (does not modify flags)
When op is SLJIT_AND, SLJIT_AND32, SLJIT_OR, SLJIT_OR32, SLJIT_XOR, or SLJIT_XOR32
Performs the binary operation using dst as the first, and the value
represented by type as the second argument. Result is written into dst.
Flags: Z (may destroy flags)

</details>

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:2983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2983)
- [sljitNativeARM_32.c:3692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3692)
- [sljitNativeARM_64.c:2662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2662)
- [sljitNativeARM_T2_32.c:3235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-3235)
- [sljitNativeLOONGARCH_64.c:3065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3065)
- [sljitNativeMIPS_common.c:3792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-3792)
- [sljitNativePPC_common.c:2801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2801)
- [sljitNativeRISCV_common.c:3753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3753)
- [sljitNativeS390X.c:3858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3858)
- [sljitNativeX86_common.c:3726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3726)

</details>

Source: [sljitLir.h:1939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1939) · [LMX adapter: code.lm2:1527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1527) · [sljitLir.h:1951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1951) · [LMX adapter: code.lm2:1527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1527)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1951 (sljit: sljit_emit_op_flags)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1951) · [LMX adapter: code.lm2:1527](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1527)


<a id="method-capi_b018c06c5401ee25"></a>
## `sljit_emit_op_src`

Prefetch a value which is only used once (and can be discarded afterwards)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `op` | `sljit_s32` | SLJIT opcode combined with supported operand-width and result-flag modifiers. † |
| `src` | `sljit_s32` | Source operand encoding a register, immediate value or memory location. † |
| `srcw` | `sljit_sw` | Immediate value, memory displacement or index shift associated with src. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op_src ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 src , sljit_sw srcw )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_op_src`](../code.lm2#L1498):**

```lm2
code\jit\sljit\sljit_emit_op_src(input_compiler input_op input_src input_srcw)
```

<details>
<summary>Details from the library documentation</summary>

Prefetch a value which is only used once (and can be discarded afterwards)

Note: same as SLJIT_PREFETCH_L1 if the target CPU does not support this instruction form.

Note: this instruction never fails, even if the memory address is invalid. Flags: - (does not modify flags)

</details>

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:2245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2245)
- [sljitNativeARM_32.c:2684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2684)
- [sljitNativeARM_64.c:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1948)
- [sljitNativeARM_T2_32.c:2251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2251)
- [sljitNativeLOONGARCH_64.c:2226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2226)
- [sljitNativeMIPS_common.c:2903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-2903)
- [sljitNativePPC_common.c:2199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2199)
- [sljitNativeRISCV_common.c:2969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-2969)
- [sljitNativeS390X.c:3217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3217)
- [sljitNativeX86_common.c:3150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3150)

</details>

Source: [sljitLir.h:1518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1518) · [LMX adapter: code.lm2:1485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1485) · [sljitLir.h:1525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1525) · [LMX adapter: code.lm2:1485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1485)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1525 (sljit: sljit_emit_op_src)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1525) · [LMX adapter: code.lm2:1485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1485)


<a id="method-capi_27c67c56ff6514d4"></a>
## `sljit_emit_return`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `op` | `sljit_s32` | SLJIT opcode combined with supported operand-width and result-flag modifiers. † |
| `src` | `sljit_s32` | Source operand encoding a register, immediate value or memory location. † |
| `srcw` | `sljit_sw` | Immediate value, memory displacement or index shift associated with src. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_return ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 src , sljit_sw srcw )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_return`](../code.lm2#L1506):**

```lm2
code\jit\sljit\sljit_emit_return(input_compiler input_op input_src input_srcw)
```

**C implementation:** [sljitLir.c:3533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3533)

Source: [sljitLir.h:967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-967) · [LMX adapter: code.lm2:1485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1485)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:967 (sljit: sljit_emit_return)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-967) · [LMX adapter: code.lm2:1485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1485)


<a id="method-capi_37a2c9f6df6f1bf7"></a>
## `sljit_emit_return_to`

Restores the saved registers and free the stack area, then the execution continues from the address specified by the source operand. This operation is similar to sljit_emit_return, but it ignores the return address. The code where the exection continues should use the same context as the caller function (see sljit_set_context). A word (pointer) value can be passed in the SLJIT_RETURN_REG register. This function can be used to jump to exception handlers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `src` | `sljit_s32` | Operand selecting the target function or continuation address. † |
| `srcw` | `sljit_sw` | Immediate target address or addressing extension associated with src. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_return_to ( struct sljit_compiler * compiler , sljit_s32 src , sljit_sw srcw )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_return_to`](../code.lm2#L1755):**

```lm2
code\jit\sljit\sljit_emit_return_to(input_compiler input_src input_srcw)
```

<details>
<summary>C implementation — source variants (11)</summary>

- [sljitNativeALPHA_64.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-914)
- [sljitNativeARM_32.c:1644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-1644)
- [sljitNativeARM_64.c:1580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1580)
- [sljitNativeARM_T2_32.c:1846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-1846)
- [sljitNativeLOONGARCH_64.c:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-1105)
- [sljitNativeMIPS_common.c:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-1314)
- [sljitNativePPC_common.c:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-1107)
- [sljitNativeRISCV_common.c:1426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-1426)
- [sljitNativeS390X.c:1891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-1891)
- [sljitNativeX86_32.c:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=en#line-647)
- [sljitNativeX86_64.c:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=en#line-760)

</details>

Source: [sljitLir.h:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-970) · [LMX adapter: code.lm2:1742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1742) · [sljitLir.h:978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-978) · [LMX adapter: code.lm2:1742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1742)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:978 (sljit: sljit_emit_return_to)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-978) · [LMX adapter: code.lm2:1742](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1742)


<a id="method-capi_f57e898c45e43f9c"></a>
## `sljit_emit_return_void`

Return to the caller function. The sljit_emit_return_void function does not return with any value. The sljit_emit_return function returns with a single value loaded from its source operand. The load operation can be between SLJIT_MOV and SLJIT_MOV_P (see sljit_emit_op1) and SLJIT_MOV_F32/SLJIT_MOV_F64 (see sljit_emit_fop1) depending on the return value specified by sljit_emit_enter/sljit_set_context.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_return_void ( struct sljit_compiler * compiler )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_return_void`](../code.lm2#L1965):**

```lm2
code\jit\sljit\sljit_emit_return_void(input_compiler)
```

<details>
<summary>C implementation — source variants (11)</summary>

- [sljitNativeALPHA_64.c:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-905)
- [sljitNativeARM_32.c:1636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-1636)
- [sljitNativeARM_64.c:1570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1570)
- [sljitNativeARM_T2_32.c:1838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-1838)
- [sljitNativeLOONGARCH_64.c:1096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-1096)
- [sljitNativeMIPS_common.c:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-1301)
- [sljitNativePPC_common.c:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-1098)
- [sljitNativeRISCV_common.c:1417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-1417)
- [sljitNativeS390X.c:1882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-1882)
- [sljitNativeX86_32.c:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=en#line-634)
- [sljitNativeX86_64.c:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=en#line-749)

</details>

Source: [sljitLir.h:958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-958) · [LMX adapter: code.lm2:1956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1956) · [sljitLir.h:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-965) · [LMX adapter: code.lm2:1956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1956)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:965 (sljit: sljit_emit_return_void)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-965) · [LMX adapter: code.lm2:1956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1956)


<a id="method-capi_710286f6686cd228"></a>
## `sljit_emit_select`

Emit a conditional select instruction which moves src1 to dst_reg, if the conditional flag is set, or src2_reg to dst_reg otherwise. The conditional flag should be set before executing the select instruction unless SLJIT_COMPARE_SELECT is specified.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `type` | `sljit_s32` | Branch or selection condition, together with the operation's supported condition flags. † |
| `dst_reg` | `sljit_s32` | General-purpose destination register receiving the operation result. † |
| `src1` | `sljit_s32` | First source operand encoding a register, immediate value or memory location. † |
| `src1w` | `sljit_sw` | Immediate value or addressing extension associated with the first source operand. † |
| `src2_reg` | `sljit_s32` | Register holding the alternative value selected when the condition is false. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_select ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 dst_reg , sljit_s32 src1 , sljit_sw src1w , sljit_s32 src2_reg )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_select`](../code.lm2#L1449):**

```lm2
code\jit\sljit\sljit_emit_select(input_compiler input_type input_dst_reg input_src1 input_src1w input_src2_reg)
```

<details>
<summary>Details from the library documentation</summary>

type must be between SLJIT_EQUAL and SLJIT_ORDERED_LESS_EQUAL
when SLJIT_COMPARE_SELECT option is NOT specified
type must be between SLJIT_LESS and SLJIT_SET_SIG_LESS_EQUAL
when SLJIT_COMPARE_SELECT option is specified
type can be combined (or'ed) with SLJIT_32 to move 32 bit
register values instead of word sized ones
type can be combined (or'ed) with SLJIT_COMPARE_SELECT
which compares src1 and src2_reg before executing the select
dst_reg and src2_reg must be valid registers
src1 must be valid operand

Note: if src1 is a memory operand, its value
might be loaded even if the condition is false

Note: when SLJIT_COMPARE_SELECT is specified, the status flag
bits might not represent the result of a normal compare
operation, hence flags are not specified after the operation

Note: if sljit_has_cpu_feature(SLJIT_HAS_CMOV) returns with a non-zero value:
(a) conditional register move (dst_reg==src2_reg, src1 is register)
can be performed using a single instruction, except on RISCV,
where three instructions are needed
(b) conditional clearing (dst_reg==src2_reg, src1==SLJIT_IMM,
src1w==0) can be performed using a single instruction,
except on x86, where two instructions are needed

Flags:
When SLJIT_COMPARE_SELECT is NOT specified: - (does not modify flags)
When SLJIT_COMPARE_SELECT is specified: - (may destroy flags)

</details>

<details>
<summary>C implementation — source variants (11)</summary>

- [sljitNativeALPHA_64.c:3035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-3035)
- [sljitNativeARM_32.c:3733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3733)
- [sljitNativeARM_64.c:2710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2710)
- [sljitNativeARM_T2_32.c:3288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-3288)
- [sljitNativeLOONGARCH_64.c:3154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3154)
- [sljitNativeMIPS_common.c:3944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-3944)
- [sljitNativePPC_common.c:2957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2957)
- [sljitNativeRISCV_common.c:3844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3844)
- [sljitNativeS390X.c:3929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3929)
- [sljitNativeX86_32.c:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=en#line-1253)
- [sljitNativeX86_64.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=en#line-1027)

</details>

Source: [sljitLir.h:1961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1961) · [LMX adapter: code.lm2:1433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1433) · [sljitLir.h:1995](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1995) · [LMX adapter: code.lm2:1433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1433)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1995 (sljit: sljit_emit_select)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1995) · [LMX adapter: code.lm2:1433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1433)


<a id="method-capi_32703b839d146144"></a>
## `sljit_emit_shift_into`

The src3 operand contains a non-zero value. Improves the generated code on certain architectures, which provides a small performance improvement.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `op` | `sljit_s32` | SLJIT opcode combined with supported operand-width and result-flag modifiers. † |
| `dst_reg` | `sljit_s32` | General-purpose destination register receiving the operation result. † |
| `src1_reg` | `sljit_s32` | Register holding the first word of the combined shift. † |
| `src2_reg` | `sljit_s32` | Register supplying bits shifted into the first word. † |
| `src3` | `sljit_s32` | Operand selecting the shift amount. † |
| `src3w` | `sljit_sw` | Immediate shift amount or addressing extension associated with src3. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_shift_into ( struct sljit_compiler * compiler , sljit_s32 op , sljit_s32 dst_reg , sljit_s32 src1_reg , sljit_s32 src2_reg , sljit_s32 src3 , sljit_sw src3w )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_shift_into`](../code.lm2#L1172):**

```lm2
code\jit\sljit\sljit_emit_shift_into(input_compiler input_op input_dst_reg input_src1_reg input_src2_reg input_src3 input_src3w)
```

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:2101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2101)
- [sljitNativeARM_32.c:2587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2587)
- [sljitNativeARM_64.c:1831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1831)
- [sljitNativeARM_T2_32.c:2146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2146)
- [sljitNativeLOONGARCH_64.c:2101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2101)
- [sljitNativeMIPS_common.c:2768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-2768)
- [sljitNativePPC_common.c:2040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2040)
- [sljitNativeRISCV_common.c:2816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-2816)
- [sljitNativeS390X.c:3030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3030)
- [sljitNativeX86_common.c:2840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-2840)

</details>

Source: [sljitLir.h:1459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1459) · [LMX adapter: code.lm2:1157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1157) · [sljitLir.h:1464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1464) · [LMX adapter: code.lm2:1157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1157)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1464 (sljit: sljit_emit_shift_into)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1464) · [LMX adapter: code.lm2:1157](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1157)


<a id="method-capi_24434f760eb220a0"></a>
## `sljit_emit_simd_extend`

Extend elements and stores them in a vector register. The extension operation increases the size of the elements (e.g. from 16 bit to 64 bit). For integer values, the extension can be signed or unsigned.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `type` | `sljit_s32` | SIMD operation flags selecting vector width, element width and operation-specific modes. † |
| `vreg` | `sljit_s32` | Vector destination register receiving widened or replicated elements. † |
| `src` | `sljit_s32` | Source operand encoding a register, immediate value or memory location. † |
| `srcw` | `sljit_sw` | Immediate value, memory displacement or index shift associated with src. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_extend ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 vreg , sljit_s32 src , sljit_sw srcw )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_simd_extend`](../code.lm2#L1382):**

```lm2
code\jit\sljit\sljit_emit_simd_extend(input_compiler input_type input_vreg input_src input_srcw)
```

<details>
<summary>Details from the library documentation</summary>

If the operation is not supported, it returns with
SLJIT_ERR_UNSUPPORTED. If SLJIT_SIMD_TEST is passed,
it does not emit any instructions.

type must be a combination of SLJIT_SIMD_*, and
SLJIT_SIMD_EXTEND_* options except SLJIT_SIMD_STORE
vreg is the destination vector register of the operation
src must be a memory operand or a vector register.
In the latter case, the source elements are stored
in the lower half of the register.

Flags: - (does not modify flags)

</details>

<details>
<summary>C implementation — source variants (8)</summary>

- [sljitLir.c:3843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3843)
- [sljitNativeARM_32.c:4543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4543)
- [sljitNativeARM_64.c:3321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3321)
- [sljitNativeARM_T2_32.c:4220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-4220)
- [sljitNativeLOONGARCH_64.c:3645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3645)
- [sljitNativeRISCV_common.c:4569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4569)
- [sljitNativeS390X.c:4433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4433)
- [sljitNativeX86_common.c:4785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-4785)

</details>

Source: [sljitLir.h:2295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2295) · [LMX adapter: code.lm2:1369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1369) · [sljitLir.h:2313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2313) · [LMX adapter: code.lm2:1369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1369)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2313 (sljit: sljit_emit_simd_extend)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2313) · [LMX adapter: code.lm2:1369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1369)


<a id="method-capi_f4e79027b1601892"></a>
## `sljit_emit_simd_lane_mov`

Moves data between a vector register lane and a register or memory. If the srcdst argument is a register, it must be a floating point register when SLJIT_SIMD_FLOAT is specified, or a general purpose register otherwise.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `type` | `sljit_s32` | SIMD operation flags selecting vector width, element width and operation-specific modes. † |
| `vreg` | `sljit_s32` | Vector register loaded or stored according to the operation's direction flag. † |
| `lane_index` | `sljit_s32` | Zero-based index of the vector lane being transferred. † |
| `srcdst` | `sljit_s32` | Register or memory operand used as source or destination according to the load/store flag. † |
| `srcdstw` | `sljit_sw` | Immediate value or addressing extension for the transfer operand. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_lane_mov ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 vreg , sljit_s32 lane_index , sljit_s32 srcdst , sljit_sw srcdstw )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_simd_lane_mov`](../code.lm2#L1274):**

```lm2
code\jit\sljit\sljit_emit_simd_lane_mov(input_compiler input_type input_vreg input_lane_index input_srcdst input_srcdstw)
```

<details>
<summary>Details from the library documentation</summary>

If the operation is not supported, it returns with
SLJIT_ERR_UNSUPPORTED. If SLJIT_SIMD_TEST is passed,
it does not emit any instructions.

type must be a combination of SLJIT_SIMD_* options
Further options:
SLJIT_32 - when SLJIT_SIMD_FLOAT is not set
SLJIT_SIMD_LANE_SIGNED - when SLJIT_SIMD_STORE
is set and SLJIT_SIMD_FLOAT is not set
SLJIT_SIMD_LANE_ZERO - when SLJIT_SIMD_LOAD
is specified
vreg is the source or destination vector register
of the operation
lane_index is the index of the lane
srcdst is the destination operand for loads, and
source operand for stores

Note:
The elem size must be lower than register size.

Flags: - (does not modify flags)

</details>

<details>
<summary>C implementation — source variants (8)</summary>

- [sljitLir.c:3812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3812)
- [sljitNativeARM_32.c:4377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4377)
- [sljitNativeARM_64.c:3199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3199)
- [sljitNativeARM_T2_32.c:4054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-4054)
- [sljitNativeLOONGARCH_64.c:3471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3471)
- [sljitNativeRISCV_common.c:4436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4436)
- [sljitNativeS390X.c:4270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4270)
- [sljitNativeX86_common.c:4212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-4212)

</details>

Source: [sljitLir.h:2234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2234) · [LMX adapter: code.lm2:1260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1260) · [sljitLir.h:2261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2261) · [LMX adapter: code.lm2:1260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1260)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2261 (sljit: sljit_emit_simd_lane_mov)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2261) · [LMX adapter: code.lm2:1260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1260)


<a id="method-capi_35d416cd69e0bd0f"></a>
## `sljit_emit_simd_lane_replicate`

Replicates a scalar value from a lane to all lanes of a vector register.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `type` | `sljit_s32` | SIMD operation flags selecting vector width, element width and operation-specific modes. † |
| `vreg` | `sljit_s32` | Vector destination register receiving widened or replicated elements. † |
| `src` | `sljit_s32` | Source operand encoding a register, immediate value or memory location. † |
| `src_lane_index` | `sljit_s32` | Zero-based source lane whose value is broadcast to all destination lanes. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_lane_replicate ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 vreg , sljit_s32 src , sljit_s32 src_lane_index )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_simd_lane_replicate`](../code.lm2#L1205):**

```lm2
code\jit\sljit\sljit_emit_simd_lane_replicate(input_compiler input_type input_vreg input_src input_src_lane_index)
```

<details>
<summary>Details from the library documentation</summary>

If the operation is not supported, it returns with
SLJIT_ERR_UNSUPPORTED. If SLJIT_SIMD_TEST is passed,
it does not emit any instructions.

type must be a combination of SLJIT_SIMD_* options
except SLJIT_SIMD_STORE.
vreg is the destination vector register of the operation
src is the vector register which lane is replicated
src_lane_index is the lane index of the src register

Flags: - (does not modify flags)

</details>

<details>
<summary>C implementation — source variants (8)</summary>

- [sljitLir.c:3828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3828)
- [sljitNativeARM_32.c:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4494)
- [sljitNativeARM_64.c:3289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3289)
- [sljitNativeARM_T2_32.c:4171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-4171)
- [sljitNativeLOONGARCH_64.c:3612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3612)
- [sljitNativeRISCV_common.c:4542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4542)
- [sljitNativeS390X.c:4410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4410)
- [sljitNativeX86_common.c:4547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-4547)

</details>

Source: [sljitLir.h:2265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2265) · [LMX adapter: code.lm2:1194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1194) · [sljitLir.h:2280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2280) · [LMX adapter: code.lm2:1194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1194)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2280 (sljit: sljit_emit_simd_lane_replicate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2280) · [LMX adapter: code.lm2:1194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1194)


<a id="method-capi_fe406532e63186fd"></a>
## `sljit_emit_simd_mov`

Moves data between a vector register and memory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `type` | `sljit_s32` | SIMD operation flags selecting vector width, element width and operation-specific modes. † |
| `vreg` | `sljit_s32` | Vector register loaded or stored according to the operation's direction flag. † |
| `srcdst` | `sljit_s32` | Register or memory operand used as source or destination according to the load/store flag. † |
| `srcdstw` | `sljit_sw` | Immediate value or addressing extension for the transfer operand. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_mov ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 vreg , sljit_s32 srcdst , sljit_sw srcdstw )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_simd_mov`](../code.lm2#L1408):**

```lm2
code\jit\sljit\sljit_emit_simd_mov(input_compiler input_type input_vreg input_srcdst input_srcdstw)
```

<a id="worked-capi_fe406532e63186fd"></a>
**LMX example · `sljit_emit_simd_mov`**

Collect the inputs of `sljit_emit_simd_mov` in one method description.

```lm2
ReadSljitEmitSimdMov:
    @code\jit\sljit\struct_sljit_compiler: compiler
    code\jit\sljit\sljit_s32: givenType
    code\jit\sljit\sljit_s32: vreg
    code\jit\sljit\sljit_s32: srcdst
    code\jit\sljit\sljit_sw: srcdstw
    return: code\jit\sljit\SLJIT_API_FUNC_ATTRIBUTE_sljit_s32
    run:
        return: code\jit\sljit\sljit_emit_simd_mov(compiler givenType vreg srcdst srcdstw)
```

Calling `run` yields a `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

If the operation is not supported, it returns with
SLJIT_ERR_UNSUPPORTED. If SLJIT_SIMD_TEST is passed,
it does not emit any instructions.

type must be a combination of SLJIT_SIMD_* and
SLJIT_SIMD_MEM_* options
vreg is the source or destination vector register
of the operation
srcdst must be a memory operand or a vector register

Note:
The alignment and element size must be
less or equal than vector register size.

Flags: - (does not modify flags)

</details>

<details>
<summary>C implementation — source variants (8)</summary>

- [sljitLir.c:3782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3782)
- [sljitNativeARM_32.c:4124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4124)
- [sljitNativeARM_64.c:2987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2987)
- [sljitNativeARM_T2_32.c:3801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-3801)
- [sljitNativeLOONGARCH_64.c:3365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3365)
- [sljitNativeRISCV_common.c:4309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4309)
- [sljitNativeS390X.c:4144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4144)
- [sljitNativeX86_common.c:3902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3902)

</details>

Source: [sljitLir.h:2183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2183) · [LMX adapter: code.lm2:1396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1396) · [sljitLir.h:2201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2201) · [LMX adapter: code.lm2:1396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1396)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2201 (sljit: sljit_emit_simd_mov)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2201) · [LMX adapter: code.lm2:1396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1396)


<a id="method-capi_44249766b2c6bf1a"></a>
## `sljit_emit_simd_op2`

Perform simd operations using vector registers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `type` | `sljit_s32` | SIMD operation flags selecting vector width, element width and operation-specific modes. † |
| `dst_vreg` | `sljit_s32` | Vector destination register receiving the SIMD result. † |
| `src1_vreg` | `sljit_s32` | First vector source register for the SIMD operation. † |
| `src2` | `sljit_s32` | Second source operand encoding a register, immediate value or memory location. † |
| `src2w` | `sljit_sw` | Immediate value or addressing extension associated with the second source operand. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_op2 ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 dst_vreg , sljit_s32 src1_vreg , sljit_s32 src2 , sljit_sw src2w )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_simd_op2`](../code.lm2#L1256):**

```lm2
code\jit\sljit\sljit_emit_simd_op2(input_compiler input_type input_dst_vreg input_src1_vreg input_src2 input_src2w)
```

<details>
<summary>Details from the library documentation</summary>

If the operation is not supported, it returns with
SLJIT_ERR_UNSUPPORTED. If SLJIT_SIMD_TEST is passed,
it does not emit any instructions.

type must be a combination of SLJIT_SIMD_*, SLJIT_SIMD_MEM_*
and SLJIT_SIMD_OP2_* options except SLJIT_SIMD_LOAD
and SLJIT_SIMD_STORE
dst_vreg is the destination register of the operation
src1_vreg is the first source register of the operation
src2 is the second source operand of the operation

Flags: - (does not modify flags)

</details>

<details>
<summary>C implementation — source variants (8)</summary>

- [sljitLir.c:3873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3873)
- [sljitNativeARM_32.c:4685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4685)
- [sljitNativeARM_64.c:3463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3463)
- [sljitNativeARM_T2_32.c:4362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-4362)
- [sljitNativeLOONGARCH_64.c:3759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3759)
- [sljitNativeRISCV_common.c:4666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4666)
- [sljitNativeS390X.c:4547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4547)
- [sljitNativeX86_common.c:4974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-4974)

</details>

Source: [sljitLir.h:2346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2346) · [LMX adapter: code.lm2:1243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1243) · [sljitLir.h:2361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2361) · [LMX adapter: code.lm2:1243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1243)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2361 (sljit: sljit_emit_simd_op2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2361) · [LMX adapter: code.lm2:1243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1243)


<a id="method-capi_62fad6277fa678c6"></a>
## `sljit_emit_simd_replicate`

Replicates a scalar value to all lanes of a vector register.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `type` | `sljit_s32` | SIMD operation flags selecting vector width, element width and operation-specific modes. † |
| `vreg` | `sljit_s32` | Vector destination register receiving widened or replicated elements. † |
| `src` | `sljit_s32` | Source operand encoding a register, immediate value or memory location. † |
| `srcw` | `sljit_sw` | Immediate value, memory displacement or index shift associated with src. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_replicate ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 vreg , sljit_s32 src , sljit_sw srcw )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_simd_replicate`](../code.lm2#L1392):**

```lm2
code\jit\sljit\sljit_emit_simd_replicate(input_compiler input_type input_vreg input_src input_srcw)
```

<details>
<summary>Details from the library documentation</summary>

If the operation is not supported, it returns with
SLJIT_ERR_UNSUPPORTED. If SLJIT_SIMD_TEST is passed,
it does not emit any instructions.

type must be a combination of SLJIT_SIMD_* options
except SLJIT_SIMD_STORE.
vreg is the destination vector register of the operation
src is the value which is replicated

Note:
The src == SLJIT_IMM and srcw == 0 can be used to
clear a register even when SLJIT_SIMD_FLOAT is set.

Flags: - (does not modify flags)

</details>

<details>
<summary>C implementation — source variants (8)</summary>

- [sljitLir.c:3797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3797)
- [sljitNativeARM_32.c:4277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4277)
- [sljitNativeARM_64.c:3135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3135)
- [sljitNativeARM_T2_32.c:3954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-3954)
- [sljitNativeLOONGARCH_64.c:3413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3413)
- [sljitNativeRISCV_common.c:4378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4378)
- [sljitNativeS390X.c:4188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4188)
- [sljitNativeX86_common.c:3961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3961)

</details>

Source: [sljitLir.h:2205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2205) · [LMX adapter: code.lm2:1369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1369) · [sljitLir.h:2223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2223) · [LMX adapter: code.lm2:1369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1369)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2223 (sljit: sljit_emit_simd_replicate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2223) · [LMX adapter: code.lm2:1369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1369)


<a id="method-capi_df1a6fd74c14c05f"></a>
## `sljit_emit_simd_sign`

Extract the highest bit (usually the sign bit) from each elements of a vector.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `type` | `sljit_s32` | SIMD operation flags selecting vector width, element width and operation-specific modes. † |
| `vreg` | `sljit_s32` | Source vector whose element sign bits are collected. † |
| `dst` | `sljit_s32` | Destination operand encoding a register or memory location. † |
| `dstw` | `sljit_sw` | Address displacement or index shift associated with a memory destination. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_simd_sign ( struct sljit_compiler * compiler , sljit_s32 type , sljit_s32 vreg , sljit_s32 dst , sljit_sw dstw )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_simd_sign`](../code.lm2#L1365):**

```lm2
code\jit\sljit\sljit_emit_simd_sign(input_compiler input_type input_vreg input_dst input_dstw)
```

<details>
<summary>Details from the library documentation</summary>

If the operation is not supported, it returns with
SLJIT_ERR_UNSUPPORTED. If SLJIT_SIMD_TEST is passed,
it does not emit any instructions.

type must be a combination of SLJIT_SIMD_* and SLJIT_32
options except SLJIT_SIMD_LOAD
vreg is the source vector register of the operation
dst is the destination operand

Flags: - (does not modify flags)

</details>

<details>
<summary>C implementation — source variants (8)</summary>

- [sljitLir.c:3858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3858)
- [sljitNativeARM_32.c:4608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4608)
- [sljitNativeARM_64.c:3386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3386)
- [sljitNativeARM_T2_32.c:4285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-4285)
- [sljitNativeLOONGARCH_64.c:3712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3712)
- [sljitNativeRISCV_common.c:4635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4635)
- [sljitNativeS390X.c:4493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4493)
- [sljitNativeX86_common.c:4860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-4860)

</details>

Source: [sljitLir.h:2317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2317) · [LMX adapter: code.lm2:1353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1353) · [sljitLir.h:2331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2331) · [LMX adapter: code.lm2:1353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1353)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2331 (sljit: sljit_emit_simd_sign)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2331) · [LMX adapter: code.lm2:1353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1353)


<a id="method-capi_9501204662de9933"></a>
## `sljit_free_code`

Free executable code.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `code` | `@` | Generated executable code allocation to release. † |
| `exec_allocator_data` | `@` | Custom context forwarded to the executable-memory allocator. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_free_code ( void * code , void * exec_allocator_data )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_free_code`](../code.lm2#L1951):**

```lm2
code\jit\sljit\sljit_free_code(input_code input_exec_allocator_data)
```

**C implementation:** [sljitLir.c:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-624)

Source: [sljitLir.h:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-733) · [LMX adapter: code.lm2:1944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1944) · [sljitLir.h:735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-735) · [LMX adapter: code.lm2:1944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1944)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:735 (sljit: sljit_free_code)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-735) · [LMX adapter: code.lm2:1944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1944)


<a id="method-capi_7dfaf473734e3b73"></a>
## `sljit_free_compiler`

Frees everything except the compiled machine code.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_free_compiler ( struct sljit_compiler * compiler )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_free_compiler`](../code.lm2#L1975):**

```lm2
code\jit\sljit\sljit_free_compiler(input_compiler)
```

**C implementation:** [sljitLir.c:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-591)

Source: [sljitLir.h:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-672) · [LMX adapter: code.lm2:1969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1969) · [sljitLir.h:673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-673) · [LMX adapter: code.lm2:1969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1969)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:673 (sljit: sljit_free_compiler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-673) · [LMX adapter: code.lm2:1969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1969)


<a id="method-capi_4f0fb179182bcbb8"></a>
## `sljit_free_stack`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stack` | `@struct_sljit_stack` | Growable stack descriptor containing the current and reserved address ranges. † |
| `allocator_data` | `@` | Custom context forwarded to the configured compiler or stack memory allocator. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_void_SLJIT_FUNC`.

```c
SLJIT_API_FUNC_ATTRIBUTE void SLJIT_FUNC sljit_free_stack ( struct sljit_stack * stack , void * allocator_data )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void SLJIT_FUNC`.

**Call shape [`sljit_free_stack`](../code.lm2#L1811):**

```lm2
code\jit\sljit\sljit_free_stack(input_stack input_allocator_data)
```

**C implementation — source variants:** [sljitUtils.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=en#line-220) · [sljitUtils.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=en#line-245) · [sljitUtils.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=en#line-255)

Source: [sljitLir.h:2717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2717) · [LMX adapter: code.lm2:1804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1804)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2717 (sljit: sljit_free_stack)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2717) · [LMX adapter: code.lm2:1804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1804)


<a id="method-capi_56bef411404977c5"></a>
## `sljit_free_unused_memory_exec`

Free unused executable memory. The allocator keeps some free memory around to reduce the number of OS executable memory allocations. This improves performance since these calls are costly. However it is sometimes desired to free all unused memory regions, e.g. before the application terminates.

### Arguments

No arguments.

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_free_unused_memory_exec ( void )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_free_unused_memory_exec`](../code.lm2#L1917):**

```lm2
code\jit\sljit\sljit_free_unused_memory_exec()
```

**C implementation — source variants:** [sljitExecAllocatorCore.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2Fallocator_src%2FsljitExecAllocatorCore.c&lang=en#line-297) · [sljitWXExecAllocatorPosix.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2Fallocator_src%2FsljitWXExecAllocatorPosix.c&lang=en#line-141) · [sljitWXExecAllocatorWindows.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2Fallocator_src%2FsljitWXExecAllocatorWindows.c&lang=en#line-99)

Source: [sljitLir.h:2776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2776) · [LMX adapter: code.lm2:1909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1909) · [sljitLir.h:2781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2781) · [LMX adapter: code.lm2:1909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1909)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2781 (sljit: sljit_free_unused_memory_exec)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2781) · [LMX adapter: code.lm2:1909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1909)


<a id="method-capi_19caaac27d8c7c51"></a>
## `sljit_generate_code`

Create executable code from the instruction stream. This is the final step of the code generation, and no more instructions can be emitted after this call.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `options` | `sljit_s32` | Code-generation flags controlling executable allocation and supported generation options. † |
| `exec_allocator_data` | `@` | Custom context forwarded to the executable-memory allocator. † |

**LMX result type:** `@SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void * sljit_generate_code ( struct sljit_compiler * compiler , sljit_s32 options , void * exec_allocator_data )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void *`.

**Call shape [`sljit_generate_code`](../code.lm2#L997):**

```lm2
code\jit\sljit\sljit_generate_code(input_compiler input_options input_exec_allocator_data)
```

<details>
<summary>Details from the library documentation</summary>

options is the combination of SLJIT_GENERATE_CODE_* bits
exec_allocator_data is passed to SLJIT_MALLOC_EXEC and
SLJIT_MALLOC_FREE functions

</details>

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-440)
- [sljitNativeARM_32.c:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-865)
- [sljitNativeARM_64.c:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-519)
- [sljitNativeARM_T2_32.c:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-611)
- [sljitNativeLOONGARCH_64.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-687)
- [sljitNativeMIPS_common.c:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-733)
- [sljitNativePPC_common.c:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-609)
- [sljitNativeRISCV_common.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-911)
- [sljitNativeS390X.c:1406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-1406)
- [sljitNativeX86_common.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-919)

</details>

Source: [sljitLir.h:724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-724) · [LMX adapter: code.lm2:986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-986) · [sljitLir.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-731) · [LMX adapter: code.lm2:986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-986)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:731 (sljit: sljit_generate_code)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-731) · [LMX adapter: code.lm2:986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-986)


<a id="method-capi_b9a63a4225f0c477"></a>
## `sljit_get_compiler_error`

Returns the current error code. If an error occurres, future calls which uses the same compiler argument returns early with the same error code. Thus there is no need for checking the error after every call, it is enough to do it after the code is compiled. Removing these checks increases the performance of the compiling process.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |

**LMX result type:** `sljit_s32`.

```c
static SLJIT_INLINE sljit_s32 sljit_get_compiler_error ( struct sljit_compiler * compiler )
```

**Native result:** `SLJIT_INLINE sljit_s32`.

**Call shape [`sljit_get_compiler_error`](../code.lm2#L2050):**

```lm2
code\jit\sljit\sljit_get_compiler_error(input_compiler)
```

**Implementation in header:** [sljitLir.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-680) · [LMX adapter: code.lm2:2042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2042)

Source: [sljitLir.h:675](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-675) · [LMX adapter: code.lm2:2042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2042) · [sljitLir.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-680) · [LMX adapter: code.lm2:2042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2042)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:680 (sljit: sljit_get_compiler_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-680) · [LMX adapter: code.lm2:2042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2042)


<a id="method-capi_15d73ba7aaf58862"></a>
## `sljit_get_const_addr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `const_` | `@struct_sljit_const` | Emitted patchable-constant descriptor whose code address or next list entry is requested. † |

**LMX result type:** `sljit_uw`.

```c
static SLJIT_INLINE sljit_uw sljit_get_const_addr ( struct sljit_const * const_ )
```

**Native result:** `SLJIT_INLINE sljit_uw`.

**Call shape [`sljit_get_const_addr`](../code.lm2#L2095):**

```lm2
code\jit\sljit\sljit_get_const_addr(input_const_)
```

**Implementation in header:** [sljitLir.h:2488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2488) · [LMX adapter: code.lm2:2089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2089)

Source: [sljitLir.h:2488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2488) · [LMX adapter: code.lm2:2089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2089)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2488 (sljit: sljit_get_const_addr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2488) · [LMX adapter: code.lm2:2089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2089)


<a id="method-capi_37f7766a0f632dd7"></a>
## `sljit_get_executable_offset`

When the protected executable allocator is used the JIT code is mapped twice. The first mapping has read/write and the second mapping has read/exec permissions. This function returns with the relative offset of the executable mapping using the writable mapping as the base after the machine code is successfully generated. The returned value is always 0 for the normal executable allocator, since it uses only one mapping with read/write/exec permissions. Dynamic code modifications requires this value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |

**LMX result type:** `sljit_sw`.

```c
static SLJIT_INLINE sljit_sw sljit_get_executable_offset ( struct sljit_compiler * compiler )
```

**Native result:** `SLJIT_INLINE sljit_sw`.

**Call shape [`sljit_get_executable_offset`](../code.lm2#L2063):**

```lm2
code\jit\sljit\sljit_get_executable_offset(input_compiler)
```

<details>
<summary>Details from the library documentation</summary>

Before a successful code generation, this function returns with 0.

</details>

**Implementation in header:** [sljitLir.h:746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-746) · [LMX adapter: code.lm2:2054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2054)

Source: [sljitLir.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-737) · [LMX adapter: code.lm2:2054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2054) · [sljitLir.h:746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-746) · [LMX adapter: code.lm2:2054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2054)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:746 (sljit: sljit_get_executable_offset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-746) · [LMX adapter: code.lm2:2054](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2054)


<a id="method-capi_46300508dc8ab139"></a>
## `sljit_get_first_const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |

**LMX result type:** `@struct_sljit_const`.

```c
static SLJIT_INLINE struct sljit_const * sljit_get_first_const ( struct sljit_compiler * compiler )
```

**Native result:** `SLJIT_INLINE struct sljit_const *`.

**Call shape [`sljit_get_first_const`](../code.lm2#L2017):**

```lm2
code\jit\sljit\sljit_get_first_const(input_compiler)
```

**Implementation in header:** [sljitLir.h:2579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2579) · [LMX adapter: code.lm2:2012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2012)

Source: [sljitLir.h:2579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2579) · [LMX adapter: code.lm2:2012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2012)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2579 (sljit: sljit_get_first_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2579) · [LMX adapter: code.lm2:2012](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2012)


<a id="method-capi_5a839b5f4ebd55b6"></a>
## `sljit_get_first_jump`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |

**LMX result type:** `@struct_sljit_jump`.

```c
static SLJIT_INLINE struct sljit_jump * sljit_get_first_jump ( struct sljit_compiler * compiler )
```

**Native result:** `SLJIT_INLINE struct sljit_jump *`.

**Call shape [`sljit_get_first_jump`](../code.lm2#L2026):**

```lm2
code\jit\sljit\sljit_get_first_jump(input_compiler)
```

**Implementation in header:** [sljitLir.h:2578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2578) · [LMX adapter: code.lm2:2021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2021)

Source: [sljitLir.h:2578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2578) · [LMX adapter: code.lm2:2021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2021)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2578 (sljit: sljit_get_first_jump)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2578) · [LMX adapter: code.lm2:2021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2021)


<a id="method-capi_d095412b00b097f6"></a>
## `sljit_get_first_label`

Label/jump/const enumeration functions. The items in each group are enumerated in creation order. Serialization / deserialization preserves this order for each group. For example the fifth label after deserialization refers to the same machine code location as the fifth label before the serialization.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |

**LMX result type:** `@struct_sljit_label`.

```c
static SLJIT_INLINE struct sljit_label * sljit_get_first_label ( struct sljit_compiler * compiler )
```

**Native result:** `SLJIT_INLINE struct sljit_label *`.

**Call shape [`sljit_get_first_label`](../code.lm2#L2038):**

```lm2
code\jit\sljit\sljit_get_first_label(input_compiler)
```

**Implementation in header:** [sljitLir.h:2577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2577) · [LMX adapter: code.lm2:2030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2030)

Source: [sljitLir.h:2572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2572) · [LMX adapter: code.lm2:2030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2030) · [sljitLir.h:2577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2577) · [LMX adapter: code.lm2:2030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2030)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2577 (sljit: sljit_get_first_label)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2577) · [LMX adapter: code.lm2:2030](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2030)


<a id="method-capi_406080f344b99a1e"></a>
## `sljit_get_generated_code_size`

The executable memory consumption of the generated code can be retrieved by this function. The returned value can be used for statistical purposes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |

**LMX result type:** `sljit_uw`.

```c
static SLJIT_INLINE sljit_uw sljit_get_generated_code_size ( struct sljit_compiler * compiler )
```

**Native result:** `SLJIT_INLINE sljit_uw`.

**Call shape [`sljit_get_generated_code_size`](../code.lm2#L2074):**

```lm2
code\jit\sljit\sljit_get_generated_code_size(input_compiler)
```

<a id="worked-capi_406080f344b99a1e"></a>
**LMX example · `sljit_get_generated_code_size`**

Collect the inputs of `sljit_get_generated_code_size` in one method description.

```lm2
ReadSljitGetGeneratedCodeSize:
    @code\jit\sljit\struct_sljit_compiler: compiler
    return: code\jit\sljit\sljit_uw
    run:
        return: code\jit\sljit\sljit_get_generated_code_size(compiler)
```

Calling `run` yields a `sljit_uw` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

Before a successful code generation, this function returns with 0.

</details>

**Implementation in header:** [sljitLir.h:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-752) · [LMX adapter: code.lm2:2067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2067)

Source: [sljitLir.h:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-748) · [LMX adapter: code.lm2:2067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2067) · [sljitLir.h:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-752) · [LMX adapter: code.lm2:2067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2067)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:752 (sljit: sljit_get_generated_code_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-752) · [LMX adapter: code.lm2:2067](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2067)


<a id="method-capi_aee8914cb283a0d3"></a>
## `sljit_get_jump_addr`

Returns the address of jump and const instructions after sljit_generate_code is called, and before the compiler is freed by sljit_free_compiler. It is recommended to save these addresses elsewhere before sljit_free_compiler is called.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Generated jump or call whose target can be assigned. † |

**LMX result type:** `sljit_uw`.

```c
static SLJIT_INLINE sljit_uw sljit_get_jump_addr ( struct sljit_jump * jump )
```

**Native result:** `SLJIT_INLINE sljit_uw`.

**Call shape [`sljit_get_jump_addr`](../code.lm2#L2148):**

```lm2
code\jit\sljit\sljit_get_jump_addr(input_jump)
```

**Implementation in header:** [sljitLir.h:2487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2487) · [LMX adapter: code.lm2:2140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2140)

Source: [sljitLir.h:2483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2483) · [LMX adapter: code.lm2:2140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2140) · [sljitLir.h:2487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2487) · [LMX adapter: code.lm2:2140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2140)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2487 (sljit: sljit_get_jump_addr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2487) · [LMX adapter: code.lm2:2140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2140)


<a id="method-capi_0f1a0192338594a0"></a>
## `sljit_get_label_abs_addr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `label` | `@struct_sljit_label` | Label marking a position in the generated instruction stream. † |

**LMX result type:** `sljit_uw`.

```c
static SLJIT_INLINE sljit_uw sljit_get_label_abs_addr ( struct sljit_label * label )
```

**Native result:** `SLJIT_INLINE sljit_uw`.

**Call shape [`sljit_get_label_abs_addr`](../code.lm2#L2184):**

```lm2
code\jit\sljit\sljit_get_label_abs_addr(input_label)
```

**Implementation in header — source variants:** [sljitLir.h:2478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2478) · [LMX adapter: code.lm2:2179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2179) · [sljitLir.h:2480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2480) · [LMX adapter: code.lm2:2179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2179)

Source: [sljitLir.h:2478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2478) · [LMX adapter: code.lm2:2179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2179)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2478 (sljit: sljit_get_label_abs_addr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2478) · [LMX adapter: code.lm2:2179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2179)


<a id="method-capi_1d168eeab7ab7dd9"></a>
## `sljit_get_label_addr`

Returns the address of a label after sljit_generate_code is called, and before the compiler is freed by sljit_free_compiler. It is recommended to save these addresses elsewhere before sljit_free_compiler is called.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `label` | `@struct_sljit_label` | Label marking a position in the generated instruction stream. † |

**LMX result type:** `sljit_uw`.

```c
static SLJIT_INLINE sljit_uw sljit_get_label_addr ( struct sljit_label * label )
```

**Native result:** `SLJIT_INLINE sljit_uw`.

**Call shape [`sljit_get_label_addr`](../code.lm2#L2191):**

```lm2
code\jit\sljit\sljit_get_label_addr(input_label)
```

<details>
<summary>Details from the library documentation</summary>

The address returned by sljit_get_label_addr is suitable for a jump/call
target, and the address returned by sljit_get_label_abs_addr is suitable
for reading memory.

</details>

**Implementation in header:** [sljitLir.h:2476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2476) · [LMX adapter: code.lm2:2179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2179)

Source: [sljitLir.h:2468](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2468) · [LMX adapter: code.lm2:2179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2179) · [sljitLir.h:2476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2476) · [LMX adapter: code.lm2:2179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2179)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2476 (sljit: sljit_get_label_addr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2476) · [LMX adapter: code.lm2:2179](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2179)


<a id="method-capi_3e1db3cf0361fb88"></a>
## `sljit_get_label_index`

A number starting from 0 is assigned to each label, which represents its creation index. The first label created by the compiler has index 0, the second one has index 1, the third one has index 2, and so on. The returned value is unspecified after sljit_generate_code() is called.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `label` | `@struct_sljit_label` | Label marking a position in the generated instruction stream. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_uw`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_uw sljit_get_label_index ( struct sljit_label * label )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_uw`.

**Call shape [`sljit_get_label_index`](../code.lm2#L2175):**

```lm2
code\jit\sljit\sljit_get_label_index(input_label)
```

<details>
<summary>Details from the library documentation</summary>

It is recommended to use this function to get the creation index
of a label, since sljit_emit_label() may return with the last label,
if no code is generated since the last sljit_emit_label() call.

</details>

**C implementation:** [sljitSerialize.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=en#line-30)

Source: [sljitLir.h:2585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2585) · [LMX adapter: code.lm2:2167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2167) · [sljitLir.h:2594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2594) · [LMX adapter: code.lm2:2167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2167)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2594 (sljit: sljit_get_label_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2594) · [LMX adapter: code.lm2:2167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2167)


<a id="method-capi_a59a49327611f990"></a>
## `sljit_get_local_base`

Copies the base address of SLJIT_SP + offset to dst. The offset can represent the starting address of a value in the local data (stack). The offset is not limited by the local data limits, it can be any value. For example if an array of bytes are stored on the stack from offset 0x40, and R0 contains the offset of an array item plus 0x120, this item can be changed by two SLJIT instructions:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `dst` | `sljit_s32` | Destination operand encoding a register or memory location. † |
| `dstw` | `sljit_sw` | Address displacement or index shift associated with a memory destination. † |
| `offset` | `sljit_sw` | Byte offset relative to the generated function's local-stack base. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_get_local_base ( struct sljit_compiler * compiler , sljit_s32 dst , sljit_sw dstw , sljit_sw offset )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_get_local_base`](../code.lm2#L1773):**

```lm2
code\jit\sljit\sljit_get_local_base(input_compiler input_dst input_dstw input_offset)
```

<details>
<summary>Details from the library documentation</summary>

sljit_get_local_base(compiler, SLJIT_R1, 0, 0x40 - 0x120);
sljit_emit_op1(compiler, SLJIT_MOV_U8, SLJIT_MEM2(SLJIT_R1, SLJIT_R0), 0, SLJIT_IMM, 0x5);

Flags: - (may destroy flags)

</details>

**C implementation — source variants:** [sljitLir.c:3893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3893) · [sljitNativeARM_64.c:3669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3669) · [sljitNativeX86_common.c:5225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-5225)

Source: [sljitLir.h:2427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2427) · [LMX adapter: code.lm2:1760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1760) · [sljitLir.h:2438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2438) · [LMX adapter: code.lm2:1760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1760)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2438 (sljit: sljit_get_local_base)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2438) · [LMX adapter: code.lm2:1760](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1760)


<a id="method-capi_15e35a565499d4c7"></a>
## `sljit_get_next_const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `const_` | `@struct_sljit_const` | Emitted patchable-constant descriptor whose code address or next list entry is requested. † |

**LMX result type:** `@struct_sljit_const`.

```c
static SLJIT_INLINE struct sljit_const * sljit_get_next_const ( struct sljit_const * const_ )
```

**Native result:** `SLJIT_INLINE struct sljit_const *`.

**Call shape [`sljit_get_next_const`](../code.lm2#L2085):**

```lm2
code\jit\sljit\sljit_get_next_const(input_const_)
```

**Implementation in header:** [sljitLir.h:2583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2583) · [LMX adapter: code.lm2:2079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2079)

Source: [sljitLir.h:2583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2583) · [LMX adapter: code.lm2:2079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2079)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2583 (sljit: sljit_get_next_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2583) · [LMX adapter: code.lm2:2079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2079)


<a id="method-capi_2f7cc0cfca1c0862"></a>
## `sljit_get_next_jump`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Generated jump or call whose target can be assigned. † |

**LMX result type:** `@struct_sljit_jump`.

```c
static SLJIT_INLINE struct sljit_jump * sljit_get_next_jump ( struct sljit_jump * jump )
```

**Native result:** `SLJIT_INLINE struct sljit_jump *`.

**Call shape [`sljit_get_next_jump`](../code.lm2#L2105):**

```lm2
code\jit\sljit\sljit_get_next_jump(input_jump)
```

**Implementation in header:** [sljitLir.h:2582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2582) · [LMX adapter: code.lm2:2100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2100)

Source: [sljitLir.h:2582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2582) · [LMX adapter: code.lm2:2100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2100)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2582 (sljit: sljit_get_next_jump)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2582) · [LMX adapter: code.lm2:2100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2100)


<a id="method-capi_0f5e97140ac38178"></a>
## `sljit_get_next_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `label` | `@struct_sljit_label` | Label marking a position in the generated instruction stream. † |

**LMX result type:** `@struct_sljit_label`.

```c
static SLJIT_INLINE struct sljit_label * sljit_get_next_label ( struct sljit_label * label )
```

**Native result:** `SLJIT_INLINE struct sljit_label *`.

**Call shape [`sljit_get_next_label`](../code.lm2#L2163):**

```lm2
code\jit\sljit\sljit_get_next_label(input_label)
```

**Implementation in header:** [sljitLir.h:2581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2581) · [LMX adapter: code.lm2:2158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2158)

Source: [sljitLir.h:2581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2581) · [LMX adapter: code.lm2:2158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2158)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2581 (sljit: sljit_get_next_label)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2581) · [LMX adapter: code.lm2:2158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2158)


<a id="method-capi_33ffb3378d7e33f7"></a>
## `sljit_get_platform_name`

Get the human readable name of the platform. Can be useful on platforms like ARM, where ARM and Thumb2 functions can be mixed, and it is useful to know the type of the code generator.

### Arguments

No arguments.

**LMX result type:** `@SLJIT_API_FUNC_ATTRIBUTE_const_char`.

```c
SLJIT_API_FUNC_ATTRIBUTE const char * sljit_get_platform_name ( void )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE const char *`.

**Call shape [`sljit_get_platform_name`](../code.lm2#L1927):**

```lm2
code\jit\sljit\sljit_get_platform_name()
```

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-33)
- [sljitNativeARM_32.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-33)
- [sljitNativeARM_64.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-33)
- [sljitNativeARM_T2_32.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-27)
- [sljitNativeLOONGARCH_64.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-27)
- [sljitNativeMIPS_common.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-38)
- [sljitNativePPC_common.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-27)
- [sljitNativeRISCV_common.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-157)
- [sljitNativeS390X.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-36)
- [sljitNativeX86_common.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-27)

</details>

Source: [sljitLir.h:2668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2668) · [LMX adapter: code.lm2:1920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1920) · [sljitLir.h:2671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2671) · [LMX adapter: code.lm2:1920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1920)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2671 (sljit: sljit_get_platform_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2671) · [LMX adapter: code.lm2:1920](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1920)


<a id="method-capi_c1043f8d4f46cc27"></a>
## `sljit_get_register_index`

The following function is a helper function for sljit_emit_op_custom. It returns with the real machine register index ( >=0 ) of any registers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `sljit_s32` | Register class: general-purpose, floating-point or a supported SIMD width. † |
| `reg` | `sljit_s32` | Abstract SLJIT register identifier to translate to a native register number. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_get_register_index ( sljit_s32 type , sljit_s32 reg )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_get_register_index`](../code.lm2#L2249):**

```lm2
code\jit\sljit\sljit_get_register_index(input_type input_reg)
```

<details>
<summary>Details from the library documentation</summary>

When type is SLJIT_GP_REGISTER:
reg must be an SLJIT_R(i), SLJIT_S(i), or SLJIT_SP register

When type is SLJIT_FLOAT_REGISTER:
reg must be an SLJIT_FR(i) or SLJIT_FS(i) register

When type is SLJIT_SIMD_REG_64 / 128 / 256 / 512 :
reg must be an SLJIT_FR(i) or SLJIT_FS(i) register

Note: it returns with -1 for unknown registers, such as virtual
registers on x86-32 or unsupported simd registers.

</details>

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:2327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2327)
- [sljitNativeARM_32.c:2758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2758)
- [sljitNativeARM_64.c:2018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2018)
- [sljitNativeARM_T2_32.c:2324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2324)
- [sljitNativeLOONGARCH_64.c:2299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2299)
- [sljitNativeMIPS_common.c:2969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-2969)
- [sljitNativePPC_common.c:2256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2256)
- [sljitNativeRISCV_common.c:3028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3028)
- [sljitNativeS390X.c:3286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3286)
- [sljitNativeX86_common.c:3196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3196)

</details>

Source: [sljitLir.h:2512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2512) · [LMX adapter: code.lm2:2241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2241) · [sljitLir.h:2527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2527) · [LMX adapter: code.lm2:2241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2241)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2527 (sljit: sljit_get_register_index)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2527) · [LMX adapter: code.lm2:2241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2241)


<a id="method-capi_fa5718aae5b7d38b"></a>
## `sljit_has_cpu_feature`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `feature_type` | `sljit_s32` | CPU capability identifier whose availability is queried. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_has_cpu_feature ( sljit_s32 feature_type )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_has_cpu_feature`](../code.lm2#L2237):**

```lm2
code\jit\sljit\sljit_has_cpu_feature(input_feature_type)
```

<a id="worked-capi_fa5718aae5b7d38b"></a>
**LMX example · `sljit_has_cpu_feature`**

Collect the inputs of `sljit_has_cpu_feature` in one method description.

```lm2
ReadSljitHasCpuFeature:
    code\jit\sljit\sljit_s32: feature_type
    return: code\jit\sljit\SLJIT_API_FUNC_ATTRIBUTE_sljit_s32
    run:
        return: code\jit\sljit\sljit_has_cpu_feature(feature_type)
```

Calling `run` yields a `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32` value that another method of the same input type can receive.

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-574)
- [sljitNativeARM_32.c:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-1164)
- [sljitNativeARM_64.c:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-638)
- [sljitNativeARM_T2_32.c:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-733)
- [sljitNativeLOONGARCH_64.c:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-826)
- [sljitNativeMIPS_common.c:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-880)
- [sljitNativePPC_common.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-772)
- [sljitNativeRISCV_common.c:1079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-1079)
- [sljitNativeS390X.c:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-1650)
- [sljitNativeX86_common.c:1032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-1032)

</details>

Source: [sljitLir.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-816) · [LMX adapter: code.lm2:2232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2232)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:816 (sljit: sljit_has_cpu_feature)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-816) · [LMX adapter: code.lm2:2232](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2232)


<a id="method-capi_20f5537baa7c3a08"></a>
## `sljit_jump_get_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Generated jump or call whose target can be assigned. † |

**LMX result type:** `@struct_sljit_label`.

```c
static SLJIT_INLINE struct sljit_label * sljit_jump_get_label ( struct sljit_jump * jump )
```

**Native result:** `SLJIT_INLINE struct sljit_label *`.

**Call shape [`sljit_jump_get_label`](../code.lm2#L2136):**

```lm2
code\jit\sljit\sljit_jump_get_label(input_jump)
```

**Implementation in header:** [sljitLir.h:2601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2601) · [LMX adapter: code.lm2:2131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2131)

Source: [sljitLir.h:2601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2601) · [LMX adapter: code.lm2:2131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2131)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2601 (sljit: sljit_jump_get_label)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2601) · [LMX adapter: code.lm2:2131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2131)


<a id="method-capi_b4def31a1a0d27b6"></a>
## `sljit_jump_get_target`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Generated jump or call whose target can be assigned. † |

**LMX result type:** `sljit_uw`.

```c
static SLJIT_INLINE sljit_uw sljit_jump_get_target ( struct sljit_jump * jump )
```

**Native result:** `SLJIT_INLINE sljit_uw`.

**Call shape [`sljit_jump_get_target`](../code.lm2#L2153):**

```lm2
code\jit\sljit\sljit_jump_get_target(input_jump)
```

**Implementation in header:** [sljitLir.h:2603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2603) · [LMX adapter: code.lm2:2140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2140)

Source: [sljitLir.h:2603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2603) · [LMX adapter: code.lm2:2140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2140)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2603 (sljit: sljit_jump_get_target)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2603) · [LMX adapter: code.lm2:2140](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2140)


<a id="method-capi_2fd3eb74e4e623bc"></a>
## `sljit_jump_has_label`

The sljit_jump_has_label() and sljit_jump_has_target() functions returns non-zero value if a label or target is set for the jump respectively. Both may return with a zero value. The other two functions return the value assigned to the jump.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Generated jump or call whose target can be assigned. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_jump_has_label ( struct sljit_jump * jump )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_jump_has_label`](../code.lm2#L2117):**

```lm2
code\jit\sljit\sljit_jump_has_label(input_jump)
```

**C implementation:** [sljitSerialize.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=en#line-35)

Source: [sljitLir.h:2596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2596) · [LMX adapter: code.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2109) · [sljitLir.h:2600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2600) · [LMX adapter: code.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2109)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2600 (sljit: sljit_jump_has_label)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2600) · [LMX adapter: code.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2109)


<a id="method-capi_32cc30e5e6f91921"></a>
## `sljit_jump_has_target`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Generated jump or call whose target can be assigned. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_jump_has_target ( struct sljit_jump * jump )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_jump_has_target`](../code.lm2#L2122):**

```lm2
code\jit\sljit\sljit_jump_has_target(input_jump)
```

**C implementation:** [sljitSerialize.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=en#line-40)

Source: [sljitLir.h:2602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2602) · [LMX adapter: code.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2109)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2602 (sljit: sljit_jump_has_target)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2602) · [LMX adapter: code.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2109)


<a id="method-capi_2d956b71920baa4d"></a>
## `sljit_jump_is_mov_addr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Generated jump or call whose target can be assigned. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_jump_is_mov_addr ( struct sljit_jump * jump )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_jump_is_mov_addr`](../code.lm2#L2127):**

```lm2
code\jit\sljit\sljit_jump_is_mov_addr(input_jump)
```

<a id="worked-capi_2d956b71920baa4d"></a>
**LMX example · `sljit_jump_is_mov_addr`**

Collect the inputs of `sljit_jump_is_mov_addr` in one method description.

```lm2
ReadSljitJumpIsMovAddr:
    @code\jit\sljit\struct_sljit_jump: jump
    return: code\jit\sljit\SLJIT_API_FUNC_ATTRIBUTE_sljit_s32
    run:
        return: code\jit\sljit\sljit_jump_is_mov_addr(jump)
```

Calling `run` yields a `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32` value that another method of the same input type can receive.

**C implementation:** [sljitSerialize.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=en#line-45)

Source: [sljitLir.h:2604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2604) · [LMX adapter: code.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2109)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2604 (sljit: sljit_jump_is_mov_addr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2604) · [LMX adapter: code.lm2:2109](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-2109)


<a id="method-capi_a79ca1cd787517cf"></a>
## `sljit_read_only_buffer_end_writing`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `addr` | `sljit_uw` | Address of the generated read-only data region whose write access is changed. † |
| `size` | `sljit_uw` | Length in bytes of the data region whose write access is changed. † |
| `executable_offset` | `sljit_sw` | Address difference between the writable and executable mappings of generated code. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_read_only_buffer_end_writing ( sljit_uw addr , sljit_uw size , sljit_sw executable_offset )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_read_only_buffer_end_writing`](../code.lm2#L1890):**

```lm2
code\jit\sljit\sljit_read_only_buffer_end_writing(input_addr input_size input_executable_offset)
```

**C implementation:** [sljitLir.c:3918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3918)

Source: [sljitLir.h:2499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2499) · [LMX adapter: code.lm2:1881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1881)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2499 (sljit: sljit_read_only_buffer_end_writing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2499) · [LMX adapter: code.lm2:1881](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1881)


<a id="method-capi_ce2eda03dea317c4"></a>
## `sljit_read_only_buffer_start_writing`

Only a single buffer is writable at a time, so sljit_read_only_buffer_end_writing() must be called before sljit_read_only_buffer_start_writing() is called again.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `addr` | `sljit_uw` | Address of the generated read-only data region whose write access is changed. † |
| `size` | `sljit_uw` | Length in bytes of the data region whose write access is changed. † |
| `executable_offset` | `sljit_sw` | Address difference between the writable and executable mappings of generated code. † |

**LMX result type:** `@SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void * sljit_read_only_buffer_start_writing ( sljit_uw addr , sljit_uw size , sljit_sw executable_offset )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void *`.

**Call shape [`sljit_read_only_buffer_start_writing`](../code.lm2#L1905):**

```lm2
code\jit\sljit\sljit_read_only_buffer_start_writing(input_addr input_size input_executable_offset)
```

**C implementation:** [sljitLir.c:3909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3909)

Source: [sljitLir.h:2496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2496) · [LMX adapter: code.lm2:1894](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1894) · [sljitLir.h:2498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2498) · [LMX adapter: code.lm2:1894](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1894)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2498 (sljit: sljit_read_only_buffer_start_writing)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2498) · [LMX adapter: code.lm2:1894](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1894)


<a id="method-capi_e2201e439a5d8198"></a>
## `sljit_serialize_compiler`

Serialize the internal structure of the compiler into a buffer. If the serialization is successful, the returned value is a newly allocated buffer which is allocated by the memory allocator assigned to the compiler. Otherwise the returned value is NULL. Unlike sljit_generate_code(), serialization does not modify the internal state of the compiler, so the code generation can be continued.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `options` | `sljit_s32` | Serialization option flags selecting which compiler information to retain. † |
| `size` | `@sljit_uw` | Receives the serialized output buffer size in bytes. † |

**LMX result type:** `@SLJIT_API_FUNC_ATTRIBUTE_sljit_uw`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_uw * sljit_serialize_compiler ( struct sljit_compiler * compiler , sljit_s32 options , sljit_uw * size )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_uw *`.

**Call shape [`sljit_serialize_compiler`](../code.lm2#L1014):**

```lm2
code\jit\sljit\sljit_serialize_compiler(input_compiler input_options input_size)
```

<details>
<summary>Details from the library documentation</summary>

options must be the combination of SLJIT_SERIALIZE_* option bits
size is an output argument, which is set to the byte size of
the result buffer if the operation is successful

Notes:
- This function is useful for ahead-of-time compilation (AOT).
- The returned buffer must be freed later by the caller.
The SLJIT_FREE() macro is suitable for this purpose:
SLJIT_FREE(returned_buffer, sljit_get_allocator_data(compiler))
- Memory allocated by sljit_alloc_memory() is not serialized.
- The type of the returned buffer is sljit_uw* to emphasize that
the buffer is word aligned. However, the 'size' output argument
contains the byte size, so this value is always divisible by
sizeof(sljit_uw).

</details>

**C implementation:** [sljitSerialize.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=en#line-129)

Source: [sljitLir.h:2612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2612) · [LMX adapter: code.lm2:1002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1002) · [sljitLir.h:2634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2634) · [LMX adapter: code.lm2:1002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1002)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2634 (sljit: sljit_serialize_compiler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2634) · [LMX adapter: code.lm2:1002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1002)


<a id="method-capi_7c032810fffdca05"></a>
## `sljit_set_compiler_memory_error`

Sets the compiler error code to SLJIT_ERR_ALLOC_FAILED except if an error was detected before. After the error code is set the compiler behaves as if the allocation failure happened during an SLJIT function call. This can greatly simplify error checking, since it is enough to check the compiler status after the code is compiled.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_compiler_memory_error ( struct sljit_compiler * compiler )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_set_compiler_memory_error`](../code.lm2#L1983):**

```lm2
code\jit\sljit\sljit_set_compiler_memory_error(input_compiler)
```

**C implementation:** [sljitLir.c:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-618)

Source: [sljitLir.h:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-682) · [LMX adapter: code.lm2:1969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1969) · [sljitLir.h:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-688) · [LMX adapter: code.lm2:1969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1969)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:688 (sljit: sljit_set_compiler_memory_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-688) · [LMX adapter: code.lm2:1969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1969)


<a id="method-capi_2cd05aab0b797262"></a>
## `sljit_set_const`

The op opcode must be set to the same value that was passed to sljit_emit_const.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `addr` | `sljit_uw` | Address of the emitted constant patch site. † |
| `op` | `sljit_s32` | Original move opcode used when the patchable constant was emitted. † |
| `new_constant` | `sljit_sw` | Replacement value to write into the generated constant instruction. † |
| `executable_offset` | `sljit_sw` | Address difference between the writable and executable mappings of generated code. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_const ( sljit_uw addr , sljit_s32 op , sljit_sw new_constant , sljit_sw executable_offset )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_set_const`](../code.lm2#L1846):**

```lm2
code\jit\sljit\sljit_set_const(input_addr input_op input_new_constant input_executable_offset)
```

<details>
<summary>C implementation — source variants (10)</summary>

- [sljitNativeALPHA_64.c:3639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-3639)
- [sljitNativeARM_32.c:4933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4933)
- [sljitNativeARM_64.c:3820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3820)
- [sljitNativeARM_T2_32.c:4601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-4601)
- [sljitNativeLOONGARCH_64.c:4085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-4085)
- [sljitNativeMIPS_common.c:4602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-4602)
- [sljitNativePPC_common.c:3474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-3474)
- [sljitNativeRISCV_common.c:4824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4824)
- [sljitNativeS390X.c:4729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4729)
- [sljitNativeX86_common.c:5418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-5418)

</details>

Source: [sljitLir.h:2493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2493) · [LMX adapter: code.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1834) · [sljitLir.h:2494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2494) · [LMX adapter: code.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1834)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2494 (sljit: sljit_set_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2494) · [LMX adapter: code.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1834)


<a id="method-capi_0e16c90d30ed64b3"></a>
## `sljit_set_context`

The SLJIT compiler has a current context (which contains the local stack space size, number of used registers, etc.) which is initialized by sljit_emit_enter. Several functions (such as sljit_emit_return) requires this context to be able to generate the appropriate code. However, some code fragments (compiled separately) may have no normal entry point so their context is unknown to the compiler.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `options` | `sljit_s32` | Function-context options controlling calling convention, prologue and register handling. † |
| `arg_types` | `sljit_s32` | Encoded return type and ordered argument types defining the generated function's calling convention. † |
| `scratches` | `sljit_s32` | Encoded counts of scratch registers available to the generated function. † |
| `saveds` | `sljit_s32` | Encoded counts of callee-preserved registers used by the generated function. † |
| `local_size` | `sljit_s32` | Number of bytes reserved for local data in the function's stack frame. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_set_context ( struct sljit_compiler * compiler , sljit_s32 options , sljit_s32 arg_types , sljit_s32 scratches , sljit_s32 saveds , sljit_s32 local_size )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_set_context`](../code.lm2#L1238):**

```lm2
code\jit\sljit\sljit_set_context(input_compiler input_options input_arg_types input_scratches input_saveds input_local_size)
```

<details>
<summary>Details from the library documentation</summary>

sljit_set_context and sljit_emit_enter have the same arguments,
but sljit_set_context does not generate any machine code.

Note: every call of sljit_emit_enter and sljit_set_context overwrites
the previous context.

</details>

<details>
<summary>C implementation — source variants (11)</summary>

- [sljitNativeALPHA_64.c:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-835)
- [sljitNativeARM_32.c:1464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-1464)
- [sljitNativeARM_64.c:1456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1456)
- [sljitNativeARM_T2_32.c:1646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-1646)
- [sljitNativeLOONGARCH_64.c:1021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-1021)
- [sljitNativeMIPS_common.c:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-1189)
- [sljitNativePPC_common.c:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-1012)
- [sljitNativeRISCV_common.c:1310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-1310)
- [sljitNativeS390X.c:1794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-1794)
- [sljitNativeX86_32.c:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=en#line-540)
- [sljitNativeX86_64.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=en#line-641)

</details>

Source: [sljitLir.h:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-941) · [LMX adapter: code.lm2:1210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1210) · [sljitLir.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-954) · [LMX adapter: code.lm2:1210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1210)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:954 (sljit: sljit_set_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-954) · [LMX adapter: code.lm2:1210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1210)


<a id="method-capi_bfc39a8d1d233241"></a>
## `sljit_set_current_flags`

Define the currently available CPU status flags. It is usually used after an sljit_emit_label or sljit_emit_op_custom operations to define which CPU status flags are available.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `current_flags` | `sljit_s32` | Description of the current condition flags after custom or externally tracked instructions. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_current_flags ( struct sljit_compiler * compiler , sljit_s32 current_flags )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_set_current_flags`](../code.lm2#L940):**

```lm2
code\jit\sljit\sljit_set_current_flags(input_compiler input_current_flags)
```

<details>
<summary>Details from the library documentation</summary>

The current_flags must be a valid combination of SLJIT_SET_* and
SLJIT_CURRENT_FLAGS_* constants.

</details>

**C implementation:** [sljitLir.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-650)

Source: [sljitLir.h:2558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2558) · [LMX adapter: code.lm2:930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-930) · [sljitLir.h:2565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2565) · [LMX adapter: code.lm2:930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-930)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2565 (sljit: sljit_set_current_flags)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2565) · [LMX adapter: code.lm2:930](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-930)


<a id="method-capi_97843b57a7cf1127"></a>
## `sljit_set_function_context`

Fill the context arguments using the addr and the function. If func_ptr is NULL, it will not be set to the address of context If addr is NULL, the function address also comes from the func pointer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `func_ptr` | `@@` | Receives a callable function pointer backed by the supplied context descriptor. † |
| `context` | `@struct_sljit_function_context` | Function-context descriptor receiving the entry address and architecture-specific context registers. † |
| `addr` | `sljit_uw` | Generated code entry address to place in the function descriptor. † |
| `func` | `sljit_set_function_context_func_callback` | Existing function supplying the architecture-specific execution context. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_function_context ( void * * func_ptr , struct sljit_function_context * context , sljit_uw addr , void ( * func ) ( void ) )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_set_function_context`](../code.lm2#L866):**

```lm2
code\jit\sljit\sljit_set_function_context(input_func_ptr input_context input_addr input_func)
```

<details>
<summary>Details from the library documentation</summary>

shift > 0

</details>

**C implementation:** [sljitNativePPC_common.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-295)

Source: [sljitNativePPC_common.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-270) · [sljitLir.h:2768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2768) · [LMX adapter: code.lm2:852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-852) · [sljitLir.h:2771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2771) · [LMX adapter: code.lm2:852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-852)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2771 (sljit: sljit_set_function_context)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2771) · [LMX adapter: code.lm2:852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-852)


<a id="method-capi_47e5e6375a190554"></a>
## `sljit_set_jump_addr`

Only the address and executable offset are required to perform dynamic code modifications. See sljit_get_executable_offset function.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `addr` | `sljit_uw` | Address of the emitted jump or call patch site. † |
| `new_target` | `sljit_uw` | Replacement jump or call destination address. † |
| `executable_offset` | `sljit_sw` | Address difference between the writable and executable mappings of generated code. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_jump_addr ( sljit_uw addr , sljit_uw new_target , sljit_sw executable_offset )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_set_jump_addr`](../code.lm2#L1877):**

```lm2
code\jit\sljit\sljit_set_jump_addr(input_addr input_new_target input_executable_offset)
```

<details>
<summary>C implementation — source variants (13)</summary>

- [sljitNativeALPHA_64.c:3614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-3614)
- [sljitNativeARM_32.c:4928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4928)
- [sljitNativeARM_64.c:3800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3800)
- [sljitNativeARM_T2_32.c:4589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-4589)
- [sljitNativeLOONGARCH_64.c:3970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3970)
- [sljitNativeMIPS_32.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=en#line-184)
- [sljitNativeMIPS_64.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=en#line-199)
- [sljitNativePPC_32.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_32.c&lang=en#line-473)
- [sljitNativePPC_64.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_64.c&lang=en#line-706)
- [sljitNativeRISCV_32.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_32.c&lang=en#line-135)
- [sljitNativeRISCV_64.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_64.c&lang=en#line-263)
- [sljitNativeS390X.c:4717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4717)
- [sljitNativeX86_common.c:5405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-5405)

</details>

Source: [sljitLir.h:2490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2490) · [LMX adapter: code.lm2:1866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1866) · [sljitLir.h:2492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2492) · [LMX adapter: code.lm2:1866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1866)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2492 (sljit: sljit_set_jump_addr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2492) · [LMX adapter: code.lm2:1866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1866)


<a id="method-capi_4c91f95f854e2630"></a>
## `sljit_set_label`

Set the destination of the jump to this label.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Generated jump or call whose target can be assigned. † |
| `label` | `@struct_sljit_label` | Label marking a position in the generated instruction stream. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_label ( struct sljit_jump * jump , struct sljit_label * label )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_set_label`](../code.lm2#L1786):**

```lm2
code\jit\sljit\sljit_set_label(input_jump input_label)
```

**C implementation:** [sljitLir.c:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-631)

Source: [sljitLir.h:1916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1916) · [LMX adapter: code.lm2:1778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1778) · [sljitLir.h:1917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1917) · [LMX adapter: code.lm2:1778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1778)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1917 (sljit: sljit_set_label)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1917) · [LMX adapter: code.lm2:1778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1778)


<a id="method-capi_d811d6781fc64e0e"></a>
## `sljit_set_target`

Set the destination address of the jump to this label.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Generated jump or call whose target can be assigned. † |
| `target` | `sljit_uw` | Absolute target address assigned to the emitted jump or address reference. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_target ( struct sljit_jump * jump , sljit_uw target )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_set_target`](../code.lm2#L1799):**

```lm2
code\jit\sljit\sljit_set_target(input_jump input_target)
```

**C implementation:** [sljitLir.c:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-639)

Source: [sljitLir.h:1918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1918) · [LMX adapter: code.lm2:1791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1791) · [sljitLir.h:1919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1919) · [LMX adapter: code.lm2:1791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1791)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:1919 (sljit: sljit_set_target)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-1919) · [LMX adapter: code.lm2:1791](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1791)


<a id="method-capi_118ab28167165076"></a>
## `sljit_stack_resize`

Can be used to increase (extend) or decrease (shrink) the stack memory area. The new start location inside the stack memory area is passed in the new_start argument. If the operation is successful, the returned value contains the start location. The start field of the stack object is also set to this value. In case of an error, the stack object is not changed, and the returned value is NULL. The function always fails if new_start is less than min_start or greater than end fields of the stack object.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stack` | `@struct_sljit_stack` | Growable stack descriptor containing the current and reserved address ranges. † |
| `new_start` | `@sljit_u8` | Requested new lower address of the committed stack region. † |
| `extra_allocation` | `sljit_uw` | Additional bytes to commit beyond the requested minimum when extending the stack. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_u8_ptr_SLJIT_FUNC`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_u8 * SLJIT_FUNC sljit_stack_resize ( struct sljit_stack * stack , sljit_u8 * new_start , sljit_uw extra_allocation )
```

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_u8 * SLJIT_FUNC`.

**Call shape [`sljit_stack_resize`](../code.lm2#L1829):**

```lm2
code\jit\sljit\sljit_stack_resize(input_stack input_new_start input_extra_allocation)
```

<a id="worked-capi_118ab28167165076"></a>
**LMX example · `sljit_stack_resize`**

Collect the inputs of `sljit_stack_resize` in one method description.

```lm2
ReadSljitStackResize:
    @code\jit\sljit\struct_sljit_stack: stack
    @code\jit\sljit\sljit_u8: new_start
    code\jit\sljit\sljit_uw: extra_allocation
    return: code\jit\sljit\SLJIT_API_FUNC_ATTRIBUTE_sljit_u8_ptr_SLJIT_FUNC
    run:
        return: code\jit\sljit\sljit_stack_resize(stack new_start extra_allocation)
```

Calling `run` yields a `SLJIT_API_FUNC_ATTRIBUTE_sljit_u8_ptr_SLJIT_FUNC` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

When extra_allocation is equal to 0:
The returned value is always equal to new_start if
the operation is successful.

When extra_allocation is greater than 0:
Returns with a new stack start location, if the operation is
successful. The start location is computed using an allocator
dependent alignment value. The alignment value is always a power
of 2 (usually eqauls to the page size of the operating system).

alignUp(x): returns ((x + (alignment - 1)) & ~(alignment - 1))
alignDown(x): returns (x & ~(alignment - 1))
start_location: max(alignDown(alignUp(new_start) - extra_allocation), min_start)

Note: min_start <= start_location <= new_start

</details>

**C implementation — source variants:** [sljitUtils.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=en#line-227) · [sljitUtils.c:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=en#line-328)

Source: [sljitLir.h:2719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2719) · [LMX adapter: code.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1816) · [sljitLir.h:2743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2743) · [LMX adapter: code.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1816)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [C source: sljitLir.h:2743 (sljit: sljit_stack_resize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2743) · [LMX adapter: code.lm2:1816](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=en#line-1816)
