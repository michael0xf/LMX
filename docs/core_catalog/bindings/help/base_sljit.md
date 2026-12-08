# base:sljit — method reference

Pinned source version: `0.95 header API; untagged snapshot`. License: BSD-2-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_e89b0a52ecf8cbb8"></a>
## `sljit_alloc_memory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `size` | `sljit_s32` | Number of auxiliary bytes to allocate with the compiler's lifetime. † |

**LMX result type:** `@SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void * sljit_alloc_memory ( struct sljit_compiler * compiler , sljit_s32 size )
```

Allocate a small amount of memory. The size must be <= 64 bytes on 32 bit, and <= 128 bytes on 64 bit architectures. The memory area is owned by the compiler, and freed by sljit_free_compiler. The returned pointer is sizeof(sljit_sw) aligned. Excellent for allocating small blocks during compiling, and no need to worry about freeing them. The size is enough to contain at most 16 pointers. If the size is outside of the range, the function will return with NULL. However, this return value does not indicate that there is no more memory (does not set the current error code of the compiler to out-of-memory status).

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void *`.

**Call shape [`sljit_alloc_memory`](../code.lm2#L895):**

```lm2
code\jit\sljit\sljit_alloc_memory(input_compiler input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sljitLir.c:715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-715)

Source: [sljitLir.h:690](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L690) · [sljitLir.h:699](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L699)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_alloc_memory](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L699)


<a id="method-capi_c0d0ccc561e36951"></a>
## `sljit_allocate_stack`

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

Allocates a new stack. Returns NULL if unsuccessful. Note: see sljit_create_compiler for the explanation of allocator_data.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_stack * SLJIT_FUNC`.

**Call shape [`sljit_allocate_stack`](../code.lm2#L1843):**

```lm2
code\jit\sljit\sljit_allocate_stack(input_start_size input_max_size input_allocator_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitUtils.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=en#line-190) · [sljitUtils.c:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=en#line-267)

Source: [sljitLir.h:2714](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2714) · [sljitLir.h:2716](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2716)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_allocate_stack](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2716)


<a id="method-capi_242972bdfcc2c16c"></a>
## `sljit_cmp_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `sljit_s32` | Comparison condition whose native support or emulation properties are queried. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_cmp_info ( sljit_s32 type )
```

If type is between SLJIT_ORDERED_EQUAL and SLJIT_ORDERED_LESS_EQUAL, sljit_cmp_info returns with: zero - if the cpu supports the floating point comparison type one - if the comparison requires two machine instructions two - if the comparison requires more than two machine instructions

When the result is non-zero, it is recommended to avoid
using the specified comparison type if it is easy to do so.

Otherwise it returns zero.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_cmp_info`](../code.lm2#L2237):**

```lm2
code\jit\sljit\sljit_cmp_info(input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitLir.c:3652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3652) · [sljitNativeALPHA_64.c:608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-608) · [sljitNativeARM_64.c:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-667) · [sljitNativeLOONGARCH_64.c:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-860) · [sljitNativeMIPS_common.c:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-921) · [sljitNativePPC_common.c:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-805) · [sljitNativeRISCV_common.c:1113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-1113) · [sljitNativeS390X.c:1681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-1681) · [sljitNativeX86_common.c:1103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-1103)

Source: [sljitLir.h:818](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L818) · [sljitLir.h:828](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L828)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_cmp_info](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L828)


<a id="method-capi_fe7cf6c412eca20e"></a>
## `sljit_compiler_get_allocator_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |

**LMX result type:** `@`.

```c
static SLJIT_INLINE void * sljit_compiler_get_allocator_data ( struct sljit_compiler * compiler )
```

Returns the allocator data passed to sljit_create_compiler.

**Native result:** `SLJIT_INLINE void *`.

**Call shape [`sljit_compiler_get_allocator_data`](../code.lm2#L1976):**

```lm2
code\jit\sljit\sljit_compiler_get_allocator_data(input_compiler)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sljitLir.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-702)

Source: [sljitLir.h:701](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L701) · [sljitLir.h:702](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L702)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_compiler_get_allocator_data](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L702)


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

**Call shape [`sljit_compiler_get_user_data`](../code.lm2#L1981):**

```lm2
code\jit\sljit\sljit_compiler_get_user_data(input_compiler)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sljitLir.h:705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-705)

Source: [sljitLir.h:705](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L705)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_compiler_get_user_data](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L705)


<a id="method-capi_48c07dc146d75ffa"></a>
## `sljit_compiler_set_user_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

```c
static SLJIT_INLINE void sljit_compiler_set_user_data ( struct sljit_compiler * compiler , void * user_data )
```

Sets/get the user data for a compiler.

**Native result:** `SLJIT_INLINE void`.

**Call shape [`sljit_compiler_set_user_data`](../code.lm2#L824):**

```lm2
code\jit\sljit\sljit_compiler_set_user_data(input_compiler input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sljitLir.h:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-704)

Source: [sljitLir.h:703](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L703) · [sljitLir.h:704](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L704)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_compiler_set_user_data](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L704)


<a id="method-capi_06b5b0ec035a99da"></a>
## `sljit_compiler_verbose`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `verbose` | `@FILE` | C file stream used by the operation. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_compiler_verbose ( struct sljit_compiler * compiler , FILE * verbose )
```

Passing NULL disables verbose.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_compiler_verbose`](../code.lm2#L837):**

```lm2
code\jit\sljit\sljit_compiler_verbose(input_compiler input_verbose)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sljitLir.c:1168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-1168)

Source: [sljitLir.h:708](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L708) · [sljitLir.h:709](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L709)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_compiler_verbose](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L709)


<a id="method-capi_a4af95035a7ed909"></a>
## `sljit_create_compiler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `allocator_data` | `@` | Custom context forwarded to the configured compiler or stack memory allocator. † |

**LMX result type:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_compiler`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_compiler * sljit_create_compiler ( void * allocator_data )
```

Creates an SLJIT compiler. The allocator_data is required by some custom memory managers. This pointer is passed to SLJIT_MALLOC and SLJIT_FREE macros. Most allocators (including the default one) ignores this value, and it is recommended to pass NULL as a dummy value for allocator_data.

Returns NULL if failed.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_compiler *`.

**Call shape [`sljit_create_compiler`](../code.lm2#L1922):**

```lm2
code\jit\sljit\sljit_create_compiler(input_allocator_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sljitLir.c:486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-486)

Source: [sljitLir.h:663](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L663) · [sljitLir.h:670](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L670)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_create_compiler](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L670)


<a id="method-capi_872a5a2a475c00bb"></a>
## `sljit_deserialize_compiler`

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

Construct a new compiler instance from a buffer produced by sljit_serialize_compiler(). If the operation is successful, the new compiler instance is returned. Otherwise the returned value is NULL.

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

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_compiler *`.

**Call shape [`sljit_deserialize_compiler`](../code.lm2#L812):**

```lm2
code\jit\sljit\sljit_deserialize_compiler(input_buffer input_size input_options input_allocator_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sljitSerialize.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=en#line-323)

Source: [sljitLir.h:2637](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2637) · [sljitLir.h:2661](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2661)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_deserialize_compiler](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2661)


<a id="method-capi_296c709d002e404d"></a>
## `sljit_emit_aligned_label`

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

Emits a label which address is aligned to a power of 2 value. When some extra space needs to be added to align the label, that space is filled with SLJIT_NOP instructions. These labels usually represent the end of a compilation block, and a new function or some read-only data (e.g. a jump table) follows it. In these typical cases the SLJIT_NOPs are never executed.

Optionally, buffers for storing read-only data or code can be allocated
by this operation. The buffers are passed as a chain list, and a separate
memory area is allocated for each item in the list. All buffers are aligned
to SLJIT_NOP instruction size, and their starting address is returned as
as a label. The sljit_get_label_abs_addr function or the SLJIT_MOV_ABS_ADDR
operation can be used to get the real address. The label of the first buffer
is always the same as the returned label. The buffers are initially
initialized with SLJIT_NOP instructions. The alignment of the buffers can
be controlled by their starting address and sizes. If the starting address
is aligned to N, and size is also divisible by N, the next buffer is aligned
to N. I.e. if a buffer is 16 byte aligned, and its size is divisible by 4,
the next buffer is 4 byte aligned. Note: if a buffer is N (>=2) byte aligned,
it is also N/2 byte aligned.

align represents the alignment, and its value can
be specified by SLJIT_LABEL_* constants

buffers is a list of read-only buffers stored in a chain list.
After calling sljit_generate_code, these buffers can be
modified by sljit_read_only_buffer_start_writing() /
sljit_read_only_buffer_end_writing() functions

Note: the constant pool (if present) may be stored before the label.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_label *`.

**Call shape [`sljit_emit_aligned_label`](../code.lm2#L959):**

```lm2
code\jit\sljit\sljit_emit_aligned_label(input_compiler input_alignment input_buffers)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:2739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2739) · [sljitNativeARM_32.c:3225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3225) · [sljitNativeARM_64.c:2473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2473) · [sljitNativeARM_T2_32.c:2790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2790) · [sljitNativeLOONGARCH_64.c:2751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2751) · [sljitNativeMIPS_common.c:3401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-3401) · [sljitNativePPC_common.c:2522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2522) · [sljitNativeRISCV_common.c:3388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3388) · [sljitNativeS390X.c:3697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3697) · [sljitNativeX86_common.c:3590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3590)

Source: [sljitLir.h:1681](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1681) · [sljitLir.h:1711](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1711)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_aligned_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1711)


<a id="method-capi_6aa5a5f908f7baf1"></a>
## `sljit_emit_atomic_load`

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

The sljit_emit_atomic_load and sljit_emit_atomic_store operation pair can perform an atomic read-modify-write operation. First, an unsigned value must be loaded from memory using sljit_emit_atomic_load. Then, the updated value must be written back to the same memory location by sljit_emit_atomic_store. A thread can only perform a single atomic operation at a time.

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

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_atomic_load`](../code.lm2#L1025):**

```lm2
code\jit\sljit\sljit_emit_atomic_load(input_compiler input_op input_dst_reg input_mem_reg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:3464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-3464) · [sljitNativeARM_32.c:4765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4765) · [sljitNativeARM_64.c:3518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3518) · [sljitNativeARM_T2_32.c:4442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-4442) · [sljitNativeLOONGARCH_64.c:3811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3811) · [sljitNativeMIPS_common.c:4436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-4436) · [sljitNativePPC_common.c:3310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-3310) · [sljitNativeRISCV_common.c:4143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4143) · [sljitNativeS390X.c:4604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4604) · [sljitNativeX86_common.c:5067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-5067)

Source: [sljitLir.h:2378](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2378) · [sljitLir.h:2401](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2401)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_atomic_load](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2401)


<a id="method-capi_22365a0f0e1ca400"></a>
## `sljit_emit_atomic_store`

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

The sljit_emit_atomic_load and sljit_emit_atomic_store operations allows performing an atomic read-modify-write operation. See the description of sljit_emit_atomic_load.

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

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_atomic_store`](../code.lm2#L1130):**

```lm2
code\jit\sljit\sljit_emit_atomic_store(input_compiler input_op input_src_reg input_mem_reg input_temp_reg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:3495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-3495) · [sljitNativeARM_32.c:4800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4800) · [sljitNativeARM_64.c:3579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3579) · [sljitNativeARM_T2_32.c:4477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-4477) · [sljitNativeLOONGARCH_64.c:3876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3876) · [sljitNativeMIPS_common.c:4470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-4470) · [sljitNativePPC_common.c:3344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-3344) · [sljitNativeRISCV_common.c:4177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4177) · [sljitNativeS390X.c:4629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4629) · [sljitNativeX86_common.c:5084](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-5084)

Source: [sljitLir.h:2405](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2405) · [sljitLir.h:2422](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2422)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_atomic_store](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2422)


<a id="method-capi_6b9ddf9c8f47f674"></a>
## `sljit_emit_call`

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

Emit a C compiler (ABI) compatible function call. type must be SLJIT_CALL or SLJIT_CALL_REG_ARG type can be combined (or'ed) with SLJIT_REWRITABLE_JUMP and/or SLJIT_CALL_RETURN arg_types can be specified by SLJIT_ARGSx (SLJIT_ARG_RETURN / SLJIT_ARG_VALUE) macros

Flags: destroy all flags.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Call shape [`sljit_emit_call`](../code.lm2#L1005):**

```lm2
code\jit\sljit\sljit_emit_call(input_compiler input_type input_arg_types)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:2904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2904) · [sljitNativeARM_32.c:3503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3503) · [sljitNativeARM_64.c:2553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2553) · [sljitNativeARM_T2_32.c:3055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-3055) · [sljitNativeLOONGARCH_64.c:2891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2891) · [sljitNativeMIPS_32.c:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=en#line-338) · [sljitNativeMIPS_64.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=en#line-288) · [sljitNativePPC_common.c:2697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2697) · [sljitNativeRISCV_common.c:3545](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3545) · [sljitNativeS390X.c:3775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3775) · [sljitNativeX86_32.c:1039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=en#line-1039) · [sljitNativeX86_64.c:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=en#line-897)

Source: [sljitLir.h:1858](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1858) · [sljitLir.h:1864](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1864)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_call](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1864)


<a id="method-capi_bf11b4c3cd5e9b56"></a>
## `sljit_emit_cmp`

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

Integer comparison operation. In most architectures it is implemented as a compare (sljit_emit_op2u with SLJIT_SUB) operation followed by an sljit_emit_jump. However, some architectures (e.g: ARM64 or RISCV) may optimize the generated code further. It is suggested to use this comparison form when appropriate. type must be between SLJIT_EQUAL and SLJIT_SIG_LESS_EQUAL type can be combined (or'ed) with SLJIT_32 or SLJIT_REWRITABLE_JUMP

Flags: may destroy flags.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Call shape [`sljit_emit_cmp`](../code.lm2#L1590):**

```lm2
code\jit\sljit\sljit_emit_cmp(input_compiler input_type input_src1 input_src1w input_src2 input_src2w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitLir.c:3572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3572) · [sljitNativeLOONGARCH_64.c:2907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2907) · [sljitNativeMIPS_common.c:3611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-3611) · [sljitNativeRISCV_common.c:3561](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3561)

Source: [sljitLir.h:1866](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1866) · [sljitLir.h:1875](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1875)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_cmp](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1875)


<a id="method-capi_f8269fd3ab88345d"></a>
## `sljit_emit_const`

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

Store a value that can be changed at runtime. The constant can be managed by sljit_get_const_addr and sljit_set_const.

op must be SLJIT_MOV, SLJIT_MOV32, SLJIT_MOV_S32,
SLJIT_MOV_U8, SLJIT_MOV32_U8

Note: when SLJIT_MOV_U8 is used, and dst is a register,
init_value supports a 9 bit signed value between [-256..255]

Flags: - (does not modify flags)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_const *`.

**Call shape [`sljit_emit_const`](../code.lm2#L1717):**

```lm2
code\jit\sljit\sljit_emit_const(input_compiler input_op input_dst input_dstw input_init_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:3531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-3531) · [sljitNativeARM_32.c:4846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4846) · [sljitNativeARM_64.c:3715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3715) · [sljitNativeARM_T2_32.c:4520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-4520) · [sljitNativeLOONGARCH_64.c:3998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3998) · [sljitNativeMIPS_common.c:4510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-4510) · [sljitNativePPC_common.c:3382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-3382) · [sljitNativeRISCV_common.c:4729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4729) · [sljitNativeS390X.c:4667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4667) · [sljitNativeX86_common.c:5255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-5255)

Source: [sljitLir.h:2440](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2440) · [sljitLir.h:2450](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2450)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_const](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2450)


<a id="method-capi_b9e11618c06dbbf5"></a>
## `sljit_emit_enter`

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

The local_size must be >= 0 and <= SLJIT_MAX_LOCAL_SIZE.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_enter`](../code.lm2#L1169):**

```lm2
code\jit\sljit\sljit_emit_enter(input_compiler input_options input_arg_types input_scratches input_saveds input_local_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-736) · [sljitNativeARM_32.c:1292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-1292) · [sljitNativeARM_64.c:1274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1274) · [sljitNativeARM_T2_32.c:1429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-1429) · [sljitNativeLOONGARCH_64.c:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-931) · [sljitNativeMIPS_common.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-976) · [sljitNativePPC_common.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-891) · [sljitNativeRISCV_common.c:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-1186) · [sljitNativeS390X.c:1691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-1691) · [sljitNativeX86_32.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=en#line-313) · [sljitNativeX86_64.c:456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=en#line-456)

Source: [sljitLir.h:934](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L934) · [sljitLir.h:937](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L937)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_enter](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L937)


<a id="method-capi_e0c4f88879c156c9"></a>
## `sljit_emit_fcmp`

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

Floating point comparison operation. In most architectures it is implemented as a SLJIT_CMP_F32/64 operation (setting appropriate flags) followed by a sljit_emit_jump. However, some architectures (e.g: MIPS) may optimize the generated code further. It is suggested to use this comparison form when appropriate. type must be between SLJIT_F_EQUAL and SLJIT_ORDERED_LESS_EQUAL type can be combined (or'ed) with SLJIT_32 or SLJIT_REWRITABLE_JUMP

Flags: destroy flags.
Note: when any operand is NaN the behaviour depends on the comparison type.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Call shape [`sljit_emit_fcmp`](../code.lm2#L1604):**

```lm2
code\jit\sljit\sljit_emit_fcmp(input_compiler input_type input_src1 input_src1w input_src2 input_src2w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sljitLir.c:3665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3665)

Source: [sljitLir.h:1879](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1879) · [sljitLir.h:1889](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1889)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_fcmp](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1889)


<a id="method-capi_57c4dfc0095f6ae5"></a>
## `sljit_emit_fcopy`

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

Special data copy which involves floating point registers.

op must be between SLJIT_COPY_TO_F64 and SLJIT_COPY32_FROM_F32
freg must be a floating point register
reg must be a register or register pair

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_fcopy`](../code.lm2#L1041):**

```lm2
code\jit\sljit\sljit_emit_fcopy(input_compiler input_op input_freg input_reg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:2707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2707) · [sljitNativeARM_32.c:3089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3089) · [sljitNativeARM_64.c:2345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2345) · [sljitNativeARM_T2_32.c:2654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2654) · [sljitNativeLOONGARCH_64.c:2716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2716) · [sljitNativeMIPS_32.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=en#line-128) · [sljitNativeMIPS_64.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=en#line-177) · [sljitNativePPC_32.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_32.c&lang=en#line-431) · [sljitNativePPC_64.c:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_64.c&lang=en#line-691) · [sljitNativeRISCV_32.c:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_32.c&lang=en#line-81) · [sljitNativeRISCV_64.c:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_64.c&lang=en#line-221) · [sljitNativeS390X.c:3650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3650) · [sljitNativeX86_32.c:1609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=en#line-1609) · [sljitNativeX86_64.c:1378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=en#line-1378)

Source: [sljitLir.h:1656](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1656) · [sljitLir.h:1662](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1662)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_fcopy](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1662)


<a id="method-capi_12710799cc4f94d4"></a>
## `sljit_emit_fmem`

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

Same as sljit_emit_mem except the followings:

Loading or storing a pair of registers is not supported.

type must be SLJIT_MOV_F64 or SLJIT_MOV_F32 and can be
combined (or'ed) with SLJIT_MEM_* flags.
freg is the source or destination floating point register
of the operation
mem must be a memory operand

Flags: - (does not modify flags)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_fmem`](../code.lm2#L1265):**

```lm2
code\jit\sljit\sljit_emit_fmem(input_compiler input_type input_freg input_mem input_memw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitLir.c:3745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3745) · [sljitNativeALPHA_64.c:3386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-3386) · [sljitNativeARM_32.c:4041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4041) · [sljitNativeARM_T2_32.c:3718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-3718) · [sljitNativeMIPS_common.c:4330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-4330)

Source: [sljitLir.h:2104](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2104) · [sljitLir.h:2116](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2116)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_fmem](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2116)


<a id="method-capi_58369f4d532d513e"></a>
## `sljit_emit_fmem_update`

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

Same as sljit_emit_mem_update except the followings:

type must be SLJIT_MOV_F64 or SLJIT_MOV_F32 and can be
combined (or'ed) with SLJIT_MEM_* flags
freg is the source or destination floating point register
of the operation
mem must be a memory operand

Flags: - (does not modify flags)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_fmem_update`](../code.lm2#L1275):**

```lm2
code\jit\sljit\sljit_emit_fmem_update(input_compiler input_type input_freg input_mem input_memw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitLir.c:3760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3760) · [sljitNativeARM_64.c:2909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2909) · [sljitNativePPC_common.c:3271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-3271)

Source: [sljitLir.h:2120](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2120) · [sljitLir.h:2130](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2130)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_fmem_update](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2130)


<a id="method-capi_83b455229edfb9da"></a>
## `sljit_emit_fop1`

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

Flags: - (may destroy flags)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_fop1`](../code.lm2#L1534):**

```lm2
code\jit\sljit\sljit_emit_fop1(input_compiler input_op input_dst input_dstw input_src input_srcw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:2548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2548) · [sljitNativeARM_32.c:2919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2919) · [sljitNativeARM_64.c:2195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2195) · [sljitNativeARM_T2_32.c:2488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2488) · [sljitNativeLOONGARCH_64.c:2527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2527) · [sljitNativeMIPS_common.c:3234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-3234) · [sljitNativePPC_common.c:2369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2369) · [sljitNativeRISCV_common.c:3218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3218) · [sljitNativeS390X.c:3466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3466) · [sljitNativeX86_common.c:3384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3384)

Source: [sljitLir.h:1578](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1578) · [sljitLir.h:1582](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1582)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_fop1](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1582)


<a id="method-capi_b340ec0317bbb8ec"></a>
## `sljit_emit_fop2`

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

Flags: - (may destroy flags)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_fop2`](../code.lm2#L1656):**

```lm2
code\jit\sljit\sljit_emit_fop2(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:2595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2595) · [sljitNativeARM_32.c:2966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2966) · [sljitNativeARM_64.c:2240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2240) · [sljitNativeARM_T2_32.c:2535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2535) · [sljitNativeLOONGARCH_64.c:2577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2577) · [sljitNativeMIPS_common.c:3284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-3284) · [sljitNativePPC_common.c:2419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2419) · [sljitNativeRISCV_common.c:3268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3268) · [sljitNativeS390X.c:3522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3522) · [sljitNativeX86_common.c:3466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3466)

Source: [sljitLir.h:1598](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1598) · [sljitLir.h:1602](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1602)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_fop2](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1602)


<a id="method-capi_b9f62ba062960d38"></a>
## `sljit_emit_fop2r`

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

Similar to sljit_emit_fop2, except the destination is always a register.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_fop2r`](../code.lm2#L1064):**

```lm2
code\jit\sljit\sljit_emit_fop2r(input_compiler input_op input_dst_freg input_src1 input_src1w input_src2 input_src2w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitLir.c:3552](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3552) · [sljitNativeLOONGARCH_64.c:2650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2650) · [sljitNativeS390X.c:3590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3590) · [sljitNativeX86_common.c:3525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3525)

Source: [sljitLir.h:1614](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1614) · [sljitLir.h:1615](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1615)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_fop2r](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1615)


<a id="method-capi_731e65a0d6314bfa"></a>
## `sljit_emit_fselect`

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

Emit a conditional floating point select instruction which moves src1 to dst_reg, if the conditional flag is set, or src2_reg to dst_reg otherwise. The conditional flag should be set before executing the select instruction.

type must be between SLJIT_EQUAL and SLJIT_ORDERED_LESS_EQUAL
type can be combined (or'ed) with SLJIT_32 to move 32 bit
floating point values instead of 64 bit ones
dst_freg and src2_freg must be valid floating point registers
src1 must be valid operand

Note: if src1 is a memory operand, its value
might be loaded even if the condition is false.

Flags: - (does not modify flags)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_fselect`](../code.lm2#L1393):**

```lm2
code\jit\sljit\sljit_emit_fselect(input_compiler input_type input_dst_freg input_src1 input_src1w input_src2_freg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:3141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-3141) · [sljitNativeARM_32.c:3813](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3813) · [sljitNativeARM_64.c:2762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2762) · [sljitNativeARM_T2_32.c:3394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-3394) · [sljitNativeLOONGARCH_64.c:3245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3245) · [sljitNativeMIPS_common.c:4052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-4052) · [sljitNativePPC_common.c:3056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-3056) · [sljitNativeRISCV_common.c:4043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4043) · [sljitNativeS390X.c:4042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4042) · [sljitNativeX86_common.c:3864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3864)

Source: [sljitLir.h:2000](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2000) · [sljitLir.h:2015](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2015)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_fselect](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2015)


<a id="method-capi_a9ad0efac3ae5827"></a>
## `sljit_emit_fset32`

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

Sets a floating point register to an immediate value.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_fset32`](../code.lm2#L974):**

```lm2
code\jit\sljit\sljit_emit_fset32(input_compiler input_freg input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:2667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2667) · [sljitNativeARM_32.c:3021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3021) · [sljitNativeARM_64.c:2289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2289) · [sljitNativeARM_T2_32.c:2586](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2586) · [sljitNativeLOONGARCH_64.c:2676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2676) · [sljitNativeMIPS_common.c:3360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-3360) · [sljitNativePPC_common.c:2482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2482) · [sljitNativeRISCV_common.c:3348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3348) · [sljitNativeS390X.c:3616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3616) · [sljitNativeX86_32.c:1507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=en#line-1507) · [sljitNativeX86_64.c:1336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=en#line-1336)

Source: [sljitLir.h:1620](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1620) · [sljitLir.h:1622](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1622)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_fset32](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1622)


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

**Call shape [`sljit_emit_fset64`](../code.lm2#L988):**

```lm2
code\jit\sljit\sljit_emit_fset64(input_compiler input_freg input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:2687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2687) · [sljitNativeARM_32.c:3053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3053) · [sljitNativeARM_64.c:2317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2317) · [sljitNativeARM_T2_32.c:2618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2618) · [sljitNativeLOONGARCH_64.c:2696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2696) · [sljitNativeMIPS_32.c:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=en#line-88) · [sljitNativeMIPS_64.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=en#line-148) · [sljitNativePPC_32.c:407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_32.c&lang=en#line-407) · [sljitNativePPC_64.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_64.c&lang=en#line-671) · [sljitNativeRISCV_32.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_32.c&lang=en#line-56) · [sljitNativeRISCV_64.c:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_64.c&lang=en#line-201) · [sljitNativeS390X.c:3633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3633) · [sljitNativeX86_32.c:1542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=en#line-1542) · [sljitNativeX86_64.c:1357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=en#line-1357)

Source: [sljitLir.h:1624](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1624)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_fset64](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1624)


<a id="method-capi_49bae83f20a9a67e"></a>
## `sljit_emit_icall`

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

Emit a C compiler (ABI) compatible function call. Direct form: set src to SLJIT_IMM() and srcw to the address Indirect form: any other valid addressing mode type must be SLJIT_CALL or SLJIT_CALL_REG_ARG type can be combined (or'ed) with SLJIT_CALL_RETURN arg_types can be specified by SLJIT_ARGSx (SLJIT_ARG_RETURN / SLJIT_ARG_VALUE) macros

Flags: destroy all flags.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_icall`](../code.lm2#L1247):**

```lm2
code\jit\sljit\sljit_emit_icall(input_compiler input_type input_arg_types input_src input_srcw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:2953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2953) · [sljitNativeARM_32.c:3603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3603) · [sljitNativeARM_64.c:2634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2634) · [sljitNativeARM_T2_32.c:3145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-3145) · [sljitNativeLOONGARCH_64.c:3037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3037) · [sljitNativeMIPS_32.c:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=en#line-394) · [sljitNativeMIPS_64.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=en#line-330) · [sljitNativePPC_common.c:2767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2767) · [sljitNativeRISCV_common.c:3725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3725) · [sljitNativeS390X.c:3825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3825) · [sljitNativeX86_32.c:1089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=en#line-1089) · [sljitNativeX86_64.c:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=en#line-917)

Source: [sljitLir.h:1929](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1929) · [sljitLir.h:1937](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1937)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_icall](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1937)


<a id="method-capi_749a507ea3af7d07"></a>
## `sljit_emit_ijump`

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

Emit an indirect jump or fast call. Direct form: set src to SLJIT_IMM() and srcw to the address Indirect form: any other valid addressing mode type must be between SLJIT_JUMP and SLJIT_FAST_CALL

Flags: does not modify flags.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_ijump`](../code.lm2#L1492):**

```lm2
code\jit\sljit\sljit_emit_ijump(input_compiler input_type input_src input_srcw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:2922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2922) · [sljitNativeARM_32.c:3559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3559) · [sljitNativeARM_64.c:2606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2606) · [sljitNativeARM_T2_32.c:3112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-3112) · [sljitNativeLOONGARCH_64.c:3006](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3006) · [sljitNativeMIPS_common.c:3750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-3750) · [sljitNativePPC_common.c:2719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2719) · [sljitNativeRISCV_common.c:3691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3691) · [sljitNativeS390X.c:3791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3791) · [sljitNativeX86_common.c:3689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3689)

Source: [sljitLir.h:1921](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1921) · [sljitLir.h:1927](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1927)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_ijump](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1927)


<a id="method-capi_13cfe4257a58a99d"></a>
## `sljit_emit_jump`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `type` | `sljit_s32` | Branch or selection condition, together with the operation's supported condition flags. † |

**LMX result type:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_jump`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump * sljit_emit_jump ( struct sljit_compiler * compiler , sljit_s32 type )
```

Emit a jump instruction. The destination is not set, only the type of the jump. type must be between SLJIT_JUMP and SLJIT_FAST_CALL type can be combined (or'ed) with SLJIT_REWRITABLE_JUMP

Flags: does not modify flags.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Call shape [`sljit_emit_jump`](../code.lm2#L908):**

```lm2
code\jit\sljit\sljit_emit_jump(input_compiler input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:2844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2844) · [sljitNativeARM_32.c:3284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3284) · [sljitNativeARM_64.c:2527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2527) · [sljitNativeARM_T2_32.c:2844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2844) · [sljitNativeLOONGARCH_64.c:2856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2856) · [sljitNativeMIPS_common.c:3495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-3495) · [sljitNativePPC_common.c:2661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2661) · [sljitNativeRISCV_common.c:3513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3513) · [sljitNativeS390X.c:3751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3751) · [sljitNativeX86_common.c:3666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3666)

Source: [sljitLir.h:1851](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1851) · [sljitLir.h:1856](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1856)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_jump](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1856)


<a id="method-capi_d88ccb833f6ff19b"></a>
## `sljit_emit_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |

**LMX result type:** `@SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_label`.

```c
SLJIT_API_FUNC_ATTRIBUTE struct sljit_label * sljit_emit_label ( struct sljit_compiler * compiler )
```

Emits a label which can be the target of jump / mov_addr instructions.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_label *`.

**Call shape [`sljit_emit_label`](../code.lm2#L1991):**

```lm2
code\jit\sljit\sljit_emit_label(input_compiler)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:2723](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2723) · [sljitNativeARM_32.c:3209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3209) · [sljitNativeARM_64.c:2457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2457) · [sljitNativeARM_T2_32.c:2774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2774) · [sljitNativeLOONGARCH_64.c:2735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2735) · [sljitNativeMIPS_common.c:3384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-3384) · [sljitNativePPC_common.c:2506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2506) · [sljitNativeRISCV_common.c:3372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3372) · [sljitNativeS390X.c:3681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3681) · [sljitNativeX86_common.c:3568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3568)

Source: [sljitLir.h:1667](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1667) · [sljitLir.h:1669](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1669)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1669)


<a id="method-capi_ddc85f4a8ee2b31e"></a>
## `sljit_emit_mem`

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

The sljit_emit_mem emits instructions for various memory operations:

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

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_mem`](../code.lm2#L1293):**

```lm2
code\jit\sljit\sljit_emit_mem(input_compiler input_type input_reg input_mem input_memw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:3307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-3307) · [sljitNativeARM_32.c:3909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3909) · [sljitNativeARM_64.c:2784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2784) · [sljitNativeARM_T2_32.c:3424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-3424) · [sljitNativeLOONGARCH_64.c:3281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3281) · [sljitNativeMIPS_common.c:4177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-4177) · [sljitNativePPC_common.c:3110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-3110) · [sljitNativeRISCV_common.c:4087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4087) · [sljitNativeS390X.c:4085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4085) · [sljitNativeX86_32.c:1333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=en#line-1333) · [sljitNativeX86_64.c:1082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=en#line-1082)

Source: [sljitLir.h:2051](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2051) · [sljitLir.h:2079](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2079)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_mem](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2079)


<a id="method-capi_e53b20a91e5cd4b5"></a>
## `sljit_emit_mem_update`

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

Emit a single memory load or store with update instruction. When the requested instruction form is not supported by the CPU, it returns with SLJIT_ERR_UNSUPPORTED instead of emulating the instruction. This allows specializing tight loops based on the supported instruction forms (see SLJIT_MEM_SUPP flag). Absolute address (SLJIT_MEM0) forms are never supported and the base (first) register specified by the mem argument must not be SLJIT_SP and must also be different from the register specified by the reg argument.

type must be between SLJIT_MOV and SLJIT_MOV_P and can be
combined (or'ed) with SLJIT_MEM_* flags
reg is the source or destination register of the operation
mem must be a memory operand

Flags: - (does not modify flags)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_mem_update`](../code.lm2#L1305):**

```lm2
code\jit\sljit\sljit_emit_mem_update(input_compiler input_type input_reg input_mem input_memw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitLir.c:3725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3725) · [sljitNativeARM_32.c:3940](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3940) · [sljitNativeARM_64.c:2855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2855) · [sljitNativeARM_T2_32.c:3599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-3599) · [sljitNativePPC_common.c:3175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-3175)

Source: [sljitLir.h:2083](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2083) · [sljitLir.h:2100](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2100)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_mem_update](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2100)


<a id="method-capi_3d0c4359f8810532"></a>
## `sljit_emit_op0`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `op` | `sljit_s32` | SLJIT opcode combined with supported operand-width and result-flag modifiers. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_op0 ( struct sljit_compiler * compiler , sljit_s32 op )
```

Flags: - (may destroy flags) Skip stack frames before return when Intel Control-flow Enforcement Technology (CET) is enabled. No instructions are emitted for other architectures.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_op0`](../code.lm2#L880):**

```lm2
code\jit\sljit\sljit_emit_op0(input_compiler input_op)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:1912](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-1912) · [sljitNativeARM_32.c:2376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2376) · [sljitNativeARM_64.c:1607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1607) · [sljitNativeARM_T2_32.c:1894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-1894) · [sljitNativeLOONGARCH_64.c:1910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-1910) · [sljitNativeMIPS_common.c:2447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-2447) · [sljitNativePPC_common.c:1413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-1413) · [sljitNativeRISCV_common.c:2596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-2596) · [sljitNativeS390X.c:1918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-1918) · [sljitNativeX86_common.c:1420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-1420)

Source: [sljitLir.h:1224](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1224) · [sljitLir.h:1230](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1230)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op0](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1230)


<a id="method-capi_e9f435b919df9c97"></a>
## `sljit_emit_op1`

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

The following unary operations are supported by using sljit_emit_op2: - binary not: SLJIT_XOR with immedate -1 as src1 or src2 - negate: SLJIT_SUB with immedate 0 as src1 Note: these operations are optimized by the compiler if the target CPU has specialized instruction forms for them.

LEVAL will be defined later with different parameters as needed

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_op1`](../code.lm2#L1547):**

```lm2
code\jit\sljit\sljit_emit_op1(input_compiler input_op input_dst input_dstw input_src input_srcw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:1953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-1953) · [sljitNativeARM_32.c:2458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2458) · [sljitNativeARM_64.c:1644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1644) · [sljitNativeARM_T2_32.c:1990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-1990) · [sljitNativeLOONGARCH_64.c:1951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-1951) · [sljitNativeMIPS_common.c:2595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-2595) · [sljitNativePPC_common.c:1622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-1622) · [sljitNativeRISCV_common.c:2646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-2646) · [sljitNativeS390X.c:2121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-2121) · [sljitNativeX86_common.c:1899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-1899)

Source: [sljitNativeS390X.c:2118](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitNativeS390X.c#L2118) · [sljitLir.h:1313](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1313) · [sljitLir.h:1319](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1319)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op1](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1319)


<a id="method-capi_cee8276803d6605e"></a>
## `sljit_emit_op2`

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

Flags: - (may destroy flags) Let bit_length be the length of the rotate operation: 32 or 64. The second operand is always masked by (bit_length - 1).

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_op2`](../code.lm2#L1670):**

```lm2
code\jit\sljit\sljit_emit_op2(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:2009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2009) · [sljitNativeARM_32.c:2502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2502) · [sljitNativeARM_64.c:1751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1751) · [sljitNativeARM_T2_32.c:2075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2075) · [sljitNativeLOONGARCH_64.c:2008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2008) · [sljitNativeMIPS_common.c:2660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-2660) · [sljitNativePPC_common.c:1765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-1765) · [sljitNativeRISCV_common.c:2712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-2712) · [sljitNativeS390X.c:2929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-2929) · [sljitNativeX86_common.c:2691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-2691)

Source: [sljitLir.h:1394](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1394) · [sljitLir.h:1400](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1400)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op2](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1400)


<a id="method-capi_cd75c21c3dc411b2"></a>
## `sljit_emit_op2_shift`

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

Emits an addition operation, where the second argument is shifted by a value.

op must be SLJIT_ADD | SLJIT_SHL_IMM, where the immedate value is stored in shift_arg

Flags: - (may destroy flags)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_op2_shift`](../code.lm2#L1631):**

```lm2
code\jit\sljit\sljit_emit_op2_shift(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w input_shift_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:2195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2195) · [sljitNativeARM_32.c:2636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2636) · [sljitNativeARM_64.c:1900](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1900) · [sljitNativeARM_T2_32.c:2203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2203) · [sljitNativeLOONGARCH_64.c:2177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2177) · [sljitNativeMIPS_common.c:2848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-2848) · [sljitNativePPC_common.c:2128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2128) · [sljitNativeRISCV_common.c:2899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-2899) · [sljitNativeS390X.c:3148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3148) · [sljitNativeX86_common.c:3031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3031)

Source: [sljitLir.h:1477](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1477) · [sljitLir.h:1482](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1482)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op2_shift](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1482)


<a id="method-capi_6544ad6fbf9e7e21"></a>
## `sljit_emit_op2cmpz`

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

Perform an integer arithmetic operation, then its result is compared to zero. In most architectures it is implemented as an sljit_emit_op2 followed by an sljit_emit_jump. However, some architectures (e.g: RISCV) may optimize the generated code further. It is suggested to use this operation form when appropriate (e.g. for loops with counters).

op must be an sljit_emit_op2 operation where zero flag can be set,
op can be combined with SLJIT_SET_* status flag setters except
SLJIT_SET_Z, SLJIT_REWRITABLE_JUMP or SLJIT_JUMP_IF_* option bits.

Note: SLJIT_JUMP_IF_NON_ZERO is the default operation if neither
SLJIT_JUMP_IF_ZERO or SLJIT_JUMP_IF_NON_ZERO is specified.
Flags: sets the variable flag depending on op argument, the
zero flag is undefined.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Call shape [`sljit_emit_op2cmpz`](../code.lm2#L1697):**

```lm2
code\jit\sljit\sljit_emit_op2cmpz(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitLir.c:3683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3683) · [sljitLir.c:3700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3700)

Source: [sljitLir.h:1897](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1897) · [sljitLir.h:1911](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1911)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op2cmpz](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1911)


<a id="method-capi_e65778ab4885b559"></a>
## `sljit_emit_op2r`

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

Similar to sljit_emit_fop2, except the destination is always a register.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_op2r`](../code.lm2#L1086):**

```lm2
code\jit\sljit\sljit_emit_op2r(input_compiler input_op input_dst_reg input_src1 input_src1w input_src2 input_src2w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:2082](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2082) · [sljitNativeARM_32.c:2569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2569) · [sljitNativeARM_64.c:1814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1814) · [sljitNativeARM_T2_32.c:2129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2129) · [sljitNativeLOONGARCH_64.c:2083](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2083) · [sljitNativeMIPS_common.c:2750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-2750) · [sljitNativePPC_common.c:2022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2022) · [sljitNativeRISCV_common.c:2792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-2792) · [sljitNativeS390X.c:3012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3012) · [sljitNativeX86_common.c:2808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-2808)

Source: [sljitLir.h:1419](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1419) · [sljitLir.h:1420](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1420)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op2r](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1420)


<a id="method-capi_7c9af844d1b221d1"></a>
## `sljit_emit_op2u`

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

The sljit_emit_op2u function is the same as sljit_emit_op2 except the result is discarded.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_op2u`](../code.lm2#L1567):**

```lm2
code\jit\sljit\sljit_emit_op2u(input_compiler input_op input_src1 input_src1w input_src2 input_src2w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:2071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2071) · [sljitNativeARM_32.c:2558](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2558) · [sljitNativeARM_64.c:1803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1803) · [sljitNativeARM_T2_32.c:2118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2118) · [sljitNativeLOONGARCH_64.c:2072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2072) · [sljitNativeMIPS_common.c:2733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-2733) · [sljitNativePPC_common.c:2007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2007) · [sljitNativeRISCV_common.c:2781](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-2781) · [sljitNativeS390X.c:2999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-2999) · [sljitNativeX86_common.c:2779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-2779)

Source: [sljitLir.h:1405](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1405) · [sljitLir.h:1408](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1408)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op2u](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1408)


<a id="method-capi_b5375daf8329889f"></a>
## `sljit_emit_op_addr`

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

Store the value of a label (see: sljit_set_label / sljit_set_target) Flags: - (does not modify flags)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE struct sljit_jump *`.

**Call shape [`sljit_emit_op_addr`](../code.lm2#L1449):**

```lm2
code\jit\sljit\sljit_emit_op_addr(input_compiler input_op input_dst input_dstw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:3577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-3577) · [sljitNativeARM_32.c:4883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4883) · [sljitNativeARM_64.c:3761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3761) · [sljitNativeARM_T2_32.c:4550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-4550) · [sljitNativeLOONGARCH_64.c:4046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-4046) · [sljitNativeMIPS_common.c:4560](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-4560) · [sljitNativePPC_common.c:3432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-3432) · [sljitNativeRISCV_common.c:4782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4782) · [sljitNativeS390X.c:4777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4777) · [sljitNativeX86_common.c:5342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-5342)

Source: [sljitLir.h:2463](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2463) · [sljitLir.h:2465](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2465)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2465)


<a id="method-capi_bada82f2c1c0695b"></a>
## `sljit_emit_op_custom`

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

Any instruction can be inserted into the instruction stream by sljit_emit_op_custom. It has a similar purpose as inline assembly. The size parameter must match to the instruction size of the target architecture:

x86: 0 < size <= 15, the instruction argument can be byte aligned.
Thumb2: if size == 2, the instruction argument must be 2 byte aligned.
if size == 4, the instruction argument must be 4 byte aligned.
s390x: size can be 2, 4, or 6, the instruction argument can be byte aligned.
Otherwise: size must be 4 and instruction argument must be 4 byte aligned.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_op_custom`](../code.lm2#L853):**

```lm2
code\jit\sljit\sljit_emit_op_custom(input_compiler input_instruction input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:2337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2337) · [sljitNativeARM_32.c:2774](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2774) · [sljitNativeARM_64.c:2031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2031) · [sljitNativeARM_T2_32.c:2340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2340) · [sljitNativeLOONGARCH_64.c:2312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2312) · [sljitNativeMIPS_common.c:2982](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-2982) · [sljitNativePPC_common.c:2269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2269) · [sljitNativeRISCV_common.c:3041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3041) · [sljitNativeS390X.c:3299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3299) · [sljitNativeX86_common.c:3214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3214)

Source: [sljitLir.h:2529](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2529) · [sljitLir.h:2540](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2540)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op_custom](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2540)


<a id="method-capi_505ea03dc1f47d16"></a>
## `sljit_emit_op_dst`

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

Copies the return address into dst. The return address is the address where the execution continues after the called function returns (see: sljit_emit_return / sljit_emit_return_void). Flags: - (does not modify flags)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_op_dst`](../code.lm2#L1433):**

```lm2
code\jit\sljit\sljit_emit_op_dst(input_compiler input_op input_dst input_dstw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:2299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2299) · [sljitNativeARM_32.c:2715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2715) · [sljitNativeARM_64.c:1989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1989) · [sljitNativeARM_T2_32.c:2281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2281) · [sljitNativeLOONGARCH_64.c:2268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2268) · [sljitNativeMIPS_common.c:2936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-2936) · [sljitNativePPC_common.c:2228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2228) · [sljitNativeRISCV_common.c:2997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-2997) · [sljitNativeS390X.c:3252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3252) · [sljitNativeX86_common.c:3177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3177)

Source: [sljitLir.h:1532](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1532) · [sljitLir.h:1538](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1538)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op_dst](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1538)


<a id="method-capi_74952049f64c7b61"></a>
## `sljit_emit_op_flags`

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

Perform an operation using the conditional flags as the second argument. Type must always be between SLJIT_EQUAL and SLJIT_ORDERED_LESS_EQUAL. The value represented by the type is 1, if the condition represented by type is fulfilled, and 0 otherwise.

When op is SLJIT_MOV or SLJIT_MOV32:
Set dst to the value represented by the type (0 or 1).
Flags: - (does not modify flags)
When op is SLJIT_AND, SLJIT_AND32, SLJIT_OR, SLJIT_OR32, SLJIT_XOR, or SLJIT_XOR32
Performs the binary operation using dst as the first, and the value
represented by type as the second argument. Result is written into dst.
Flags: Z (may destroy flags)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_op_flags`](../code.lm2#L1513):**

```lm2
code\jit\sljit\sljit_emit_op_flags(input_compiler input_op input_dst input_dstw input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:2983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2983) · [sljitNativeARM_32.c:3692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3692) · [sljitNativeARM_64.c:2662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2662) · [sljitNativeARM_T2_32.c:3235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-3235) · [sljitNativeLOONGARCH_64.c:3065](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3065) · [sljitNativeMIPS_common.c:3792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-3792) · [sljitNativePPC_common.c:2801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2801) · [sljitNativeRISCV_common.c:3753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3753) · [sljitNativeS390X.c:3858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3858) · [sljitNativeX86_common.c:3726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3726)

Source: [sljitLir.h:1939](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1939) · [sljitLir.h:1951](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1951)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op_flags](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1951)


<a id="method-capi_b018c06c5401ee25"></a>
## `sljit_emit_op_src`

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

Prefetch a value which is only used once (and can be discarded afterwards) Note: same as SLJIT_PREFETCH_L1 if the target CPU does not support this instruction form. Note: this instruction never fails, even if the memory address is invalid. Flags: - (does not modify flags)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_op_src`](../code.lm2#L1467):**

```lm2
code\jit\sljit\sljit_emit_op_src(input_compiler input_op input_src input_srcw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:2245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2245) · [sljitNativeARM_32.c:2684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2684) · [sljitNativeARM_64.c:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1948) · [sljitNativeARM_T2_32.c:2251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2251) · [sljitNativeLOONGARCH_64.c:2226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2226) · [sljitNativeMIPS_common.c:2903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-2903) · [sljitNativePPC_common.c:2199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2199) · [sljitNativeRISCV_common.c:2969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-2969) · [sljitNativeS390X.c:3217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3217) · [sljitNativeX86_common.c:3150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3150)

Source: [sljitLir.h:1518](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1518) · [sljitLir.h:1525](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1525)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_op_src](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1525)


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

**Call shape [`sljit_emit_return`](../code.lm2#L1475):**

```lm2
code\jit\sljit\sljit_emit_return(input_compiler input_op input_src input_srcw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sljitLir.c:3533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3533)

Source: [sljitLir.h:967](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L967)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_return](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L967)


<a id="method-capi_37a2c9f6df6f1bf7"></a>
## `sljit_emit_return_to`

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

Restores the saved registers and free the stack area, then the execution continues from the address specified by the source operand. This operation is similar to sljit_emit_return, but it ignores the return address. The code where the exection continues should use the same context as the caller function (see sljit_set_context). A word (pointer) value can be passed in the SLJIT_RETURN_REG register. This function can be used to jump to exception handlers.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_return_to`](../code.lm2#L1735):**

```lm2
code\jit\sljit\sljit_emit_return_to(input_compiler input_src input_srcw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-914) · [sljitNativeARM_32.c:1644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-1644) · [sljitNativeARM_64.c:1580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1580) · [sljitNativeARM_T2_32.c:1846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-1846) · [sljitNativeLOONGARCH_64.c:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-1105) · [sljitNativeMIPS_common.c:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-1314) · [sljitNativePPC_common.c:1107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-1107) · [sljitNativeRISCV_common.c:1426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-1426) · [sljitNativeS390X.c:1891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-1891) · [sljitNativeX86_32.c:647](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=en#line-647) · [sljitNativeX86_64.c:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=en#line-760)

Source: [sljitLir.h:970](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L970) · [sljitLir.h:978](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L978)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_return_to](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L978)


<a id="method-capi_f57e898c45e43f9c"></a>
## `sljit_emit_return_void`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_emit_return_void ( struct sljit_compiler * compiler )
```

Return to the caller function. The sljit_emit_return_void function does not return with any value. The sljit_emit_return function returns with a single value loaded from its source operand. The load operation can be between SLJIT_MOV and SLJIT_MOV_P (see sljit_emit_op1) and SLJIT_MOV_F32/SLJIT_MOV_F64 (see sljit_emit_fop1) depending on the return value specified by sljit_emit_enter/sljit_set_context.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_return_void`](../code.lm2#L1948):**

```lm2
code\jit\sljit\sljit_emit_return_void(input_compiler)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-905) · [sljitNativeARM_32.c:1636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-1636) · [sljitNativeARM_64.c:1570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1570) · [sljitNativeARM_T2_32.c:1838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-1838) · [sljitNativeLOONGARCH_64.c:1096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-1096) · [sljitNativeMIPS_common.c:1301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-1301) · [sljitNativePPC_common.c:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-1098) · [sljitNativeRISCV_common.c:1417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-1417) · [sljitNativeS390X.c:1882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-1882) · [sljitNativeX86_32.c:634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=en#line-634) · [sljitNativeX86_64.c:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=en#line-749)

Source: [sljitLir.h:958](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L958) · [sljitLir.h:965](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L965)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_return_void](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L965)


<a id="method-capi_710286f6686cd228"></a>
## `sljit_emit_select`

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

Emit a conditional select instruction which moves src1 to dst_reg, if the conditional flag is set, or src2_reg to dst_reg otherwise. The conditional flag should be set before executing the select instruction unless SLJIT_COMPARE_SELECT is specified.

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

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_select`](../code.lm2#L1415):**

```lm2
code\jit\sljit\sljit_emit_select(input_compiler input_type input_dst_reg input_src1 input_src1w input_src2_reg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:3035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-3035) · [sljitNativeARM_32.c:3733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-3733) · [sljitNativeARM_64.c:2710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2710) · [sljitNativeARM_T2_32.c:3288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-3288) · [sljitNativeLOONGARCH_64.c:3154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3154) · [sljitNativeMIPS_common.c:3944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-3944) · [sljitNativePPC_common.c:2957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2957) · [sljitNativeRISCV_common.c:3844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3844) · [sljitNativeS390X.c:3929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3929) · [sljitNativeX86_32.c:1253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=en#line-1253) · [sljitNativeX86_64.c:1027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=en#line-1027)

Source: [sljitLir.h:1961](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1961) · [sljitLir.h:1995](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1995)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_select](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1995)


<a id="method-capi_32703b839d146144"></a>
## `sljit_emit_shift_into`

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

The src3 operand contains a non-zero value. Improves the generated code on certain architectures, which provides a small performance improvement.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_shift_into`](../code.lm2#L1110):**

```lm2
code\jit\sljit\sljit_emit_shift_into(input_compiler input_op input_dst_reg input_src1_reg input_src2_reg input_src3 input_src3w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:2101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2101) · [sljitNativeARM_32.c:2587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2587) · [sljitNativeARM_64.c:1831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1831) · [sljitNativeARM_T2_32.c:2146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2146) · [sljitNativeLOONGARCH_64.c:2101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2101) · [sljitNativeMIPS_common.c:2768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-2768) · [sljitNativePPC_common.c:2040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2040) · [sljitNativeRISCV_common.c:2816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-2816) · [sljitNativeS390X.c:3030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3030) · [sljitNativeX86_common.c:2840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-2840)

Source: [sljitLir.h:1459](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1459) · [sljitLir.h:1464](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1464)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_shift_into](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1464)


<a id="method-capi_24434f760eb220a0"></a>
## `sljit_emit_simd_extend`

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

Extend elements and stores them in a vector register. The extension operation increases the size of the elements (e.g. from 16 bit to 64 bit). For integer values, the extension can be signed or unsigned.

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

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_simd_extend`](../code.lm2#L1342):**

```lm2
code\jit\sljit\sljit_emit_simd_extend(input_compiler input_type input_vreg input_src input_srcw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitLir.c:3843](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3843) · [sljitNativeARM_32.c:4543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4543) · [sljitNativeARM_64.c:3321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3321) · [sljitNativeARM_T2_32.c:4220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-4220) · [sljitNativeLOONGARCH_64.c:3645](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3645) · [sljitNativeRISCV_common.c:4569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4569) · [sljitNativeS390X.c:4433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4433) · [sljitNativeX86_common.c:4785](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-4785)

Source: [sljitLir.h:2295](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2295) · [sljitLir.h:2313](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2313)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_simd_extend](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2313)


<a id="method-capi_f4e79027b1601892"></a>
## `sljit_emit_simd_lane_mov`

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

Moves data between a vector register lane and a register or memory. If the srcdst argument is a register, it must be a floating point register when SLJIT_SIMD_FLOAT is specified, or a general purpose register otherwise.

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

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_simd_lane_mov`](../code.lm2#L1225):**

```lm2
code\jit\sljit\sljit_emit_simd_lane_mov(input_compiler input_type input_vreg input_lane_index input_srcdst input_srcdstw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitLir.c:3812](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3812) · [sljitNativeARM_32.c:4377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4377) · [sljitNativeARM_64.c:3199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3199) · [sljitNativeARM_T2_32.c:4054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-4054) · [sljitNativeLOONGARCH_64.c:3471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3471) · [sljitNativeRISCV_common.c:4436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4436) · [sljitNativeS390X.c:4270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4270) · [sljitNativeX86_common.c:4212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-4212)

Source: [sljitLir.h:2234](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2234) · [sljitLir.h:2261](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2261)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_simd_lane_mov](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2261)


<a id="method-capi_35d416cd69e0bd0f"></a>
## `sljit_emit_simd_lane_replicate`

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

Replicates a scalar value from a lane to all lanes of a vector register.

If the operation is not supported, it returns with
SLJIT_ERR_UNSUPPORTED. If SLJIT_SIMD_TEST is passed,
it does not emit any instructions.

type must be a combination of SLJIT_SIMD_* options
except SLJIT_SIMD_STORE.
vreg is the destination vector register of the operation
src is the vector register which lane is replicated
src_lane_index is the lane index of the src register

Flags: - (does not modify flags)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_simd_lane_replicate`](../code.lm2#L1148):**

```lm2
code\jit\sljit\sljit_emit_simd_lane_replicate(input_compiler input_type input_vreg input_src input_src_lane_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitLir.c:3828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3828) · [sljitNativeARM_32.c:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4494) · [sljitNativeARM_64.c:3289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3289) · [sljitNativeARM_T2_32.c:4171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-4171) · [sljitNativeLOONGARCH_64.c:3612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3612) · [sljitNativeRISCV_common.c:4542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4542) · [sljitNativeS390X.c:4410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4410) · [sljitNativeX86_common.c:4547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-4547)

Source: [sljitLir.h:2265](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2265) · [sljitLir.h:2280](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2280)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_simd_lane_replicate](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2280)


<a id="method-capi_fe406532e63186fd"></a>
## `sljit_emit_simd_mov`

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

Moves data between a vector register and memory.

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

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_simd_mov`](../code.lm2#L1370):**

```lm2
code\jit\sljit\sljit_emit_simd_mov(input_compiler input_type input_vreg input_srcdst input_srcdstw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitLir.c:3782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3782) · [sljitNativeARM_32.c:4124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4124) · [sljitNativeARM_64.c:2987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2987) · [sljitNativeARM_T2_32.c:3801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-3801) · [sljitNativeLOONGARCH_64.c:3365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3365) · [sljitNativeRISCV_common.c:4309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4309) · [sljitNativeS390X.c:4144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4144) · [sljitNativeX86_common.c:3902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3902)

Source: [sljitLir.h:2183](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2183) · [sljitLir.h:2201](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2201)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_simd_mov](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2201)


<a id="method-capi_44249766b2c6bf1a"></a>
## `sljit_emit_simd_op2`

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

Perform simd operations using vector registers.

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

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_simd_op2`](../code.lm2#L1204):**

```lm2
code\jit\sljit\sljit_emit_simd_op2(input_compiler input_type input_dst_vreg input_src1_vreg input_src2 input_src2w)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitLir.c:3873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3873) · [sljitNativeARM_32.c:4685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4685) · [sljitNativeARM_64.c:3463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3463) · [sljitNativeARM_T2_32.c:4362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-4362) · [sljitNativeLOONGARCH_64.c:3759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3759) · [sljitNativeRISCV_common.c:4666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4666) · [sljitNativeS390X.c:4547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4547) · [sljitNativeX86_common.c:4974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-4974)

Source: [sljitLir.h:2346](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2346) · [sljitLir.h:2361](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2361)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_simd_op2](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2361)


<a id="method-capi_62fad6277fa678c6"></a>
## `sljit_emit_simd_replicate`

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

Replicates a scalar value to all lanes of a vector register.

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

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_simd_replicate`](../code.lm2#L1352):**

```lm2
code\jit\sljit\sljit_emit_simd_replicate(input_compiler input_type input_vreg input_src input_srcw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitLir.c:3797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3797) · [sljitNativeARM_32.c:4277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4277) · [sljitNativeARM_64.c:3135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3135) · [sljitNativeARM_T2_32.c:3954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-3954) · [sljitNativeLOONGARCH_64.c:3413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3413) · [sljitNativeRISCV_common.c:4378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4378) · [sljitNativeS390X.c:4188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4188) · [sljitNativeX86_common.c:3961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3961)

Source: [sljitLir.h:2205](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2205) · [sljitLir.h:2223](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2223)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_simd_replicate](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2223)


<a id="method-capi_df1a6fd74c14c05f"></a>
## `sljit_emit_simd_sign`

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

Extract the highest bit (usually the sign bit) from each elements of a vector.

If the operation is not supported, it returns with
SLJIT_ERR_UNSUPPORTED. If SLJIT_SIMD_TEST is passed,
it does not emit any instructions.

type must be a combination of SLJIT_SIMD_* and SLJIT_32
options except SLJIT_SIMD_LOAD
vreg is the source vector register of the operation
dst is the destination operand

Flags: - (does not modify flags)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_emit_simd_sign`](../code.lm2#L1323):**

```lm2
code\jit\sljit\sljit_emit_simd_sign(input_compiler input_type input_vreg input_dst input_dstw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitLir.c:3858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3858) · [sljitNativeARM_32.c:4608](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4608) · [sljitNativeARM_64.c:3386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3386) · [sljitNativeARM_T2_32.c:4285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-4285) · [sljitNativeLOONGARCH_64.c:3712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3712) · [sljitNativeRISCV_common.c:4635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4635) · [sljitNativeS390X.c:4493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4493) · [sljitNativeX86_common.c:4860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-4860)

Source: [sljitLir.h:2317](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2317) · [sljitLir.h:2331](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2331)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_emit_simd_sign](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2331)


<a id="method-capi_9501204662de9933"></a>
## `sljit_free_code`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `code` | `@` | Generated executable code allocation to release. † |
| `exec_allocator_data` | `@` | Custom context forwarded to the executable-memory allocator. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_free_code ( void * code , void * exec_allocator_data )
```

Free executable code.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_free_code`](../code.lm2#L1934):**

```lm2
code\jit\sljit\sljit_free_code(input_code input_exec_allocator_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sljitLir.c:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-624)

Source: [sljitLir.h:733](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L733) · [sljitLir.h:735](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L735)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_free_code](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L735)


<a id="method-capi_7dfaf473734e3b73"></a>
## `sljit_free_compiler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_free_compiler ( struct sljit_compiler * compiler )
```

Frees everything except the compiled machine code.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_free_compiler`](../code.lm2#L1958):**

```lm2
code\jit\sljit\sljit_free_compiler(input_compiler)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sljitLir.c:591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-591)

Source: [sljitLir.h:672](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L672) · [sljitLir.h:673](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L673)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_free_compiler](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L673)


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

**Call shape [`sljit_free_stack`](../code.lm2#L1792):**

```lm2
code\jit\sljit\sljit_free_stack(input_stack input_allocator_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitUtils.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=en#line-220) · [sljitUtils.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=en#line-245) · [sljitUtils.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=en#line-255)

Source: [sljitLir.h:2717](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2717)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_free_stack](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2717)


<a id="method-capi_56bef411404977c5"></a>
## `sljit_free_unused_memory_exec`

### Arguments

No arguments.

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_free_unused_memory_exec ( void )
```

Free unused executable memory. The allocator keeps some free memory around to reduce the number of OS executable memory allocations. This improves performance since these calls are costly. However it is sometimes desired to free all unused memory regions, e.g. before the application terminates.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_free_unused_memory_exec`](../code.lm2#L1899):**

```lm2
code\jit\sljit\sljit_free_unused_memory_exec()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation — source variants:** [sljitExecAllocatorCore.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2Fallocator_src%2FsljitExecAllocatorCore.c&lang=en#line-297) · [sljitWXExecAllocatorPosix.c:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2Fallocator_src%2FsljitWXExecAllocatorPosix.c&lang=en#line-141) · [sljitWXExecAllocatorWindows.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2Fallocator_src%2FsljitWXExecAllocatorWindows.c&lang=en#line-99)

Source: [sljitLir.h:2776](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2776) · [sljitLir.h:2781](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2781)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_free_unused_memory_exec](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2781)


<a id="method-capi_19caaac27d8c7c51"></a>
## `sljit_generate_code`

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

Create executable code from the instruction stream. This is the final step of the code generation, and no more instructions can be emitted after this call.

options is the combination of SLJIT_GENERATE_CODE_* bits
exec_allocator_data is passed to SLJIT_MALLOC_EXEC and
SLJIT_MALLOC_FREE functions

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void *`.

**Call shape [`sljit_generate_code`](../code.lm2#L924):**

```lm2
code\jit\sljit\sljit_generate_code(input_compiler input_options input_exec_allocator_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-440) · [sljitNativeARM_32.c:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-865) · [sljitNativeARM_64.c:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-519) · [sljitNativeARM_T2_32.c:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-611) · [sljitNativeLOONGARCH_64.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-687) · [sljitNativeMIPS_common.c:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-733) · [sljitNativePPC_common.c:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-609) · [sljitNativeRISCV_common.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-911) · [sljitNativeS390X.c:1406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-1406) · [sljitNativeX86_common.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-919)

Source: [sljitLir.h:724](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L724) · [sljitLir.h:731](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L731)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_generate_code](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L731)


<a id="method-capi_b9a63a4225f0c477"></a>
## `sljit_get_compiler_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |

**LMX result type:** `sljit_s32`.

```c
static SLJIT_INLINE sljit_s32 sljit_get_compiler_error ( struct sljit_compiler * compiler )
```

Returns the current error code. If an error occurres, future calls which uses the same compiler argument returns early with the same error code. Thus there is no need for checking the error after every call, it is enough to do it after the code is compiled. Removing these checks increases the performance of the compiling process.

**Native result:** `SLJIT_INLINE sljit_s32`.

**Call shape [`sljit_get_compiler_error`](../code.lm2#L2033):**

```lm2
code\jit\sljit\sljit_get_compiler_error(input_compiler)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sljitLir.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-680)

Source: [sljitLir.h:675](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L675) · [sljitLir.h:680](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L680)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_compiler_error](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L680)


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

**Call shape [`sljit_get_const_addr`](../code.lm2#L2076):**

```lm2
code\jit\sljit\sljit_get_const_addr(input_const_)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sljitLir.h:2488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2488)

Source: [sljitLir.h:2488](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2488)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_const_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2488)


<a id="method-capi_37f7766a0f632dd7"></a>
## `sljit_get_executable_offset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |

**LMX result type:** `sljit_sw`.

```c
static SLJIT_INLINE sljit_sw sljit_get_executable_offset ( struct sljit_compiler * compiler )
```

When the protected executable allocator is used the JIT code is mapped twice. The first mapping has read/write and the second mapping has read/exec permissions. This function returns with the relative offset of the executable mapping using the writable mapping as the base after the machine code is successfully generated. The returned value is always 0 for the normal executable allocator, since it uses only one mapping with read/write/exec permissions. Dynamic code modifications requires this value.

Before a successful code generation, this function returns with 0.

**Native result:** `SLJIT_INLINE sljit_sw`.

**Call shape [`sljit_get_executable_offset`](../code.lm2#L2046):**

```lm2
code\jit\sljit\sljit_get_executable_offset(input_compiler)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sljitLir.h:746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-746)

Source: [sljitLir.h:737](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L737) · [sljitLir.h:746](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L746)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_executable_offset](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L746)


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

**Call shape [`sljit_get_first_const`](../code.lm2#L2000):**

```lm2
code\jit\sljit\sljit_get_first_const(input_compiler)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sljitLir.h:2579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2579)

Source: [sljitLir.h:2579](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2579)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_first_const](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2579)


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

**Call shape [`sljit_get_first_jump`](../code.lm2#L2009):**

```lm2
code\jit\sljit\sljit_get_first_jump(input_compiler)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sljitLir.h:2578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2578)

Source: [sljitLir.h:2578](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2578)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_first_jump](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2578)


<a id="method-capi_d095412b00b097f6"></a>
## `sljit_get_first_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |

**LMX result type:** `@struct_sljit_label`.

```c
static SLJIT_INLINE struct sljit_label * sljit_get_first_label ( struct sljit_compiler * compiler )
```

Label/jump/const enumeration functions. The items in each group are enumerated in creation order. Serialization / deserialization preserves this order for each group. For example the fifth label after deserialization refers to the same machine code location as the fifth label before the serialization.

**Native result:** `SLJIT_INLINE struct sljit_label *`.

**Call shape [`sljit_get_first_label`](../code.lm2#L2021):**

```lm2
code\jit\sljit\sljit_get_first_label(input_compiler)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sljitLir.h:2577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2577)

Source: [sljitLir.h:2572](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2572) · [sljitLir.h:2577](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2577)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_first_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2577)


<a id="method-capi_406080f344b99a1e"></a>
## `sljit_get_generated_code_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |

**LMX result type:** `sljit_uw`.

```c
static SLJIT_INLINE sljit_uw sljit_get_generated_code_size ( struct sljit_compiler * compiler )
```

The executable memory consumption of the generated code can be retrieved by this function. The returned value can be used for statistical purposes.

Before a successful code generation, this function returns with 0.

**Native result:** `SLJIT_INLINE sljit_uw`.

**Call shape [`sljit_get_generated_code_size`](../code.lm2#L2057):**

```lm2
code\jit\sljit\sljit_get_generated_code_size(input_compiler)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sljitLir.h:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-752)

Source: [sljitLir.h:748](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L748) · [sljitLir.h:752](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L752)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_generated_code_size](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L752)


<a id="method-capi_aee8914cb283a0d3"></a>
## `sljit_get_jump_addr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Generated jump or call whose target can be assigned. † |

**LMX result type:** `sljit_uw`.

```c
static SLJIT_INLINE sljit_uw sljit_get_jump_addr ( struct sljit_jump * jump )
```

Returns the address of jump and const instructions after sljit_generate_code is called, and before the compiler is freed by sljit_free_compiler. It is recommended to save these addresses elsewhere before sljit_free_compiler is called.

**Native result:** `SLJIT_INLINE sljit_uw`.

**Call shape [`sljit_get_jump_addr`](../code.lm2#L2129):**

```lm2
code\jit\sljit\sljit_get_jump_addr(input_jump)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sljitLir.h:2487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2487)

Source: [sljitLir.h:2483](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2483) · [sljitLir.h:2487](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2487)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_jump_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2487)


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

**Call shape [`sljit_get_label_abs_addr`](../code.lm2#L2165):**

```lm2
code\jit\sljit\sljit_get_label_abs_addr(input_label)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [sljitLir.h:2478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2478) · [sljitLir.h:2480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2480)

Source: [sljitLir.h:2478](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2478)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_label_abs_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2478)


<a id="method-capi_1d168eeab7ab7dd9"></a>
## `sljit_get_label_addr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `label` | `@struct_sljit_label` | Label marking a position in the generated instruction stream. † |

**LMX result type:** `sljit_uw`.

```c
static SLJIT_INLINE sljit_uw sljit_get_label_addr ( struct sljit_label * label )
```

Returns the address of a label after sljit_generate_code is called, and before the compiler is freed by sljit_free_compiler. It is recommended to save these addresses elsewhere before sljit_free_compiler is called.

The address returned by sljit_get_label_addr is suitable for a jump/call
target, and the address returned by sljit_get_label_abs_addr is suitable
for reading memory.

**Native result:** `SLJIT_INLINE sljit_uw`.

**Call shape [`sljit_get_label_addr`](../code.lm2#L2172):**

```lm2
code\jit\sljit\sljit_get_label_addr(input_label)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sljitLir.h:2476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2476)

Source: [sljitLir.h:2468](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2468) · [sljitLir.h:2476](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2476)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_label_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2476)


<a id="method-capi_3e1db3cf0361fb88"></a>
## `sljit_get_label_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `label` | `@struct_sljit_label` | Label marking a position in the generated instruction stream. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_uw`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_uw sljit_get_label_index ( struct sljit_label * label )
```

A number starting from 0 is assigned to each label, which represents its creation index. The first label created by the compiler has index 0, the second one has index 1, the third one has index 2, and so on. The returned value is unspecified after sljit_generate_code() is called.

It is recommended to use this function to get the creation index
of a label, since sljit_emit_label() may return with the last label,
if no code is generated since the last sljit_emit_label() call.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_uw`.

**Call shape [`sljit_get_label_index`](../code.lm2#L2156):**

```lm2
code\jit\sljit\sljit_get_label_index(input_label)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sljitSerialize.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=en#line-30)

Source: [sljitLir.h:2585](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2585) · [sljitLir.h:2594](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2594)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_label_index](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2594)


<a id="method-capi_a59a49327611f990"></a>
## `sljit_get_local_base`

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

Copies the base address of SLJIT_SP + offset to dst. The offset can represent the starting address of a value in the local data (stack). The offset is not limited by the local data limits, it can be any value. For example if an array of bytes are stored on the stack from offset 0x40, and R0 contains the offset of an array item plus 0x120, this item can be changed by two SLJIT instructions:

sljit_get_local_base(compiler, SLJIT_R1, 0, 0x40 - 0x120);
sljit_emit_op1(compiler, SLJIT_MOV_U8, SLJIT_MEM2(SLJIT_R1, SLJIT_R0), 0, SLJIT_IMM, 0x5);

Flags: - (may destroy flags)

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_get_local_base`](../code.lm2#L1754):**

```lm2
code\jit\sljit\sljit_get_local_base(input_compiler input_dst input_dstw input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitLir.c:3893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3893) · [sljitNativeARM_64.c:3669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3669) · [sljitNativeX86_common.c:5225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-5225)

Source: [sljitLir.h:2427](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2427) · [sljitLir.h:2438](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2438)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_local_base](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2438)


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

**Call shape [`sljit_get_next_const`](../code.lm2#L2067):**

```lm2
code\jit\sljit\sljit_get_next_const(input_const_)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sljitLir.h:2583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2583)

Source: [sljitLir.h:2583](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2583)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_next_const](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2583)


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

**Call shape [`sljit_get_next_jump`](../code.lm2#L2086):**

```lm2
code\jit\sljit\sljit_get_next_jump(input_jump)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sljitLir.h:2582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2582)

Source: [sljitLir.h:2582](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2582)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_next_jump](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2582)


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

**Call shape [`sljit_get_next_label`](../code.lm2#L2144):**

```lm2
code\jit\sljit\sljit_get_next_label(input_label)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sljitLir.h:2581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2581)

Source: [sljitLir.h:2581](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2581)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_next_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2581)


<a id="method-capi_33ffb3378d7e33f7"></a>
## `sljit_get_platform_name`

### Arguments

No arguments.

**LMX result type:** `@SLJIT_API_FUNC_ATTRIBUTE_const_char`.

```c
SLJIT_API_FUNC_ATTRIBUTE const char * sljit_get_platform_name ( void )
```

Get the human readable name of the platform. Can be useful on platforms like ARM, where ARM and Thumb2 functions can be mixed, and it is useful to know the type of the code generator.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE const char *`.

**Call shape [`sljit_get_platform_name`](../code.lm2#L1909):**

```lm2
code\jit\sljit\sljit_get_platform_name()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation — source variants:** [sljitNativeALPHA_64.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-33) · [sljitNativeARM_32.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-33) · [sljitNativeARM_64.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-33) · [sljitNativeARM_T2_32.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-27) · [sljitNativeLOONGARCH_64.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-27) · [sljitNativeMIPS_common.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-38) · [sljitNativePPC_common.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-27) · [sljitNativeRISCV_common.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-157) · [sljitNativeS390X.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-36) · [sljitNativeX86_common.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-27)

Source: [sljitLir.h:2668](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2668) · [sljitLir.h:2671](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2671)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_platform_name](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2671)


<a id="method-capi_c1043f8d4f46cc27"></a>
## `sljit_get_register_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `sljit_s32` | Register class: general-purpose, floating-point or a supported SIMD width. † |
| `reg` | `sljit_s32` | Abstract SLJIT register identifier to translate to a native register number. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_get_register_index ( sljit_s32 type , sljit_s32 reg )
```

The following function is a helper function for sljit_emit_op_custom. It returns with the real machine register index ( >=0 ) of any registers.

When type is SLJIT_GP_REGISTER:
reg must be an SLJIT_R(i), SLJIT_S(i), or SLJIT_SP register

When type is SLJIT_FLOAT_REGISTER:
reg must be an SLJIT_FR(i) or SLJIT_FS(i) register

When type is SLJIT_SIMD_REG_64 / 128 / 256 / 512 :
reg must be an SLJIT_FR(i) or SLJIT_FS(i) register

Note: it returns with -1 for unknown registers, such as virtual
registers on x86-32 or unsupported simd registers.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_get_register_index`](../code.lm2#L2225):**

```lm2
code\jit\sljit\sljit_get_register_index(input_type input_reg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:2327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-2327) · [sljitNativeARM_32.c:2758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-2758) · [sljitNativeARM_64.c:2018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-2018) · [sljitNativeARM_T2_32.c:2324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-2324) · [sljitNativeLOONGARCH_64.c:2299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-2299) · [sljitNativeMIPS_common.c:2969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-2969) · [sljitNativePPC_common.c:2256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-2256) · [sljitNativeRISCV_common.c:3028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-3028) · [sljitNativeS390X.c:3286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-3286) · [sljitNativeX86_common.c:3196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-3196)

Source: [sljitLir.h:2512](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2512) · [sljitLir.h:2527](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2527)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_get_register_index](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2527)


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

**Call shape [`sljit_has_cpu_feature`](../code.lm2#L2212):**

```lm2
code\jit\sljit\sljit_has_cpu_feature(input_feature_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-574) · [sljitNativeARM_32.c:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-1164) · [sljitNativeARM_64.c:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-638) · [sljitNativeARM_T2_32.c:733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-733) · [sljitNativeLOONGARCH_64.c:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-826) · [sljitNativeMIPS_common.c:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-880) · [sljitNativePPC_common.c:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-772) · [sljitNativeRISCV_common.c:1079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-1079) · [sljitNativeS390X.c:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-1650) · [sljitNativeX86_common.c:1032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-1032)

Source: [sljitLir.h:816](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L816)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_has_cpu_feature](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L816)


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

**Call shape [`sljit_jump_get_label`](../code.lm2#L2117):**

```lm2
code\jit\sljit\sljit_jump_get_label(input_jump)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sljitLir.h:2601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2601)

Source: [sljitLir.h:2601](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2601)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_jump_get_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2601)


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

**Call shape [`sljit_jump_get_target`](../code.lm2#L2134):**

```lm2
code\jit\sljit\sljit_jump_get_target(input_jump)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [sljitLir.h:2603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=en#line-2603)

Source: [sljitLir.h:2603](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2603)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_jump_get_target](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2603)


<a id="method-capi_2fd3eb74e4e623bc"></a>
## `sljit_jump_has_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Generated jump or call whose target can be assigned. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`.

```c
SLJIT_API_FUNC_ATTRIBUTE sljit_s32 sljit_jump_has_label ( struct sljit_jump * jump )
```

The sljit_jump_has_label() and sljit_jump_has_target() functions returns non-zero value if a label or target is set for the jump respectively. Both may return with a zero value. The other two functions return the value assigned to the jump.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_jump_has_label`](../code.lm2#L2098):**

```lm2
code\jit\sljit\sljit_jump_has_label(input_jump)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sljitSerialize.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=en#line-35)

Source: [sljitLir.h:2596](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2596) · [sljitLir.h:2600](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2600)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_jump_has_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2600)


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

**Call shape [`sljit_jump_has_target`](../code.lm2#L2103):**

```lm2
code\jit\sljit\sljit_jump_has_target(input_jump)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sljitSerialize.c:40](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=en#line-40)

Source: [sljitLir.h:2602](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2602)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_jump_has_target](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2602)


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

**Call shape [`sljit_jump_is_mov_addr`](../code.lm2#L2108):**

```lm2
code\jit\sljit\sljit_jump_is_mov_addr(input_jump)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sljitSerialize.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=en#line-45)

Source: [sljitLir.h:2604](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2604)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_jump_is_mov_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2604)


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

**Call shape [`sljit_read_only_buffer_end_writing`](../code.lm2#L1872):**

```lm2
code\jit\sljit\sljit_read_only_buffer_end_writing(input_addr input_size input_executable_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sljitLir.c:3918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3918)

Source: [sljitLir.h:2499](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2499)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_read_only_buffer_end_writing](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2499)


<a id="method-capi_ce2eda03dea317c4"></a>
## `sljit_read_only_buffer_start_writing`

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

Only a single buffer is writable at a time, so sljit_read_only_buffer_end_writing() must be called before sljit_read_only_buffer_start_writing() is called again.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void *`.

**Call shape [`sljit_read_only_buffer_start_writing`](../code.lm2#L1887):**

```lm2
code\jit\sljit\sljit_read_only_buffer_start_writing(input_addr input_size input_executable_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sljitLir.c:3909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-3909)

Source: [sljitLir.h:2496](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2496) · [sljitLir.h:2498](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2498)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_read_only_buffer_start_writing](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2498)


<a id="method-capi_e2201e439a5d8198"></a>
## `sljit_serialize_compiler`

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

Serialize the internal structure of the compiler into a buffer. If the serialization is successful, the returned value is a newly allocated buffer which is allocated by the memory allocator assigned to the compiler. Otherwise the returned value is NULL. Unlike sljit_generate_code(), serialization does not modify the internal state of the compiler, so the code generation can be continued.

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

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_uw *`.

**Call shape [`sljit_serialize_compiler`](../code.lm2#L941):**

```lm2
code\jit\sljit\sljit_serialize_compiler(input_compiler input_options input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sljitSerialize.c:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=en#line-129)

Source: [sljitLir.h:2612](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2612) · [sljitLir.h:2634](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2634)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_serialize_compiler](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2634)


<a id="method-capi_7c032810fffdca05"></a>
## `sljit_set_compiler_memory_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_compiler_memory_error ( struct sljit_compiler * compiler )
```

Sets the compiler error code to SLJIT_ERR_ALLOC_FAILED except if an error was detected before. After the error code is set the compiler behaves as if the allocation failure happened during an SLJIT function call. This can greatly simplify error checking, since it is enough to check the compiler status after the code is compiled.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_set_compiler_memory_error`](../code.lm2#L1966):**

```lm2
code\jit\sljit\sljit_set_compiler_memory_error(input_compiler)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sljitLir.c:618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-618)

Source: [sljitLir.h:682](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L682) · [sljitLir.h:688](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L688)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_set_compiler_memory_error](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L688)


<a id="method-capi_2cd05aab0b797262"></a>
## `sljit_set_const`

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

The op opcode must be set to the same value that was passed to sljit_emit_const.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_set_const`](../code.lm2#L1827):**

```lm2
code\jit\sljit\sljit_set_const(input_addr input_op input_new_constant input_executable_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:3639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-3639) · [sljitNativeARM_32.c:4933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4933) · [sljitNativeARM_64.c:3820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3820) · [sljitNativeARM_T2_32.c:4601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-4601) · [sljitNativeLOONGARCH_64.c:4085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-4085) · [sljitNativeMIPS_common.c:4602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-4602) · [sljitNativePPC_common.c:3474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-3474) · [sljitNativeRISCV_common.c:4824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-4824) · [sljitNativeS390X.c:4729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4729) · [sljitNativeX86_common.c:5418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-5418)

Source: [sljitLir.h:2493](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2493) · [sljitLir.h:2494](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2494)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_set_const](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2494)


<a id="method-capi_0e16c90d30ed64b3"></a>
## `sljit_set_context`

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

The SLJIT compiler has a current context (which contains the local stack space size, number of used registers, etc.) which is initialized by sljit_emit_enter. Several functions (such as sljit_emit_return) requires this context to be able to generate the appropriate code. However, some code fragments (compiled separately) may have no normal entry point so their context is unknown to the compiler.

sljit_set_context and sljit_emit_enter have the same arguments,
but sljit_set_context does not generate any machine code.

Note: every call of sljit_emit_enter and sljit_set_context overwrites
the previous context.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_s32`.

**Call shape [`sljit_set_context`](../code.lm2#L1183):**

```lm2
code\jit\sljit\sljit_set_context(input_compiler input_options input_arg_types input_scratches input_saveds input_local_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-835) · [sljitNativeARM_32.c:1464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-1464) · [sljitNativeARM_64.c:1456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-1456) · [sljitNativeARM_T2_32.c:1646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-1646) · [sljitNativeLOONGARCH_64.c:1021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-1021) · [sljitNativeMIPS_common.c:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=en#line-1189) · [sljitNativePPC_common.c:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-1012) · [sljitNativeRISCV_common.c:1310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=en#line-1310) · [sljitNativeS390X.c:1794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-1794) · [sljitNativeX86_32.c:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=en#line-540) · [sljitNativeX86_64.c:641](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=en#line-641)

Source: [sljitLir.h:941](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L941) · [sljitLir.h:954](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L954)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_set_context](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L954)


<a id="method-capi_bfc39a8d1d233241"></a>
## `sljit_set_current_flags`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `compiler` | `@struct_sljit_compiler` | JIT code-emission context used to build the instruction stream. † |
| `current_flags` | `sljit_s32` | Description of the current condition flags after custom or externally tracked instructions. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_current_flags ( struct sljit_compiler * compiler , sljit_s32 current_flags )
```

Define the currently available CPU status flags. It is usually used after an sljit_emit_label or sljit_emit_op_custom operations to define which CPU status flags are available.

The current_flags must be a valid combination of SLJIT_SET_* and
SLJIT_CURRENT_FLAGS_* constants.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_set_current_flags`](../code.lm2#L867):**

```lm2
code\jit\sljit\sljit_set_current_flags(input_compiler input_current_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sljitLir.c:650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-650)

Source: [sljitLir.h:2558](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2558) · [sljitLir.h:2565](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2565)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_set_current_flags](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2565)


<a id="method-capi_97843b57a7cf1127"></a>
## `sljit_set_function_context`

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

Fill the context arguments using the addr and the function. If func_ptr is NULL, it will not be set to the address of context If addr is NULL, the function address also comes from the func pointer.

shift > 0

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_set_function_context`](../code.lm2#L794):**

```lm2
code\jit\sljit\sljit_set_function_context(input_func_ptr input_context input_addr input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sljitNativePPC_common.c:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=en#line-295)

Source: [sljitNativePPC_common.c:270](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitNativePPC_common.c#L270) · [sljitLir.h:2768](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2768) · [sljitLir.h:2771](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2771)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_set_function_context](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2771)


<a id="method-capi_47e5e6375a190554"></a>
## `sljit_set_jump_addr`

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

Only the address and executable offset are required to perform dynamic code modifications. See sljit_get_executable_offset function.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_set_jump_addr`](../code.lm2#L1859):**

```lm2
code\jit\sljit\sljit_set_jump_addr(input_addr input_new_target input_executable_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitNativeALPHA_64.c:3614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=en#line-3614) · [sljitNativeARM_32.c:4928](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=en#line-4928) · [sljitNativeARM_64.c:3800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=en#line-3800) · [sljitNativeARM_T2_32.c:4589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=en#line-4589) · [sljitNativeLOONGARCH_64.c:3970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=en#line-3970) · [sljitNativeMIPS_32.c:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=en#line-184) · [sljitNativeMIPS_64.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=en#line-199) · [sljitNativePPC_32.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_32.c&lang=en#line-473) · [sljitNativePPC_64.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_64.c&lang=en#line-706) · [sljitNativeRISCV_32.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_32.c&lang=en#line-135) · [sljitNativeRISCV_64.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_64.c&lang=en#line-263) · [sljitNativeS390X.c:4717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=en#line-4717) · [sljitNativeX86_common.c:5405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=en#line-5405)

Source: [sljitLir.h:2490](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2490) · [sljitLir.h:2492](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2492)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_set_jump_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2492)


<a id="method-capi_4c91f95f854e2630"></a>
## `sljit_set_label`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Generated jump or call whose target can be assigned. † |
| `label` | `@struct_sljit_label` | Label marking a position in the generated instruction stream. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_label ( struct sljit_jump * jump , struct sljit_label * label )
```

Set the destination of the jump to this label.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_set_label`](../code.lm2#L1767):**

```lm2
code\jit\sljit\sljit_set_label(input_jump input_label)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sljitLir.c:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-631)

Source: [sljitLir.h:1916](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1916) · [sljitLir.h:1917](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1917)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_set_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1917)


<a id="method-capi_d811d6781fc64e0e"></a>
## `sljit_set_target`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `jump` | `@struct_sljit_jump` | Generated jump or call whose target can be assigned. † |
| `target` | `sljit_uw` | Absolute target address assigned to the emitted jump or address reference. † |

**LMX result type:** `SLJIT_API_FUNC_ATTRIBUTE_void`.

```c
SLJIT_API_FUNC_ATTRIBUTE void sljit_set_target ( struct sljit_jump * jump , sljit_uw target )
```

Set the destination address of the jump to this label.

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE void`.

**Call shape [`sljit_set_target`](../code.lm2#L1780):**

```lm2
code\jit\sljit\sljit_set_target(input_jump input_target)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sljitLir.c:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=en#line-639)

Source: [sljitLir.h:1918](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1918) · [sljitLir.h:1919](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1919)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_set_target](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1919)


<a id="method-capi_118ab28167165076"></a>
## `sljit_stack_resize`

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

Can be used to increase (extend) or decrease (shrink) the stack memory area. The new start location inside the stack memory area is passed in the new_start argument. If the operation is successful, the returned value contains the start location. The start field of the stack object is also set to this value. In case of an error, the stack object is not changed, and the returned value is NULL. The function always fails if new_start is less than min_start or greater than end fields of the stack object.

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

**Native result:** `SLJIT_API_FUNC_ATTRIBUTE sljit_u8 * SLJIT_FUNC`.

**Call shape [`sljit_stack_resize`](../code.lm2#L1810):**

```lm2
code\jit\sljit\sljit_stack_resize(input_stack input_new_start input_extra_allocation)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [sljitUtils.c:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=en#line-227) · [sljitUtils.c:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=en#line-328)

Source: [sljitLir.h:2719](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2719) · [sljitLir.h:2743](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2743)

**Further reading:** [DevDocs: Functions (related C reference)](https://devdocs.io/c/language/functions) · [Wikipedia: Just-in-time compilation](https://en.wikipedia.org/wiki/Just-in-time_compilation) · [Repository: sljit: sljit_stack_resize](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2743)
