# bundles_extra:gb — method reference

Pinned source version: `gb.h 0.33 + gb_ini.h 0.93`. License: Public domain.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_dc9af2074fe5918f"></a>
## `gb_adler32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_void_ptr` | Input byte sequence used to calculate the checksum or hash. † |
| `len` | `isize` | Number of input bytes included in the checksum or hash. † |

**LMX result type:** `u32`.

```c
GB_EXTERN u32 gb_adler32 ( void const * data , isize len )
```

/////////////////////////////////////////////////////////////

Hashing and Checksum Functions

**Native result:** `u32`.

**Call shape [`gb_adler32`](../hash.lm2#L554):**

```lm2
hash\gb\adler32(input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7052)

Source: [gb.h:1750](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1750) · [gb.h:1756](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1756)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_adler32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1756)


<a id="method-capi_2f9649307cb2c4d9"></a>
## `gb_affinity_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAffinity` | CPU-affinity descriptor mapping processor cores to their hardware threads. † |

```c
GB_DEF void gb_affinity_destroy ( gbAffinity * a )
```

**Native result:** `void`.

**Call shape [`gb_affinity_destroy`](../os.lm2#L2853):**

```lm2
os\gb\affinity_destroy(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:5000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5000) · [gb.h:5055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5055) · [gb.h:5151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5151)

Source: [gb.h:1050](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1050)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_affinity_destroy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1050)


<a id="method-capi_1322e1ba75833e44"></a>
## `gb_affinity_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAffinity` | CPU-affinity descriptor mapping processor cores to their hardware threads. † |

```c
GB_DEF void gb_affinity_init ( gbAffinity * a )
```

IMPORTANT TODO(bill): This gbAffinity stuff for linux needs be improved a lot! NOTE(zangent): I have to read /proc/cpuinfo to get the number of threads per core.

**Native result:** `void`.

**Call shape [`gb_affinity_init`](../os.lm2#L2860):**

```lm2
os\gb\affinity_init(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4951) · [gb.h:5027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5027) · [gb.h:5085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5085)

Source: [gb.h:5081](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L5081) · [gb.h:1049](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1049)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_affinity_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1049)


<a id="method-capi_d5eef3bb6c109d34"></a>
## `gb_affinity_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAffinity` | CPU-affinity descriptor mapping processor cores to their hardware threads. † |
| `core` | `isize` | Processor-core index within the discovered CPU topology. † |
| `thread` | `isize` | Hardware-thread index within the selected processor core. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_affinity_set ( gbAffinity * a , isize core , isize thread )
```

**Native result:** `b32`.

**Call shape [`gb_affinity_set`](../os.lm2#L2591):**

```lm2
os\gb\affinity_set(input_a input_core input_thread)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:5005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5005) · [gb.h:5059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5059) · [gb.h:5155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5155)

Source: [gb.h:1051](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1051)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_affinity_set](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1051)


<a id="method-capi_3fc1e303bcbf1768"></a>
## `gb_affinity_thread_count_for_core`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAffinity` | CPU-affinity descriptor mapping processor cores to their hardware threads. † |
| `core` | `isize` | Processor-core index within the discovered CPU topology. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_affinity_thread_count_for_core ( gbAffinity * a , isize core )
```

**Native result:** `isize`.

**Call shape [`gb_affinity_thread_count_for_core`](../os.lm2#L2577):**

```lm2
os\gb\affinity_thread_count_for_core(input_a input_core)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:5021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5021) · [gb.h:5075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5075) · [gb.h:5159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5159)

Source: [gb.h:1052](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1052)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_affinity_thread_count_for_core](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1052)


<a id="method-capi_8d481e00ef323b37"></a>
## `gb_align_forward`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `@` | Address to round forward to the requested alignment boundary. † |
| `alignment` | `isize` | Required alignment of the allocated or accessed memory. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_align_forward ( void * ptr , isize alignment )
```

**Native result:** `void *`.

**Call shape [`gb_align_forward`](../os.lm2#L2518):**

```lm2
os\gb\align_forward(input_ptr input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:3638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3638)

Source: [gb.h:801](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L801)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_align_forward](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L801)


<a id="method-capi_640823b8a8b3840e"></a>
## `gb_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `size` | `isize` | Number of payload bytes to allocate or copy into the allocation. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_alloc ( gbAllocator a , isize size )
```

**Native result:** `void *`.

**Call shape [`gb_alloc`](../os.lm2#L4882):**

```lm2
os\memory\gb\alloc(input_a input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4032)

Source: [gb.h:1118](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1118)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_alloc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1118)


<a id="method-capi_84885a0d3159e4fc"></a>
## `gb_alloc_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `size` | `isize` | Number of payload bytes to allocate or copy into the allocation. † |
| `alignment` | `isize` | Required alignment of the allocated or accessed memory. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_alloc_align ( gbAllocator a , isize size , isize alignment )
```

Is this a decent default alignment?

**Native result:** `void *`.

**Call shape [`gb_alloc_align`](../os.lm2#L4897):**

```lm2
os\memory\gb\alloc_align(input_a input_size input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4031)

Source: [gb.h:1108](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1108) · [gb.h:1117](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1117)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_alloc_align](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1117)


<a id="method-capi_e7517c7da0606cd9"></a>
## `gb_alloc_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `size` | `isize` | Number of payload bytes to allocate or copy into the allocation. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_alloc_copy ( gbAllocator a , void const * src , isize size )
```

For gb_resize, should the use need to pass the old_size or only the new_size?

**Native result:** `void *`.

**Call shape [`gb_alloc_copy`](../os.lm2#L4854):**

```lm2
os\memory\gb\alloc_copy(input_a input_src input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4038)

Source: [gb.h:1123](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1123) · [gb.h:1125](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1125)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_alloc_copy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1125)


<a id="method-capi_8f86347cb8ce3ca7"></a>
## `gb_alloc_copy_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `src` | `const_void_ptr` | Source data used by the operation. † |
| `size` | `isize` | Number of payload bytes to allocate or copy into the allocation. † |
| `alignment` | `isize` | Required alignment of the allocated or accessed memory. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_alloc_copy_align ( gbAllocator a , void const * src , isize size , isize alignment )
```

**Native result:** `void *`.

**Call shape [`gb_alloc_copy_align`](../os.lm2#L4870):**

```lm2
os\memory\gb\alloc_copy_align(input_a input_src input_size input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4041)

Source: [gb.h:1126](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1126)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_alloc_copy_align](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1126)


<a id="method-capi_9d4908fbcd11540b"></a>
## `gb_alloc_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `@char`.

```c
GB_DEF char * gb_alloc_str ( gbAllocator a , char const * str )
```

**Native result:** `char *`.

**Call shape [`gb_alloc_str`](../os.lm2#L4825):**

```lm2
os\memory\gb\alloc_str(input_a input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4045)

Source: [gb.h:1127](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1127)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_alloc_str](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1127)


<a id="method-capi_7b1f3afbd10e3cd9"></a>
## `gb_alloc_str_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `len` | `isize` | Number of string bytes to copy before appending a terminating zero. † |

**LMX result type:** `@char`.

```c
GB_DEF char * gb_alloc_str_len ( gbAllocator a , char const * str , isize len )
```

**Native result:** `char *`.

**Call shape [`gb_alloc_str_len`](../os.lm2#L4839):**

```lm2
os\memory\gb\alloc_str_len(input_a input_str input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4049)

Source: [gb.h:1128](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1128)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_alloc_str_len](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1128)


<a id="method-capi_547bf89fb8748a84"></a>
## `gb_allocation_header`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | User-data address whose preceding allocation metadata is requested. † |

**LMX result type:** `@gbAllocationHeader`.

```c
GB_DEF gbAllocationHeader * gb_allocation_header ( void * data )
```

**Native result:** `gbAllocationHeader *`.

**Call shape [`gb_allocation_header`](../os.lm2#L5207):**

```lm2
os\memory\gb\allocation_header(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5530)

Source: [gb.h:1225](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1225)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_allocation_header](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1225)


<a id="method-capi_3cf8fa56d67fb8fe"></a>
## `gb_allocation_header_fill`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `header` | `@gbAllocationHeader` | Allocation-header storage receiving block-size and alignment bookkeeping. † |
| `data` | `@` | Aligned payload address associated with the allocation header. † |
| `size` | `isize` | Block-size bookkeeping value stored in the allocation header, in bytes. † |

```c
GB_DEF void gb_allocation_header_fill ( gbAllocationHeader * header , void * data , isize size )
```

**Native result:** `void`.

**Call shape [`gb_allocation_header_fill`](../os.lm2#L5071):**

```lm2
os\memory\gb\allocation_header_fill(input_header input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5538)

Source: [gb.h:1226](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1226)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_allocation_header_fill](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1226)


<a id="method-capi_7a5618cf5c23ab0d"></a>
## `gb_arena_alignment_of`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arena` | `@gbArena` | Memory arena used for grouped allocations. † |
| `alignment` | `isize` | Required alignment of the allocated or accessed memory. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_arena_alignment_of ( gbArena * arena , isize alignment )
```

**Native result:** `isize`.

**Call shape [`gb_arena_alignment_of`](../os.lm2#L5096):**

```lm2
os\memory\gb\arena_alignment_of(input_arena input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5336)

Source: [gb.h:1171](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1171)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_arena_alignment_of](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1171)


<a id="method-capi_9cdd0166cb081bb6"></a>
## `gb_arena_allocator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arena` | `@gbArena` | Memory arena used for grouped allocations. † |

**LMX result type:** `gbAllocator`.

```c
GB_DEF gbAllocator gb_arena_allocator ( gbArena * arena )
```

Allocation Types: alloc, free_all, resize

**Native result:** `gbAllocator`.

**Call shape [`gb_arena_allocator`](../os.lm2#L5218):**

```lm2
os\memory\gb\arena_allocator(input_arena)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5361)

Source: [gb.h:1176](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1176) · [gb.h:1177](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1177)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_arena_allocator](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1177)


<a id="method-capi_75d91ff128c093e5"></a>
## `gb_arena_allocator_proc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `allocator_data` | `@` | State of the selected arena, pool, free-list, scratch or heap allocator. † |
| `type` | `gbAllocationType` | Allocation operation selector: allocate, free, free-all or resize. † |
| `size` | `isize` | Requested allocation or resized payload length in bytes. † |
| `alignment` | `isize` | Required alignment of the allocated or accessed memory. † |
| `old_memory` | `@` | Existing allocation passed to a free or resize operation. † |
| `old_size` | `isize` | Previous payload length in bytes for the existing allocation. † |
| `flags` | `u64` | Allocation flags, including whether newly allocated memory should be cleared. † |

**LMX result type:** `@`.

```c
extern void * gb_arena_allocator_proc ( void * allocator_data , gbAllocationType type , isize size , isize alignment , void * old_memory , isize old_size , u64 flags )
```

**Native result:** `void *`.

**Call shape [`gb_arena_allocator_proc`](../os.lm2#L4985):**

```lm2
os\memory\gb\arena_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gb.h:1178](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1178)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_arena_allocator_proc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1178)


<a id="method-capi_e3651ac62f58b712"></a>
## `gb_arena_check`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arena` | `@gbArena` | Memory arena used for grouped allocations. † |

```c
GB_DEF void gb_arena_check ( gbArena * arena )
```

**Native result:** `void`.

**Call shape [`gb_arena_check`](../os.lm2#L5226):**

```lm2
os\memory\gb\arena_check(input_arena)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5354)

Source: [gb.h:1173](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1173)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_arena_check](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1173)


<a id="method-capi_47c0340f15a3bed5"></a>
## `gb_arena_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arena` | `@gbArena` | Memory arena used for grouped allocations. † |

```c
GB_DEF void gb_arena_free ( gbArena * arena )
```

**Native result:** `void`.

**Call shape [`gb_arena_free`](../os.lm2#L5231):**

```lm2
os\memory\gb\arena_free(input_arena)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5328)

Source: [gb.h:1169](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1169)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_arena_free](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1169)


<a id="method-capi_61a4f0cf7bb3aeeb"></a>
## `gb_arena_init_from_allocator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arena` | `@gbArena` | Memory arena used for grouped allocations. † |
| `backing` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `size` | `isize` | Byte capacity of the backing memory region. † |

```c
GB_DEF void gb_arena_init_from_allocator ( gbArena * arena , gbAllocator backing , isize size )
```

**Native result:** `void`.

**Call shape [`gb_arena_init_from_allocator`](../os.lm2#L5084):**

```lm2
os\memory\gb\arena_init_from_allocator(input_arena input_backing input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5317)

Source: [gb.h:1167](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1167)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_arena_init_from_allocator](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1167)


<a id="method-capi_b72b7620e31681e0"></a>
## `gb_arena_init_from_memory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arena` | `@gbArena` | Memory arena used for grouped allocations. † |
| `start` | `@` | Start of the caller-provided memory region used as allocator storage. † |
| `size` | `isize` | Byte capacity of the backing memory region. † |

```c
GB_DEF void gb_arena_init_from_memory ( gbArena * arena , void * start , isize size )
```

**Native result:** `void`.

**Call shape [`gb_arena_init_from_memory`](../os.lm2#L5115):**

```lm2
os\memory\gb\arena_init_from_memory(input_arena input_start input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5308)

Source: [gb.h:1166](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1166)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_arena_init_from_memory](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1166)


<a id="method-capi_e0f877d3ef0b5d67"></a>
## `gb_arena_init_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arena` | `@gbArena` | Memory arena used for grouped allocations. † |
| `parent_arena` | `@gbArena` | Memory arena used for grouped allocations. † |
| `size` | `isize` | Byte capacity of the backing memory region. † |

```c
GB_DEF void gb_arena_init_sub ( gbArena * arena , gbArena * parent_arena , isize size )
```

**Native result:** `void`.

**Call shape [`gb_arena_init_sub`](../os.lm2#L5128):**

```lm2
os\memory\gb\arena_init_sub(input_arena input_parent_arena input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5325)

Source: [gb.h:1168](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1168)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_arena_init_sub](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1168)


<a id="method-capi_7c620084fbf34473"></a>
## `gb_arena_size_remaining`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arena` | `@gbArena` | Memory arena used for grouped allocations. † |
| `alignment` | `isize` | Required alignment of the allocated or accessed memory. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_arena_size_remaining ( gbArena * arena , isize alignment )
```

**Native result:** `isize`.

**Call shape [`gb_arena_size_remaining`](../os.lm2#L5102):**

```lm2
os\memory\gb\arena_size_remaining(input_arena input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5349)

Source: [gb.h:1172](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1172)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_arena_size_remaining](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1172)


<a id="method-capi_a1413e0e84d174cd"></a>
## `gb_assert_handler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `prefix` | `const_char_ptr` | Diagnostic prefix identifying the assertion category. † |
| `condition` | `const_char_ptr` | Source text of the condition that failed the assertion. † |
| `file` | `const_char_ptr` | Source-file path at which the assertion failed. † |
| `line` | `i32` | Source line number at which the assertion failed. † |
| `msg` | `const_char_ptr` | Additional formatted explanation of the failed assertion. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
GB_DEF void gb_assert_handler ( char const * prefix , char const * condition , char const * file , i32 line , char const * msg , ... )
```

**Native result:** `void`.

**Call form `gb_assert_handler`:** variadic arguments require a finite typed specialization

**Implementation in header:** [gb.h:3619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3619)

Source: [gb.h:788](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L788)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_assert_handler](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L788)


<a id="method-capi_f54f4e32384c5fad"></a>
## `gb_atomic32_compare_exchange`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomic32_volatile` | Atomic value accessed by the synchronization operation. † |
| `expected` | `i32` | Expected old value whose equality permits the atomic replacement. † |
| `desired` | `i32` | New value written by the atomic exchange when its condition is satisfied. † |

**LMX result type:** `i32`.

```c
GB_DEF i32 gb_atomic32_compare_exchange ( gbAtomic32 volatile * a , i32 expected , i32 desired )
```

**Native result:** `i32`.

**Call shape [`gb_atomic32_compare_exchange`](../os.lm2#L11380):**

```lm2
os\thread\gb\atomic32_compare_exchange(input_a input_expected input_desired)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4093) · [gb.h:4222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4222)

Source: [gb.h:879](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L879)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic32_compare_exchange](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L879)


<a id="method-capi_e5d351c0454c9e63"></a>
## `gb_atomic32_exchanged`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomic32_volatile` | Atomic value accessed by the synchronization operation. † |
| `desired` | `i32` | New value written by the atomic exchange when its condition is satisfied. † |

**LMX result type:** `i32`.

```c
GB_DEF i32 gb_atomic32_exchanged ( gbAtomic32 volatile * a , i32 desired )
```

**Native result:** `i32`.

**Call shape [`gb_atomic32_exchanged`](../os.lm2#L11333):**

```lm2
os\thread\gb\atomic32_exchanged(input_a input_desired)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4096) · [gb.h:4232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4232)

Source: [gb.h:880](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L880)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic32_exchanged](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L880)


<a id="method-capi_7f67492a8d992893"></a>
## `gb_atomic32_fetch_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomic32_volatile` | Atomic value accessed by the synchronization operation. † |
| `operand` | `i32` | Value added atomically to the stored value. † |

**LMX result type:** `i32`.

```c
GB_DEF i32 gb_atomic32_fetch_add ( gbAtomic32 volatile * a , i32 operand )
```

**Native result:** `i32`.

**Call shape [`gb_atomic32_fetch_add`](../os.lm2#L11344):**

```lm2
os\thread\gb\atomic32_fetch_add(input_a input_operand)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4099) · [gb.h:4243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4243)

Source: [gb.h:881](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L881)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic32_fetch_add](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L881)


<a id="method-capi_273997d76ed17613"></a>
## `gb_atomic32_fetch_and`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomic32_volatile` | Atomic value accessed by the synchronization operation. † |
| `operand` | `i32` | Bit mask combined atomically with the stored value using AND. † |

**LMX result type:** `i32`.

```c
GB_DEF i32 gb_atomic32_fetch_and ( gbAtomic32 volatile * a , i32 operand )
```

**Native result:** `i32`.

**Call shape [`gb_atomic32_fetch_and`](../os.lm2#L11350):**

```lm2
os\thread\gb\atomic32_fetch_and(input_a input_operand)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4102) · [gb.h:4253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4253)

Source: [gb.h:882](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L882)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic32_fetch_and](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L882)


<a id="method-capi_b567a624e913d51d"></a>
## `gb_atomic32_fetch_or`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomic32_volatile` | Atomic value accessed by the synchronization operation. † |
| `operand` | `i32` | Bit mask combined atomically with the stored value using OR. † |

**LMX result type:** `i32`.

```c
GB_DEF i32 gb_atomic32_fetch_or ( gbAtomic32 volatile * a , i32 operand )
```

**Native result:** `i32`.

**Call shape [`gb_atomic32_fetch_or`](../os.lm2#L11356):**

```lm2
os\thread\gb\atomic32_fetch_or(input_a input_operand)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4105) · [gb.h:4268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4268)

Source: [gb.h:883](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L883)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic32_fetch_or](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L883)


<a id="method-capi_25b286ffc58179e9"></a>
## `gb_atomic32_load`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomic32_const_volatile` | Atomic value accessed by the synchronization operation. † |

**LMX result type:** `i32`.

```c
GB_DEF i32 gb_atomic32_load ( gbAtomic32 const volatile * a )
```

**Native result:** `i32`.

**Call shape [`gb_atomic32_load`](../os.lm2#L11614):**

```lm2
os\thread\gb\atomic32_load(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4090) · [gb.h:4219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4219)

Source: [gb.h:877](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L877)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic32_load](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L877)


<a id="method-capi_9c1ce246a009413f"></a>
## `gb_atomic32_spin_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomic32_volatile` | Atomic value accessed by the synchronization operation. † |
| `time_out` | `isize` | Retry-count limit for acquiring the spin lock, with a negative value allowing unlimited retries. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_atomic32_spin_lock ( gbAtomic32 volatile * a , isize time_out )
```

**Native result:** `b32`.

**Call shape [`gb_atomic32_spin_lock`](../os.lm2#L11392):**

```lm2
os\thread\gb\atomic32_spin_lock(input_a input_time_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4422)

Source: [gb.h:884](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L884)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic32_spin_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L884)


<a id="method-capi_cca08a858992820d"></a>
## `gb_atomic32_spin_unlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomic32_volatile` | Atomic value accessed by the synchronization operation. † |

```c
GB_DEF void gb_atomic32_spin_unlock ( gbAtomic32 volatile * a )
```

**Native result:** `void`.

**Call shape [`gb_atomic32_spin_unlock`](../os.lm2#L11632):**

```lm2
os\thread\gb\atomic32_spin_unlock(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4432)

Source: [gb.h:885](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L885)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic32_spin_unlock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L885)


<a id="method-capi_d4c1c8a57d9282ec"></a>
## `gb_atomic32_store`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomic32_volatile` | Atomic value accessed by the synchronization operation. † |
| `value` | `i32` | New value to write atomically. † |

```c
GB_DEF void gb_atomic32_store ( gbAtomic32 volatile * a , i32 value )
```

**Native result:** `void`.

**Call shape [`gb_atomic32_store`](../os.lm2#L11366):**

```lm2
os\thread\gb\atomic32_store(input_a input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4091) · [gb.h:4220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4220)

Source: [gb.h:878](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L878)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic32_store](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L878)


<a id="method-capi_8314e52a83f37d04"></a>
## `gb_atomic32_try_acquire_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomic32_volatile` | Atomic value accessed by the synchronization operation. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_atomic32_try_acquire_lock ( gbAtomic32 volatile * a )
```

**Native result:** `b32`.

**Call shape [`gb_atomic32_try_acquire_lock`](../os.lm2#L11624):**

```lm2
os\thread\gb\atomic32_try_acquire_lock(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4453)

Source: [gb.h:886](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L886)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic32_try_acquire_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L886)


<a id="method-capi_9c6312391a5cbaac"></a>
## `gb_atomic64_compare_exchange`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomic64_volatile` | Atomic value accessed by the synchronization operation. † |
| `expected` | `i64` | Expected old value whose equality permits the atomic replacement. † |
| `desired` | `i64` | New value written by the atomic exchange when its condition is satisfied. † |

**LMX result type:** `i64`.

```c
GB_DEF i64 gb_atomic64_compare_exchange ( gbAtomic64 volatile * a , i64 expected , i64 desired )
```

**Native result:** `i64`.

**Call shape [`gb_atomic64_compare_exchange`](../os.lm2#L11451):**

```lm2
os\thread\gb\atomic64_compare_exchange(input_a input_expected input_desired)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4147) · [gb.h:4314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4314)

Source: [gb.h:891](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L891)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic64_compare_exchange](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L891)


<a id="method-capi_9bdbbb1686a1271b"></a>
## `gb_atomic64_exchanged`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomic64_volatile` | Atomic value accessed by the synchronization operation. † |
| `desired` | `i64` | New value written by the atomic exchange when its condition is satisfied. † |

**LMX result type:** `i64`.

```c
GB_DEF i64 gb_atomic64_exchanged ( gbAtomic64 volatile * a , i64 desired )
```

**Native result:** `i64`.

**Call shape [`gb_atomic64_exchanged`](../os.lm2#L11404):**

```lm2
os\thread\gb\atomic64_exchanged(input_a input_desired)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4151) · [gb.h:4334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4334)

Source: [gb.h:892](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L892)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic64_exchanged](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L892)


<a id="method-capi_15bb78830ccc624b"></a>
## `gb_atomic64_fetch_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomic64_volatile` | Atomic value accessed by the synchronization operation. † |
| `operand` | `i64` | Value added atomically to the stored value. † |

**LMX result type:** `i64`.

```c
GB_DEF i64 gb_atomic64_fetch_add ( gbAtomic64 volatile * a , i64 operand )
```

**Native result:** `i64`.

**Call shape [`gb_atomic64_fetch_add`](../os.lm2#L11415):**

```lm2
os\thread\gb\atomic64_fetch_add(input_a input_operand)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4167) · [gb.h:4354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4354)

Source: [gb.h:893](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L893)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic64_fetch_add](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L893)


<a id="method-capi_d21104d9bec842c5"></a>
## `gb_atomic64_fetch_and`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomic64_volatile` | Atomic value accessed by the synchronization operation. † |
| `operand` | `i64` | Bit mask combined atomically with the stored value using AND. † |

**LMX result type:** `i64`.

```c
GB_DEF i64 gb_atomic64_fetch_and ( gbAtomic64 volatile * a , i64 operand )
```

**Native result:** `i64`.

**Call shape [`gb_atomic64_fetch_and`](../os.lm2#L11421):**

```lm2
os\thread\gb\atomic64_fetch_and(input_a input_operand)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4183) · [gb.h:4372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4372)

Source: [gb.h:894](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L894)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic64_fetch_and](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L894)


<a id="method-capi_cd623e8bffdeb63b"></a>
## `gb_atomic64_fetch_or`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomic64_volatile` | Atomic value accessed by the synchronization operation. † |
| `operand` | `i64` | Bit mask combined atomically with the stored value using OR. † |

**LMX result type:** `i64`.

```c
GB_DEF i64 gb_atomic64_fetch_or ( gbAtomic64 volatile * a , i64 operand )
```

**Native result:** `i64`.

**Call shape [`gb_atomic64_fetch_or`](../os.lm2#L11427):**

```lm2
os\thread\gb\atomic64_fetch_or(input_a input_operand)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4199) · [gb.h:4395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4395)

Source: [gb.h:895](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L895)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic64_fetch_or](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L895)


<a id="method-capi_9056b3ea06998072"></a>
## `gb_atomic64_load`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomic64_const_volatile` | Atomic value accessed by the synchronization operation. † |

**LMX result type:** `i64`.

```c
GB_DEF i64 gb_atomic64_load ( gbAtomic64 const volatile * a )
```

**Native result:** `i64`.

**Call shape [`gb_atomic64_load`](../os.lm2#L11642):**

```lm2
os\thread\gb\atomic64_load(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4109) · [gb.h:4284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4284)

Source: [gb.h:889](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L889)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic64_load](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L889)


<a id="method-capi_8beaceeb143944d7"></a>
## `gb_atomic64_spin_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomic64_volatile` | Atomic value accessed by the synchronization operation. † |
| `time_out` | `isize` | Retry-count limit for acquiring the spin lock, with a negative value allowing unlimited retries. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_atomic64_spin_lock ( gbAtomic64 volatile * a , isize time_out )
```

**Native result:** `b32`.

**Call shape [`gb_atomic64_spin_lock`](../os.lm2#L11463):**

```lm2
os\thread\gb\atomic64_spin_lock(input_a input_time_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4437)

Source: [gb.h:896](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L896)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic64_spin_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L896)


<a id="method-capi_d4137e44e85e2ae6"></a>
## `gb_atomic64_spin_unlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomic64_volatile` | Atomic value accessed by the synchronization operation. † |

```c
GB_DEF void gb_atomic64_spin_unlock ( gbAtomic64 volatile * a )
```

**Native result:** `void`.

**Call shape [`gb_atomic64_spin_unlock`](../os.lm2#L11660):**

```lm2
os\thread\gb\atomic64_spin_unlock(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4448)

Source: [gb.h:897](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L897)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic64_spin_unlock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L897)


<a id="method-capi_5aee15c9092c7c95"></a>
## `gb_atomic64_store`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomic64_volatile` | Atomic value accessed by the synchronization operation. † |
| `value` | `i64` | New value to write atomically. † |

```c
GB_DEF void gb_atomic64_store ( gbAtomic64 volatile * a , i64 value )
```

**Native result:** `void`.

**Call shape [`gb_atomic64_store`](../os.lm2#L11437):**

```lm2
os\thread\gb\atomic64_store(input_a input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4129) · [gb.h:4300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4300)

Source: [gb.h:890](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L890)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic64_store](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L890)


<a id="method-capi_2898191b2cc70826"></a>
## `gb_atomic64_try_acquire_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomic64_volatile` | Atomic value accessed by the synchronization operation. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_atomic64_try_acquire_lock ( gbAtomic64 volatile * a )
```

**Native result:** `b32`.

**Call shape [`gb_atomic64_try_acquire_lock`](../os.lm2#L11652):**

```lm2
os\thread\gb\atomic64_try_acquire_lock(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4461)

Source: [gb.h:898](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L898)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic64_try_acquire_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L898)


<a id="method-capi_d78092521ca9d8c8"></a>
## `gb_atomic_ptr_compare_exchange`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomicPtr_volatile` | Atomic value accessed by the synchronization operation. † |
| `expected` | `@` | Expected old value whose equality permits the atomic replacement. † |
| `desired` | `@` | New value written by the atomic exchange when its condition is satisfied. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_atomic_ptr_compare_exchange ( gbAtomicPtr volatile * a , void * expected , void * desired )
```

**Native result:** `void *`.

**Call shape [`gb_atomic_ptr_compare_exchange`](../os.lm2#L11534):**

```lm2
os\thread\gb\atomic_ptr_compare_exchange(input_a input_expected input_desired)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4479) · [gb.h:4512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4512)

Source: [gb.h:903](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L903)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic_ptr_compare_exchange](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L903)


<a id="method-capi_48d13eb9b1d236d8"></a>
## `gb_atomic_ptr_exchanged`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomicPtr_volatile` | Atomic value accessed by the synchronization operation. † |
| `desired` | `@` | New value written by the atomic exchange when its condition is satisfied. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_atomic_ptr_exchanged ( gbAtomicPtr volatile * a , void * desired )
```

**Native result:** `void *`.

**Call shape [`gb_atomic_ptr_exchanged`](../os.lm2#L11487):**

```lm2
os\thread\gb\atomic_ptr_exchanged(input_a input_desired)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4482) · [gb.h:4515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4515)

Source: [gb.h:904](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L904)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic_ptr_exchanged](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L904)


<a id="method-capi_5df121df5b3b34af"></a>
## `gb_atomic_ptr_fetch_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomicPtr_volatile` | Atomic value accessed by the synchronization operation. † |
| `operand` | `@` | Value added atomically to the stored value. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_atomic_ptr_fetch_add ( gbAtomicPtr volatile * a , void * operand )
```

**Native result:** `void *`.

**Call shape [`gb_atomic_ptr_fetch_add`](../os.lm2#L11498):**

```lm2
os\thread\gb\atomic_ptr_fetch_add(input_a input_operand)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4485) · [gb.h:4518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4518)

Source: [gb.h:905](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L905)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic_ptr_fetch_add](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L905)


<a id="method-capi_49f377f870e73f01"></a>
## `gb_atomic_ptr_fetch_and`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomicPtr_volatile` | Atomic value accessed by the synchronization operation. † |
| `operand` | `@` | Bit mask combined atomically with the stored value using AND. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_atomic_ptr_fetch_and ( gbAtomicPtr volatile * a , void * operand )
```

**Native result:** `void *`.

**Call shape [`gb_atomic_ptr_fetch_and`](../os.lm2#L11504):**

```lm2
os\thread\gb\atomic_ptr_fetch_and(input_a input_operand)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4488) · [gb.h:4521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4521)

Source: [gb.h:906](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L906)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic_ptr_fetch_and](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L906)


<a id="method-capi_954be83385c5ec5e"></a>
## `gb_atomic_ptr_fetch_or`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomicPtr_volatile` | Atomic value accessed by the synchronization operation. † |
| `operand` | `@` | Bit mask combined atomically with the stored value using OR. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_atomic_ptr_fetch_or ( gbAtomicPtr volatile * a , void * operand )
```

**Native result:** `void *`.

**Call shape [`gb_atomic_ptr_fetch_or`](../os.lm2#L11510):**

```lm2
os\thread\gb\atomic_ptr_fetch_or(input_a input_operand)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4491) · [gb.h:4524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4524)

Source: [gb.h:907](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L907)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic_ptr_fetch_or](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L907)


<a id="method-capi_d5a0368b58d59949"></a>
## `gb_atomic_ptr_load`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomicPtr_const_volatile` | Atomic value accessed by the synchronization operation. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_atomic_ptr_load ( gbAtomicPtr const volatile * a )
```

**Native result:** `void *`.

**Call shape [`gb_atomic_ptr_load`](../os.lm2#L11670):**

```lm2
os\thread\gb\atomic_ptr_load(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4473) · [gb.h:4506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4506)

Source: [gb.h:901](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L901)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic_ptr_load](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L901)


<a id="method-capi_96894ad2f3b9357d"></a>
## `gb_atomic_ptr_spin_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomicPtr_volatile` | Atomic value accessed by the synchronization operation. † |
| `time_out` | `isize` | Retry-count limit for acquiring the spin lock, with a negative value allowing unlimited retries. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_atomic_ptr_spin_lock ( gbAtomicPtr volatile * a , isize time_out )
```

**Native result:** `b32`.

**Call shape [`gb_atomic_ptr_spin_lock`](../os.lm2#L11475):**

```lm2
os\thread\gb\atomic_ptr_spin_lock(input_a input_time_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4494) · [gb.h:4527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4527)

Source: [gb.h:908](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L908)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic_ptr_spin_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L908)


<a id="method-capi_3f97887e05c08afc"></a>
## `gb_atomic_ptr_spin_unlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomicPtr_volatile` | Atomic value accessed by the synchronization operation. † |

```c
GB_DEF void gb_atomic_ptr_spin_unlock ( gbAtomicPtr volatile * a )
```

**Native result:** `void`.

**Call shape [`gb_atomic_ptr_spin_unlock`](../os.lm2#L11688):**

```lm2
os\thread\gb\atomic_ptr_spin_unlock(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4497) · [gb.h:4530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4530)

Source: [gb.h:909](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L909)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic_ptr_spin_unlock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L909)


<a id="method-capi_317b9eb67565626b"></a>
## `gb_atomic_ptr_store`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomicPtr_volatile` | Atomic value accessed by the synchronization operation. † |
| `value` | `@` | New value to write atomically. † |

```c
GB_DEF void gb_atomic_ptr_store ( gbAtomicPtr volatile * a , void * value )
```

**Native result:** `void`.

**Call shape [`gb_atomic_ptr_store`](../os.lm2#L11520):**

```lm2
os\thread\gb\atomic_ptr_store(input_a input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4476) · [gb.h:4509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4509)

Source: [gb.h:902](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L902)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic_ptr_store](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L902)


<a id="method-capi_2855f56f3e3b4fa7"></a>
## `gb_atomic_ptr_try_acquire_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAtomicPtr_volatile` | Atomic value accessed by the synchronization operation. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_atomic_ptr_try_acquire_lock ( gbAtomicPtr volatile * a )
```

**Native result:** `b32`.

**Call shape [`gb_atomic_ptr_try_acquire_lock`](../os.lm2#L11680):**

```lm2
os\thread\gb\atomic_ptr_try_acquire_lock(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4500) · [gb.h:4533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4533)

Source: [gb.h:910](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L910)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_atomic_ptr_try_acquire_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L910)


<a id="method-capi_b1663dc2275477d1"></a>
## `gb_binary_search`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `const_void_ptr` | First element of the array being searched or rearranged. † |
| `count` | `isize` | Number of elements in the array. † |
| `size` | `isize` | Size of one array element in bytes. † |
| `key` | `const_void_ptr` | Search key compared with sorted array elements. † |
| `compare_proc` | `gbCompareProc` | Element-comparison callback returning ordering information. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_binary_search ( void const * base , isize count , isize size , void const * key , gbCompareProc compare_proc )
```

Returns index or -1 if not found

**Native result:** `isize`.

**Call shape [`gb_binary_search`](../os.lm2#L2415):**

```lm2
os\gb\binary_search(input_base input_count input_size input_key input_compare_proc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5954)

Source: [gb.h:1336](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1336) · [gb.h:1338](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1338)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_binary_search](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1338)


<a id="method-capi_a4bd26179e4e6f15"></a>
## `gb_bprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@char`.

```c
GB_DEF char * gb_bprintf ( char const * fmt , ... ) GB_PRINTF_ARGS ( 1 )
```

**Native result:** `char *`.

**Call form `gb_bprintf`:** variadic arguments require a finite typed specialization

**Implementation in header:** [gb.h:8216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8216)

Source: [gb.h:2093](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2093)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_bprintf](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2093)


<a id="method-capi_184b8d38dc4d0146"></a>
## `gb_bprintf_va`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `va` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `@char`.

```c
GB_DEF char * gb_bprintf_va ( char const * fmt , va_list va )
```

**Native result:** `char *`.

**Call shape [`gb_bprintf_va`](../text.lm2#L3540):**

```lm2
text\gb\bprintf_va(input_fmt input_va)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8252)

Source: [gb.h:2094](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2094)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_bprintf_va](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2094)


<a id="method-capi_0a3ec27a5f0de4c9"></a>
## `gb_char_first_occurence`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `c` | `char` | Character whose occurrence is sought in the input string. † |

**LMX result type:** `const_char_ptr`.

```c
GB_DEF char const * gb_char_first_occurence ( char const * str , char c )
```

**Native result:** `char const *`.

**Call shape [`gb_char_first_occurence`](../os.lm2#L2372):**

```lm2
os\gb\char_first_occurence(input_str input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6260)

Source: [gb.h:1381](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1381)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_char_first_occurence](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1381)


<a id="method-capi_79d4dc89deacd6e8"></a>
## `gb_char_is_alpha`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `char` | Character whose classification or converted value is requested. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_char_is_alpha ( char c )
```

**Native result:** `b32`.

**Call shape [`gb_char_is_alpha`](../os.lm2#L2047):**

```lm2
os\gb\char_is_alpha(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6040)

Source: [gb.h:1357](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1357)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_char_is_alpha](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1357)


<a id="method-capi_b9545684c2539ab4"></a>
## `gb_char_is_alphanumeric`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `char` | Character whose classification or converted value is requested. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_char_is_alphanumeric ( char c )
```

**Native result:** `b32`.

**Call shape [`gb_char_is_alphanumeric`](../os.lm2#L2052):**

```lm2
os\gb\char_is_alphanumeric(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6047)

Source: [gb.h:1358](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1358)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_char_is_alphanumeric](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1358)


<a id="method-capi_90e1c678f2d290b2"></a>
## `gb_char_is_digit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `char` | Character whose classification or converted value is requested. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_char_is_digit ( char c )
```

**Native result:** `b32`.

**Call shape [`gb_char_is_digit`](../os.lm2#L2057):**

```lm2
os\gb\char_is_digit(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6026)

Source: [gb.h:1355](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1355)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_char_is_digit](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1355)


<a id="method-capi_8d0622a2860cb52c"></a>
## `gb_char_is_hex_digit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `char` | Character whose classification or converted value is requested. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_char_is_hex_digit ( char c )
```

**Native result:** `b32`.

**Call shape [`gb_char_is_hex_digit`](../os.lm2#L2062):**

```lm2
os\gb\char_is_hex_digit(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6032)

Source: [gb.h:1356](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1356)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_char_is_hex_digit](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1356)


<a id="method-capi_753a3e0d92b56f2c"></a>
## `gb_char_is_space`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `char` | Character whose classification or converted value is requested. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_char_is_space ( char c )
```

**Native result:** `b32`.

**Call shape [`gb_char_is_space`](../os.lm2#L2067):**

```lm2
os\gb\char_is_space(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6015)

Source: [gb.h:1354](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1354)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_char_is_space](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1354)


<a id="method-capi_fe1614ca8209e761"></a>
## `gb_char_last_occurence`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `c` | `char` | Character whose occurrence is sought in the input string. † |

**LMX result type:** `const_char_ptr`.

```c
GB_DEF char const * gb_char_last_occurence ( char const * str , char c )
```

**Native result:** `char const *`.

**Call shape [`gb_char_last_occurence`](../os.lm2#L2378):**

```lm2
os\gb\char_last_occurence(input_str input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6271)

Source: [gb.h:1382](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1382)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_char_last_occurence](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1382)


<a id="method-capi_c74dca6e262e96e0"></a>
## `gb_char_to_lower`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `char` | Character whose classification or converted value is requested. † |

**LMX result type:** `char`.

```c
GB_DEF char gb_char_to_lower ( char c )
```

/////////////////////////////////////////////////////////////

Char Functions

**Native result:** `char`.

**Call shape [`gb_char_to_lower`](../os.lm2#L2033):**

```lm2
os\gb\char_to_lower(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6003)

Source: [gb.h:1346](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1346) · [gb.h:1352](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1352)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_char_to_lower](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1352)


<a id="method-capi_44b76cc98929ab3d"></a>
## `gb_char_to_upper`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `char` | Character whose classification or converted value is requested. † |

**LMX result type:** `char`.

```c
GB_DEF char gb_char_to_upper ( char c )
```

**Native result:** `char`.

**Call shape [`gb_char_to_upper`](../os.lm2#L2038):**

```lm2
os\gb\char_to_upper(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6009)

Source: [gb.h:1353](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1353)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_char_to_upper](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1353)


<a id="method-capi_4d253ce1e719ffe9"></a>
## `gb_count_set_bits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mask` | `u64` | Integer bit mask whose one bits are counted. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_count_set_bits ( u64 mask )
```

**Native result:** `isize`.

**Call shape [`gb_count_set_bits`](../os.lm2#L3034):**

```lm2
os\gb\count_set_bits(input_mask)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:9020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9020)

Source: [gb.h:2157](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2157)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_count_set_bits](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2157)


<a id="method-capi_291ed1376352032b"></a>
## `gb_crc32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_void_ptr` | Input byte sequence used to calculate the checksum or hash. † |
| `len` | `isize` | Number of input bytes included in the checksum or hash. † |

**LMX result type:** `u32`.

```c
GB_EXTERN u32 gb_crc32 ( void const * data , isize len )
```

**Native result:** `u32`.

**Call shape [`gb_crc32`](../hash.lm2#L560):**

```lm2
hash\gb\crc32(input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7220)

Source: [gb.h:1758](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1758)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_crc32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1758)


<a id="method-capi_b4cb6090b5de4c12"></a>
## `gb_crc64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_void_ptr` | Input byte sequence used to calculate the checksum or hash. † |
| `len` | `isize` | Number of input bytes included in the checksum or hash. † |

**LMX result type:** `u64`.

```c
GB_EXTERN u64 gb_crc64 ( void const * data , isize len )
```

**Native result:** `u64`.

**Call shape [`gb_crc64`](../hash.lm2#L590):**

```lm2
hash\gb\crc64(input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7230)

Source: [gb.h:1759](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1759)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_crc64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1759)


<a id="method-capi_2c2bc6dfc6efea98"></a>
## `gb_default_resize_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `ptr` | `@` | Existing allocated block to resize while preserving its contents. † |
| `old_size` | `isize` | Previous block size in bytes. † |
| `new_size` | `isize` | Requested new block size in bytes. † |
| `alignment` | `isize` | Required alignment of the allocated or accessed memory. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_default_resize_align ( gbAllocator a , void * ptr , isize old_size , isize new_size , isize alignment )
```

Use this if you don't need a "fancy" resize allocation

**Native result:** `void *`.

**Call shape [`gb_default_resize_align`](../os.lm2#L2434):**

```lm2
os\gb\default_resize_align(input_a input_ptr input_old_size input_new_size input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4057)

Source: [gb.h:1137](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1137) · [gb.h:1138](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1138)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_default_resize_align](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1138)


<a id="method-capi_897f8836c285c580"></a>
## `gb_digit_to_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `char` | Character whose classification or converted value is requested. † |

**LMX result type:** `i32`.

```c
GB_DEF i32 gb_digit_to_int ( char c )
```

**Native result:** `i32`.

**Call shape [`gb_digit_to_int`](../os.lm2#L2076):**

```lm2
os\gb\digit_to_int(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6051)

Source: [gb.h:1359](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1359)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_digit_to_int](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1359)


<a id="method-capi_d88fd549525bfec7"></a>
## `gb_dll_load`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filepath` | `const_char_ptr` | Filesystem path of the shared library to load. † |

**LMX result type:** `gbDllHandle`.

```c
GB_DEF gbDllHandle gb_dll_load ( char const * filepath )
```

/////////////////////////////////////////////////////////////

DLL Handling

**Native result:** `gbDllHandle`.

**Call shape [`gb_dll_load`](../os.lm2#L2092):**

```lm2
os\gb\dll_load(input_filepath)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:8657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8657) · [gb.h:8665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8665)

Source: [gb.h:8649](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L8649) · [gb.h:2107](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2107)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_dll_load](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2107)


<a id="method-capi_b34e3a65d224ff34"></a>
## `gb_dll_proc_address`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dll` | `gbDllHandle` | Loaded shared-library handle used for symbol lookup or unloading. † |
| `proc_name` | `const_char_ptr` | Exported symbol name whose function address is requested. † |

**LMX result type:** `gbDllProc`.

```c
GB_DEF gbDllProc gb_dll_proc_address ( gbDllHandle dll , char const * proc_name )
```

**Native result:** `gbDllProc`.

**Call shape [`gb_dll_proc_address`](../os.lm2#L2446):**

```lm2
os\gb\dll_proc_address(input_dll input_proc_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:8661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8661) · [gb.h:8671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8671)

Source: [gb.h:2109](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2109)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_dll_proc_address](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2109)


<a id="method-capi_12a355d78bdb9ef9"></a>
## `gb_dll_unload`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dll` | `gbDllHandle` | Loaded shared-library handle used for symbol lookup or unloading. † |

```c
GB_DEF void gb_dll_unload ( gbDllHandle dll )
```

**Native result:** `void`.

**Call shape [`gb_dll_unload`](../os.lm2#L2201):**

```lm2
os\gb\dll_unload(input_dll)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:8660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8660) · [gb.h:8670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8670)

Source: [gb.h:2108](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2108)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_dll_unload](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2108)


<a id="method-capi_8d61f29f29effb59"></a>
## `gb_endian_swap16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `i` | `u16` | Integer value whose byte order is reversed. † |

**LMX result type:** `u16`.

```c
GB_DEF u16 gb_endian_swap16 ( u16 i )
```

**Native result:** `u16`.

**Call shape [`gb_endian_swap16`](../os.lm2#L2959):**

```lm2
os\gb\endian_swap16(input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:9003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9003)

Source: [gb.h:2153](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2153)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_endian_swap16](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2153)


<a id="method-capi_d8fdf168ab829d34"></a>
## `gb_endian_swap32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `i` | `u32` | Integer value whose byte order is reversed. † |

**LMX result type:** `u32`.

```c
GB_DEF u32 gb_endian_swap32 ( u32 i )
```

**Native result:** `u32`.

**Call shape [`gb_endian_swap32`](../os.lm2#L2997):**

```lm2
os\gb\endian_swap32(input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:9007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9007)

Source: [gb.h:2154](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2154)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_endian_swap32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2154)


<a id="method-capi_a8093d770ed9a73c"></a>
## `gb_endian_swap64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `i` | `u64` | Integer value whose byte order is reversed. † |

**LMX result type:** `u64`.

```c
GB_DEF u64 gb_endian_swap64 ( u64 i )
```

**Native result:** `u64`.

**Call shape [`gb_endian_swap64`](../os.lm2#L3025):**

```lm2
os\gb\endian_swap64(input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:9012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9012)

Source: [gb.h:2155](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2155)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_endian_swap64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2155)


<a id="method-capi_67bdb86ff98eddd6"></a>
## `gb_exit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `code` | `u32` | Process termination status returned to the operating system. † |

```c
GB_DEF void gb_exit ( u32 code )
```

**Native result:** `void`.

**Call shape [`gb_exit`](../os.lm2#L2988):**

```lm2
os\gb\exit(input_code)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:8971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8971) · [gb.h:8973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8973)

Source: [gb.h:2148](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2148)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_exit](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2148)


<a id="method-capi_a8d2ef6134158117"></a>
## `gb_file_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |

**LMX result type:** `gbFileError`.

```c
GB_DEF gbFileError gb_file_close ( gbFile * file )
```

**Native result:** `gbFileError`.

**Call shape [`gb_file_close`](../fs.lm2#L2456):**

```lm2
fs\gb\file_close(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7714)

Source: [gb.h:2034](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2034)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_close](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2034)


<a id="method-capi_1559058ac8a22cb6"></a>
## `gb_file_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `existing_filename` | `const_char_ptr` | Path of the existing source file. † |
| `new_filename` | `const_char_ptr` | Destination path for the copied or moved file. † |
| `fail_if_exists` | `b32` | Nonzero rejects copying when the destination already exists. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_file_copy ( char const * existing_filename , char const * new_filename , b32 fail_if_exists )
```

**Native result:** `b32`.

**Call shape [`gb_file_copy`](../fs.lm2#L2236):**

```lm2
fs\gb\file_copy(input_existing_filename input_new_filename input_fail_if_exists)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:7931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7931) · [gb.h:7998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7998)

Source: [gb.h:2059](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2059)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_copy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2059)


<a id="method-capi_03e369028914cfcf"></a>
## `gb_file_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `gbFileError`.

```c
GB_DEF gbFileError gb_file_create ( gbFile * file , char const * filename )
```

**Native result:** `gbFileError`.

**Call shape [`gb_file_create`](../fs.lm2#L2262):**

```lm2
fs\gb\file_create(input_file input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7794)

Source: [gb.h:2022](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2022)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_create](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2022)


<a id="method-capi_3a32827dc94ed59b"></a>
## `gb_file_exists`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filepath` | `const_char_ptr` | Filesystem path of the file to inspect or read. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_file_exists ( char const * filepath )
```

Should these have different na,es as they do not take in a gbFile * ???

**Native result:** `b32`.

**Call shape [`gb_file_exists`](../fs.lm2#L2083):**

```lm2
fs\gb\file_exists(input_filepath)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:7853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7853) · [gb.h:7901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7901)

Source: [gb.h:2056](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2056) · [gb.h:2057](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2057)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_exists](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2057)


<a id="method-capi_761b154322dc8fd6"></a>
## `gb_file_free_contents`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fc` | `@gbFileContents` | Whole-file buffer descriptor retaining its allocation and byte length. † |

```c
GB_DEF void gb_file_free_contents ( gbFileContents * fc )
```

**Native result:** `void`.

**Call shape [`gb_file_free_contents`](../fs.lm2#L2484):**

```lm2
fs\gb\file_free_contents(input_fc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8063)

Source: [gb.h:2053](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2053)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_free_contents](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2053)


<a id="method-capi_a8680cfcf445858e"></a>
## `gb_file_get_standard`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `std` | `gbFileStandardType` | Standard stream selector for input, output or error output. † |

**LMX result type:** `gbFile_ptr_const`.

```c
GB_DEF gbFile * const gb_file_get_standard ( gbFileStandardType std )
```

**Native result:** `gbFile * const`.

**Call shape [`gb_file_get_standard`](../fs.lm2#L2182):**

```lm2
fs\gb\file_get_standard(input_std)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:7823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7823) · [gb.h:7873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7873)

Source: [gb.h:2020](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2020)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_get_standard](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2020)


<a id="method-capi_dee8d3e8285f6394"></a>
## `gb_file_has_changed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_file_has_changed ( gbFile * file )
```

**Native result:** `b32`.

**Call shape [`gb_file_has_changed`](../fs.lm2#L2438):**

```lm2
fs\gb\file_has_changed(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7806)

Source: [gb.h:2040](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2040)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_has_changed](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2040)


<a id="method-capi_b14ce91ae27718ea"></a>
## `gb_file_last_write_time`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filepath` | `const_char_ptr` | Filesystem path of the file to inspect or read. † |

**LMX result type:** `gbFileTime`.

```c
GB_DEF gbFileTime gb_file_last_write_time ( char const * filepath )
```

**Native result:** `gbFileTime`.

**Call shape [`gb_file_last_write_time`](../fs.lm2#L2092):**

```lm2
fs\gb\file_last_write_time(input_filepath)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:7909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7909) · [gb.h:7986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7986)

Source: [gb.h:2058](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2058)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_last_write_time](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2058)


<a id="method-capi_474004d76d4a09e4"></a>
## `gb_file_move`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `existing_filename` | `const_char_ptr` | Path of the existing source file. † |
| `new_filename` | `const_char_ptr` | Destination path for the copied or moved file. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_file_move ( char const * existing_filename , char const * new_filename )
```

**Native result:** `b32`.

**Call shape [`gb_file_move`](../fs.lm2#L2064):**

```lm2
fs\gb\file_move(input_existing_filename input_new_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:7950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7950) · [gb.h:8018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8018)

Source: [gb.h:2060](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2060)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_move](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2060)


<a id="method-capi_ec3d9848c7b259b0"></a>
## `gb_file_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |

**LMX result type:** `const_char_ptr`.

```c
GB_DEF char const * gb_file_name ( gbFile * file )
```

**Native result:** `char const *`.

**Call shape [`gb_file_name`](../fs.lm2#L2447):**

```lm2
fs\gb\file_name(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7804)

Source: [gb.h:2038](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2038)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_name](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2038)


<a id="method-capi_c4b9bf1c4e91af21"></a>
## `gb_file_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |
| `fd` | `gbFileDescriptor` | Native file descriptor wrapped by the gb file object. † |
| `ops` | `gbFileOperations` | File-operation callbacks implementing reading, writing, seeking and closing. † |
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `gbFileError`.

```c
GB_DEF gbFileError gb_file_new ( gbFile * file , gbFileDescriptor fd , gbFileOperations ops , char const * filename )
```

**Native result:** `gbFileError`.

**Call shape [`gb_file_new`](../fs.lm2#L2332):**

```lm2
fs\gb\file_new(input_file input_fd input_ops input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7684)

Source: [gb.h:2025](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2025)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_new](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2025)


<a id="method-capi_02cce8b6e229675f"></a>
## `gb_file_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `gbFileError`.

```c
GB_DEF gbFileError gb_file_open ( gbFile * file , char const * filename )
```

**Native result:** `gbFileError`.

**Call shape [`gb_file_open`](../fs.lm2#L2268):**

```lm2
fs\gb\file_open(input_file input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7799)

Source: [gb.h:2023](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2023)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_open](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2023)


<a id="method-capi_b59661983b80b74f"></a>
## `gb_file_open_mode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |
| `mode` | `gbFileMode` | File-opening mode specifying read, write and append access. † |
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `gbFileError`.

```c
GB_DEF gbFileError gb_file_open_mode ( gbFile * file , gbFileMode mode , char const * filename )
```

**Native result:** `gbFileError`.

**Call shape [`gb_file_open_mode`](../fs.lm2#L2346):**

```lm2
fs\gb\file_open_mode(input_file input_mode input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7701)

Source: [gb.h:2024](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2024)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_open_mode](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2024)


<a id="method-capi_144a5a6b55ac0d77"></a>
## `gb_file_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |
| `buffer` | `@` | Destination for bytes read from the file. † |
| `size` | `isize` | Requested byte count for the file transfer. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_file_read ( gbFile * file , void * buffer , isize size )
```

**Native result:** `b32`.

**Call shape [`gb_file_read`](../fs.lm2#L2394):**

```lm2
fs\gb\file_read(input_file input_buffer input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7790)

Source: [gb.h:2035](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2035)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_read](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2035)


<a id="method-capi_6df142cd4568c230"></a>
## `gb_file_read_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |
| `buffer` | `@` | Destination for bytes read from the file. † |
| `size` | `isize` | Requested byte count for the file transfer. † |
| `offset` | `i64` | Byte position in the file at which the operation starts. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_file_read_at ( gbFile * file , void * buffer , isize size , i64 offset )
```

**Native result:** `b32`.

**Call shape [`gb_file_read_at`](../fs.lm2#L2410):**

```lm2
fs\gb\file_read_at(input_file input_buffer input_size input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7754](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7754)

Source: [gb.h:2028](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2028)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_read_at](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2028)


<a id="method-capi_4266d094b7a15631"></a>
## `gb_file_read_at_check`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |
| `buffer` | `@` | Destination for bytes read from the file. † |
| `size` | `isize` | Requested byte count for the file transfer. † |
| `offset` | `i64` | Byte position in the file at which the operation starts. † |
| `bytes_read` | `@isize` | Receives the number of bytes actually read. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_file_read_at_check ( gbFile * file , void * buffer , isize size , i64 offset , isize * bytes_read )
```

**Native result:** `b32`.

**Call shape [`gb_file_read_at_check`](../fs.lm2#L2428):**

```lm2
fs\gb\file_read_at_check(input_file input_buffer input_size input_offset input_bytes_read)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7743)

Source: [gb.h:2026](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2026)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_read_at_check](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2026)


<a id="method-capi_116d1014a0058092"></a>
## `gb_file_read_contents`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `zero_terminate` | `b32` | Nonzero appends a zero byte to the loaded file buffer for string use. † |
| `filepath` | `const_char_ptr` | Filesystem path of the file to inspect or read. † |

**LMX result type:** `gbFileContents`.

```c
GB_DEF gbFileContents gb_file_read_contents ( gbAllocator a , b32 zero_terminate , char const * filepath )
```

**Native result:** `gbFileContents`.

**Call shape [`gb_file_read_contents`](../fs.lm2#L2250):**

```lm2
fs\gb\file_read_contents(input_a input_zero_terminate input_filepath)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8040)

Source: [gb.h:2052](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2052)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_read_contents](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2052)


<a id="method-capi_a60b72607ee02635"></a>
## `gb_file_remove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_file_remove ( char const * filename )
```

**Native result:** `b32`.

**Call shape [`gb_file_remove`](../fs.lm2#L2073):**

```lm2
fs\gb\file_remove(input_filename)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:7969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7969) · [gb.h:8025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8025)

Source: [gb.h:2061](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2061)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_remove](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2061)


<a id="method-capi_50077bcd4d58b0e3"></a>
## `gb_file_seek`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |
| `offset` | `i64` | Byte position in the file at which the operation starts. † |

**LMX result type:** `i64`.

```c
GB_DEF i64 gb_file_seek ( gbFile * file , i64 offset )
```

**Native result:** `i64`.

**Call shape [`gb_file_seek`](../fs.lm2#L2369):**

```lm2
fs\gb\file_seek(input_file input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7762)

Source: [gb.h:2030](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2030)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_seek](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2030)


<a id="method-capi_0aaf7e7296ef4ae3"></a>
## `gb_file_seek_to_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |

**LMX result type:** `i64`.

```c
GB_DEF i64 gb_file_seek_to_end ( gbFile * file )
```

**Native result:** `i64`.

**Call shape [`gb_file_seek_to_end`](../fs.lm2#L2465):**

```lm2
fs\gb\file_seek_to_end(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7769)

Source: [gb.h:2031](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2031)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_seek_to_end](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2031)


<a id="method-capi_a7fae2b54f384058"></a>
## `gb_file_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |

**LMX result type:** `i64`.

```c
GB_DEF i64 gb_file_size ( gbFile * file )
```

**Native result:** `i64`.

**Call shape [`gb_file_size`](../fs.lm2#L2470):**

```lm2
fs\gb\file_size(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:7835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7835) · [gb.h:7885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7885)

Source: [gb.h:2037](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2037)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_size](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2037)


<a id="method-capi_6e2ddd6689a36a24"></a>
## `gb_file_skip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |
| `bytes` | `i64` | Amount of data measured in bytes. † |

**LMX result type:** `i64`.

```c
GB_DEF i64 gb_file_skip ( gbFile * file , i64 bytes )
```

**Native result:** `i64`.

**Call shape [`gb_file_skip`](../fs.lm2#L2358):**

```lm2
fs\gb\file_skip(input_file input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7777)

Source: [gb.h:2032](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2032)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_skip](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2032)


<a id="method-capi_bc5e55abee7354fd"></a>
## `gb_file_tell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |

**LMX result type:** `i64`.

```c
GB_DEF i64 gb_file_tell ( gbFile * file )
```

**Native result:** `i64`.

**Call shape [`gb_file_tell`](../fs.lm2#L2475):**

```lm2
fs\gb\file_tell(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7784)

Source: [gb.h:2033](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2033)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_tell](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2033)


<a id="method-capi_7fa0e0d40894c993"></a>
## `gb_file_truncate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |
| `size` | `i64` | Requested new file length in bytes. † |

**LMX result type:** `gbFileError`.

```c
GB_DEF gbFileError gb_file_truncate ( gbFile * file , i64 size )
```

**Native result:** `gbFileError`.

**Call shape [`gb_file_truncate`](../fs.lm2#L2380):**

```lm2
fs\gb\file_truncate(input_file input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:7841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7841) · [gb.h:7894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7894)

Source: [gb.h:2039](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2039)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_truncate](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2039)


<a id="method-capi_e49789aceb5d7098"></a>
## `gb_file_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |
| `buffer` | `const_void_ptr` | Input bytes to write to the file. † |
| `size` | `isize` | Requested byte count for the file transfer. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_file_write ( gbFile * file , void const * buffer , isize size )
```

**Native result:** `b32`.

**Call shape [`gb_file_write`](../fs.lm2#L2282):**

```lm2
fs\gb\file_write(input_file input_buffer input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7791)

Source: [gb.h:2036](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2036)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_write](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2036)


<a id="method-capi_96319c4b6766be36"></a>
## `gb_file_write_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |
| `buffer` | `const_void_ptr` | Input bytes to write to the file. † |
| `size` | `isize` | Requested byte count for the file transfer. † |
| `offset` | `i64` | Byte position in the file at which the operation starts. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_file_write_at ( gbFile * file , void const * buffer , isize size , i64 offset )
```

**Native result:** `b32`.

**Call shape [`gb_file_write_at`](../fs.lm2#L2298):**

```lm2
fs\gb\file_write_at(input_file input_buffer input_size input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7758)

Source: [gb.h:2029](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2029)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_write_at](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2029)


<a id="method-capi_24ae88842ef7d9bb"></a>
## `gb_file_write_at_check`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |
| `buffer` | `const_void_ptr` | Input bytes to write to the file. † |
| `size` | `isize` | Requested byte count for the file transfer. † |
| `offset` | `i64` | Byte position in the file at which the operation starts. † |
| `bytes_written` | `@isize` | Receives the number of bytes actually written. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_file_write_at_check ( gbFile * file , void const * buffer , isize size , i64 offset , isize * bytes_written )
```

**Native result:** `b32`.

**Call shape [`gb_file_write_at_check`](../fs.lm2#L2316):**

```lm2
fs\gb\file_write_at_check(input_file input_buffer input_size input_offset input_bytes_written)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7748)

Source: [gb.h:2027](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2027)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_write_at_check](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2027)


<a id="method-capi_cd6818a6f3f6d087"></a>
## `gb_fnv32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_void_ptr` | Input byte sequence used to calculate the checksum or hash. † |
| `len` | `isize` | Number of input bytes included in the checksum or hash. † |

**LMX result type:** `u32`.

```c
GB_EXTERN u32 gb_fnv32 ( void const * data , isize len )
```

**Native result:** `u32`.

**Call shape [`gb_fnv32`](../hash.lm2#L566):**

```lm2
hash\gb\fnv32(input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7240)

Source: [gb.h:1761](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1761)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_fnv32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1761)


<a id="method-capi_93e8ba0de736fdd8"></a>
## `gb_fnv32a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_void_ptr` | Input byte sequence used to calculate the checksum or hash. † |
| `len` | `isize` | Number of input bytes included in the checksum or hash. † |

**LMX result type:** `u32`.

```c
GB_EXTERN u32 gb_fnv32a ( void const * data , isize len )
```

**Native result:** `u32`.

**Call shape [`gb_fnv32a`](../hash.lm2#L572):**

```lm2
hash\gb\fnv32a(input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7264)

Source: [gb.h:1763](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1763)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_fnv32a](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1763)


<a id="method-capi_fe81db9404371a7f"></a>
## `gb_fnv64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_void_ptr` | Input byte sequence used to calculate the checksum or hash. † |
| `len` | `isize` | Number of input bytes included in the checksum or hash. † |

**LMX result type:** `u64`.

```c
GB_EXTERN u64 gb_fnv64 ( void const * data , isize len )
```

**Native result:** `u64`.

**Call shape [`gb_fnv64`](../hash.lm2#L596):**

```lm2
hash\gb\fnv64(input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7252)

Source: [gb.h:1762](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1762)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_fnv64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1762)


<a id="method-capi_d219db477de9dadc"></a>
## `gb_fnv64a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_void_ptr` | Input byte sequence used to calculate the checksum or hash. † |
| `len` | `isize` | Number of input bytes included in the checksum or hash. † |

**LMX result type:** `u64`.

```c
GB_EXTERN u64 gb_fnv64a ( void const * data , isize len )
```

**Native result:** `u64`.

**Call shape [`gb_fnv64a`](../hash.lm2#L602):**

```lm2
hash\gb\fnv64a(input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7276)

Source: [gb.h:1764](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1764)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_fnv64a](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1764)


<a id="method-capi_7948c4b2f5180726"></a>
## `gb_fprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@gbFile` | File object used for file-system I/O. † |
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `isize`.

```c
GB_DEF isize gb_fprintf ( gbFile * f , char const * fmt , ... ) GB_PRINTF_ARGS ( 2 )
```

**Native result:** `isize`.

**Call form `gb_fprintf`:** variadic arguments require a finite typed specialization

**Implementation in header:** [gb.h:8207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8207)

Source: [gb.h:2090](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2090)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_fprintf](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2090)


<a id="method-capi_a8e819d5b3dbe4a5"></a>
## `gb_fprintf_va`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@gbFile` | File object used for file-system I/O. † |
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `va` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_fprintf_va ( gbFile * f , char const * fmt , va_list va )
```

**Native result:** `isize`.

**Call shape [`gb_fprintf_va`](../text.lm2#L3776):**

```lm2
text\gb\fprintf_va(input_f input_fmt input_va)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8244)

Source: [gb.h:2091](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2091)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_fprintf_va](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2091)


<a id="method-capi_964286874dec6ba1"></a>
## `gb_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `ptr` | `@` | Allocation owned by the selected allocator to release. † |

```c
GB_DEF void gb_free ( gbAllocator a , void * ptr )
```

**Native result:** `void`.

**Call shape [`gb_free`](../os.lm2#L4908):**

```lm2
os\memory\gb\free(input_a input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4033)

Source: [gb.h:1119](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1119)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_free](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1119)


<a id="method-capi_47cf9a5382d7c9db"></a>
## `gb_free_all`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |

```c
GB_DEF void gb_free_all ( gbAllocator a )
```

**Native result:** `void`.

**Call shape [`gb_free_all`](../os.lm2#L4718):**

```lm2
os\memory\gb\free_all(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4034)

Source: [gb.h:1120](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1120)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_free_all](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1120)


<a id="method-capi_aef628cdfdcea739"></a>
## `gb_free_list_allocator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fl` | `@gbFreeList` | Free-list allocator state containing available blocks and allocation accounting. † |

**LMX result type:** `gbAllocator`.

```c
GB_DEF gbAllocator gb_free_list_allocator ( gbFreeList * fl )
```

Allocation Types: alloc, free, free_all, resize

**Native result:** `gbAllocator`.

**Call shape [`gb_free_list_allocator`](../os.lm2#L5242):**

```lm2
os\memory\gb\free_list_allocator(input_fl)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5571)

Source: [gb.h:1266](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1266) · [gb.h:1267](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1267)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_free_list_allocator](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1267)


<a id="method-capi_ec3ad3398e47f62e"></a>
## `gb_free_list_allocator_proc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `allocator_data` | `@` | State of the selected arena, pool, free-list, scratch or heap allocator. † |
| `type` | `gbAllocationType` | Allocation operation selector: allocate, free, free-all or resize. † |
| `size` | `isize` | Requested allocation or resized payload length in bytes. † |
| `alignment` | `isize` | Required alignment of the allocated or accessed memory. † |
| `old_memory` | `@` | Existing allocation passed to a free or resize operation. † |
| `old_size` | `isize` | Previous payload length in bytes for the existing allocation. † |
| `flags` | `u64` | Allocation flags, including whether newly allocated memory should be cleared. † |

**LMX result type:** `@`.

```c
extern void * gb_free_list_allocator_proc ( void * allocator_data , gbAllocationType type , isize size , isize alignment , void * old_memory , isize old_size , u64 flags )
```

**Native result:** `void *`.

**Call shape [`gb_free_list_allocator_proc`](../os.lm2#L4996):**

```lm2
os\memory\gb\free_list_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gb.h:1268](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1268)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_free_list_allocator_proc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1268)


<a id="method-capi_ba7cb8f4fdd48743"></a>
## `gb_free_list_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fl` | `@gbFreeList` | Free-list allocator state containing available blocks and allocation accounting. † |
| `start` | `@` | Start of the caller-provided memory region used as allocator storage. † |
| `size` | `isize` | Byte capacity of the backing memory region. † |

```c
GB_DEF void gb_free_list_init ( gbFreeList * fl , void * start , isize size )
```

**Native result:** `void`.

**Call shape [`gb_free_list_init`](../os.lm2#L5154):**

```lm2
os\memory\gb\free_list_init(input_fl input_start input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5553)

Source: [gb.h:1263](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1263)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_free_list_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1263)


<a id="method-capi_31e1d7e0b369b0af"></a>
## `gb_free_list_init_from_allocator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fl` | `@gbFreeList` | Free-list allocator state containing available blocks and allocation accounting. † |
| `backing` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `size` | `isize` | Byte capacity of the backing memory region. † |

```c
GB_DEF void gb_free_list_init_from_allocator ( gbFreeList * fl , gbAllocator backing , isize size )
```

**Native result:** `void`.

**Call shape [`gb_free_list_init_from_allocator`](../os.lm2#L5141):**

```lm2
os\memory\gb\free_list_init_from_allocator(input_fl input_backing input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5564)

Source: [gb.h:1264](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1264)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_free_list_init_from_allocator](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1264)


<a id="method-capi_37586b9166e0c1d4"></a>
## `gb_heap_allocator`

### Arguments

No arguments.

**LMX result type:** `gbAllocator`.

```c
GB_DEF gbAllocator gb_heap_allocator ( void )
```

Probably use a custom heap allocator system that doesn't depend on malloc/free Base it off TCMalloc or something else? Or something entirely custom?

**Native result:** `gbAllocator`.

**Call shape [`gb_heap_allocator`](../os.lm2#L5197):**

```lm2
os\memory\gb\heap_allocator()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [gb.h:4878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4878)

Source: [gb.h:1142](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1142) · [gb.h:1144](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1144)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_heap_allocator](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1144)


<a id="method-capi_a0db980c7b2d80e6"></a>
## `gb_heap_allocator_proc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `allocator_data` | `@` | State of the selected arena, pool, free-list, scratch or heap allocator. † |
| `type` | `gbAllocationType` | Allocation operation selector: allocate, free, free-all or resize. † |
| `size` | `isize` | Requested allocation or resized payload length in bytes. † |
| `alignment` | `isize` | Required alignment of the allocated or accessed memory. † |
| `old_memory` | `@` | Existing allocation passed to a free or resize operation. † |
| `old_size` | `isize` | Previous payload length in bytes for the existing allocation. † |
| `flags` | `u64` | Allocation flags, including whether newly allocated memory should be cleared. † |

**LMX result type:** `@`.

```c
extern void * gb_heap_allocator_proc ( void * allocator_data , gbAllocationType type , isize size , isize alignment , void * old_memory , isize old_size , u64 flags )
```

**Native result:** `void *`.

**Call shape [`gb_heap_allocator_proc`](../os.lm2#L5007):**

```lm2
os\memory\gb\heap_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gb.h:1145](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1145)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_heap_allocator_proc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1145)


<a id="method-capi_be538fc6bd3a4758"></a>
## `gb_hex_digit_to_int`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `char` | Character whose classification or converted value is requested. † |

**LMX result type:** `i32`.

```c
GB_DEF i32 gb_hex_digit_to_int ( char c )
```

**Native result:** `i32`.

**Call shape [`gb_hex_digit_to_int`](../os.lm2#L2081):**

```lm2
os\gb\hex_digit_to_int(input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6055)

Source: [gb.h:1360](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1360)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_hex_digit_to_int](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1360)


<a id="method-capi_390abbf68a7bc06a"></a>
## `gb_i64_to_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `i64` | Integer to format as a textual number. † |
| `string` | `@char` | Output string receiving the integer's textual representation. † |
| `base` | `i32` | Numeral radix used for integer formatting or parsing. † |

```c
GB_DEF void gb_i64_to_str ( i64 value , char * string , i32 base )
```

**Native result:** `void`.

**Call shape [`gb_i64_to_str`](../os.lm2#L2473):**

```lm2
os\gb\i64_to_str(input_value input_string input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6403)

Source: [gb.h:1392](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1392)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_i64_to_str](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1392)


<a id="method-capi_f7a5b65cecd0b080"></a>
## `gb_ini_error_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `gbIniError_const` | INI parser error value whose explanatory text is requested. † |

**LMX result type:** `const_char_ptr`.

```c
char const * gb_ini_error_string ( gbIniError const err )
```

**Native result:** `char const *`.

**Call shape [`gb_ini_error_string`](../document.lm2#L22647):**

```lm2
document\config\gb\ini_error_string(input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb_ini.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-245)

Source: [gb_ini.h:245](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L245)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_ini_error_string](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L245)


<a id="method-capi_1c8fd6913e4e8f25"></a>
## `gb_ini_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |
| `handler_func` | `@gbIniHandler` | Callback receiving each parsed INI section, key and value. † |
| `data` | `@` | Application context passed to the INI entry callback. † |

**LMX result type:** `gbIniError`.

```c
gbIniError gb_ini_parse ( char const * filename , gbIniHandler * handler_func , void * data )
```

**Native result:** `gbIniError`.

**Call shape [`gb_ini_parse`](../document.lm2#L22671):**

```lm2
document\config\gb\ini_parse(input_filename input_handler_func input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb_ini.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-333)

Source: [gb_ini.h:242](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L242)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_ini_parse](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L242)


<a id="method-capi_475832fbac434872"></a>
## `gb_ini_parse_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@FILE` | C file stream used by the operation. † |
| `handler_func` | `@gbIniHandler` | Callback receiving each parsed INI section, key and value. † |
| `data` | `@` | Application context passed to the INI entry callback. † |

**LMX result type:** `gbIniError`.

```c
gbIniError gb_ini_parse_file ( FILE * file , gbIniHandler * handler_func , void * data )
```

**Native result:** `gbIniError`.

**Call shape [`gb_ini_parse_file`](../document.lm2#L22685):**

```lm2
document\config\gb\ini_parse_file(input_file input_handler_func input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb_ini.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-347)

Source: [gb_ini.h:243](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L243)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_ini_parse_file](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb_ini.h#L243)


<a id="method-capi_9969bf89bc7a0aef"></a>
## `gb_is_power_of_two`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `isize` | Integer tested for being a positive power of two. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_is_power_of_two ( isize x )
```

/////////////////////////////////////////////////////////////

Memory

**Native result:** `b32`.

**Call shape [`gb_is_power_of_two`](../os.lm2#L2360):**

```lm2
os\gb\is_power_of_two(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:3632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3632)

Source: [gb.h:792](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L792) · [gb.h:799](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L799)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_is_power_of_two](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L799)


<a id="method-capi_9b5564f03bb198ed"></a>
## `gb_key_state_update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@gbKeyState` | Key-state record retaining current press and transition flags. † |
| `is_down` | `b32` | Current physical key state, true when pressed. † |

```c
GB_DEF void gb_key_state_update ( gbKeyState * s , b32 is_down )
```

**Native result:** `void`.

**Call shape [`gb_key_state_update`](../os.lm2#L2602):**

```lm2
os\gb\key_state_update(input_s input_is_down)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:9042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9042)

Source: [gb.h:2314](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2314)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_key_state_update](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2314)


<a id="method-capi_acc12f29d47aa774"></a>
## `gb_lfence`

### Arguments

No arguments.

```c
GB_DEF void gb_lfence ( void )
```

**Native result:** `void`.

**Call shape [`gb_lfence`](../os.lm2#L2823):**

```lm2
os\gb\lfence()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [gb.h:4575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4575)

Source: [gb.h:917](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L917)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_lfence](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L917)


<a id="method-capi_4a1aef0335fe53ea"></a>
## `gb_memchr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_void_ptr` | Memory range searched for the requested byte. † |
| `byte_value` | `u8` | Byte value sought in the memory range. † |
| `size` | `isize` | Number of bytes in the memory operation. † |

**LMX result type:** `const_void_ptr`.

```c
GB_DEF void const * gb_memchr ( void const * data , u8 byte_value , isize size )
```

**Native result:** `void const *`.

**Call shape [`gb_memchr`](../os.lm2#L4806):**

```lm2
os\memory\gb\memchr(input_data input_byte_value input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:3994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3994)

Source: [gb.h:821](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L821)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_memchr](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L821)


<a id="method-capi_513c04371e168498"></a>
## `gb_memcompare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `const_void_ptr` | One of the two memory ranges compared byte by byte. † |
| `s2` | `const_void_ptr` | One of the two memory ranges compared byte by byte. † |
| `size` | `isize` | Number of bytes in the memory operation. † |

**LMX result type:** `i32`.

```c
GB_DEF i32 gb_memcompare ( void const * s1 , void const * s2 , isize size )
```

**Native result:** `i32`.

**Call shape [`gb_memcompare`](../os.lm2#L4792):**

```lm2
os\memory\gb\memcompare(input_s1 input_s2 input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:3938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3938)

Source: [gb.h:819](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L819)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_memcompare](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L819)


<a id="method-capi_7b4269e649637d2f"></a>
## `gb_memcopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@` | Destination storage for the operation result. † |
| `source` | `const_void_ptr` | Source data used by the operation. † |
| `size` | `isize` | Number of bytes in the memory operation. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_memcopy ( void * dest , void const * source , isize size )
```

**Native result:** `void *`.

**Call shape [`gb_memcopy`](../os.lm2#L4956):**

```lm2
os\memory\gb\memcopy(input_dest input_source input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:3662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3662)

Source: [gb.h:816](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L816)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_memcopy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L816)


<a id="method-capi_0be80850377bfa5d"></a>
## `gb_memmove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@` | Destination storage for the operation result. † |
| `source` | `const_void_ptr` | Source data used by the operation. † |
| `size` | `isize` | Number of bytes in the memory operation. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_memmove ( void * dest , void const * source , isize size )
```

**Native result:** `void *`.

**Call shape [`gb_memmove`](../os.lm2#L4963):**

```lm2
os\memory\gb\memmove(input_dest input_source input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:3822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3822)

Source: [gb.h:817](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L817)

**Further reading:** [DevDocs: memmove (related C operation)](https://devdocs.io/c/string/byte/memmove) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_memmove](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L817)


<a id="method-capi_420b6e009dcbd52d"></a>
## `gb_memrchr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_void_ptr` | Memory range searched for the requested byte. † |
| `byte_value` | `u8` | Byte value sought in the memory range. † |
| `size` | `isize` | Number of bytes in the memory operation. † |

**LMX result type:** `const_void_ptr`.

```c
GB_DEF void const * gb_memrchr ( void const * data , u8 byte_value , isize size )
```

**Native result:** `void const *`.

**Call shape [`gb_memrchr`](../os.lm2#L4813):**

```lm2
os\memory\gb\memrchr(input_data input_byte_value input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4020)

Source: [gb.h:822](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L822)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_memrchr](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L822)


<a id="method-capi_e2f57d4c3a035723"></a>
## `gb_memset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | Destination memory range to fill with one repeated byte. † |
| `byte_value` | `u8` | Byte value copied into every destination position. † |
| `size` | `isize` | Number of bytes in the memory operation. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_memset ( void * data , u8 byte_value , isize size )
```

**Native result:** `void *`.

**Call shape [`gb_memset`](../os.lm2#L5058):**

```lm2
os\memory\gb\memset(input_data input_byte_value input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:3869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3869)

Source: [gb.h:818](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L818)

**Further reading:** [DevDocs: memset (related C operation)](https://devdocs.io/c/string/byte/memset) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_memset](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L818)


<a id="method-capi_e7b5a79f907259b0"></a>
## `gb_memswap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `i` | `@` | One of the two memory regions whose contents are exchanged. † |
| `j` | `@` | One of the two memory regions whose contents are exchanged. † |
| `size` | `isize` | Number of bytes in the memory operation. † |

```c
GB_DEF void gb_memswap ( void * i , void * j , isize size )
```

**Native result:** `void`.

**Call shape [`gb_memswap`](../os.lm2#L5044):**

```lm2
os\memory\gb\memswap(input_i input_j input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:3956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3956)

Source: [gb.h:820](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L820)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_memswap](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L820)


<a id="method-capi_5efe38b7599bceb1"></a>
## `gb_mfence`

### Arguments

No arguments.

```c
GB_DEF void gb_mfence ( void )
```

**Native result:** `void`.

**Call shape [`gb_mfence`](../os.lm2#L2828):**

```lm2
os\gb\mfence()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [gb.h:4551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4551)

Source: [gb.h:915](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L915)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_mfence](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L915)


<a id="method-capi_ea445baed02fcc86"></a>
## `gb_murmur32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_void_ptr` | Input byte sequence used to calculate the checksum or hash. † |
| `len` | `isize` | Number of input bytes included in the checksum or hash. † |

**LMX result type:** `u32`.

```c
GB_EXTERN u32 gb_murmur32 ( void const * data , isize len )
```

Default seed of 0x9747b28c NOTE(bill): I prefer using murmur64 for most hashes

**Native result:** `u32`.

**Call shape [`gb_murmur32`](../hash.lm2#L579):**

```lm2
hash\gb\murmur32(input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7288)

Source: [gb.h:1766](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1766) · [gb.h:1768](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1768)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_murmur32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1768)


<a id="method-capi_ffec062d3029a113"></a>
## `gb_murmur32_seed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_void_ptr` | Input byte sequence used to calculate the checksum or hash. † |
| `len` | `isize` | Number of input bytes included in the checksum or hash. † |
| `seed` | `u32` | Seed mixed into the hash calculation. † |

**LMX result type:** `u32`.

```c
GB_EXTERN u32 gb_murmur32_seed ( void const * data , isize len , u32 seed )
```

**Native result:** `u32`.

**Call shape [`gb_murmur32_seed`](../hash.lm2#L622):**

```lm2
hash\gb\murmur32_seed(input_data input_len input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7291)

Source: [gb.h:1771](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1771)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_murmur32_seed](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1771)


<a id="method-capi_64d25dae16efa046"></a>
## `gb_murmur64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_void_ptr` | Input byte sequence used to calculate the checksum or hash. † |
| `len` | `isize` | Number of input bytes included in the checksum or hash. † |

**LMX result type:** `u64`.

```c
GB_EXTERN u64 gb_murmur64 ( void const * data , isize len )
```

**Native result:** `u64`.

**Call shape [`gb_murmur64`](../hash.lm2#L608):**

```lm2
hash\gb\murmur64(input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7289)

Source: [gb.h:1769](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1769)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_murmur64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1769)


<a id="method-capi_02a24b418363c8e0"></a>
## `gb_murmur64_seed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_void_ptr` | Input byte sequence used to calculate the checksum or hash. † |
| `len` | `isize` | Number of input bytes included in the checksum or hash. † |
| `seed` | `u64` | Seed mixed into the hash calculation. † |

**LMX result type:** `u64`.

```c
GB_EXTERN u64 gb_murmur64_seed ( void const * data , isize len , u64 seed )
```

**Native result:** `u64`.

**Call shape [`gb_murmur64_seed`](../hash.lm2#L636):**

```lm2
hash\gb\murmur64_seed(input_data input_len input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:7338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7338)

Source: [gb.h:1772](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1772)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_murmur64_seed](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1772)


<a id="method-capi_3ebfe1d1ef728b9c"></a>
## `gb_mutex_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@gbMutex` | Mutual-exclusion synchronization object. † |

```c
GB_DEF void gb_mutex_destroy ( gbMutex * m )
```

**Native result:** `void`.

**Call shape [`gb_mutex_destroy`](../os.lm2#L11706):**

```lm2
os\thread\gb\mutex_destroy(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4622)

Source: [gb.h:948](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L948)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_mutex_destroy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L948)


<a id="method-capi_5991e23377880324"></a>
## `gb_mutex_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@gbMutex` | Mutual-exclusion synchronization object. † |

```c
GB_DEF void gb_mutex_init ( gbMutex * m )
```

**Native result:** `void`.

**Call shape [`gb_mutex_init`](../os.lm2#L11711):**

```lm2
os\thread\gb\mutex_init(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4612)

Source: [gb.h:947](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L947)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_mutex_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L947)


<a id="method-capi_b1214a9dcd114a1c"></a>
## `gb_mutex_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@gbMutex` | Mutual-exclusion synchronization object. † |

```c
GB_DEF void gb_mutex_lock ( gbMutex * m )
```

**Native result:** `void`.

**Call shape [`gb_mutex_lock`](../os.lm2#L11716):**

```lm2
os\thread\gb\mutex_lock(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4630)

Source: [gb.h:949](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L949)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_mutex_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L949)


<a id="method-capi_14f7219be35e9d60"></a>
## `gb_mutex_try_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@gbMutex` | Mutual-exclusion synchronization object. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_mutex_try_lock ( gbMutex * m )
```

**Native result:** `b32`.

**Call shape [`gb_mutex_try_lock`](../os.lm2#L11698):**

```lm2
os\thread\gb\mutex_try_lock(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4638)

Source: [gb.h:950](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L950)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_mutex_try_lock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L950)


<a id="method-capi_9bcd799f65461f24"></a>
## `gb_mutex_unlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@gbMutex` | Mutual-exclusion synchronization object. † |

```c
GB_DEF void gb_mutex_unlock ( gbMutex * m )
```

**Native result:** `void`.

**Call shape [`gb_mutex_unlock`](../os.lm2#L11721):**

```lm2
os\thread\gb\mutex_unlock(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4646)

Source: [gb.h:951](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L951)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_mutex_unlock](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L951)


<a id="method-capi_cef96ba1ccdeae90"></a>
## `gb_path_base_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `const_char_ptr`.

```c
GB_DEF char const * gb_path_base_name ( char const * path )
```

**Native result:** `char const *`.

**Call shape [`gb_path_base_name`](../os.lm2#L6441):**

```lm2
os\path\gb\path_base_name(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8100)

Source: [gb.h:2075](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2075)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_path_base_name](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2075)


<a id="method-capi_59646a54d139ce76"></a>
## `gb_path_extension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `const_char_ptr`.

```c
GB_DEF char const * gb_path_extension ( char const * path )
```

**Native result:** `char const *`.

**Call shape [`gb_path_extension`](../os.lm2#L6446):**

```lm2
os\path\gb\path_extension(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8107)

Source: [gb.h:2076](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2076)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_path_extension](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2076)


<a id="method-capi_cf6a39c5d0630973"></a>
## `gb_path_get_full_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `@char`.

```c
GB_DEF char * gb_path_get_full_name ( gbAllocator a , char const * path )
```

**Native result:** `char *`.

**Call shape [`gb_path_get_full_name`](../os.lm2#L6487):**

```lm2
os\path\gb\path_get_full_name(input_a input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8120)

Source: [gb.h:2077](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2077)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_path_get_full_name](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2077)


<a id="method-capi_c9b0aa026bb86e6c"></a>
## `gb_path_is_absolute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_path_is_absolute ( char const * path )
```

**Native result:** `b32`.

**Call shape [`gb_path_is_absolute`](../os.lm2#L6455):**

```lm2
os\path\gb\path_is_absolute(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8074)

Source: [gb.h:2072](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2072)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_path_is_absolute](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2072)


<a id="method-capi_a69b55a5b09feb5f"></a>
## `gb_path_is_relative`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_path_is_relative ( char const * path )
```

**Native result:** `b32`.

**Call shape [`gb_path_is_relative`](../os.lm2#L6460):**

```lm2
os\path\gb\path_is_relative(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8087)

Source: [gb.h:2073](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2073)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_path_is_relative](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2073)


<a id="method-capi_250eecade7aaaa9f"></a>
## `gb_path_is_root`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_path_is_root ( char const * path )
```

**Native result:** `b32`.

**Call shape [`gb_path_is_root`](../os.lm2#L6465):**

```lm2
os\path\gb\path_is_root(input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8089)

Source: [gb.h:2074](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2074)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_path_is_root](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2074)


<a id="method-capi_0d4a2f4786c8cdf0"></a>
## `gb_platform_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |

```c
GB_DEF void gb_platform_destroy ( gbPlatform * p )
```

**Native result:** `void`.

**Call shape [`gb_platform_destroy`](../os.lm2#L2888):**

```lm2
os\gb\platform_destroy(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:9805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9805) · [gb.h:10624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10624)

Source: [gb.h:2509](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2509)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_platform_destroy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2509)


<a id="method-capi_5adbdc155d45539d"></a>
## `gb_platform_display`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |

```c
GB_DEF void gb_platform_display ( gbPlatform * p )
```

**Native result:** `void`.

**Call shape [`gb_platform_display`](../os.lm2#L2893):**

```lm2
os\gb\platform_display(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:9782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9782) · [gb.h:10605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10605)

Source: [gb.h:2508](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2508)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_platform_display](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2508)


<a id="method-capi_0dcd4905f95fa95e"></a>
## `gb_platform_get_clipboard_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |

**LMX result type:** `@char`.

```c
GB_DEF char * gb_platform_get_clipboard_text ( gbPlatform * p , gbAllocator a )
```

Handle UTF-8

**Native result:** `char *`.

**Call shape [`gb_platform_get_clipboard_text`](../os.lm2#L2694):**

```lm2
os\gb\platform_get_clipboard_text(input_p input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:10015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10015) · [gb.h:10665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10665)

Source: [gb.h:10014](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L10014) · [gb.h:2515](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2515)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_platform_get_clipboard_text](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2515)


<a id="method-capi_ecee9bcf31fe155c"></a>
## `gb_platform_has_clipboard_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_platform_has_clipboard_text ( gbPlatform * p )
```

**Native result:** `b32`.

**Call shape [`gb_platform_has_clipboard_text`](../os.lm2#L2880):**

```lm2
os\gb\platform_has_clipboard_text(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:9962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9962) · [gb.h:10656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10656)

Source: [gb.h:2513](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2513)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_platform_has_clipboard_text](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2513)


<a id="method-capi_05c319c8dcc5b1b0"></a>
## `gb_platform_hide_window`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |

```c
GB_DEF void gb_platform_hide_window ( gbPlatform * p )
```

**Native result:** `void`.

**Call shape [`gb_platform_hide_window`](../os.lm2#L2898):**

```lm2
os\gb\platform_hide_window(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:9936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9936) · [gb.h:10702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10702)

Source: [gb.h:2522](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2522)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_platform_hide_window](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2522)


<a id="method-capi_e1e5e145624e3aff"></a>
## `gb_platform_init_with_opengl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |
| `window_title` | `const_char_ptr` | Initial window-title text. † |
| `width` | `i32` | Requested display or window width in pixels. † |
| `height` | `i32` | Requested display or window height in pixels. † |
| `window_flags` | `u32` | Window-creation flags selecting visibility, decoration and display behaviour. † |
| `major` | `i32` | Major version of the requested OpenGL context. † |
| `minor` | `i32` | Minor version of the requested OpenGL context. † |
| `core` | `b32` | Nonzero requests an OpenGL core-profile context. † |
| `compatible` | `b32` | Nonzero requests an OpenGL compatibility-profile context. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_platform_init_with_opengl ( gbPlatform * p , char const * window_title , i32 width , i32 height , u32 window_flags , i32 major , i32 minor , b32 core , b32 compatible )
```

OpenGL Rendering

**Native result:** `b32`.

**Call shape [`gb_platform_init_with_opengl`](../os.lm2#L2681):**

```lm2
os\gb\platform_init_with_opengl(input_p input_window_title input_width input_height input_window_flags input_major input_minor input_core input_compatible)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:9547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9547) · [gb.h:10283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10283)

Source: [gb.h:2505](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2505) · [gb.h:2506](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2506)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_platform_init_with_opengl](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2506)


<a id="method-capi_299576d7081d5a85"></a>
## `gb_platform_init_with_software`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |
| `window_title` | `const_char_ptr` | Initial window-title text. † |
| `width` | `i32` | Requested display or window width in pixels. † |
| `height` | `i32` | Requested display or window height in pixels. † |
| `window_flags` | `u32` | Window-creation flags selecting visibility, decoration and display behaviour. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_platform_init_with_software ( gbPlatform * p , char const * window_title , i32 width , i32 height , u32 window_flags )
```

Software rendering

**Native result:** `b32`.

**Call shape [`gb_platform_init_with_software`](../os.lm2#L2654):**

```lm2
os\gb\platform_init_with_software(input_p input_window_title input_width input_height input_window_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:9538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9538) · [gb.h:10278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10278)

Source: [gb.h:10277](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L10277) · [gb.h:2504](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2504)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_platform_init_with_software](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2504)


<a id="method-capi_3b97dd718d6d266b"></a>
## `gb_platform_make_opengl_context_current`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |

```c
GB_DEF void gb_platform_make_opengl_context_current ( gbPlatform * p )
```

**Native result:** `void`.

**Call shape [`gb_platform_make_opengl_context_current`](../os.lm2#L2903):**

```lm2
os\gb\platform_make_opengl_context_current(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:9925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9925) · [gb.h:10694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10694)

Source: [gb.h:2520](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2520)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_platform_make_opengl_context_current](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2520)


<a id="method-capi_7b3588b522889912"></a>
## `gb_platform_set_clipboard_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

```c
GB_DEF void gb_platform_set_clipboard_text ( gbPlatform * p , char const * str )
```

Handle UTF-8

**Native result:** `void`.

**Call shape [`gb_platform_set_clipboard_text`](../os.lm2#L2635):**

```lm2
os\gb\platform_set_clipboard_text(input_p input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:9985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9985) · [gb.h:10661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10661)

Source: [gb.h:9984](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L9984) · [gb.h:2514](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2514)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_platform_set_clipboard_text](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2514)


<a id="method-capi_833929bf47192154"></a>
## `gb_platform_set_controller_vibration`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |
| `index` | `isize` | Controller index whose vibration motors are adjusted. † |
| `left_motor` | `f32` | Requested normalized vibration strength for the left motor. † |
| `right_motor` | `f32` | Requested normalized vibration strength for the right motor. † |

```c
GB_DEF void gb_platform_set_controller_vibration ( gbPlatform * p , isize index , f32 left_motor , f32 right_motor )
```

**Native result:** `void`.

**Call shape [`gb_platform_set_controller_vibration`](../os.lm2#L2729):**

```lm2
os\gb\platform_set_controller_vibration(input_p input_index input_left_motor input_right_motor)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:9833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9833) · [gb.h:10652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10652)

Source: [gb.h:2512](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2512)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_platform_set_controller_vibration](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2512)


<a id="method-capi_13336cf50bb88b40"></a>
## `gb_platform_set_mouse_position`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |
| `x` | `i32` | Horizontal mouse position in window-client pixels. † |
| `y` | `i32` | Vertical mouse position in window-client pixels. † |

```c
GB_DEF void gb_platform_set_mouse_position ( gbPlatform * p , i32 x , i32 y )
```

**Native result:** `void`.

**Call shape [`gb_platform_set_mouse_position`](../os.lm2#L2707):**

```lm2
os\gb\platform_set_mouse_position(input_p input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:9820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9820) · [gb.h:10644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10644)

Source: [gb.h:2511](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2511)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_platform_set_mouse_position](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2511)


<a id="method-capi_007076a433fbd023"></a>
## `gb_platform_set_window_position`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |
| `x` | `i32` | Horizontal screen position of the window. † |
| `y` | `i32` | Vertical screen position of the window. † |

```c
GB_DEF void gb_platform_set_window_position ( gbPlatform * p , i32 x , i32 y )
```

**Native result:** `void`.

**Call shape [`gb_platform_set_window_position`](../os.lm2#L2714):**

```lm2
os\gb\platform_set_window_position(input_p input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:9846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9846) · [gb.h:10670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10670)

Source: [gb.h:2516](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2516)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_platform_set_window_position](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2516)


<a id="method-capi_29a693d83677efb4"></a>
## `gb_platform_set_window_title`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |
| `title` | `const_char_ptr` | Text displayed as the title of the UI element or window. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
GB_DEF void gb_platform_set_window_title ( gbPlatform * p , char const * title , ... ) GB_PRINTF_ARGS ( 2 )
```

**Native result:** `void`.

**Call form `gb_platform_set_window_title`:** variadic arguments require a finite typed specialization

**Implementation in header — source variants:** [gb.h:9856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9856) · [gb.h:10674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10674)

Source: [gb.h:2517](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2517)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_platform_set_window_title](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2517)


<a id="method-capi_b67185914bb0e4df"></a>
## `gb_platform_show_cursor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |
| `show` | `b32` | Nonzero shows the mouse cursor and zero hides it. † |

```c
GB_DEF void gb_platform_show_cursor ( gbPlatform * p , b32 show )
```

**Native result:** `void`.

**Call shape [`gb_platform_show_cursor`](../os.lm2#L2623):**

```lm2
os\gb\platform_show_cursor(input_p input_show)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:9815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9815) · [gb.h:10636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10636)

Source: [gb.h:2510](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2510)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_platform_show_cursor](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2510)


<a id="method-capi_fc741f192c32e0be"></a>
## `gb_platform_show_window`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |

```c
GB_DEF void gb_platform_show_window ( gbPlatform * p )
```

**Native result:** `void`.

**Call shape [`gb_platform_show_window`](../os.lm2#L2908):**

```lm2
os\gb\platform_show_window(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:9931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9931) · [gb.h:10698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10698)

Source: [gb.h:2521](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2521)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_platform_show_window](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2521)


<a id="method-capi_bfb2f70c631f4e8f"></a>
## `gb_platform_toggle_borderless`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |

```c
GB_DEF void gb_platform_toggle_borderless ( gbPlatform * p )
```

**Native result:** `void`.

**Call shape [`gb_platform_toggle_borderless`](../os.lm2#L2913):**

```lm2
os\gb\platform_toggle_borderless(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:9910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9910) · [gb.h:10690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10690)

Source: [gb.h:2519](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2519)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_platform_toggle_borderless](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2519)


<a id="method-capi_de498578b9c924c3"></a>
## `gb_platform_toggle_fullscreen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |
| `fullscreen_desktop` | `b32` | Selects desktop-sized borderless fullscreen behaviour when enabling fullscreen. † |

```c
GB_DEF void gb_platform_toggle_fullscreen ( gbPlatform * p , b32 fullscreen_desktop )
```

**Native result:** `void`.

**Call shape [`gb_platform_toggle_fullscreen`](../os.lm2#L2613):**

```lm2
os\gb\platform_toggle_fullscreen(input_p input_fullscreen_desktop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:9869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9869) · [gb.h:10686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10686)

Source: [gb.h:2518](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2518)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_platform_toggle_fullscreen](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2518)


<a id="method-capi_9c77a3832a86e40d"></a>
## `gb_platform_update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |

```c
GB_DEF void gb_platform_update ( gbPlatform * p )
```

**Native result:** `void`.

**Call shape [`gb_platform_update`](../os.lm2#L2918):**

```lm2
os\gb\platform_update(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:9604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9604) · [gb.h:10488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10488)

Source: [gb.h:2507](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2507)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_platform_update](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2507)


<a id="method-capi_7563bd2cbe8228e9"></a>
## `gb_pointer_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `@` | Base address to which a byte displacement is added or from which it is subtracted. † |
| `bytes` | `isize` | Amount of data measured in bytes. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_pointer_add ( void * ptr , isize bytes )
```

**Native result:** `void *`.

**Call shape [`gb_pointer_add`](../os.lm2#L2529):**

```lm2
os\gb\pointer_add(input_ptr input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:3649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3649)

Source: [gb.h:803](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L803)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_pointer_add](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L803)


<a id="method-capi_b47bbfd09d3e424e"></a>
## `gb_pointer_add_const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `const_void_ptr` | Base address to which a byte displacement is added or from which it is subtracted. † |
| `bytes` | `isize` | Amount of data measured in bytes. † |

**LMX result type:** `const_void_ptr`.

```c
GB_DEF void const * gb_pointer_add_const ( void const * ptr , isize bytes )
```

**Native result:** `void const *`.

**Call shape [`gb_pointer_add_const`](../os.lm2#L2390):**

```lm2
os\gb\pointer_add_const(input_ptr input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:3651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3651)

Source: [gb.h:805](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L805)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_pointer_add_const](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L805)


<a id="method-capi_af22a50486b74cda"></a>
## `gb_pointer_diff`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `begin` | `const_void_ptr` | Starting address of the byte-distance calculation. † |
| `end` | `const_void_ptr` | Ending address of the byte-distance calculation. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_pointer_diff ( void const * begin , void const * end )
```

**Native result:** `isize`.

**Call shape [`gb_pointer_diff`](../os.lm2#L2122):**

```lm2
os\gb\pointer_diff(input_begin input_end)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:3653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3653)

Source: [gb.h:807](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L807)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_pointer_diff](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L807)


<a id="method-capi_ea1650053f0e0ef6"></a>
## `gb_pointer_sub`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `@` | Base address to which a byte displacement is added or from which it is subtracted. † |
| `bytes` | `isize` | Amount of data measured in bytes. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_pointer_sub ( void * ptr , isize bytes )
```

**Native result:** `void *`.

**Call shape [`gb_pointer_sub`](../os.lm2#L2535):**

```lm2
os\gb\pointer_sub(input_ptr input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:3650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3650)

Source: [gb.h:804](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L804)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_pointer_sub](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L804)


<a id="method-capi_4fdb629e8e8feb63"></a>
## `gb_pointer_sub_const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `const_void_ptr` | Base address to which a byte displacement is added or from which it is subtracted. † |
| `bytes` | `isize` | Amount of data measured in bytes. † |

**LMX result type:** `const_void_ptr`.

```c
GB_DEF void const * gb_pointer_sub_const ( void const * ptr , isize bytes )
```

**Native result:** `void const *`.

**Call shape [`gb_pointer_sub_const`](../os.lm2#L2396):**

```lm2
os\gb\pointer_sub_const(input_ptr input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:3652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3652)

Source: [gb.h:806](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L806)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_pointer_sub_const](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L806)


<a id="method-capi_2e7399b32ed5df54"></a>
## `gb_pool_allocator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@gbPool` | Fixed-size allocation pool. † |

**LMX result type:** `gbAllocator`.

```c
GB_DEF gbAllocator gb_pool_allocator ( gbPool * pool )
```

Allocation Types: alloc, free

**Native result:** `gbAllocator`.

**Call shape [`gb_pool_allocator`](../os.lm2#L5253):**

```lm2
os\memory\gb\pool_allocator(input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5476)

Source: [gb.h:1214](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1214) · [gb.h:1215](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1215)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_pool_allocator](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1215)


<a id="method-capi_d4c14a922abdba5b"></a>
## `gb_pool_allocator_proc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `allocator_data` | `@` | State of the selected arena, pool, free-list, scratch or heap allocator. † |
| `type` | `gbAllocationType` | Allocation operation selector: allocate, free, free-all or resize. † |
| `size` | `isize` | Requested allocation or resized payload length in bytes. † |
| `alignment` | `isize` | Required alignment of the allocated or accessed memory. † |
| `old_memory` | `@` | Existing allocation passed to a free or resize operation. † |
| `old_size` | `isize` | Previous payload length in bytes for the existing allocation. † |
| `flags` | `u64` | Allocation flags, including whether newly allocated memory should be cleared. † |

**LMX result type:** `@`.

```c
extern void * gb_pool_allocator_proc ( void * allocator_data , gbAllocationType type , isize size , isize alignment , void * old_memory , isize old_size , u64 flags )
```

**Native result:** `void *`.

**Call shape [`gb_pool_allocator_proc`](../os.lm2#L5018):**

```lm2
os\memory\gb\pool_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gb.h:1216](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1216)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_pool_allocator_proc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1216)


<a id="method-capi_f411834760b53829"></a>
## `gb_pool_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@gbPool` | Fixed-size allocation pool. † |

```c
GB_DEF void gb_pool_free ( gbPool * pool )
```

**Native result:** `void`.

**Call shape [`gb_pool_free`](../os.lm2#L5261):**

```lm2
os\memory\gb\pool_free(input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5469)

Source: [gb.h:1212](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1212)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_pool_free](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1212)


<a id="method-capi_34a2f3cb2f451f2c"></a>
## `gb_pool_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@gbPool` | Fixed-size allocation pool. † |
| `backing` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `num_blocks` | `isize` | Number of fixed-size blocks reserved in the pool. † |
| `block_size` | `isize` | Payload size of one pool block in bytes. † |

```c
GB_DEF void gb_pool_init ( gbPool * pool , gbAllocator backing , isize num_blocks , isize block_size )
```

**Native result:** `void`.

**Call shape [`gb_pool_init`](../os.lm2#L5169):**

```lm2
os\memory\gb\pool_init(input_pool input_backing input_num_blocks input_block_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5434)

Source: [gb.h:1210](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1210)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_pool_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1210)


<a id="method-capi_1a07ee3ae2b9eafa"></a>
## `gb_pool_init_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@gbPool` | Fixed-size allocation pool. † |
| `backing` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `num_blocks` | `isize` | Number of fixed-size blocks reserved in the pool. † |
| `block_size` | `isize` | Payload size of one pool block in bytes. † |
| `block_align` | `isize` | Required address alignment of each pool block in bytes. † |

```c
GB_DEF void gb_pool_init_align ( gbPool * pool , gbAllocator backing , isize num_blocks , isize block_size , isize block_align )
```

**Native result:** `void`.

**Call shape [`gb_pool_init_align`](../os.lm2#L5186):**

```lm2
os\memory\gb\pool_init_align(input_pool input_backing input_num_blocks input_block_size input_block_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5438)

Source: [gb.h:1211](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1211)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_pool_init_align](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1211)


<a id="method-capi_fe8b9f640540bb87"></a>
## `gb_printf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `isize`.

```c
GB_DEF isize gb_printf ( char const * fmt , ... ) GB_PRINTF_ARGS ( 1 )
```

/////////////////////////////////////////////////////////////

Printing

**Native result:** `isize`.

**Call form `gb_printf`:** variadic arguments require a finite typed specialization

**Implementation in header:** [gb.h:8188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8188)

Source: [gb.h:2080](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2080) · [gb.h:2086](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2086)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_printf](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2086)


<a id="method-capi_fb6e0e7cad74521d"></a>
## `gb_printf_err`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `isize`.

```c
GB_DEF isize gb_printf_err ( char const * fmt , ... ) GB_PRINTF_ARGS ( 1 )
```

**Native result:** `isize`.

**Call form `gb_printf_err`:** variadic arguments require a finite typed specialization

**Implementation in header:** [gb.h:8198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8198)

Source: [gb.h:2088](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2088)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_printf_err](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2088)


<a id="method-capi_e7b0847eb18b859d"></a>
## `gb_printf_err_va`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `va` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_printf_err_va ( char const * fmt , va_list va )
```

**Native result:** `isize`.

**Call shape [`gb_printf_err_va`](../text.lm2#L3523):**

```lm2
text\gb\printf_err_va(input_fmt input_va)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8240)

Source: [gb.h:2089](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2089)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_printf_err_va](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2089)


<a id="method-capi_fead2e0709cc710a"></a>
## `gb_printf_va`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `va` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_printf_va ( char const * fmt , va_list va )
```

**Native result:** `isize`.

**Call shape [`gb_printf_va`](../text.lm2#L3529):**

```lm2
text\gb\printf_va(input_fmt input_va)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8236)

Source: [gb.h:2087](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2087)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_printf_va](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2087)


<a id="method-capi_499c875eab45e1ac"></a>
## `gb_radix_sort_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `items` | `@u16` | Integer array sorted in place by radix. † |
| `temp` | `@u16` | Temporary array with room for count elements used between radix passes. † |
| `count` | `isize` | Number of integer elements to sort. † |

```c
extern void gb_radix_sort_u16 ( u16 * items , u16 * temp , isize count )
```

**Native result:** `void`.

**Call shape [`gb_radix_sort_u16`](../seq.lm2#L2430):**

```lm2
seq\gb\radix_sort_u16(input_items input_temp input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gb.h:1331](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1331)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_radix_sort_u16](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1331)


<a id="method-capi_607f282d424fad30"></a>
## `gb_radix_sort_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `items` | `@u32` | Integer array sorted in place by radix. † |
| `temp` | `@u32` | Temporary array with room for count elements used between radix passes. † |
| `count` | `isize` | Number of integer elements to sort. † |

```c
extern void gb_radix_sort_u32 ( u32 * items , u32 * temp , isize count )
```

**Native result:** `void`.

**Call shape [`gb_radix_sort_u32`](../seq.lm2#L2443):**

```lm2
seq\gb\radix_sort_u32(input_items input_temp input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gb.h:1332](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1332)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_radix_sort_u32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1332)


<a id="method-capi_525271138957a106"></a>
## `gb_radix_sort_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `items` | `@u64` | Integer array sorted in place by radix. † |
| `temp` | `@u64` | Temporary array with room for count elements used between radix passes. † |
| `count` | `isize` | Number of integer elements to sort. † |

```c
extern void gb_radix_sort_u64 ( u64 * items , u64 * temp , isize count )
```

**Native result:** `void`.

**Call shape [`gb_radix_sort_u64`](../seq.lm2#L2456):**

```lm2
seq\gb\radix_sort_u64(input_items input_temp input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gb.h:1333](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1333)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_radix_sort_u64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1333)


<a id="method-capi_8c185bfe8960a726"></a>
## `gb_radix_sort_u8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `items` | `@u8` | Integer array sorted in place by radix. † |
| `temp` | `@u8` | Temporary array with room for count elements used between radix passes. † |
| `count` | `isize` | Number of integer elements to sort. † |

```c
extern void gb_radix_sort_u8 ( u8 * items , u8 * temp , isize count )
```

**Native result:** `void`.

**Call shape [`gb_radix_sort_u8`](../seq.lm2#L2469):**

```lm2
seq\gb\radix_sort_u8(input_items input_temp input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gb.h:1330](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1330)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_radix_sort_u8](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1330)


<a id="method-capi_bb1d9da401702747"></a>
## `gb_random_gen_isize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@gbRandom` | Pseudorandom-number generator state. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_random_gen_isize ( gbRandom * r )
```

**Native result:** `isize`.

**Call shape [`gb_random_gen_isize`](../random.lm2#L405):**

```lm2
random\gb\random_gen_isize(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8906)

Source: [gb.h:2140](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2140)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_random_gen_isize](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2140)


<a id="method-capi_1540cbcf7135fecc"></a>
## `gb_random_gen_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@gbRandom` | Pseudorandom-number generator state. † |

**LMX result type:** `u32`.

```c
GB_DEF u32 gb_random_gen_u32 ( gbRandom * r )
```

**Native result:** `u32`.

**Call shape [`gb_random_gen_u32`](../random.lm2#L414):**

```lm2
random\gb\random_gen_u32(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8875)

Source: [gb.h:2137](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2137)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_random_gen_u32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2137)


<a id="method-capi_dabe801b69efbeef"></a>
## `gb_random_gen_u32_unique`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@gbRandom` | Pseudorandom-number generator state. † |

**LMX result type:** `u32`.

```c
GB_DEF u32 gb_random_gen_u32_unique ( gbRandom * r )
```

**Native result:** `u32`.

**Call shape [`gb_random_gen_u32_unique`](../random.lm2#L419):**

```lm2
random\gb\random_gen_u32_unique(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8890)

Source: [gb.h:2138](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2138)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_random_gen_u32_unique](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2138)


<a id="method-capi_078870cb0b0e5d2a"></a>
## `gb_random_gen_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@gbRandom` | Pseudorandom-number generator state. † |

**LMX result type:** `u64`.

```c
GB_DEF u64 gb_random_gen_u64 ( gbRandom * r )
```

**Native result:** `u64`.

**Call shape [`gb_random_gen_u64`](../random.lm2#L428):**

```lm2
random\gb\random_gen_u64(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8901)

Source: [gb.h:2139](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2139)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_random_gen_u64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2139)


<a id="method-capi_f6763c5bd52734f8"></a>
## `gb_random_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@gbRandom` | Pseudorandom-number generator state. † |

```c
GB_DEF void gb_random_init ( gbRandom * r )
```

Generates from numerous sources to produce a decent pseudo-random seed

**Native result:** `void`.

**Call shape [`gb_random_init`](../random.lm2#L437):**

```lm2
random\gb\random_init(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8851)

Source: [gb.h:2135](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2135) · [gb.h:2136](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2136)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_random_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2136)


<a id="method-capi_ccf0940d17054247"></a>
## `gb_random_range_f64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@gbRandom` | Pseudorandom-number generator state. † |
| `lower_inc` | `f64` | Inclusive lower bound of the generated random range. † |
| `higher_inc` | `f64` | Inclusive upper bound of the generated random range. † |

**LMX result type:** `f64`.

```c
GB_DEF f64 gb_random_range_f64 ( gbRandom * r , f64 lower_inc , f64 higher_inc )
```

**Native result:** `f64`.

**Call shape [`gb_random_range_f64`](../random.lm2#L367):**

```lm2
random\gb\random_range_f64(input_r input_lower_inc input_higher_inc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8959)

Source: [gb.h:2143](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2143)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_random_range_f64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2143)


<a id="method-capi_278c8e3b0a9f02d2"></a>
## `gb_random_range_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@gbRandom` | Pseudorandom-number generator state. † |
| `lower_inc` | `i64` | Inclusive lower bound of the generated random range. † |
| `higher_inc` | `i64` | Inclusive upper bound of the generated random range. † |

**LMX result type:** `i64`.

```c
GB_DEF i64 gb_random_range_i64 ( gbRandom * r , i64 lower_inc , i64 higher_inc )
```

**Native result:** `i64`.

**Call shape [`gb_random_range_i64`](../random.lm2#L381):**

```lm2
random\gb\random_range_i64(input_r input_lower_inc input_higher_inc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8914)

Source: [gb.h:2141](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2141)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_random_range_i64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2141)


<a id="method-capi_532176c5187f581a"></a>
## `gb_random_range_isize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@gbRandom` | Pseudorandom-number generator state. † |
| `lower_inc` | `isize` | Inclusive lower bound of the generated random range. † |
| `higher_inc` | `isize` | Inclusive upper bound of the generated random range. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_random_range_isize ( gbRandom * r , isize lower_inc , isize higher_inc )
```

**Native result:** `isize`.

**Call shape [`gb_random_range_isize`](../random.lm2#L395):**

```lm2
random\gb\random_range_isize(input_r input_lower_inc input_higher_inc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8923)

Source: [gb.h:2142](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2142)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_random_range_isize](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2142)


<a id="method-capi_7dd6c36530deb284"></a>
## `gb_rdtsc`

### Arguments

No arguments.

**LMX result type:** `u64`.

```c
GB_DEF u64 gb_rdtsc ( void )
```

/////////////////////////////////////////////////////////////

Time

**Native result:** `u64`.

**Call shape [`gb_rdtsc`](../os.lm2#L2811):**

```lm2
os\gb\rdtsc()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header — source variants:** [gb.h:8683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8683) · [gb.h:8685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8685) · [gb.h:8691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8691) · [gb.h:8697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8697)

Source: [gb.h:2112](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2112) · [gb.h:2118](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2118)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_rdtsc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2118)


<a id="method-capi_3883ebcaccc40bf7"></a>
## `gb_resize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `ptr` | `@` | Existing allocated block to resize while preserving its contents. † |
| `old_size` | `isize` | Previous block size in bytes. † |
| `new_size` | `isize` | Requested new block size in bytes. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_resize ( gbAllocator a , void * ptr , isize old_size , isize new_size )
```

**Native result:** `void *`.

**Call shape [`gb_resize`](../os.lm2#L4924):**

```lm2
os\memory\gb\resize(input_a input_ptr input_old_size input_new_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4035)

Source: [gb.h:1121](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1121)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_resize](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1121)


<a id="method-capi_388e80a633a374b2"></a>
## `gb_resize_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `ptr` | `@` | Existing allocated block to resize while preserving its contents. † |
| `old_size` | `isize` | Previous block size in bytes. † |
| `new_size` | `isize` | Requested new block size in bytes. † |
| `alignment` | `isize` | Required alignment of the allocated or accessed memory. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_resize_align ( gbAllocator a , void * ptr , isize old_size , isize new_size , isize alignment )
```

**Native result:** `void *`.

**Call shape [`gb_resize_align`](../os.lm2#L4942):**

```lm2
os\memory\gb\resize_align(input_a input_ptr input_old_size input_new_size input_alignment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4036)

Source: [gb.h:1122](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1122)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_resize_align](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1122)


<a id="method-capi_9b13fd7ff7d20219"></a>
## `gb_reverse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@` | First element of the array being searched or rearranged. † |
| `count` | `isize` | Number of elements in the array. † |
| `size` | `isize` | Size of one array element in bytes. † |

```c
GB_DEF void gb_reverse ( void * base , isize count , isize size )
```

**Native result:** `void`.

**Call shape [`gb_reverse`](../os.lm2#L2558):**

```lm2
os\gb\reverse(input_base input_count input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5985)

Source: [gb.h:1344](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1344)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_reverse](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1344)


<a id="method-capi_9ae8f54c876bbf9a"></a>
## `gb_scratch_allocator`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@gbScratchMemory` | Scratch-memory allocator state retaining the ring-buffer storage and allocation positions. † |

**LMX result type:** `gbAllocator`.

```c
GB_DEF gbAllocator gb_scratch_allocator ( gbScratchMemory * s )
```

Allocation Types: alloc, free, free_all, resize

**Native result:** `gbAllocator`.

**Call shape [`gb_scratch_allocator`](../os.lm2#L2929):**

```lm2
os\gb\scratch_allocator(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5715)

Source: [gb.h:1287](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1287) · [gb.h:1288](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1288)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_scratch_allocator](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1288)


<a id="method-capi_816fd9b4a53d7376"></a>
## `gb_scratch_allocator_proc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `allocator_data` | `@` | State of the selected arena, pool, free-list, scratch or heap allocator. † |
| `type` | `gbAllocationType` | Allocation operation selector: allocate, free, free-all or resize. † |
| `size` | `isize` | Requested allocation or resized payload length in bytes. † |
| `alignment` | `isize` | Required alignment of the allocated or accessed memory. † |
| `old_memory` | `@` | Existing allocation passed to a free or resize operation. † |
| `old_size` | `isize` | Previous payload length in bytes for the existing allocation. † |
| `flags` | `u64` | Allocation flags, including whether newly allocated memory should be cleared. † |

**LMX result type:** `@`.

```c
extern void * gb_scratch_allocator_proc ( void * allocator_data , gbAllocationType type , isize size , isize alignment , void * old_memory , isize old_size , u64 flags )
```

**Native result:** `void *`.

**Call shape [`gb_scratch_allocator_proc`](../os.lm2#L2495):**

```lm2
os\gb\scratch_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [gb.h:1289](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1289)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_scratch_allocator_proc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1289)


<a id="method-capi_383a53f98977704b"></a>
## `gb_scratch_memory_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@gbScratchMemory` | Scratch-memory allocator state retaining the ring-buffer storage and allocation positions. † |
| `start` | `@` | Start of the caller-provided memory region used as allocator storage. † |
| `size` | `isize` | Byte capacity of the backing memory region. † |

```c
GB_DEF void gb_scratch_memory_init ( gbScratchMemory * s , void * start , isize size )
```

**Native result:** `void`.

**Call shape [`gb_scratch_memory_init`](../os.lm2#L2754):**

```lm2
os\gb\scratch_memory_init(input_s input_start input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5699)

Source: [gb.h:1283](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1283)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_scratch_memory_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1283)


<a id="method-capi_32dfc451a0b98b17"></a>
## `gb_scratch_memory_is_in_use`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@gbScratchMemory` | Scratch-memory allocator state retaining the ring-buffer storage and allocation positions. † |
| `ptr` | `@` | Address tested for lying in the active scratch-allocation region. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_scratch_memory_is_in_use ( gbScratchMemory * s , void * ptr )
```

**Native result:** `b32`.

**Call shape [`gb_scratch_memory_is_in_use`](../os.lm2#L2741):**

```lm2
os\gb\scratch_memory_is_in_use(input_s input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5707)

Source: [gb.h:1284](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1284)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_scratch_memory_is_in_use](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1284)


<a id="method-capi_6e4bce6607e93e86"></a>
## `gb_semaphore_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@gbSemaphore` | Semaphore synchronization object. † |

```c
GB_DEF void gb_semaphore_destroy ( gbSemaphore * s )
```

**Native result:** `void`.

**Call shape [`gb_semaphore_destroy`](../os.lm2#L11730):**

```lm2
os\thread\gb\semaphore_destroy(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4592) · [gb.h:4598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4598) · [gb.h:4604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4604)

Source: [gb.h:931](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L931)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_semaphore_destroy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L931)


<a id="method-capi_37afd6d717e2731f"></a>
## `gb_semaphore_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@gbSemaphore` | Semaphore synchronization object. † |

```c
GB_DEF void gb_semaphore_init ( gbSemaphore * s )
```

**Native result:** `void`.

**Call shape [`gb_semaphore_init`](../os.lm2#L11735):**

```lm2
os\thread\gb\semaphore_init(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4591) · [gb.h:4597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4597) · [gb.h:4603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4603)

Source: [gb.h:930](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L930)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_semaphore_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L930)


<a id="method-capi_dfc83f70788bb116"></a>
## `gb_semaphore_post`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@gbSemaphore` | Semaphore synchronization object. † |
| `count` | `i32` | Number of semaphore permits to release. † |

```c
GB_DEF void gb_semaphore_post ( gbSemaphore * s , i32 count )
```

**Native result:** `void`.

**Call shape [`gb_semaphore_post`](../os.lm2#L11545):**

```lm2
os\thread\gb\semaphore_post(input_s input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4593) · [gb.h:4599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4599) · [gb.h:4605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4605)

Source: [gb.h:932](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L932)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_semaphore_post](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L932)


<a id="method-capi_8dd71df9615edfa2"></a>
## `gb_semaphore_release`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@gbSemaphore` | Semaphore synchronization object. † |

```c
GB_DEF void gb_semaphore_release ( gbSemaphore * s )
```

**Native result:** `void`.

**Call shape [`gb_semaphore_release`](../os.lm2#L11740):**

```lm2
os\thread\gb\semaphore_release(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4588)

Source: [gb.h:933](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L933)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_semaphore_release](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L933)


<a id="method-capi_06de2943195fe284"></a>
## `gb_semaphore_wait`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@gbSemaphore` | Semaphore synchronization object. † |

```c
GB_DEF void gb_semaphore_wait ( gbSemaphore * s )
```

**Native result:** `void`.

**Call shape [`gb_semaphore_wait`](../os.lm2#L11745):**

```lm2
os\thread\gb\semaphore_wait(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:4594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4594) · [gb.h:4600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4600) · [gb.h:4606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4606)

Source: [gb.h:934](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L934)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_semaphore_wait](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L934)


<a id="method-capi_f56591458d7bf7d7"></a>
## `gb_set_env`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const_char_ptr` | Environment-variable name to assign or remove. † |
| `value` | `const_char_ptr` | New textual value of the environment variable. † |

```c
GB_DEF void gb_set_env ( char const * name , char const * value )
```

**Native result:** `void`.

**Call shape [`gb_set_env`](../os.lm2#L2110):**

```lm2
os\gb\set_env(input_name input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8984)

Source: [gb.h:2150](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2150)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_set_env](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2150)


<a id="method-capi_127fa273d07a6247"></a>
## `gb_sfence`

### Arguments

No arguments.

```c
GB_DEF void gb_sfence ( void )
```

**Native result:** `void`.

**Call shape [`gb_sfence`](../os.lm2#L2833):**

```lm2
os\gb\sfence()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [gb.h:4563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4563)

Source: [gb.h:916](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L916)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_sfence](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L916)


<a id="method-capi_faa3772da35ebc34"></a>
## `gb_shuffle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@` | First element of the array being searched or rearranged. † |
| `count` | `isize` | Number of elements in the array. † |
| `size` | `isize` | Size of one array element in bytes. † |

```c
GB_DEF void gb_shuffle ( void * base , isize count , isize size )
```

**Native result:** `void`.

**Call shape [`gb_shuffle`](../os.lm2#L2565):**

```lm2
os\gb\shuffle(input_base input_count input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5972)

Source: [gb.h:1341](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1341)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_shuffle](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1341)


<a id="method-capi_8e3e40488a5ab0b2"></a>
## `gb_sleep_ms`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ms` | `u32` | Requested sleep interval in milliseconds. † |

```c
GB_DEF void gb_sleep_ms ( u32 ms )
```

**Native result:** `void`.

**Call shape [`gb_sleep_ms`](../os.lm2#L3005):**

```lm2
os\gb\sleep_ms(input_ms)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:8745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8745) · [gb.h:8795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8795)

Source: [gb.h:2121](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2121)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_sleep_ms](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2121)


<a id="method-capi_74ffa131aa7d55ca"></a>
## `gb_snprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@char` | Character data processed by this text operation. † |
| `n` | `isize` | Capacity of the formatted-output destination in bytes. † |
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `isize`.

```c
GB_DEF isize gb_snprintf ( char * str , isize n , char const * fmt , ... ) GB_PRINTF_ARGS ( 3 )
```

**Native result:** `isize`.

**Call form `gb_snprintf`:** variadic arguments require a finite typed specialization

**Implementation in header:** [gb.h:8225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8225)

Source: [gb.h:2095](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2095)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_snprintf](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2095)


<a id="method-capi_dcc9df44a241286a"></a>
## `gb_snprintf_va`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@char` | Character data processed by this text operation. † |
| `n` | `isize` | Capacity of the formatted-output destination in bytes. † |
| `fmt` | `const_char_ptr` | Format string describing the conversion of values to or from text. † |
| `va` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_snprintf_va ( char * str , isize n , char const * fmt , va_list va )
```

**Native result:** `isize`.

**Call shape [`gb_snprintf_va`](../text.lm2#L3762):**

```lm2
text\gb\snprintf_va(input_str input_n input_fmt input_va)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8461)

Source: [gb.h:2096](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2096)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_snprintf_va](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2096)


<a id="method-capi_3010a1a4b04d877e"></a>
## `gb_sort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `@` | First element of the array being searched or rearranged. † |
| `count` | `isize` | Number of elements in the array. † |
| `size` | `isize` | Size of one array element in bytes. † |
| `compare_proc` | `gbCompareProc` | Element-comparison callback returning ordering information. † |

```c
GB_DEF void gb_sort ( void * base , isize count , isize size , gbCompareProc compare_proc )
```

Better sorting algorithms NOTE(bill): Uses quick sort for large arrays but insertion sort for small

**Native result:** `void`.

**Call shape [`gb_sort`](../seq.lm2#L2417):**

```lm2
seq\gb\sort(input_base input_count input_size input_compare_proc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5862)

Source: [gb.h:1321](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1321) · [gb.h:1324](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1324)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_sort](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1324)


<a id="method-capi_767bad30d6031f5e"></a>
## `gb_str_concat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | Destination storage for the operation result. † |
| `dest_len` | `isize` | Length or extent of the data referenced by `dest`. † |
| `src_a` | `const_char_ptr` | First string segment copied into the concatenation result. † |
| `src_a_len` | `isize` | Length or extent of the data referenced by `src_a`. † |
| `src_b` | `const_char_ptr` | Second string segment appended after the first. † |
| `src_b_len` | `isize` | Length or extent of the data referenced by `src_b`. † |

```c
GB_DEF void gb_str_concat ( char * dest , isize dest_len , char const * src_a , isize src_a_len , char const * src_b , isize src_b_len )
```

**Native result:** `void`.

**Call shape [`gb_str_concat`](../text.lm2#L3746):**

```lm2
text\gb\str_concat(input_dest input_dest_len input_src_a input_src_a_len input_src_b input_src_b_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6284)

Source: [gb.h:1384](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1384)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_str_concat](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1384)


<a id="method-capi_57ec3afb230fcc1a"></a>
## `gb_str_has_prefix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `prefix` | `const_char_ptr` | Text that must match the start of the input string. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_str_has_prefix ( char const * str , char const * prefix )
```

**Native result:** `b32`.

**Call shape [`gb_str_has_prefix`](../text.lm2#L3265):**

```lm2
text\gb\str_has_prefix(input_str input_prefix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6239)

Source: [gb.h:1378](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1378)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_str_has_prefix](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1378)


<a id="method-capi_8dba916a44c03beb"></a>
## `gb_str_has_suffix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `suffix` | `const_char_ptr` | Text that must match the end of the input string. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_str_has_suffix ( char const * str , char const * suffix )
```

**Native result:** `b32`.

**Call shape [`gb_str_has_suffix`](../text.lm2#L3276):**

```lm2
text\gb\str_has_suffix(input_str input_suffix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6248)

Source: [gb.h:1379](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1379)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_str_has_suffix](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1379)


<a id="method-capi_e0a79d9ca70bd0e9"></a>
## `gb_str_to_f32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `end_ptr` | `@@char` | Receives a pointer to the first character not consumed by number parsing. † |

**LMX result type:** `f32`.

```c
GB_DEF f32 gb_str_to_f32 ( char const * str , char * * end_ptr )
```

**Native result:** `f32`.

**Call shape [`gb_str_to_f32`](../text.lm2#L3472):**

```lm2
text\gb\str_to_f32(input_str input_end_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6445)

Source: [gb.h:1390](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1390)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_str_to_f32](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1390)


<a id="method-capi_18c392bb3b23d5f9"></a>
## `gb_str_to_f64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `end_ptr` | `@@char` | Receives a pointer to the first character not consumed by number parsing. † |

**LMX result type:** `f64`.

```c
GB_DEF f64 gb_str_to_f64 ( char const * str , char * * end_ptr )
```

**Native result:** `f64`.

**Call shape [`gb_str_to_f64`](../text.lm2#L3483):**

```lm2
text\gb\str_to_f64(input_str input_end_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6451)

Source: [gb.h:1391](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1391)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_str_to_f64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1391)


<a id="method-capi_09c2eeffd17a9b50"></a>
## `gb_str_to_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `end_ptr` | `@@char` | Receives a pointer to the first character not consumed by number parsing. † |
| `base` | `i32` | Numeral radix used for integer formatting or parsing. † |

**LMX result type:** `i64`.

```c
GB_DEF i64 gb_str_to_i64 ( char const * str , char * * end_ptr , i32 base )
```

**Native result:** `i64`.

**Call shape [`gb_str_to_i64`](../text.lm2#L3497):**

```lm2
text\gb\str_to_i64(input_str input_end_ptr input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6379)

Source: [gb.h:1389](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1389)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_str_to_i64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1389)


<a id="method-capi_ae75548ca9d4ef6b"></a>
## `gb_str_to_lower`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@char` | Character data processed by this text operation. † |

```c
GB_DEF void gb_str_to_lower ( char * str )
```

ASCII only

**Native result:** `void`.

**Call shape [`gb_str_to_lower`](../text.lm2#L3795):**

```lm2
text\gb\str_to_lower(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6068)

Source: [gb.h:1362](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1362) · [gb.h:1363](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1363)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_str_to_lower](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1363)


<a id="method-capi_33bbfba2dc5ca20f"></a>
## `gb_str_to_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `end_ptr` | `@@char` | Receives a pointer to the first character not consumed by number parsing. † |
| `base` | `i32` | Numeral radix used for integer formatting or parsing. † |

**LMX result type:** `u64`.

```c
GB_DEF u64 gb_str_to_u64 ( char const * str , char * * end_ptr , i32 base )
```

Make better

**Native result:** `u64`.

**Call shape [`gb_str_to_u64`](../text.lm2#L3511):**

```lm2
text\gb\str_to_u64(input_str input_end_ptr input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6362)

Source: [gb.h:6361](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L6361) · [gb.h:1388](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1388)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_str_to_u64](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1388)


<a id="method-capi_2aa812a11733b99e"></a>
## `gb_str_to_upper`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@char` | Character data processed by this text operation. † |

```c
GB_DEF void gb_str_to_upper ( char * str )
```

**Native result:** `void`.

**Call shape [`gb_str_to_upper`](../text.lm2#L3800):**

```lm2
text\gb\str_to_upper(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6076)

Source: [gb.h:1364](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1364)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_str_to_upper](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1364)


<a id="method-capi_1d5586ee8f9f0df3"></a>
## `gb_strcmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `const_char_ptr` | One of the two strings compared lexicographically. † |
| `s2` | `const_char_ptr` | One of the two strings compared lexicographically. † |

**LMX result type:** `i32`.

```c
GB_DEF i32 gb_strcmp ( char const * s1 , char const * s2 )
```

**Native result:** `i32`.

**Call shape [`gb_strcmp`](../text.lm2#L3254):**

```lm2
text\gb\strcmp(input_s1 input_s2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6149)

Source: [gb.h:1368](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1368)

**Further reading:** [DevDocs: strcmp (related C operation)](https://devdocs.io/c/string/byte/strcmp) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_strcmp](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1368)


<a id="method-capi_a552847d2b016ece"></a>
## `gb_strcpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | Destination storage for the operation result. † |
| `source` | `const_char_ptr` | Source data used by the operation. † |

**LMX result type:** `@char`.

```c
GB_DEF char * gb_strcpy ( char * dest , char const * source )
```

**Native result:** `char *`.

**Call shape [`gb_strcpy`](../text.lm2#L3686):**

```lm2
text\gb\strcpy(input_dest input_source)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6156)

Source: [gb.h:1370](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1370)

**Further reading:** [DevDocs: strcpy (related C operation)](https://devdocs.io/c/string/byte/strcpy) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_strcpy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1370)


<a id="method-capi_7ee94d32bf1689aa"></a>
## `gb_string_allocation_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `gbString_const` | Dynamically allocated string managed by the gb library. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_string_allocation_size ( gbString const str )
```

**Native result:** `isize`.

**Call shape [`gb_string_allocation_size`](../text.lm2#L3389):**

```lm2
text\gb\string_allocation_size(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6685)

Source: [gb.h:1540](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1540)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_allocation_size](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1540)


<a id="method-capi_7e4aad9d53d1a70b"></a>
## `gb_string_append`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `gbString` | Dynamically allocated string managed by the gb library. † |
| `other` | `gbString_const` | Dynamically allocated string managed by the gb library. † |

**LMX result type:** `gbString`.

```c
GB_DEF gbString gb_string_append ( gbString str , gbString const other )
```

**Native result:** `gbString`.

**Call shape [`gb_string_append`](../text.lm2#L3662):**

```lm2
text\gb\string_append(input_str input_other)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6594)

Source: [gb.h:1533](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1533)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_append](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1533)


<a id="method-capi_65b4a0d41341f720"></a>
## `gb_string_append_fmt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `gbString` | Dynamically allocated string managed by the gb library. † |
| `fmt` | `const_char_ptr` | Format string describing the text to append. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `gbString`.

```c
GB_DEF gbString gb_string_append_fmt ( gbString str , char const * fmt , ... )
```

**Native result:** `gbString`.

**Call form `gb_string_append_fmt`:** variadic arguments require a finite typed specialization

**Implementation in header:** [gb.h:6625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6625)

Source: [gb.h:1537](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1537)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_append_fmt](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1537)


<a id="method-capi_606c6d997b2cd81f"></a>
## `gb_string_append_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `gbString` | Dynamically allocated string managed by the gb library. † |
| `other` | `const_void_ptr` | Source text or byte sequence to append to the dynamic string. † |
| `num_bytes` | `isize` | Amount of data measured in bytes. † |

**LMX result type:** `gbString`.

```c
GB_DEF gbString gb_string_append_length ( gbString str , void const * other , isize num_bytes )
```

**Native result:** `gbString`.

**Call shape [`gb_string_append_length`](../text.lm2#L3650):**

```lm2
text\gb\string_append_length(input_str input_other input_num_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6596)

Source: [gb.h:1534](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1534)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_append_length](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1534)


<a id="method-capi_0b53356c53fb5f1f"></a>
## `gb_string_append_rune`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `gbString` | Dynamically allocated string managed by the gb library. † |
| `r` | `Rune` | Unicode code point to encode as UTF-8. † |

**LMX result type:** `gbString`.

```c
GB_DEF gbString gb_string_append_rune ( gbString str , Rune r )
```

**Native result:** `gbString`.

**Call shape [`gb_string_append_rune`](../text.lm2#L3602):**

```lm2
text\gb\string_append_rune(input_str input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6616)

Source: [gb.h:1536](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1536)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_append_rune](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1536)


<a id="method-capi_1a8916caeac40b05"></a>
## `gb_string_appendc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `gbString` | Dynamically allocated string managed by the gb library. † |
| `other` | `const_char_ptr` | Source text or byte sequence to append to the dynamic string. † |

**LMX result type:** `gbString`.

```c
GB_DEF gbString gb_string_appendc ( gbString str , char const * other )
```

**Native result:** `gbString`.

**Call shape [`gb_string_appendc`](../text.lm2#L3636):**

```lm2
text\gb\string_appendc(input_str input_other)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6612)

Source: [gb.h:1535](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1535)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_appendc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1535)


<a id="method-capi_8697b21451608327"></a>
## `gb_string_are_equal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lhs` | `gbString_const` | Dynamically allocated string managed by the gb library. † |
| `rhs` | `gbString_const` | Dynamically allocated string managed by the gb library. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_string_are_equal ( gbString const lhs , gbString const rhs )
```

**Native result:** `b32`.

**Call shape [`gb_string_are_equal`](../text.lm2#L3380):**

```lm2
text\gb\string_are_equal(input_lhs input_rhs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6691)

Source: [gb.h:1541](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1541)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_are_equal](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1541)


<a id="method-capi_78e6105312da72fc"></a>
## `gb_string_available_space`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `gbString_const` | Dynamically allocated string managed by the gb library. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_string_available_space ( gbString const str )
```

**Native result:** `isize`.

**Call shape [`gb_string_available_space`](../text.lm2#L3394):**

```lm2
text\gb\string_available_space(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6583)

Source: [gb.h:1531](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1531)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_available_space](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1531)


<a id="method-capi_b8862383050ce3d6"></a>
## `gb_string_capacity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `gbString_const` | Dynamically allocated string managed by the gb library. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_string_capacity ( gbString const str )
```

**Native result:** `isize`.

**Call shape [`gb_string_capacity`](../text.lm2#L3399):**

```lm2
text\gb\string_capacity(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6581)

Source: [gb.h:1530](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1530)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_capacity](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1530)


<a id="method-capi_e81e03c7f682a3b1"></a>
## `gb_string_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `gbString` | Dynamically allocated string managed by the gb library. † |

```c
GB_DEF void gb_string_clear ( gbString str )
```

**Native result:** `void`.

**Call shape [`gb_string_clear`](../text.lm2#L3353):**

```lm2
text\gb\string_clear(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6592)

Source: [gb.h:1532](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1532)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_clear](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1532)


<a id="method-capi_f0ec5dc28dff3e1d"></a>
## `gb_string_duplicate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `str` | `gbString_const` | Dynamically allocated string managed by the gb library. † |

**LMX result type:** `gbString`.

```c
GB_DEF gbString gb_string_duplicate ( gbAllocator a , gbString const str )
```

**Native result:** `gbString`.

**Call shape [`gb_string_duplicate`](../text.lm2#L3578):**

```lm2
text\gb\string_duplicate(input_a input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6578)

Source: [gb.h:1528](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1528)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_duplicate](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1528)


<a id="method-capi_c8e3e369da87deb5"></a>
## `gb_string_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `gbString` | Dynamically allocated string managed by the gb library. † |

```c
GB_DEF void gb_string_free ( gbString str )
```

**Native result:** `void`.

**Call shape [`gb_string_free`](../text.lm2#L3358):**

```lm2
text\gb\string_free(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6570)

Source: [gb.h:1527](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1527)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_free](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1527)


<a id="method-capi_cf1b3d794194c742"></a>
## `gb_string_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `gbString_const` | Dynamically allocated string managed by the gb library. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_string_length ( gbString const str )
```

**Native result:** `isize`.

**Call shape [`gb_string_length`](../text.lm2#L3404):**

```lm2
text\gb\string_length(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6580)

Source: [gb.h:1529](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1529)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_length](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1529)


<a id="method-capi_49cac947d39ce7ab"></a>
## `gb_string_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `gbString`.

```c
GB_DEF gbString gb_string_make ( gbAllocator a , char const * str )
```

**Native result:** `gbString`.

**Call shape [`gb_string_make`](../text.lm2#L3552):**

```lm2
text\gb\string_make(input_a input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6542)

Source: [gb.h:1525](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1525)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_make](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1525)


<a id="method-capi_d98125c1d20d1e5a"></a>
## `gb_string_make_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `str` | `const_void_ptr` | Input bytes copied into the new dynamic string. † |
| `num_bytes` | `isize` | Amount of data measured in bytes. † |

**LMX result type:** `gbString`.

```c
GB_DEF gbString gb_string_make_length ( gbAllocator a , void const * str , isize num_bytes )
```

**Native result:** `gbString`.

**Call shape [`gb_string_make_length`](../text.lm2#L3566):**

```lm2
text\gb\string_make_length(input_a input_str input_num_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6547)

Source: [gb.h:1526](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1526)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_make_length](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1526)


<a id="method-capi_a43dbb961e55faa3"></a>
## `gb_string_make_reserve`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `capacity` | `isize` | Initial dynamic-string capacity in bytes. † |

**LMX result type:** `gbString`.

```c
GB_DEF gbString gb_string_make_reserve ( gbAllocator a , isize capacity )
```

**Native result:** `gbString`.

**Call shape [`gb_string_make_reserve`](../text.lm2#L3590):**

```lm2
text\gb\string_make_reserve(input_a input_capacity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6521)

Source: [gb.h:1524](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1524)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_make_reserve](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1524)


<a id="method-capi_13fffaa52c3e8748"></a>
## `gb_string_make_space_for`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `gbString` | Dynamically allocated string managed by the gb library. † |
| `add_len` | `isize` | Number of additional payload bytes to reserve after the current string. † |

**LMX result type:** `gbString`.

```c
GB_DEF gbString gb_string_make_space_for ( gbString str , isize add_len )
```

**Native result:** `gbString`.

**Call shape [`gb_string_make_space_for`](../text.lm2#L3674):**

```lm2
text\gb\string_make_space_for(input_str input_add_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6655)

Source: [gb.h:1539](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1539)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_make_space_for](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1539)


<a id="method-capi_d7619a4dec9efe60"></a>
## `gb_string_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `gbString` | Dynamically allocated string managed by the gb library. † |
| `cstr` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `gbString`.

```c
GB_DEF gbString gb_string_set ( gbString str , char const * cstr )
```

**Native result:** `gbString`.

**Call shape [`gb_string_set`](../text.lm2#L3614):**

```lm2
text\gb\string_set(input_str input_cstr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6637)

Source: [gb.h:1538](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1538)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_set](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1538)


<a id="method-capi_12c22550d462ce20"></a>
## `gb_string_trim`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `gbString` | Dynamically allocated string managed by the gb library. † |
| `cut_set` | `const_char_ptr` | Set of characters removed from both ends of the string. † |

**LMX result type:** `gbString`.

```c
GB_DEF gbString gb_string_trim ( gbString str , char const * cut_set )
```

**Native result:** `gbString`.

**Call shape [`gb_string_trim`](../text.lm2#L3625):**

```lm2
text\gb\string_trim(input_str input_cut_set)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6709)

Source: [gb.h:1542](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1542)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_trim](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1542)


<a id="method-capi_40565e9e92a13e7c"></a>
## `gb_string_trim_space`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `gbString` | Dynamically allocated string managed by the gb library. † |

**LMX result type:** `gbString`.

```c
GB_DEF gbString gb_string_trim_space ( gbString str )
```

**Native result:** `gbString`.

**Call shape [`gb_string_trim_space`](../text.lm2#L3345):**

```lm2
text\gb\string_trim_space(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6734)

Source: [gb.h:1543](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1543)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_string_trim_space](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1543)


<a id="method-capi_0d1429514e532727"></a>
## `gb_strlcpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | Destination storage for the operation result. † |
| `source` | `const_char_ptr` | Source data used by the operation. † |
| `len` | `isize` | Destination capacity including space for the terminating zero. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_strlcpy ( char * dest , char const * source , isize len )
```

**Native result:** `isize`.

**Call shape [`gb_strlcpy`](../text.lm2#L3727):**

```lm2
text\gb\strlcpy(input_dest input_source input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6182)

Source: [gb.h:1372](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1372)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_strlcpy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1372)


<a id="method-capi_a6600473b2590246"></a>
## `gb_strlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_strlen ( char const * str )
```

**Native result:** `isize`.

**Call shape [`gb_strlen`](../text.lm2#L3285):**

```lm2
text\gb\strlen(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6085)

Source: [gb.h:1366](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1366)

**Further reading:** [DevDocs: strlen (related C operation)](https://devdocs.io/c/string/byte/strlen) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_strlen](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1366)


<a id="method-capi_608a47ff2673f4f5"></a>
## `gb_strncmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `const_char_ptr` | One of the two strings compared lexicographically. † |
| `s2` | `const_char_ptr` | One of the two strings compared lexicographically. † |
| `len` | `isize` | Maximum number of character bytes to compare. † |

**LMX result type:** `i32`.

```c
GB_DEF i32 gb_strncmp ( char const * s1 , char const * s2 , isize len )
```

**Native result:** `i32`.

**Call shape [`gb_strncmp`](../text.lm2#L3448):**

```lm2
text\gb\strncmp(input_s1 input_s2 input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6217)

Source: [gb.h:1369](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1369)

**Further reading:** [DevDocs: strncmp (related C operation)](https://devdocs.io/c/string/byte/strncmp) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_strncmp](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1369)


<a id="method-capi_6a7064eff66fc27a"></a>
## `gb_strncpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | Destination storage for the operation result. † |
| `source` | `const_char_ptr` | Source data used by the operation. † |
| `len` | `isize` | Number of destination character positions copied or zero-padded. † |

**LMX result type:** `@char`.

```c
GB_DEF char * gb_strncpy ( char * dest , char const * source , isize len )
```

**Native result:** `char *`.

**Call shape [`gb_strncpy`](../text.lm2#L3714):**

```lm2
text\gb\strncpy(input_dest input_source input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6166)

Source: [gb.h:1371](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1371)

**Further reading:** [DevDocs: strncpy (related C operation)](https://devdocs.io/c/string/byte/strncpy) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_strncpy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1371)


<a id="method-capi_ffb6610e92d49c9f"></a>
## `gb_strnlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `max_len` | `isize` | Maximum number of input bytes to inspect. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_strnlen ( char const * str , isize max_len )
```

**Native result:** `isize`.

**Call shape [`gb_strnlen`](../text.lm2#L3460):**

```lm2
text\gb\strnlen(input_str input_max_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6107)

Source: [gb.h:1367](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1367)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_strnlen](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1367)


<a id="method-capi_ff9f806096e28d68"></a>
## `gb_strrev`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@char` | Character data processed by this text operation. † |

**LMX result type:** `@char`.

```c
GB_DEF char * gb_strrev ( char * str )
```

**Native result:** `char *`.

**Call shape [`gb_strrev`](../text.lm2#L3786):**

```lm2
text\gb\strrev(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6202)

Source: [gb.h:1373](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1373)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_strrev](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1373)


<a id="method-capi_03c141618fd14d3b"></a>
## `gb_strtok`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `output` | `@char` | Destination buffer for the next token's text. † |
| `src` | `const_char_ptr` | Input string position from which token scanning begins. † |
| `delimit` | `const_char_ptr` | Set of separator characters delimiting tokens. † |

**LMX result type:** `const_char_ptr`.

```c
GB_DEF char const * gb_strtok ( char * output , char const * src , char const * delimit )
```

**Native result:** `char const *`.

**Call shape [`gb_strtok`](../text.lm2#L3700):**

```lm2
text\gb\strtok(input_output input_src input_delimit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6230)

Source: [gb.h:1376](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1376)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_strtok](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1376)


<a id="method-capi_8068f30f748b3db7"></a>
## `gb_sync_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@gbSync` | Synchronization barrier state containing the target count and arrived-thread count. † |

```c
GB_DEF void gb_sync_destroy ( gbSync * s )
```

**Native result:** `void`.

**Call shape [`gb_sync_destroy`](../os.lm2#L11763):**

```lm2
os\thread\gb\sync_destroy(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4811)

Source: [gb.h:1011](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1011)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_sync_destroy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1011)


<a id="method-capi_68cfc9028daf6365"></a>
## `gb_sync_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@gbSync` | Synchronization barrier state containing the target count and arrived-thread count. † |

```c
GB_DEF void gb_sync_init ( gbSync * s )
```

**Native result:** `void`.

**Call shape [`gb_sync_init`](../os.lm2#L11768):**

```lm2
os\thread\gb\sync_init(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4804)

Source: [gb.h:1010](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1010)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_sync_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1010)


<a id="method-capi_d2e04f9d115524eb"></a>
## `gb_sync_reach`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@gbSync` | Synchronization barrier state containing the target count and arrived-thread count. † |

**LMX result type:** `i32`.

```c
GB_DEF i32 gb_sync_reach ( gbSync * s )
```

**Native result:** `i32`.

**Call shape [`gb_sync_reach`](../os.lm2#L11755):**

```lm2
os\thread\gb\sync_reach(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4840)

Source: [gb.h:1014](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1014)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_sync_reach](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1014)


<a id="method-capi_10442620d7714b1f"></a>
## `gb_sync_reach_and_wait`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@gbSync` | Synchronization barrier state containing the target count and arrived-thread count. † |

```c
GB_DEF void gb_sync_reach_and_wait ( gbSync * s )
```

**Native result:** `void`.

**Call shape [`gb_sync_reach_and_wait`](../os.lm2#L11773):**

```lm2
os\thread\gb\sync_reach_and_wait(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4851)

Source: [gb.h:1015](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1015)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_sync_reach_and_wait](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1015)


<a id="method-capi_e4758038f1c0727a"></a>
## `gb_sync_release`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@gbSync` | Synchronization barrier state containing the target count and arrived-thread count. † |

```c
GB_DEF void gb_sync_release ( gbSync * s )
```

**Native result:** `void`.

**Call shape [`gb_sync_release`](../os.lm2#L11778):**

```lm2
os\thread\gb\sync_release(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4831)

Source: [gb.h:1013](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1013)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_sync_release](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1013)


<a id="method-capi_ce319e7fecf193c8"></a>
## `gb_sync_set_target`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@gbSync` | Synchronization barrier state containing the target count and arrived-thread count. † |
| `count` | `i32` | Number of thread arrivals required to release the barrier. † |

```c
GB_DEF void gb_sync_set_target ( gbSync * s , i32 count )
```

**Native result:** `void`.

**Call shape [`gb_sync_set_target`](../os.lm2#L11556):**

```lm2
os\thread\gb\sync_set_target(input_s input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4820)

Source: [gb.h:1012](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1012)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_sync_set_target](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1012)


<a id="method-capi_f14fc4a2feff298c"></a>
## `gb_temp_arena_memory_begin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arena` | `@gbArena` | Memory arena used for grouped allocations. † |

**LMX result type:** `gbTempArenaMemory`.

```c
GB_DEF gbTempArenaMemory gb_temp_arena_memory_begin ( gbArena * arena )
```

**Native result:** `gbTempArenaMemory`.

**Call shape [`gb_temp_arena_memory_begin`](../os.lm2#L2870):**

```lm2
os\gb\temp_arena_memory_begin(input_arena)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5410)

Source: [gb.h:1187](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1187)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_temp_arena_memory_begin](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1187)


<a id="method-capi_10f36c3774c9eb99"></a>
## `gb_temp_arena_memory_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tmp_mem` | `gbTempArenaMemory` | Saved arena checkpoint whose temporary allocations are discarded on restoration. † |

```c
GB_DEF void gb_temp_arena_memory_end ( gbTempArenaMemory tmp_mem )
```

**Native result:** `void`.

**Call shape [`gb_temp_arena_memory_end`](../os.lm2#L2260):**

```lm2
os\gb\temp_arena_memory_end(input_tmp_mem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5418)

Source: [gb.h:1188](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1188)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_temp_arena_memory_end](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1188)


<a id="method-capi_c4106ad4f180cac5"></a>
## `gb_thread_current_id`

### Arguments

No arguments.

**LMX result type:** `u32`.

```c
GB_DEF u32 gb_thread_current_id ( void )
```

**Native result:** `u32`.

**Call shape [`gb_thread_current_id`](../os.lm2#L11604):**

```lm2
os\thread\gb\thread_current_id()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [gb.h:4742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4742)

Source: [gb.h:994](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L994)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_thread_current_id](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L994)


<a id="method-capi_c451c028a1dffd84"></a>
## `gb_thread_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@gbThread` | Thread object and its execution state. † |

```c
GB_DEF void gb_thread_destroy ( gbThread * t )
```

**Native result:** `void`.

**Call shape [`gb_thread_destroy`](../os.lm2#L11787):**

```lm2
os\thread\gb\thread_destroy(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4670)

Source: [gb.h:989](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L989)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_thread_destroy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L989)


<a id="method-capi_e129f5d1501a8684"></a>
## `gb_thread_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@gbThread` | Thread object and its execution state. † |

```c
GB_DEF void gb_thread_init ( gbThread * t )
```

**Native result:** `void`.

**Call shape [`gb_thread_init`](../os.lm2#L11792):**

```lm2
os\thread\gb\thread_init(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4660)

Source: [gb.h:988](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L988)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_thread_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L988)


<a id="method-capi_56245a4511cc5950"></a>
## `gb_thread_is_running`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@gbThread_const` | Thread object and its execution state. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_thread_is_running ( gbThread const * t )
```

**Native result:** `b32`.

**Call shape [`gb_thread_is_running`](../os.lm2#L11807):**

```lm2
os\thread\gb\thread_is_running(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4740)

Source: [gb.h:993](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L993)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_thread_is_running](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L993)


<a id="method-capi_9d3e630736e28ebd"></a>
## `gb_thread_join`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@gbThread` | Thread object and its execution state. † |

```c
GB_DEF void gb_thread_join ( gbThread * t )
```

**Native result:** `void`.

**Call shape [`gb_thread_join`](../os.lm2#L11797):**

```lm2
os\thread\gb\thread_join(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4726)

Source: [gb.h:992](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L992)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_thread_join](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L992)


<a id="method-capi_3382350793807fd4"></a>
## `gb_thread_set_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@gbThread` | Thread object and its execution state. † |
| `name` | `const_char_ptr` | Human-readable thread name assigned for diagnostics. † |

```c
GB_DEF void gb_thread_set_name ( gbThread * t , char const * name )
```

**Native result:** `void`.

**Call shape [`gb_thread_set_name`](../os.lm2#L11567):**

```lm2
os\thread\gb\thread_set_name(input_t input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4768)

Source: [gb.h:995](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L995)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_thread_set_name](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L995)


<a id="method-capi_00f653f7179684a1"></a>
## `gb_thread_start`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@gbThread` | Thread object and its execution state. † |
| `proc` | `@gbThreadProc` | Entry callback executed by the new thread. † |
| `data` | `@` | Application context made available to the thread entry callback. † |

```c
GB_DEF void gb_thread_start ( gbThread * t , gbThreadProc * proc , void * data )
```

**Native result:** `void`.

**Call shape [`gb_thread_start`](../os.lm2#L11580):**

```lm2
os\thread\gb\thread_start(input_t input_proc input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4697)

Source: [gb.h:990](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L990)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_thread_start](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L990)


<a id="method-capi_f0d66d3c25dc4cd0"></a>
## `gb_thread_start_with_stack`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@gbThread` | Thread object and its execution state. † |
| `proc` | `@gbThreadProc` | Entry callback executed by the new thread. † |
| `data` | `@` | Application context made available to the thread entry callback. † |
| `stack_size` | `isize` | Requested thread stack size in bytes. † |

```c
GB_DEF void gb_thread_start_with_stack ( gbThread * t , gbThreadProc * proc , void * data , isize stack_size )
```

**Native result:** `void`.

**Call shape [`gb_thread_start_with_stack`](../os.lm2#L11595):**

```lm2
os\thread\gb\thread_start_with_stack(input_t input_proc input_data input_stack_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:4699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4699)

Source: [gb.h:991](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L991)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_thread_start_with_stack](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L991)


<a id="method-capi_fe7bf01dad07fbb7"></a>
## `gb_time_now`

### Arguments

No arguments.

**LMX result type:** `f64`.

```c
GB_DEF f64 gb_time_now ( void )
```

**Native result:** `f64`.

**Call shape [`gb_time_now`](../os.lm2#L14033):**

```lm2
os\time\gb\time_now()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header — source variants:** [gb.h:8719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8719) · [gb.h:8752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8752)

Source: [gb.h:2119](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2119)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_time_now](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2119)


<a id="method-capi_fd31bd3085212627"></a>
## `gb_u64_to_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `u64` | Integer to format as a textual number. † |
| `string` | `@char` | Character data processed by this text operation. † |
| `base` | `i32` | Numeral radix used for integer formatting or parsing. † |

```c
GB_DEF void gb_u64_to_str ( u64 value , char * string , i32 base )
```

**Native result:** `void`.

**Call shape [`gb_u64_to_str`](../os.lm2#L2793):**

```lm2
os\gb\u64_to_str(input_value input_string input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6429)

Source: [gb.h:1393](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1393)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_u64_to_str](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1393)


<a id="method-capi_e830254c2dc3628b"></a>
## `gb_ucs2_to_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@u8` | Destination for UTF-8 encoded bytes and the terminating zero. † |
| `len` | `isize` | Capacity of the UTF-8 destination in bytes. † |
| `str` | `@u16_const` | Zero-terminated sequence of 16-bit character units to encode as UTF-8. † |

**LMX result type:** `@u8`.

```c
GB_DEF u8 * gb_ucs2_to_utf8 ( u8 * buffer , isize len , u16 const * str )
```

**Native result:** `u8 *`.

**Call shape [`gb_ucs2_to_utf8`](../os.lm2#L2780):**

```lm2
os\gb\ucs2_to_utf8(input_buffer input_len input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6810)

Source: [gb.h:1408](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1408)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_ucs2_to_utf8](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1408)


<a id="method-capi_17c6a93c9c3793df"></a>
## `gb_ucs2_to_utf8_buf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@u16_const` | Zero-terminated sequence of 16-bit character units to encode as UTF-8. † |

**LMX result type:** `@u8`.

```c
GB_DEF u8 * gb_ucs2_to_utf8_buf ( u16 const * str )
```

**Native result:** `u8 *`.

**Call shape [`gb_ucs2_to_utf8_buf`](../os.lm2#L2939):**

```lm2
os\gb\ucs2_to_utf8_buf(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6854)

Source: [gb.h:1410](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1410)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_ucs2_to_utf8_buf](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1410)


<a id="method-capi_2d35e76072c95fdd"></a>
## `gb_unset_env`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const_char_ptr` | Environment-variable name to assign or remove. † |

```c
GB_DEF void gb_unset_env ( char const * name )
```

**Native result:** `void`.

**Call shape [`gb_unset_env`](../os.lm2#L2100):**

```lm2
os\gb\unset_env(input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:8993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8993)

Source: [gb.h:2151](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2151)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_unset_env](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2151)


<a id="method-capi_21eb697661654123"></a>
## `gb_utc_time_now`

### Arguments

No arguments.

**LMX result type:** `u64`.

```c
GB_DEF u64 gb_utc_time_now ( void )
```

**Native result:** `u64`.

**Call shape [`gb_utc_time_now`](../os.lm2#L2816):**

```lm2
os\gb\utc_time_now()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header — source variants:** [gb.h:8734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8734) · [gb.h:8778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8778)

Source: [gb.h:2120](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2120)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_utc_time_now](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2120)


<a id="method-capi_b6b84074b4d9a383"></a>
## `gb_utf8_codepoint_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@u8_const` | UTF-8 byte sequence to inspect, decode or count. † |
| `str_len` | `isize` | Length or extent of the data referenced by `str`. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_utf8_codepoint_size ( u8 const * str , isize str_len )
```

**Native result:** `isize`.

**Call shape [`gb_utf8_codepoint_size`](../text.lm2#L9986):**

```lm2
text\unicode\gb\utf8_codepoint_size(input_str input_str_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6958)

Source: [gb.h:1414](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1414)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_utf8_codepoint_size](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1414)


<a id="method-capi_9b8bf49592e22b60"></a>
## `gb_utf8_decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@u8_const` | UTF-8 byte sequence to inspect, decode or count. † |
| `str_len` | `isize` | Length or extent of the data referenced by `str`. † |
| `codepoint` | `@Rune` | Receives the Unicode code point decoded from the first UTF-8 sequence. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_utf8_decode ( u8 const * str , isize str_len , Rune * codepoint )
```

**Native result:** `isize`.

**Call shape [`gb_utf8_decode`](../text.lm2#L10000):**

```lm2
text\unicode\gb\utf8_decode(input_str input_str_len input_codepoint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6894)

Source: [gb.h:1413](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1413)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_utf8_decode](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1413)


<a id="method-capi_8527b4eb59ec7881"></a>
## `gb_utf8_encode_rune`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `u8_array_4` | Destination with room for up to four UTF-8 bytes encoding one code point. † |
| `r` | `Rune` | Unicode code point to encode as UTF-8. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_utf8_encode_rune ( u8 buf [ 4 ] , Rune r )
```

**Native result:** `isize`.

**Call shape [`gb_utf8_encode_rune`](../text.lm2#L10012):**

```lm2
text\unicode\gb\utf8_encode_rune(input_buf input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6967)

Source: [gb.h:1415](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1415)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_utf8_encode_rune](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1415)


<a id="method-capi_842915c2c0b900ee"></a>
## `gb_utf8_strlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@u8_const` | UTF-8 byte sequence to inspect, decode or count. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_utf8_strlen ( u8 const * str )
```

/////////////////////////////////////////////////////////////

UTF-8 Handling

NOTE(bill): Does not check if utf-8 string is valid

**Native result:** `isize`.

**Call shape [`gb_utf8_strlen`](../text.lm2#L10023):**

```lm2
text\unicode\gb\utf8_strlen(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6115)

Source: [gb.h:1396](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1396) · [gb.h:1403](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1403)

**Further reading:** [DevDocs: strlen (related C operation)](https://devdocs.io/c/string/byte/strlen) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_utf8_strlen](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1403)


<a id="method-capi_9ca4fb80693dddb9"></a>
## `gb_utf8_strnlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@u8_const` | UTF-8 byte sequence to inspect, decode or count. † |
| `max_len` | `isize` | Maximum number of input bytes to inspect. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_utf8_strnlen ( u8 const * str , isize max_len )
```

**Native result:** `isize`.

**Call shape [`gb_utf8_strnlen`](../text.lm2#L9975):**

```lm2
text\unicode\gb\utf8_strnlen(input_str input_max_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6131)

Source: [gb.h:1404](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1404)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_utf8_strnlen](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1404)


<a id="method-capi_06ef0a0dbb1f479c"></a>
## `gb_utf8_to_ucs2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@u16` | Destination for 16-bit character units and their terminating zero. † |
| `len` | `isize` | Capacity of the destination measured in 16-bit character units. † |
| `str` | `@u8_const` | Zero-terminated UTF-8 text to decode into 16-bit character units. † |

**LMX result type:** `@u16`.

```c
GB_DEF u16 * gb_utf8_to_ucs2 ( u16 * buffer , isize len , u8 const * str )
```

/////////////////////////////////////////////////////////////

Windows UTF-8 Handling

**Native result:** `u16 *`.

**Call shape [`gb_utf8_to_ucs2`](../text.lm2#L9963):**

```lm2
text\unicode\gb\utf8_to_ucs2(input_buffer input_len input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6746)

Source: [gb.h:6739](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L6739) · [gb.h:1407](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1407)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_utf8_to_ucs2](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1407)


<a id="method-capi_e69b748cc1d51c04"></a>
## `gb_utf8_to_ucs2_buf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@u8_const` | Zero-terminated UTF-8 text to decode into 16-bit character units. † |

**LMX result type:** `@u16`.

```c
GB_DEF u16 * gb_utf8_to_ucs2_buf ( u8 const * str )
```

**Native result:** `u16 *`.

**Call shape [`gb_utf8_to_ucs2_buf`](../text.lm2#L10032):**

```lm2
text\unicode\gb\utf8_to_ucs2_buf(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:6849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6849)

Source: [gb.h:1409](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1409)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_utf8_to_ucs2_buf](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1409)


<a id="method-capi_d43d557636583d92"></a>
## `gb_video_mode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `width` | `i32` | Requested display or window width in pixels. † |
| `height` | `i32` | Requested display or window height in pixels. † |
| `bits_per_pixel` | `i32` | Colour depth of the requested display mode in bits per pixel. † |

**LMX result type:** `gbVideoMode`.

```c
GB_DEF gbVideoMode gb_video_mode ( i32 width , i32 height , i32 bits_per_pixel )
```

**Native result:** `gbVideoMode`.

**Call shape [`gb_video_mode`](../os.lm2#L2329):**

```lm2
os\gb\video_mode(input_width input_height input_bits_per_pixel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:10763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10763)

Source: [gb.h:2495](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2495)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_video_mode](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2495)


<a id="method-capi_8279e7a9a52a15c4"></a>
## `gb_video_mode_get_desktop`

### Arguments

No arguments.

**LMX result type:** `gbVideoMode`.

```c
GB_DEF gbVideoMode gb_video_mode_get_desktop ( void )
```

**Native result:** `gbVideoMode`.

**Call shape [`gb_video_mode_get_desktop`](../os.lm2#L2802):**

```lm2
os\gb\video_mode_get_desktop()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header — source variants:** [gb.h:9941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9941) · [gb.h:10728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10728)

Source: [gb.h:2497](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2497)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_video_mode_get_desktop](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2497)


<a id="method-capi_977c0a6eaee9a684"></a>
## `gb_video_mode_get_fullscreen_modes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `modes` | `@gbVideoMode` | Destination array for available fullscreen display-mode descriptions. † |
| `max_mode_count` | `isize` | Maximum number of display-mode records the destination can hold. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_video_mode_get_fullscreen_modes ( gbVideoMode * modes , isize max_mode_count )
```

**Native result:** `isize`.

**Call shape [`gb_video_mode_get_fullscreen_modes`](../os.lm2#L2766):**

```lm2
os\gb\video_mode_get_fullscreen_modes(input_modes input_max_mode_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:9947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9947) · [gb.h:10736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10736)

Source: [gb.h:2498](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2498)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_video_mode_get_fullscreen_modes](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2498)


<a id="method-capi_c9110a952cdb67a9"></a>
## `gb_video_mode_is_valid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mode` | `gbVideoMode` | Display-mode description containing width, height and colour depth to validate. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_video_mode_is_valid ( gbVideoMode mode )
```

**Native result:** `b32`.

**Call shape [`gb_video_mode_is_valid`](../os.lm2#L2280):**

```lm2
os\gb\video_mode_is_valid(input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:10771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10771)

Source: [gb.h:2496](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2496)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_video_mode_is_valid](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2496)


<a id="method-capi_513f092ec8b81038"></a>
## `gb_virtual_memory`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | Base address of the virtual-memory region represented by the returned descriptor. † |
| `size` | `isize` | Size in bytes of the virtual-memory region to describe, allocate or retain. † |

**LMX result type:** `gbVirtualMemory`.

```c
GB_DEF gbVirtualMemory gb_virtual_memory ( void * data , isize size )
```

/////////////////////////////////////////////////////////////

Virtual Memory

**Native result:** `gbVirtualMemory`.

**Call shape [`gb_virtual_memory`](../os.lm2#L5031):**

```lm2
os\memory\gb\virtual_memory(input_data input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:5181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5181)

Source: [gb.h:5175](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L5175) · [gb.h:1068](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1068)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_virtual_memory](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1068)


<a id="method-capi_61547321e61465d4"></a>
## `gb_virtual_memory_page_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `alignment_out` | `@isize` | Receives the platform virtual-memory allocation alignment in bytes. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_virtual_memory_page_size ( isize * alignment_out )
```

**Native result:** `isize`.

**Call shape [`gb_virtual_memory_page_size`](../os.lm2#L5271):**

```lm2
os\memory\gb\virtual_memory_page_size(input_alignment_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:5238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5238) · [gb.h:5285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5285)

Source: [gb.h:1073](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1073)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_virtual_memory_page_size](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1073)


<a id="method-capi_afb4501447584fdf"></a>
## `gb_vm_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `addr` | `@` | Requested virtual base address, or null to let the operating system choose. † |
| `size` | `isize` | Size in bytes of the virtual-memory region to describe, allocate or retain. † |

**LMX result type:** `gbVirtualMemory`.

```c
GB_DEF gbVirtualMemory gb_vm_alloc ( void * addr , isize size )
```

**Native result:** `gbVirtualMemory`.

**Call shape [`gb_vm_alloc`](../os.lm2#L2507):**

```lm2
os\gb\vm_alloc(input_addr input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:5190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5190) · [gb.h:5251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5251)

Source: [gb.h:1069](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1069)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_vm_alloc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1069)


<a id="method-capi_f2960eb1fea78028"></a>
## `gb_vm_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vm` | `gbVirtualMemory` | Virtual-memory descriptor containing the mapped address and byte length. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_vm_free ( gbVirtualMemory vm )
```

**Native result:** `b32`.

**Call shape [`gb_vm_free`](../os.lm2#L2300):**

```lm2
os\gb\vm_free(input_vm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:5198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5198) · [gb.h:5259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5259)

Source: [gb.h:1070](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1070)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_vm_free](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1070)


<a id="method-capi_0fcf26c63f7e15d9"></a>
## `gb_vm_purge`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vm` | `gbVirtualMemory` | Virtual-memory descriptor containing the mapped address and byte length. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_vm_purge ( gbVirtualMemory vm )
```

**Native result:** `b32`.

**Call shape [`gb_vm_purge`](../os.lm2#L2305):**

```lm2
os\gb\vm_purge(input_vm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:5232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5232) · [gb.h:5280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5280)

Source: [gb.h:1072](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1072)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_vm_purge](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1072)


<a id="method-capi_ac87d128fbbf118d"></a>
## `gb_vm_trim`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `vm` | `gbVirtualMemory` | Virtual-memory descriptor containing the mapped address and byte length. † |
| `lead_size` | `isize` | Number of leading bytes to discard before the retained virtual-memory region. † |
| `size` | `isize` | Size in bytes of the virtual-memory region to describe, allocate or retain. † |

**LMX result type:** `gbVirtualMemory`.

```c
GB_DEF gbVirtualMemory gb_vm_trim ( gbVirtualMemory vm , isize lead_size , isize size )
```

**Native result:** `gbVirtualMemory`.

**Call shape [`gb_vm_trim`](../os.lm2#L2460):**

```lm2
os\gb\vm_trim(input_vm input_lead_size input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [gb.h:5216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5216) · [gb.h:5264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5264)

Source: [gb.h:1071](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1071)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_vm_trim](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1071)


<a id="method-capi_477df23ada38cdb7"></a>
## `gb_yield`

### Arguments

No arguments.

```c
GB_DEF void gb_yield ( void )
```

**Native result:** `void`.

**Call shape [`gb_yield`](../os.lm2#L2838):**

```lm2
os\gb\yield()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [gb.h:8976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8976)

Source: [gb.h:2149](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2149)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_yield](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2149)


<a id="method-capi_b8d5d5bcb3d52dc2"></a>
## `gb_yield_thread`

### Arguments

No arguments.

```c
GB_DEF void gb_yield_thread ( void )
```

Fences

**Native result:** `void`.

**Call shape [`gb_yield_thread`](../os.lm2#L2844):**

```lm2
os\gb\yield_thread()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [gb.h:4539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4539)

Source: [gb.h:913](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L913) · [gb.h:914](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L914)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_yield_thread](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L914)


<a id="method-capi_6fdf7cd6b4b47109"></a>
## `gb_zero_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `@` | Start of the memory region to clear to zero. † |
| `size` | `isize` | Number of bytes in the memory operation. † |

```c
GB_DEF void gb_zero_size ( void * ptr , isize size )
```

**Native result:** `void`.

**Call shape [`gb_zero_size`](../os.lm2#L2545):**

```lm2
os\gb\zero_size(input_ptr input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [gb.h:3655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3655)

Source: [gb.h:810](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L810)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_zero_size](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L810)
