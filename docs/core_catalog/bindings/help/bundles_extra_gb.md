# bundles_extra:gb — method reference

Pinned source version: `gb.h 0.33 + gb_ini.h 0.93`. License: Public domain.

<a id="example"></a>
## LMX example · `gb_char_to_lower`

In ASCII the capital letter A has code 65. Convert it to lower case.

```lm2
LowercaseLetter:
    return: char
    run:
        char: code := 65
        return: os\gb\char_to_lower(code)
```

The result is 97, the code for a. This operation works on a single ASCII character.

[`gb_char_to_lower`](#method-capi_c74dca6e262e96e0)

## Practical examples

- [Grow a string that owns its storage](#scenario-more_systems_gb_string_growth)

## Function examples

[`gb_affinity_destroy`](#worked-capi_2f9649307cb2c4d9) · [`gb_char_is_alphanumeric`](#worked-capi_b9545684c2539ab4) · [`gb_count_set_bits`](#worked-capi_4d253ce1e719ffe9) · [`gb_exit`](#worked-capi_67bdb86ff98eddd6)

[`gb_file_get_standard`](#worked-capi_a8680cfcf445858e) · [`gb_random_gen_isize`](#worked-capi_bb1d9da401702747) · [`gb_scratch_allocator`](#worked-capi_9ae8f54c876bbf9a) · [`gb_scratch_memory_init`](#worked-capi_383a53f98977704b)

[`gb_string_allocation_size`](#worked-capi_7ee94d32bf1689aa) · [`gb_sync_reach`](#worked-capi_d2e04f9d115524eb) · [`gb_video_mode_get_desktop`](#worked-capi_8279e7a9a52a15c4) · [`gb_video_mode_is_valid`](#worked-capi_c9110a952cdb67a9)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_dc9af2074fe5918f"></a>
## `gb_adler32`

/////////////////////////////////////////////////////////////

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Input byte sequence used to calculate the checksum or hash. † |
| `len` | `isize` | Number of input bytes included in the checksum or hash. † |

**LMX result type:** `u32`.

```c
GB_EXTERN u32 gb_adler32 ( void const * data , isize len )
```

**Native result:** `u32`.

**Call shape [`gb_adler32`](../hash.lm2#L516):**

```lm2
hash\gb\adler32(input_data input_len)
```

<details>
<summary>Details from the library documentation</summary>

Hashing and Checksum Functions

</details>

**Implementation in header:** [gb.h:7052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7052) · [LMX adapter: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

Source: [gb.h:1750](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1750) · [LMX adapter: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508) · [gb.h:1756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1756) · [LMX adapter: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1756 (gb: gb_adler32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1756) · [LMX adapter: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)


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

**Call shape [`gb_affinity_destroy`](../os.lm2#L2946):**

```lm2
os\gb\affinity_destroy(input_a)
```

<a id="worked-capi_2f9649307cb2c4d9"></a>
**LMX example · `gb_affinity_destroy`**

Finish using the resource once, even when control reaches this code repeatedly.

```lm2
if: releasePending
    os\gb\affinity_destroy(a)
    releasePending := 0
```

The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `affinity_destroy`.

**Implementation in header — source variants:** [gb.h:5000](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5000) · [LMX adapter: os.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2942) · [gb.h:5055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5055) · [LMX adapter: os.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2942) · [gb.h:5151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5151) · [LMX adapter: os.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2942)

Source: [gb.h:1050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1050) · [LMX adapter: os.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2942)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1050 (gb: gb_affinity_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1050) · [LMX adapter: os.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2942)


<a id="method-capi_1322e1ba75833e44"></a>
## `gb_affinity_init`

IMPORTANT TODO(bill): This gbAffinity stuff for linux needs be improved a lot! NOTE(zangent): I have to read /proc/cpuinfo to get the number of threads per core.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@gbAffinity` | CPU-affinity descriptor mapping processor cores to their hardware threads. † |

```c
GB_DEF void gb_affinity_init ( gbAffinity * a )
```

**Native result:** `void`.

**Call shape [`gb_affinity_init`](../os.lm2#L2953):**

```lm2
os\gb\affinity_init(input_a)
```

**Implementation in header — source variants:** [gb.h:4951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4951) · [LMX adapter: os.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2942) · [gb.h:5027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5027) · [LMX adapter: os.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2942) · [gb.h:5085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5085) · [LMX adapter: os.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2942)

Source: [gb.h:5081](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5081) · [LMX adapter: os.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2942) · [gb.h:1049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1049) · [LMX adapter: os.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2942)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1049 (gb: gb_affinity_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1049) · [LMX adapter: os.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2942)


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

**Call shape [`gb_affinity_set`](../os.lm2#L2688):**

```lm2
os\gb\affinity_set(input_a input_core input_thread)
```

**Implementation in header — source variants:** [gb.h:5005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5005) · [LMX adapter: os.lm2:2680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2680) · [gb.h:5059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5059) · [LMX adapter: os.lm2:2680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2680) · [gb.h:5155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5155) · [LMX adapter: os.lm2:2680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2680)

Source: [gb.h:1051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1051) · [LMX adapter: os.lm2:2680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2680)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1051 (gb: gb_affinity_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1051) · [LMX adapter: os.lm2:2680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2680)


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

**Call shape [`gb_affinity_thread_count_for_core`](../os.lm2#L2675):**

```lm2
os\gb\affinity_thread_count_for_core(input_a input_core)
```

**Implementation in header — source variants:** [gb.h:5021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5021) · [LMX adapter: os.lm2:2668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2668) · [gb.h:5075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5075) · [LMX adapter: os.lm2:2668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2668) · [gb.h:5159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5159) · [LMX adapter: os.lm2:2668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2668)

Source: [gb.h:1052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1052) · [LMX adapter: os.lm2:2668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2668)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1052 (gb: gb_affinity_thread_count_for_core)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1052) · [LMX adapter: os.lm2:2668](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2668)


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

**Call shape [`gb_align_forward`](../os.lm2#L2617):**

```lm2
os\gb\align_forward(input_ptr input_alignment)
```

**Implementation in header:** [gb.h:3638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3638) · [LMX adapter: os.lm2:2610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2610)

Source: [gb.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-801) · [LMX adapter: os.lm2:2610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2610)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:801 (gb: gb_align_forward)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-801) · [LMX adapter: os.lm2:2610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2610)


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

**Call shape [`gb_alloc`](../os.lm2#L5041):**

```lm2
os\memory\gb\alloc(input_a input_size)
```

**Implementation in header:** [gb.h:4032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4032) · [LMX adapter: os.lm2:5034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5034)

Source: [gb.h:1118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1118) · [LMX adapter: os.lm2:5034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5034)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1118 (gb: gb_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1118) · [LMX adapter: os.lm2:5034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5034)


<a id="method-capi_84885a0d3159e4fc"></a>
## `gb_alloc_align`

Is this a decent default alignment?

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

**Native result:** `void *`.

**Call shape [`gb_alloc_align`](../os.lm2#L5055):**

```lm2
os\memory\gb\alloc_align(input_a input_size input_alignment)
```

**Implementation in header:** [gb.h:4031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4031) · [LMX adapter: os.lm2:5046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5046)

Source: [gb.h:1108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1108) · [LMX adapter: os.lm2:5046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5046) · [gb.h:1117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1117) · [LMX adapter: os.lm2:5046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5046)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1117 (gb: gb_alloc_align)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1117) · [LMX adapter: os.lm2:5046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5046)


<a id="method-capi_e7517c7da0606cd9"></a>
## `gb_alloc_copy`

For gb_resize, should the use need to pass the old_size or only the new_size?

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `src` | `const: @` | Source data used by the operation. † |
| `size` | `isize` | Number of payload bytes to allocate or copy into the allocation. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_alloc_copy ( gbAllocator a , void const * src , isize size )
```

**Native result:** `void *`.

**Call shape [`gb_alloc_copy`](../os.lm2#L5014):**

```lm2
os\memory\gb\alloc_copy(input_a input_src input_size)
```

**Implementation in header:** [gb.h:4038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4038) · [LMX adapter: os.lm2:5004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5004)

Source: [gb.h:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1123) · [LMX adapter: os.lm2:5004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5004) · [gb.h:1125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1125) · [LMX adapter: os.lm2:5004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5004)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1125 (gb: gb_alloc_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1125) · [LMX adapter: os.lm2:5004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5004)


<a id="method-capi_8f86347cb8ce3ca7"></a>
## `gb_alloc_copy_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `src` | `const: @` | Source data used by the operation. † |
| `size` | `isize` | Number of payload bytes to allocate or copy into the allocation. † |
| `alignment` | `isize` | Required alignment of the allocated or accessed memory. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_alloc_copy_align ( gbAllocator a , void const * src , isize size , isize alignment )
```

**Native result:** `void *`.

**Call shape [`gb_alloc_copy_align`](../os.lm2#L5029):**

```lm2
os\memory\gb\alloc_copy_align(input_a input_src input_size input_alignment)
```

**Implementation in header:** [gb.h:4041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4041) · [LMX adapter: os.lm2:5019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5019)

Source: [gb.h:1126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1126) · [LMX adapter: os.lm2:5019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5019)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1126 (gb: gb_alloc_copy_align)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1126) · [LMX adapter: os.lm2:5019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5019)


<a id="method-capi_9d4908fbcd11540b"></a>
## `gb_alloc_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `@char`.

```c
GB_DEF char * gb_alloc_str ( gbAllocator a , char const * str )
```

**Native result:** `char *`.

**Call shape [`gb_alloc_str`](../os.lm2#L4985):**

```lm2
os\memory\gb\alloc_str(input_a input_str)
```

**Implementation in header:** [gb.h:4045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4045) · [LMX adapter: os.lm2:4978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4978)

Source: [gb.h:1127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1127) · [LMX adapter: os.lm2:4978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4978)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1127 (gb: gb_alloc_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1127) · [LMX adapter: os.lm2:4978](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4978)


<a id="method-capi_7b1f3afbd10e3cd9"></a>
## `gb_alloc_str_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `str` | `const: @char` | Character data processed by this text operation. † |
| `len` | `isize` | Number of string bytes to copy before appending a terminating zero. † |

**LMX result type:** `@char`.

```c
GB_DEF char * gb_alloc_str_len ( gbAllocator a , char const * str , isize len )
```

**Native result:** `char *`.

**Call shape [`gb_alloc_str_len`](../os.lm2#L4999):**

```lm2
os\memory\gb\alloc_str_len(input_a input_str input_len)
```

**Implementation in header:** [gb.h:4049](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4049) · [LMX adapter: os.lm2:4990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4990)

Source: [gb.h:1128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1128) · [LMX adapter: os.lm2:4990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4990)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1128 (gb: gb_alloc_str_len)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1128) · [LMX adapter: os.lm2:4990](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4990)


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

**Call shape [`gb_allocation_header`](../os.lm2#L5356):**

```lm2
os\memory\gb\allocation_header(input_data)
```

**Implementation in header:** [gb.h:5530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5530) · [LMX adapter: os.lm2:5351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5351)

Source: [gb.h:1225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1225) · [LMX adapter: os.lm2:5351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5351)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1225 (gb: gb_allocation_header)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1225) · [LMX adapter: os.lm2:5351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5351)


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

**Call shape [`gb_allocation_header_fill`](../os.lm2#L5224):**

```lm2
os\memory\gb\allocation_header_fill(input_header input_data input_size)
```

**Implementation in header:** [gb.h:5538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5538) · [LMX adapter: os.lm2:5216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5216)

Source: [gb.h:1226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1226) · [LMX adapter: os.lm2:5216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5216)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1226 (gb: gb_allocation_header_fill)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1226) · [LMX adapter: os.lm2:5216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5216)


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

**Call shape [`gb_arena_alignment_of`](../os.lm2#L5249):**

```lm2
os\memory\gb\arena_alignment_of(input_arena input_alignment)
```

**Implementation in header:** [gb.h:5336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5336) · [LMX adapter: os.lm2:5242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5242)

Source: [gb.h:1171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1171) · [LMX adapter: os.lm2:5242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5242)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1171 (gb: gb_arena_alignment_of)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1171) · [LMX adapter: os.lm2:5242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5242)


<a id="method-capi_9cdd0166cb081bb6"></a>
## `gb_arena_allocator`

Allocation Types: alloc, free_all, resize

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arena` | `@gbArena` | Memory arena used for grouped allocations. † |

**LMX result type:** `gbAllocator`.

```c
GB_DEF gbAllocator gb_arena_allocator ( gbArena * arena )
```

**Native result:** `gbAllocator`.

**Call shape [`gb_arena_allocator`](../os.lm2#L5367):**

```lm2
os\memory\gb\arena_allocator(input_arena)
```

**Implementation in header:** [gb.h:5361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5361) · [LMX adapter: os.lm2:5361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5361)

Source: [gb.h:1176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1176) · [LMX adapter: os.lm2:5361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5361) · [gb.h:1177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1177) · [LMX adapter: os.lm2:5361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5361)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1177 (gb: gb_arena_allocator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1177) · [LMX adapter: os.lm2:5361](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5361)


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

**Call shape [`gb_arena_allocator_proc`](../os.lm2#L5139):**

```lm2
os\memory\gb\arena_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
```

Source: [gb.h:1178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1178) · [LMX adapter: os.lm2:5123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5123)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1178 (gb: gb_arena_allocator_proc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1178) · [LMX adapter: os.lm2:5123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5123)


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

**Call shape [`gb_arena_check`](../os.lm2#L5375):**

```lm2
os\memory\gb\arena_check(input_arena)
```

**Implementation in header:** [gb.h:5354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5354) · [LMX adapter: os.lm2:5371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5371)

Source: [gb.h:1173](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1173) · [LMX adapter: os.lm2:5371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5371)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1173 (gb: gb_arena_check)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1173) · [LMX adapter: os.lm2:5371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5371)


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

**Call shape [`gb_arena_free`](../os.lm2#L5380):**

```lm2
os\memory\gb\arena_free(input_arena)
```

**Implementation in header:** [gb.h:5328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5328) · [LMX adapter: os.lm2:5371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5371)

Source: [gb.h:1169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1169) · [LMX adapter: os.lm2:5371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5371)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1169 (gb: gb_arena_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1169) · [LMX adapter: os.lm2:5371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5371)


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

**Call shape [`gb_arena_init_from_allocator`](../os.lm2#L5237):**

```lm2
os\memory\gb\arena_init_from_allocator(input_arena input_backing input_size)
```

**Implementation in header:** [gb.h:5317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5317) · [LMX adapter: os.lm2:5229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5229)

Source: [gb.h:1167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1167) · [LMX adapter: os.lm2:5229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5229)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1167 (gb: gb_arena_init_from_allocator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1167) · [LMX adapter: os.lm2:5229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5229)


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

**Call shape [`gb_arena_init_from_memory`](../os.lm2#L5268):**

```lm2
os\memory\gb\arena_init_from_memory(input_arena input_start input_size)
```

**Implementation in header:** [gb.h:5308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5308) · [LMX adapter: os.lm2:5260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5260)

Source: [gb.h:1166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1166) · [LMX adapter: os.lm2:5260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5260)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1166 (gb: gb_arena_init_from_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1166) · [LMX adapter: os.lm2:5260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5260)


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

**Call shape [`gb_arena_init_sub`](../os.lm2#L5280):**

```lm2
os\memory\gb\arena_init_sub(input_arena input_parent_arena input_size)
```

**Implementation in header:** [gb.h:5325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5325) · [LMX adapter: os.lm2:5273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5273)

Source: [gb.h:1168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1168) · [LMX adapter: os.lm2:5273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5273)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1168 (gb: gb_arena_init_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1168) · [LMX adapter: os.lm2:5273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5273)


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

**Call shape [`gb_arena_size_remaining`](../os.lm2#L5255):**

```lm2
os\memory\gb\arena_size_remaining(input_arena input_alignment)
```

**Implementation in header:** [gb.h:5349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5349) · [LMX adapter: os.lm2:5242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5242)

Source: [gb.h:1172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1172) · [LMX adapter: os.lm2:5242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5242)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1172 (gb: gb_arena_size_remaining)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1172) · [LMX adapter: os.lm2:5242](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5242)


<a id="method-capi_a1413e0e84d174cd"></a>
## `gb_assert_handler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `prefix` | `const: @char` | Diagnostic prefix identifying the assertion category. † |
| `condition` | `const: @char` | Source text of the condition that failed the assertion. † |
| `file` | `const: @char` | Source-file path at which the assertion failed. † |
| `line` | `i32` | Source line number at which the assertion failed. † |
| `msg` | `const: @char` | Additional formatted explanation of the failed assertion. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
GB_DEF void gb_assert_handler ( char const * prefix , char const * condition , char const * file , i32 line , char const * msg , ... )
```

**Native result:** `void`.

**Call form `gb_assert_handler`:** variadic arguments require a finite typed specialization

**Implementation in header:** [gb.h:3619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3619) · [LMX description: bundles_extra_gb.lmx:391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-391)

Source: [gb.h:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-788) · [LMX description: bundles_extra_gb.lmx:391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-391)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:788 (gb: gb_assert_handler)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-788) · [LMX description: bundles_extra_gb.lmx:391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-391)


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

**Call shape [`gb_atomic32_compare_exchange`](../os.lm2#L11766):**

```lm2
os\thread\gb\atomic32_compare_exchange(input_a input_expected input_desired)
```

**Implementation in header — source variants:** [gb.h:4093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4093) · [LMX adapter: os.lm2:11758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11758) · [gb.h:4222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4222) · [LMX adapter: os.lm2:11758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11758)

Source: [gb.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-879) · [LMX adapter: os.lm2:11758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11758)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:879 (gb: gb_atomic32_compare_exchange)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-879) · [LMX adapter: os.lm2:11758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11758)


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

**Call shape [`gb_atomic32_exchanged`](../os.lm2#L11720):**

```lm2
os\thread\gb\atomic32_exchanged(input_a input_desired)
```

**Implementation in header — source variants:** [gb.h:4096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4096) · [LMX adapter: os.lm2:11713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11713) · [gb.h:4232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4232) · [LMX adapter: os.lm2:11713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11713)

Source: [gb.h:880](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-880) · [LMX adapter: os.lm2:11713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11713)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:880 (gb: gb_atomic32_exchanged)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-880) · [LMX adapter: os.lm2:11713](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11713)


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

**Call shape [`gb_atomic32_fetch_add`](../os.lm2#L11731):**

```lm2
os\thread\gb\atomic32_fetch_add(input_a input_operand)
```

**Implementation in header — source variants:** [gb.h:4099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4099) · [LMX adapter: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11724) · [gb.h:4243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4243) · [LMX adapter: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11724)

Source: [gb.h:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-881) · [LMX adapter: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11724)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:881 (gb: gb_atomic32_fetch_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-881) · [LMX adapter: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11724)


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

**Call shape [`gb_atomic32_fetch_and`](../os.lm2#L11737):**

```lm2
os\thread\gb\atomic32_fetch_and(input_a input_operand)
```

**Implementation in header — source variants:** [gb.h:4102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4102) · [LMX adapter: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11724) · [gb.h:4253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4253) · [LMX adapter: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11724)

Source: [gb.h:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-882) · [LMX adapter: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11724)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:882 (gb: gb_atomic32_fetch_and)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-882) · [LMX adapter: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11724)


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

**Call shape [`gb_atomic32_fetch_or`](../os.lm2#L11743):**

```lm2
os\thread\gb\atomic32_fetch_or(input_a input_operand)
```

**Implementation in header — source variants:** [gb.h:4105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4105) · [LMX adapter: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11724) · [gb.h:4268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4268) · [LMX adapter: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11724)

Source: [gb.h:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-883) · [LMX adapter: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11724)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:883 (gb: gb_atomic32_fetch_or)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-883) · [LMX adapter: os.lm2:11724](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11724)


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

**Call shape [`gb_atomic32_load`](../os.lm2#L12001):**

```lm2
os\thread\gb\atomic32_load(input_a)
```

**Implementation in header — source variants:** [gb.h:4090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4090) · [LMX adapter: os.lm2:11996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11996) · [gb.h:4219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4219) · [LMX adapter: os.lm2:11996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11996)

Source: [gb.h:877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-877) · [LMX adapter: os.lm2:11996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11996)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:877 (gb: gb_atomic32_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-877) · [LMX adapter: os.lm2:11996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11996)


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

**Call shape [`gb_atomic32_spin_lock`](../os.lm2#L11779):**

```lm2
os\thread\gb\atomic32_spin_lock(input_a input_time_out)
```

**Implementation in header:** [gb.h:4422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4422) · [LMX adapter: os.lm2:11771](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11771)

Source: [gb.h:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-884) · [LMX adapter: os.lm2:11771](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11771)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:884 (gb: gb_atomic32_spin_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-884) · [LMX adapter: os.lm2:11771](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11771)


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

**Call shape [`gb_atomic32_spin_unlock`](../os.lm2#L12019):**

```lm2
os\thread\gb\atomic32_spin_unlock(input_a)
```

**Implementation in header:** [gb.h:4432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4432) · [LMX adapter: os.lm2:12015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12015)

Source: [gb.h:885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-885) · [LMX adapter: os.lm2:12015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12015)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:885 (gb: gb_atomic32_spin_unlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-885) · [LMX adapter: os.lm2:12015](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12015)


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

**Call shape [`gb_atomic32_store`](../os.lm2#L11753):**

```lm2
os\thread\gb\atomic32_store(input_a input_value)
```

**Implementation in header — source variants:** [gb.h:4091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4091) · [LMX adapter: os.lm2:11747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11747) · [gb.h:4220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4220) · [LMX adapter: os.lm2:11747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11747)

Source: [gb.h:878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-878) · [LMX adapter: os.lm2:11747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11747)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:878 (gb: gb_atomic32_store)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-878) · [LMX adapter: os.lm2:11747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11747)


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

**Call shape [`gb_atomic32_try_acquire_lock`](../os.lm2#L12011):**

```lm2
os\thread\gb\atomic32_try_acquire_lock(input_a)
```

**Implementation in header:** [gb.h:4453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4453) · [LMX adapter: os.lm2:12006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12006)

Source: [gb.h:886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-886) · [LMX adapter: os.lm2:12006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12006)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:886 (gb: gb_atomic32_try_acquire_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-886) · [LMX adapter: os.lm2:12006](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12006)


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

**Call shape [`gb_atomic64_compare_exchange`](../os.lm2#L11837):**

```lm2
os\thread\gb\atomic64_compare_exchange(input_a input_expected input_desired)
```

**Implementation in header — source variants:** [gb.h:4147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4147) · [LMX adapter: os.lm2:11829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11829) · [gb.h:4314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4314) · [LMX adapter: os.lm2:11829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11829)

Source: [gb.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-891) · [LMX adapter: os.lm2:11829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11829)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:891 (gb: gb_atomic64_compare_exchange)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-891) · [LMX adapter: os.lm2:11829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11829)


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

**Call shape [`gb_atomic64_exchanged`](../os.lm2#L11791):**

```lm2
os\thread\gb\atomic64_exchanged(input_a input_desired)
```

**Implementation in header — source variants:** [gb.h:4151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4151) · [LMX adapter: os.lm2:11784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11784) · [gb.h:4334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4334) · [LMX adapter: os.lm2:11784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11784)

Source: [gb.h:892](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-892) · [LMX adapter: os.lm2:11784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11784)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:892 (gb: gb_atomic64_exchanged)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-892) · [LMX adapter: os.lm2:11784](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11784)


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

**Call shape [`gb_atomic64_fetch_add`](../os.lm2#L11802):**

```lm2
os\thread\gb\atomic64_fetch_add(input_a input_operand)
```

**Implementation in header — source variants:** [gb.h:4167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4167) · [LMX adapter: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11795) · [gb.h:4354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4354) · [LMX adapter: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11795)

Source: [gb.h:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-893) · [LMX adapter: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11795)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:893 (gb: gb_atomic64_fetch_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-893) · [LMX adapter: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11795)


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

**Call shape [`gb_atomic64_fetch_and`](../os.lm2#L11808):**

```lm2
os\thread\gb\atomic64_fetch_and(input_a input_operand)
```

**Implementation in header — source variants:** [gb.h:4183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4183) · [LMX adapter: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11795) · [gb.h:4372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4372) · [LMX adapter: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11795)

Source: [gb.h:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-894) · [LMX adapter: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11795)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:894 (gb: gb_atomic64_fetch_and)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-894) · [LMX adapter: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11795)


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

**Call shape [`gb_atomic64_fetch_or`](../os.lm2#L11814):**

```lm2
os\thread\gb\atomic64_fetch_or(input_a input_operand)
```

**Implementation in header — source variants:** [gb.h:4199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4199) · [LMX adapter: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11795) · [gb.h:4395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4395) · [LMX adapter: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11795)

Source: [gb.h:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-895) · [LMX adapter: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11795)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:895 (gb: gb_atomic64_fetch_or)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-895) · [LMX adapter: os.lm2:11795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11795)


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

**Call shape [`gb_atomic64_load`](../os.lm2#L12029):**

```lm2
os\thread\gb\atomic64_load(input_a)
```

**Implementation in header — source variants:** [gb.h:4109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4109) · [LMX adapter: os.lm2:12024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12024) · [gb.h:4284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4284) · [LMX adapter: os.lm2:12024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12024)

Source: [gb.h:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-889) · [LMX adapter: os.lm2:12024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12024)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:889 (gb: gb_atomic64_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-889) · [LMX adapter: os.lm2:12024](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12024)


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

**Call shape [`gb_atomic64_spin_lock`](../os.lm2#L11850):**

```lm2
os\thread\gb\atomic64_spin_lock(input_a input_time_out)
```

**Implementation in header:** [gb.h:4437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4437) · [LMX adapter: os.lm2:11842](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11842)

Source: [gb.h:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-896) · [LMX adapter: os.lm2:11842](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11842)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:896 (gb: gb_atomic64_spin_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-896) · [LMX adapter: os.lm2:11842](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11842)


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

**Call shape [`gb_atomic64_spin_unlock`](../os.lm2#L12047):**

```lm2
os\thread\gb\atomic64_spin_unlock(input_a)
```

**Implementation in header:** [gb.h:4448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4448) · [LMX adapter: os.lm2:12043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12043)

Source: [gb.h:897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-897) · [LMX adapter: os.lm2:12043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12043)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:897 (gb: gb_atomic64_spin_unlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-897) · [LMX adapter: os.lm2:12043](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12043)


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

**Call shape [`gb_atomic64_store`](../os.lm2#L11824):**

```lm2
os\thread\gb\atomic64_store(input_a input_value)
```

**Implementation in header — source variants:** [gb.h:4129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4129) · [LMX adapter: os.lm2:11818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11818) · [gb.h:4300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4300) · [LMX adapter: os.lm2:11818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11818)

Source: [gb.h:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-890) · [LMX adapter: os.lm2:11818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11818)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:890 (gb: gb_atomic64_store)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-890) · [LMX adapter: os.lm2:11818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11818)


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

**Call shape [`gb_atomic64_try_acquire_lock`](../os.lm2#L12039):**

```lm2
os\thread\gb\atomic64_try_acquire_lock(input_a)
```

**Implementation in header:** [gb.h:4461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4461) · [LMX adapter: os.lm2:12034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12034)

Source: [gb.h:898](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-898) · [LMX adapter: os.lm2:12034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12034)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:898 (gb: gb_atomic64_try_acquire_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-898) · [LMX adapter: os.lm2:12034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12034)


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

**Call shape [`gb_atomic_ptr_compare_exchange`](../os.lm2#L11921):**

```lm2
os\thread\gb\atomic_ptr_compare_exchange(input_a input_expected input_desired)
```

**Implementation in header — source variants:** [gb.h:4479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4479) · [LMX adapter: os.lm2:11913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11913) · [gb.h:4512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4512) · [LMX adapter: os.lm2:11913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11913)

Source: [gb.h:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-903) · [LMX adapter: os.lm2:11913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11913)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:903 (gb: gb_atomic_ptr_compare_exchange)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-903) · [LMX adapter: os.lm2:11913](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11913)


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

**Call shape [`gb_atomic_ptr_exchanged`](../os.lm2#L11875):**

```lm2
os\thread\gb\atomic_ptr_exchanged(input_a input_desired)
```

**Implementation in header — source variants:** [gb.h:4482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4482) · [LMX adapter: os.lm2:11868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11868) · [gb.h:4515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4515) · [LMX adapter: os.lm2:11868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11868)

Source: [gb.h:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-904) · [LMX adapter: os.lm2:11868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11868)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:904 (gb: gb_atomic_ptr_exchanged)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-904) · [LMX adapter: os.lm2:11868](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11868)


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

**Call shape [`gb_atomic_ptr_fetch_add`](../os.lm2#L11886):**

```lm2
os\thread\gb\atomic_ptr_fetch_add(input_a input_operand)
```

**Implementation in header — source variants:** [gb.h:4485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4485) · [LMX adapter: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11879) · [gb.h:4518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4518) · [LMX adapter: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11879)

Source: [gb.h:905](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-905) · [LMX adapter: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11879)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:905 (gb: gb_atomic_ptr_fetch_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-905) · [LMX adapter: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11879)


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

**Call shape [`gb_atomic_ptr_fetch_and`](../os.lm2#L11892):**

```lm2
os\thread\gb\atomic_ptr_fetch_and(input_a input_operand)
```

**Implementation in header — source variants:** [gb.h:4488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4488) · [LMX adapter: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11879) · [gb.h:4521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4521) · [LMX adapter: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11879)

Source: [gb.h:906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-906) · [LMX adapter: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11879)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:906 (gb: gb_atomic_ptr_fetch_and)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-906) · [LMX adapter: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11879)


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

**Call shape [`gb_atomic_ptr_fetch_or`](../os.lm2#L11898):**

```lm2
os\thread\gb\atomic_ptr_fetch_or(input_a input_operand)
```

**Implementation in header — source variants:** [gb.h:4491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4491) · [LMX adapter: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11879) · [gb.h:4524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4524) · [LMX adapter: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11879)

Source: [gb.h:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-907) · [LMX adapter: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11879)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:907 (gb: gb_atomic_ptr_fetch_or)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-907) · [LMX adapter: os.lm2:11879](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11879)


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

**Call shape [`gb_atomic_ptr_load`](../os.lm2#L12057):**

```lm2
os\thread\gb\atomic_ptr_load(input_a)
```

**Implementation in header — source variants:** [gb.h:4473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4473) · [LMX adapter: os.lm2:12052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12052) · [gb.h:4506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4506) · [LMX adapter: os.lm2:12052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12052)

Source: [gb.h:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-901) · [LMX adapter: os.lm2:12052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12052)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:901 (gb: gb_atomic_ptr_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-901) · [LMX adapter: os.lm2:12052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12052)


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

**Call shape [`gb_atomic_ptr_spin_lock`](../os.lm2#L11863):**

```lm2
os\thread\gb\atomic_ptr_spin_lock(input_a input_time_out)
```

**Implementation in header — source variants:** [gb.h:4494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4494) · [LMX adapter: os.lm2:11855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11855) · [gb.h:4527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4527) · [LMX adapter: os.lm2:11855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11855)

Source: [gb.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-908) · [LMX adapter: os.lm2:11855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11855)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:908 (gb: gb_atomic_ptr_spin_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-908) · [LMX adapter: os.lm2:11855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11855)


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

**Call shape [`gb_atomic_ptr_spin_unlock`](../os.lm2#L12075):**

```lm2
os\thread\gb\atomic_ptr_spin_unlock(input_a)
```

**Implementation in header — source variants:** [gb.h:4497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4497) · [LMX adapter: os.lm2:12071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12071) · [gb.h:4530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4530) · [LMX adapter: os.lm2:12071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12071)

Source: [gb.h:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-909) · [LMX adapter: os.lm2:12071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12071)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:909 (gb: gb_atomic_ptr_spin_unlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-909) · [LMX adapter: os.lm2:12071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12071)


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

**Call shape [`gb_atomic_ptr_store`](../os.lm2#L11908):**

```lm2
os\thread\gb\atomic_ptr_store(input_a input_value)
```

**Implementation in header — source variants:** [gb.h:4476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4476) · [LMX adapter: os.lm2:11902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11902) · [gb.h:4509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4509) · [LMX adapter: os.lm2:11902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11902)

Source: [gb.h:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-902) · [LMX adapter: os.lm2:11902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11902)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:902 (gb: gb_atomic_ptr_store)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-902) · [LMX adapter: os.lm2:11902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11902)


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

**Call shape [`gb_atomic_ptr_try_acquire_lock`](../os.lm2#L12067):**

```lm2
os\thread\gb\atomic_ptr_try_acquire_lock(input_a)
```

**Implementation in header — source variants:** [gb.h:4500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4500) · [LMX adapter: os.lm2:12062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12062) · [gb.h:4533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4533) · [LMX adapter: os.lm2:12062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12062)

Source: [gb.h:910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-910) · [LMX adapter: os.lm2:12062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12062)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:910 (gb: gb_atomic_ptr_try_acquire_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-910) · [LMX adapter: os.lm2:12062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12062)


<a id="method-capi_b1663dc2275477d1"></a>
## `gb_binary_search`

Returns index or -1 if not found

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `base` | `const: @` | First element of the array being searched or rearranged. † |
| `count` | `isize` | Number of elements in the array. † |
| `size` | `isize` | Size of one array element in bytes. † |
| `key` | `const: @` | Search key compared with sorted array elements. † |
| `compare_proc` | `gbCompareProc` | Element-comparison callback returning ordering information. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_binary_search ( void const * base , isize count , isize size , void const * key , gbCompareProc compare_proc )
```

**Native result:** `isize`.

**Call shape [`gb_binary_search`](../os.lm2#L2518):**

```lm2
os\gb\binary_search(input_base input_count input_size input_key input_compare_proc)
```

**Implementation in header:** [gb.h:5954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5954) · [LMX adapter: os.lm2:2505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2505)

Source: [gb.h:1336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1336) · [LMX adapter: os.lm2:2505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2505) · [gb.h:1338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1338) · [LMX adapter: os.lm2:2505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2505)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1338 (gb: gb_binary_search)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1338) · [LMX adapter: os.lm2:2505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2505)


<a id="method-capi_a4bd26179e4e6f15"></a>
## `gb_bprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@char`.

```c
GB_DEF char * gb_bprintf ( char const * fmt , ... ) GB_PRINTF_ARGS ( 1 )
```

**Native result:** `char *`.

**Call form `gb_bprintf`:** variadic arguments require a finite typed specialization

**Implementation in header:** [gb.h:8216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8216) · [LMX description: bundles_extra_gb.lmx:424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-424)

Source: [gb.h:2093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2093) · [LMX description: bundles_extra_gb.lmx:424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-424)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2093 (gb: gb_bprintf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2093) · [LMX description: bundles_extra_gb.lmx:424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-424)


<a id="method-capi_184b8d38dc4d0146"></a>
## `gb_bprintf_va`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `va` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `@char`.

```c
GB_DEF char * gb_bprintf_va ( char const * fmt , va_list va )
```

**Native result:** `char *`.

**Call shape [`gb_bprintf_va`](../text.lm2#L3430):**

```lm2
text\gb\bprintf_va(input_fmt input_va)
```

**Implementation in header:** [gb.h:8252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8252) · [LMX adapter: text.lm2:3423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3423)

Source: [gb.h:2094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2094) · [LMX adapter: text.lm2:3423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3423)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2094 (gb: gb_bprintf_va)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2094) · [LMX adapter: text.lm2:3423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3423)


<a id="method-capi_0a3ec27a5f0de4c9"></a>
## `gb_char_first_occurence`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `c` | `char` | Character whose occurrence is sought in the input string. † |

**LMX result type:** `const: @char`.

```c
GB_DEF char const * gb_char_first_occurence ( char const * str , char c )
```

**Native result:** `char const *`.

**Call shape [`gb_char_first_occurence`](../os.lm2#L2476):**

```lm2
os\gb\char_first_occurence(input_str input_c)
```

**Implementation in header:** [gb.h:6260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6260) · [LMX adapter: os.lm2:2469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2469)

Source: [gb.h:1381](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1381) · [LMX adapter: os.lm2:2469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2469)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1381 (gb: gb_char_first_occurence)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1381) · [LMX adapter: os.lm2:2469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2469)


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

**Call shape [`gb_char_is_alpha`](../os.lm2#L2121):**

```lm2
os\gb\char_is_alpha(input_c)
```

**Implementation in header:** [gb.h:6040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6040) · [LMX adapter: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2116)

Source: [gb.h:1357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1357) · [LMX adapter: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2116)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1357 (gb: gb_char_is_alpha)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1357) · [LMX adapter: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2116)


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

**Call shape [`gb_char_is_alphanumeric`](../os.lm2#L2126):**

```lm2
os\gb\char_is_alphanumeric(input_c)
```

<a id="worked-capi_b9545684c2539ab4"></a>
**LMX example · `gb_char_is_alphanumeric`**

Collect the inputs of `char_is_alphanumeric` in one method description.

```lm2
ReadCharIsAlphanumeric:
    char: c
    return: os\gb\b32
    run:
        return: os\gb\char_is_alphanumeric(c)
```

Calling `run` yields a `b32` value that another method of the same input type can receive.

**Implementation in header:** [gb.h:6047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6047) · [LMX adapter: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2116)

Source: [gb.h:1358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1358) · [LMX adapter: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2116)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1358 (gb: gb_char_is_alphanumeric)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1358) · [LMX adapter: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2116)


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

**Call shape [`gb_char_is_digit`](../os.lm2#L2131):**

```lm2
os\gb\char_is_digit(input_c)
```

**Implementation in header:** [gb.h:6026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6026) · [LMX adapter: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2116)

Source: [gb.h:1355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1355) · [LMX adapter: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2116)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1355 (gb: gb_char_is_digit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1355) · [LMX adapter: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2116)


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

**Call shape [`gb_char_is_hex_digit`](../os.lm2#L2136):**

```lm2
os\gb\char_is_hex_digit(input_c)
```

**Implementation in header:** [gb.h:6032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6032) · [LMX adapter: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2116)

Source: [gb.h:1356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1356) · [LMX adapter: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2116)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1356 (gb: gb_char_is_hex_digit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1356) · [LMX adapter: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2116)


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

**Call shape [`gb_char_is_space`](../os.lm2#L2141):**

```lm2
os\gb\char_is_space(input_c)
```

**Implementation in header:** [gb.h:6015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6015) · [LMX adapter: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2116)

Source: [gb.h:1354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1354) · [LMX adapter: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2116)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1354 (gb: gb_char_is_space)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1354) · [LMX adapter: os.lm2:2116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2116)


<a id="method-capi_fe1614ca8209e761"></a>
## `gb_char_last_occurence`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `c` | `char` | Character whose occurrence is sought in the input string. † |

**LMX result type:** `const: @char`.

```c
GB_DEF char const * gb_char_last_occurence ( char const * str , char c )
```

**Native result:** `char const *`.

**Call shape [`gb_char_last_occurence`](../os.lm2#L2482):**

```lm2
os\gb\char_last_occurence(input_str input_c)
```

**Implementation in header:** [gb.h:6271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6271) · [LMX adapter: os.lm2:2469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2469)

Source: [gb.h:1382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1382) · [LMX adapter: os.lm2:2469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2469)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1382 (gb: gb_char_last_occurence)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1382) · [LMX adapter: os.lm2:2469](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2469)


<a id="method-capi_c74dca6e262e96e0"></a>
## `gb_char_to_lower`

/////////////////////////////////////////////////////////////

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `char` | Character whose classification or converted value is requested. † |

**LMX result type:** `char`.

```c
GB_DEF char gb_char_to_lower ( char c )
```

**Native result:** `char`.

**Call shape [`gb_char_to_lower`](../os.lm2#L2107):**

```lm2
os\gb\char_to_lower(input_c)
```

<details>
<summary>Details from the library documentation</summary>

Char Functions

</details>

**Implementation in header:** [gb.h:6003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6003) · [LMX adapter: os.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2101)

Source: [gb.h:1346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1346) · [LMX adapter: os.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2101) · [gb.h:1352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1352) · [LMX adapter: os.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2101)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1352 (gb: gb_char_to_lower)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1352) · [LMX adapter: os.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2101)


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

**Call shape [`gb_char_to_upper`](../os.lm2#L2112):**

```lm2
os\gb\char_to_upper(input_c)
```

**Implementation in header:** [gb.h:6009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6009) · [LMX adapter: os.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2101)

Source: [gb.h:1353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1353) · [LMX adapter: os.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2101)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1353 (gb: gb_char_to_upper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1353) · [LMX adapter: os.lm2:2101](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2101)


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

**Call shape [`gb_count_set_bits`](../os.lm2#L3124):**

```lm2
os\gb\count_set_bits(input_mask)
```

<a id="worked-capi_4d253ce1e719ffe9"></a>
**LMX example · `gb_count_set_bits`**

Collect the inputs of `count_set_bits` in one method description.

```lm2
ReadCountSetBits:
    os\gb\u64: mask
    return: os\gb\isize
    run:
        return: os\gb\count_set_bits(mask)
```

Calling `run` yields a `isize` value that another method of the same input type can receive.

**Implementation in header:** [gb.h:9020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9020) · [LMX adapter: os.lm2:3119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3119)

Source: [gb.h:2157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2157) · [LMX adapter: os.lm2:3119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3119)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2157 (gb: gb_count_set_bits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2157) · [LMX adapter: os.lm2:3119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3119)


<a id="method-capi_291ed1376352032b"></a>
## `gb_crc32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Input byte sequence used to calculate the checksum or hash. † |
| `len` | `isize` | Number of input bytes included in the checksum or hash. † |

**LMX result type:** `u32`.

```c
GB_EXTERN u32 gb_crc32 ( void const * data , isize len )
```

**Native result:** `u32`.

**Call shape [`gb_crc32`](../hash.lm2#L522):**

```lm2
hash\gb\crc32(input_data input_len)
```

**Implementation in header:** [gb.h:7220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7220) · [LMX adapter: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

Source: [gb.h:1758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1758) · [LMX adapter: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1758 (gb: gb_crc32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1758) · [LMX adapter: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)


<a id="method-capi_b4cb6090b5de4c12"></a>
## `gb_crc64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Input byte sequence used to calculate the checksum or hash. † |
| `len` | `isize` | Number of input bytes included in the checksum or hash. † |

**LMX result type:** `u64`.

```c
GB_EXTERN u64 gb_crc64 ( void const * data , isize len )
```

**Native result:** `u64`.

**Call shape [`gb_crc64`](../hash.lm2#L552):**

```lm2
hash\gb\crc64(input_data input_len)
```

**Implementation in header:** [gb.h:7230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7230) · [LMX adapter: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)

Source: [gb.h:1759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1759) · [LMX adapter: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1759 (gb: gb_crc64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1759) · [LMX adapter: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)


<a id="method-capi_2c2bc6dfc6efea98"></a>
## `gb_default_resize_align`

Use this if you don't need a "fancy" resize allocation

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

**Native result:** `void *`.

**Call shape [`gb_default_resize_align`](../os.lm2#L2535):**

```lm2
os\gb\default_resize_align(input_a input_ptr input_old_size input_new_size input_alignment)
```

**Implementation in header:** [gb.h:4057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4057) · [LMX adapter: os.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2523)

Source: [gb.h:1137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1137) · [LMX adapter: os.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2523) · [gb.h:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1138) · [LMX adapter: os.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2523)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1138 (gb: gb_default_resize_align)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1138) · [LMX adapter: os.lm2:2523](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2523)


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

**Call shape [`gb_digit_to_int`](../os.lm2#L2150):**

```lm2
os\gb\digit_to_int(input_c)
```

**Implementation in header:** [gb.h:6051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6051) · [LMX adapter: os.lm2:2145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2145)

Source: [gb.h:1359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1359) · [LMX adapter: os.lm2:2145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2145)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1359 (gb: gb_digit_to_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1359) · [LMX adapter: os.lm2:2145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2145)


<a id="method-capi_d88fd549525bfec7"></a>
## `gb_dll_load`

/////////////////////////////////////////////////////////////

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filepath` | `const: @char` | Filesystem path of the shared library to load. † |

**LMX result type:** `gbDllHandle`.

```c
GB_DEF gbDllHandle gb_dll_load ( char const * filepath )
```

**Native result:** `gbDllHandle`.

**Call shape [`gb_dll_load`](../os.lm2#L2166):**

```lm2
os\gb\dll_load(input_filepath)
```

<details>
<summary>Details from the library documentation</summary>

DLL Handling

</details>

**Implementation in header — source variants:** [gb.h:8657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8657) · [LMX adapter: os.lm2:2160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2160) · [gb.h:8665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8665) · [LMX adapter: os.lm2:2160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2160)

Source: [gb.h:8649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8649) · [LMX adapter: os.lm2:2160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2160) · [gb.h:2107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2107) · [LMX adapter: os.lm2:2160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2160)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2107 (gb: gb_dll_load)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2107) · [LMX adapter: os.lm2:2160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2160)


<a id="method-capi_b34e3a65d224ff34"></a>
## `gb_dll_proc_address`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dll` | `gbDllHandle` | Loaded shared-library handle used for symbol lookup or unloading. † |
| `proc_name` | `const: @char` | Exported symbol name whose function address is requested. † |

**LMX result type:** `gbDllProc`.

```c
GB_DEF gbDllProc gb_dll_proc_address ( gbDllHandle dll , char const * proc_name )
```

**Native result:** `gbDllProc`.

**Call shape [`gb_dll_proc_address`](../os.lm2#L2547):**

```lm2
os\gb\dll_proc_address(input_dll input_proc_name)
```

**Implementation in header — source variants:** [gb.h:8661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8661) · [LMX adapter: os.lm2:2540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2540) · [gb.h:8671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8671) · [LMX adapter: os.lm2:2540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2540)

Source: [gb.h:2109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2109) · [LMX adapter: os.lm2:2540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2540)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2109 (gb: gb_dll_proc_address)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2109) · [LMX adapter: os.lm2:2540](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2540)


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

**Call shape [`gb_dll_unload`](../os.lm2#L2287):**

```lm2
os\gb\dll_unload(input_dll)
```

**Implementation in header — source variants:** [gb.h:8660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8660) · [LMX adapter: os.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2283) · [gb.h:8670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8670) · [LMX adapter: os.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2283)

Source: [gb.h:2108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2108) · [LMX adapter: os.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2283)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2108 (gb: gb_dll_unload)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2108) · [LMX adapter: os.lm2:2283](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2283)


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

**Call shape [`gb_endian_swap16`](../os.lm2#L3055):**

```lm2
os\gb\endian_swap16(input_i)
```

**Implementation in header:** [gb.h:9003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9003) · [LMX adapter: os.lm2:3050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3050)

Source: [gb.h:2153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2153) · [LMX adapter: os.lm2:3050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3050)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2153 (gb: gb_endian_swap16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2153) · [LMX adapter: os.lm2:3050](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3050)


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

**Call shape [`gb_endian_swap32`](../os.lm2#L3085):**

```lm2
os\gb\endian_swap32(input_i)
```

**Implementation in header:** [gb.h:9007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9007) · [LMX adapter: os.lm2:3080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3080)

Source: [gb.h:2154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2154) · [LMX adapter: os.lm2:3080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3080)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2154 (gb: gb_endian_swap32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2154) · [LMX adapter: os.lm2:3080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3080)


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

**Call shape [`gb_endian_swap64`](../os.lm2#L3115):**

```lm2
os\gb\endian_swap64(input_i)
```

**Implementation in header:** [gb.h:9012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9012) · [LMX adapter: os.lm2:3110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3110)

Source: [gb.h:2155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2155) · [LMX adapter: os.lm2:3110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3110)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2155 (gb: gb_endian_swap64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2155) · [LMX adapter: os.lm2:3110](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3110)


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

**Call shape [`gb_exit`](../os.lm2#L3076):**

```lm2
os\gb\exit(input_code)
```

<a id="worked-capi_67bdb86ff98eddd6"></a>
**LMX example · `gb_exit`**

Count calls to `exit` while processing the next item.

```lm2
if: hasItem
    os\gb\exit(code)
    calls += 1
```

Initialise `calls` to zero before processing. An empty queue leaves the count unchanged.

**Implementation in header — source variants:** [gb.h:8971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8971) · [LMX adapter: os.lm2:3072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3072) · [gb.h:8973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8973) · [LMX adapter: os.lm2:3072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3072)

Source: [gb.h:2148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2148) · [LMX adapter: os.lm2:3072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3072)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2148 (gb: gb_exit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2148) · [LMX adapter: os.lm2:3072](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3072)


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

**Call shape [`gb_file_close`](../fs.lm2#L2488):**

```lm2
fs\gb\file_close(input_file)
```

**Implementation in header:** [gb.h:7714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7714) · [LMX adapter: fs.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2483)

Source: [gb.h:2034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2034) · [LMX adapter: fs.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2483)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2034 (gb: gb_file_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2034) · [LMX adapter: fs.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2483)


<a id="method-capi_1559058ac8a22cb6"></a>
## `gb_file_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `existing_filename` | `const: @char` | Path of the existing source file. † |
| `new_filename` | `const: @char` | Destination path for the copied or moved file. † |
| `fail_if_exists` | `b32` | Nonzero rejects copying when the destination already exists. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_file_copy ( char const * existing_filename , char const * new_filename , b32 fail_if_exists )
```

**Native result:** `b32`.

**Call shape [`gb_file_copy`](../fs.lm2#L2268):**

```lm2
fs\gb\file_copy(input_existing_filename input_new_filename input_fail_if_exists)
```

**Implementation in header — source variants:** [gb.h:7931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7931) · [LMX adapter: fs.lm2:2260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2260) · [gb.h:7998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7998) · [LMX adapter: fs.lm2:2260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2260)

Source: [gb.h:2059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2059) · [LMX adapter: fs.lm2:2260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2260)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2059 (gb: gb_file_copy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2059) · [LMX adapter: fs.lm2:2260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2260)


<a id="method-capi_03e369028914cfcf"></a>
## `gb_file_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `gbFileError`.

```c
GB_DEF gbFileError gb_file_create ( gbFile * file , char const * filename )
```

**Native result:** `gbFileError`.

**Call shape [`gb_file_create`](../fs.lm2#L2294):**

```lm2
fs\gb\file_create(input_file input_filename)
```

**Implementation in header:** [gb.h:7794](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7794) · [LMX adapter: fs.lm2:2287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2287)

Source: [gb.h:2022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2022) · [LMX adapter: fs.lm2:2287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2287)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2022 (gb: gb_file_create)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2022) · [LMX adapter: fs.lm2:2287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2287)


<a id="method-capi_3a32827dc94ed59b"></a>
## `gb_file_exists`

Should these have different na,es as they do not take in a gbFile * ???

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filepath` | `const: @char` | Filesystem path of the file to inspect or read. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_file_exists ( char const * filepath )
```

**Native result:** `b32`.

**Call shape [`gb_file_exists`](../fs.lm2#L2104):**

```lm2
fs\gb\file_exists(input_filepath)
```

**Implementation in header — source variants:** [gb.h:7853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7853) · [LMX adapter: fs.lm2:2098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2098) · [gb.h:7901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7901) · [LMX adapter: fs.lm2:2098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2098)

Source: [gb.h:2056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2056) · [LMX adapter: fs.lm2:2098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2098) · [gb.h:2057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2057) · [LMX adapter: fs.lm2:2098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2098)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2057 (gb: gb_file_exists)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2057) · [LMX adapter: fs.lm2:2098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2098)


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

**Call shape [`gb_file_free_contents`](../fs.lm2#L2516):**

```lm2
fs\gb\file_free_contents(input_fc)
```

**Implementation in header:** [gb.h:8063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8063) · [LMX adapter: fs.lm2:2512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2512)

Source: [gb.h:2053](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2053) · [LMX adapter: fs.lm2:2512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2512)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2053 (gb: gb_file_free_contents)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2053) · [LMX adapter: fs.lm2:2512](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2512)


<a id="method-capi_a8680cfcf445858e"></a>
## `gb_file_get_standard`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `std` | `gbFileStandardType` | Standard stream selector for input, output or error output. † |

**LMX result type:** `const: @gbFile`.

```c
GB_DEF gbFile * const gb_file_get_standard ( gbFileStandardType std )
```

**Native result:** `gbFile * const`.

**Call shape [`gb_file_get_standard`](../fs.lm2#L2219):**

```lm2
fs\gb\file_get_standard(input_std)
```

<a id="worked-capi_a8680cfcf445858e"></a>
**LMX example · `gb_file_get_standard`**

Collect the inputs of `file_get_standard` in one method description.

```lm2
ReadFileGetStandard:
    fs\gb\gbFileStandardType: std
    return: const: @fs\gb\gbFile
    run:
        return: fs\gb\file_get_standard(std)
```

Calling `run` yields a `gbFile_ptr_const` value that another method of the same input type can receive.

**Implementation in header — source variants:** [gb.h:7823](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7823) · [LMX adapter: fs.lm2:2214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2214) · [gb.h:7873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7873) · [LMX adapter: fs.lm2:2214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2214)

Source: [gb.h:2020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2020) · [LMX adapter: fs.lm2:2214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2214)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2020 (gb: gb_file_get_standard)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2020) · [LMX adapter: fs.lm2:2214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2214)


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

**Call shape [`gb_file_has_changed`](../fs.lm2#L2470):**

```lm2
fs\gb\file_has_changed(input_file)
```

**Implementation in header:** [gb.h:7806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7806) · [LMX adapter: fs.lm2:2465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2465)

Source: [gb.h:2040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2040) · [LMX adapter: fs.lm2:2465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2465)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2040 (gb: gb_file_has_changed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2040) · [LMX adapter: fs.lm2:2465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2465)


<a id="method-capi_b14ce91ae27718ea"></a>
## `gb_file_last_write_time`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filepath` | `const: @char` | Filesystem path of the file to inspect or read. † |

**LMX result type:** `gbFileTime`.

```c
GB_DEF gbFileTime gb_file_last_write_time ( char const * filepath )
```

**Native result:** `gbFileTime`.

**Call shape [`gb_file_last_write_time`](../fs.lm2#L2113):**

```lm2
fs\gb\file_last_write_time(input_filepath)
```

**Implementation in header — source variants:** [gb.h:7909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7909) · [LMX adapter: fs.lm2:2108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2108) · [gb.h:7986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7986) · [LMX adapter: fs.lm2:2108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2108)

Source: [gb.h:2058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2058) · [LMX adapter: fs.lm2:2108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2108)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2058 (gb: gb_file_last_write_time)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2058) · [LMX adapter: fs.lm2:2108](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2108)


<a id="method-capi_474004d76d4a09e4"></a>
## `gb_file_move`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `existing_filename` | `const: @char` | Path of the existing source file. † |
| `new_filename` | `const: @char` | Destination path for the copied or moved file. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_file_move ( char const * existing_filename , char const * new_filename )
```

**Native result:** `b32`.

**Call shape [`gb_file_move`](../fs.lm2#L2085):**

```lm2
fs\gb\file_move(input_existing_filename input_new_filename)
```

**Implementation in header — source variants:** [gb.h:7950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7950) · [LMX adapter: fs.lm2:2079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2079) · [gb.h:8018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8018) · [LMX adapter: fs.lm2:2079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2079)

Source: [gb.h:2060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2060) · [LMX adapter: fs.lm2:2079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2079)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2060 (gb: gb_file_move)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2060) · [LMX adapter: fs.lm2:2079](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2079)


<a id="method-capi_ec3d9848c7b259b0"></a>
## `gb_file_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |

**LMX result type:** `const: @char`.

```c
GB_DEF char const * gb_file_name ( gbFile * file )
```

**Native result:** `char const *`.

**Call shape [`gb_file_name`](../fs.lm2#L2479):**

```lm2
fs\gb\file_name(input_file)
```

**Implementation in header:** [gb.h:7804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7804) · [LMX adapter: fs.lm2:2474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2474)

Source: [gb.h:2038](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2038) · [LMX adapter: fs.lm2:2474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2474)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2038 (gb: gb_file_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2038) · [LMX adapter: fs.lm2:2474](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2474)


<a id="method-capi_c4b9bf1c4e91af21"></a>
## `gb_file_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |
| `fd` | `gbFileDescriptor` | Native file descriptor wrapped by the gb file object. † |
| `ops` | `gbFileOperations` | File-operation callbacks implementing reading, writing, seeking and closing. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `gbFileError`.

```c
GB_DEF gbFileError gb_file_new ( gbFile * file , gbFileDescriptor fd , gbFileOperations ops , char const * filename )
```

**Native result:** `gbFileError`.

**Call shape [`gb_file_new`](../fs.lm2#L2364):**

```lm2
fs\gb\file_new(input_file input_fd input_ops input_filename)
```

**Implementation in header:** [gb.h:7684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7684) · [LMX adapter: fs.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2353)

Source: [gb.h:2025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2025) · [LMX adapter: fs.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2353)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2025 (gb: gb_file_new)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2025) · [LMX adapter: fs.lm2:2353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2353)


<a id="method-capi_02cce8b6e229675f"></a>
## `gb_file_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `gbFileError`.

```c
GB_DEF gbFileError gb_file_open ( gbFile * file , char const * filename )
```

**Native result:** `gbFileError`.

**Call shape [`gb_file_open`](../fs.lm2#L2300):**

```lm2
fs\gb\file_open(input_file input_filename)
```

**Implementation in header:** [gb.h:7799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7799) · [LMX adapter: fs.lm2:2287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2287)

Source: [gb.h:2023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2023) · [LMX adapter: fs.lm2:2287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2287)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2023 (gb: gb_file_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2023) · [LMX adapter: fs.lm2:2287](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2287)


<a id="method-capi_b59661983b80b74f"></a>
## `gb_file_open_mode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |
| `mode` | `gbFileMode` | File-opening mode specifying read, write and append access. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `gbFileError`.

```c
GB_DEF gbFileError gb_file_open_mode ( gbFile * file , gbFileMode mode , char const * filename )
```

**Native result:** `gbFileError`.

**Call shape [`gb_file_open_mode`](../fs.lm2#L2378):**

```lm2
fs\gb\file_open_mode(input_file input_mode input_filename)
```

**Implementation in header:** [gb.h:7701](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7701) · [LMX adapter: fs.lm2:2369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2369)

Source: [gb.h:2024](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2024) · [LMX adapter: fs.lm2:2369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2369)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2024 (gb: gb_file_open_mode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2024) · [LMX adapter: fs.lm2:2369](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2369)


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

**Call shape [`gb_file_read`](../fs.lm2#L2426):**

```lm2
fs\gb\file_read(input_file input_buffer input_size)
```

**Implementation in header:** [gb.h:7790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7790) · [LMX adapter: fs.lm2:2417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2417)

Source: [gb.h:2035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2035) · [LMX adapter: fs.lm2:2417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2417)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2035 (gb: gb_file_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2035) · [LMX adapter: fs.lm2:2417](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2417)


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

**Call shape [`gb_file_read_at`](../fs.lm2#L2442):**

```lm2
fs\gb\file_read_at(input_file input_buffer input_size input_offset)
```

**Implementation in header:** [gb.h:7754](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7754) · [LMX adapter: fs.lm2:2431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2431)

Source: [gb.h:2028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2028) · [LMX adapter: fs.lm2:2431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2431)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2028 (gb: gb_file_read_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2028) · [LMX adapter: fs.lm2:2431](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2431)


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

**Call shape [`gb_file_read_at_check`](../fs.lm2#L2460):**

```lm2
fs\gb\file_read_at_check(input_file input_buffer input_size input_offset input_bytes_read)
```

**Implementation in header:** [gb.h:7743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7743) · [LMX adapter: fs.lm2:2447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2447)

Source: [gb.h:2026](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2026) · [LMX adapter: fs.lm2:2447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2447)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2026 (gb: gb_file_read_at_check)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2026) · [LMX adapter: fs.lm2:2447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2447)


<a id="method-capi_116d1014a0058092"></a>
## `gb_file_read_contents`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `zero_terminate` | `b32` | Nonzero appends a zero byte to the loaded file buffer for string use. † |
| `filepath` | `const: @char` | Filesystem path of the file to inspect or read. † |

**LMX result type:** `gbFileContents`.

```c
GB_DEF gbFileContents gb_file_read_contents ( gbAllocator a , b32 zero_terminate , char const * filepath )
```

**Native result:** `gbFileContents`.

**Call shape [`gb_file_read_contents`](../fs.lm2#L2282):**

```lm2
fs\gb\file_read_contents(input_a input_zero_terminate input_filepath)
```

**Implementation in header:** [gb.h:8040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8040) · [LMX adapter: fs.lm2:2273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2273)

Source: [gb.h:2052](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2052) · [LMX adapter: fs.lm2:2273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2273)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2052 (gb: gb_file_read_contents)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2052) · [LMX adapter: fs.lm2:2273](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2273)


<a id="method-capi_a60b72607ee02635"></a>
## `gb_file_remove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_file_remove ( char const * filename )
```

**Native result:** `b32`.

**Call shape [`gb_file_remove`](../fs.lm2#L2094):**

```lm2
fs\gb\file_remove(input_filename)
```

**Implementation in header — source variants:** [gb.h:7969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7969) · [LMX adapter: fs.lm2:2089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2089) · [gb.h:8025](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8025) · [LMX adapter: fs.lm2:2089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2089)

Source: [gb.h:2061](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2061) · [LMX adapter: fs.lm2:2089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2089)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2061 (gb: gb_file_remove)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2061) · [LMX adapter: fs.lm2:2089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2089)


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

**Call shape [`gb_file_seek`](../fs.lm2#L2401):**

```lm2
fs\gb\file_seek(input_file input_offset)
```

**Implementation in header:** [gb.h:7762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7762) · [LMX adapter: fs.lm2:2394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2394)

Source: [gb.h:2030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2030) · [LMX adapter: fs.lm2:2394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2394)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2030 (gb: gb_file_seek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2030) · [LMX adapter: fs.lm2:2394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2394)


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

**Call shape [`gb_file_seek_to_end`](../fs.lm2#L2497):**

```lm2
fs\gb\file_seek_to_end(input_file)
```

**Implementation in header:** [gb.h:7769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7769) · [LMX adapter: fs.lm2:2492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2492)

Source: [gb.h:2031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2031) · [LMX adapter: fs.lm2:2492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2492)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2031 (gb: gb_file_seek_to_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2031) · [LMX adapter: fs.lm2:2492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2492)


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

**Call shape [`gb_file_size`](../fs.lm2#L2502):**

```lm2
fs\gb\file_size(input_file)
```

**Implementation in header — source variants:** [gb.h:7835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7835) · [LMX adapter: fs.lm2:2492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2492) · [gb.h:7885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7885) · [LMX adapter: fs.lm2:2492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2492)

Source: [gb.h:2037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2037) · [LMX adapter: fs.lm2:2492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2492)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2037 (gb: gb_file_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2037) · [LMX adapter: fs.lm2:2492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2492)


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

**Call shape [`gb_file_skip`](../fs.lm2#L2390):**

```lm2
fs\gb\file_skip(input_file input_bytes)
```

**Implementation in header:** [gb.h:7777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7777) · [LMX adapter: fs.lm2:2383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2383)

Source: [gb.h:2032](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2032) · [LMX adapter: fs.lm2:2383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2383)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2032 (gb: gb_file_skip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2032) · [LMX adapter: fs.lm2:2383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2383)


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

**Call shape [`gb_file_tell`](../fs.lm2#L2507):**

```lm2
fs\gb\file_tell(input_file)
```

**Implementation in header:** [gb.h:7784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7784) · [LMX adapter: fs.lm2:2492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2492)

Source: [gb.h:2033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2033) · [LMX adapter: fs.lm2:2492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2492)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2033 (gb: gb_file_tell)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2033) · [LMX adapter: fs.lm2:2492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2492)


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

**Call shape [`gb_file_truncate`](../fs.lm2#L2412):**

```lm2
fs\gb\file_truncate(input_file input_size)
```

**Implementation in header — source variants:** [gb.h:7841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7841) · [LMX adapter: fs.lm2:2405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2405) · [gb.h:7894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7894) · [LMX adapter: fs.lm2:2405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2405)

Source: [gb.h:2039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2039) · [LMX adapter: fs.lm2:2405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2405)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2039 (gb: gb_file_truncate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2039) · [LMX adapter: fs.lm2:2405](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2405)


<a id="method-capi_e49789aceb5d7098"></a>
## `gb_file_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |
| `buffer` | `const: @` | Input bytes to write to the file. † |
| `size` | `isize` | Requested byte count for the file transfer. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_file_write ( gbFile * file , void const * buffer , isize size )
```

**Native result:** `b32`.

**Call shape [`gb_file_write`](../fs.lm2#L2314):**

```lm2
fs\gb\file_write(input_file input_buffer input_size)
```

**Implementation in header:** [gb.h:7791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7791) · [LMX adapter: fs.lm2:2305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2305)

Source: [gb.h:2036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2036) · [LMX adapter: fs.lm2:2305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2305)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2036 (gb: gb_file_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2036) · [LMX adapter: fs.lm2:2305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2305)


<a id="method-capi_96319c4b6766be36"></a>
## `gb_file_write_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |
| `buffer` | `const: @` | Input bytes to write to the file. † |
| `size` | `isize` | Requested byte count for the file transfer. † |
| `offset` | `i64` | Byte position in the file at which the operation starts. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_file_write_at ( gbFile * file , void const * buffer , isize size , i64 offset )
```

**Native result:** `b32`.

**Call shape [`gb_file_write_at`](../fs.lm2#L2330):**

```lm2
fs\gb\file_write_at(input_file input_buffer input_size input_offset)
```

**Implementation in header:** [gb.h:7758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7758) · [LMX adapter: fs.lm2:2319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2319)

Source: [gb.h:2029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2029) · [LMX adapter: fs.lm2:2319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2319)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2029 (gb: gb_file_write_at)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2029) · [LMX adapter: fs.lm2:2319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2319)


<a id="method-capi_24ae88842ef7d9bb"></a>
## `gb_file_write_at_check`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@gbFile` | File object used for file-system I/O. † |
| `buffer` | `const: @` | Input bytes to write to the file. † |
| `size` | `isize` | Requested byte count for the file transfer. † |
| `offset` | `i64` | Byte position in the file at which the operation starts. † |
| `bytes_written` | `@isize` | Receives the number of bytes actually written. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_file_write_at_check ( gbFile * file , void const * buffer , isize size , i64 offset , isize * bytes_written )
```

**Native result:** `b32`.

**Call shape [`gb_file_write_at_check`](../fs.lm2#L2348):**

```lm2
fs\gb\file_write_at_check(input_file input_buffer input_size input_offset input_bytes_written)
```

**Implementation in header:** [gb.h:7748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7748) · [LMX adapter: fs.lm2:2335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2335)

Source: [gb.h:2027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2027) · [LMX adapter: fs.lm2:2335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2335)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2027 (gb: gb_file_write_at_check)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2027) · [LMX adapter: fs.lm2:2335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2335)


<a id="method-capi_cd6818a6f3f6d087"></a>
## `gb_fnv32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Input byte sequence used to calculate the checksum or hash. † |
| `len` | `isize` | Number of input bytes included in the checksum or hash. † |

**LMX result type:** `u32`.

```c
GB_EXTERN u32 gb_fnv32 ( void const * data , isize len )
```

**Native result:** `u32`.

**Call shape [`gb_fnv32`](../hash.lm2#L528):**

```lm2
hash\gb\fnv32(input_data input_len)
```

**Implementation in header:** [gb.h:7240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7240) · [LMX adapter: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

Source: [gb.h:1761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1761) · [LMX adapter: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1761 (gb: gb_fnv32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1761) · [LMX adapter: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)


<a id="method-capi_93e8ba0de736fdd8"></a>
## `gb_fnv32a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Input byte sequence used to calculate the checksum or hash. † |
| `len` | `isize` | Number of input bytes included in the checksum or hash. † |

**LMX result type:** `u32`.

```c
GB_EXTERN u32 gb_fnv32a ( void const * data , isize len )
```

**Native result:** `u32`.

**Call shape [`gb_fnv32a`](../hash.lm2#L534):**

```lm2
hash\gb\fnv32a(input_data input_len)
```

**Implementation in header:** [gb.h:7264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7264) · [LMX adapter: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

Source: [gb.h:1763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1763) · [LMX adapter: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1763 (gb: gb_fnv32a)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1763) · [LMX adapter: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)


<a id="method-capi_fe81db9404371a7f"></a>
## `gb_fnv64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Input byte sequence used to calculate the checksum or hash. † |
| `len` | `isize` | Number of input bytes included in the checksum or hash. † |

**LMX result type:** `u64`.

```c
GB_EXTERN u64 gb_fnv64 ( void const * data , isize len )
```

**Native result:** `u64`.

**Call shape [`gb_fnv64`](../hash.lm2#L558):**

```lm2
hash\gb\fnv64(input_data input_len)
```

**Implementation in header:** [gb.h:7252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7252) · [LMX adapter: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)

Source: [gb.h:1762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1762) · [LMX adapter: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1762 (gb: gb_fnv64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1762) · [LMX adapter: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)


<a id="method-capi_d219db477de9dadc"></a>
## `gb_fnv64a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Input byte sequence used to calculate the checksum or hash. † |
| `len` | `isize` | Number of input bytes included in the checksum or hash. † |

**LMX result type:** `u64`.

```c
GB_EXTERN u64 gb_fnv64a ( void const * data , isize len )
```

**Native result:** `u64`.

**Call shape [`gb_fnv64a`](../hash.lm2#L564):**

```lm2
hash\gb\fnv64a(input_data input_len)
```

**Implementation in header:** [gb.h:7276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7276) · [LMX adapter: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)

Source: [gb.h:1764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1764) · [LMX adapter: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1764 (gb: gb_fnv64a)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1764) · [LMX adapter: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)


<a id="method-capi_7948c4b2f5180726"></a>
## `gb_fprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@gbFile` | File object used for file-system I/O. † |
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `isize`.

```c
GB_DEF isize gb_fprintf ( gbFile * f , char const * fmt , ... ) GB_PRINTF_ARGS ( 2 )
```

**Native result:** `isize`.

**Call form `gb_fprintf`:** variadic arguments require a finite typed specialization

**Implementation in header:** [gb.h:8207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8207) · [LMX description: bundles_extra_gb.lmx:492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-492)

Source: [gb.h:2090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2090) · [LMX description: bundles_extra_gb.lmx:492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-492)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2090 (gb: gb_fprintf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2090) · [LMX description: bundles_extra_gb.lmx:492](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-492)


<a id="method-capi_a8e819d5b3dbe4a5"></a>
## `gb_fprintf_va`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@gbFile` | File object used for file-system I/O. † |
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `va` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_fprintf_va ( gbFile * f , char const * fmt , va_list va )
```

**Native result:** `isize`.

**Call shape [`gb_fprintf_va`](../text.lm2#L3665):**

```lm2
text\gb\fprintf_va(input_f input_fmt input_va)
```

**Implementation in header:** [gb.h:8244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8244) · [LMX adapter: text.lm2:3656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3656)

Source: [gb.h:2091](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2091) · [LMX adapter: text.lm2:3656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3656)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2091 (gb: gb_fprintf_va)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2091) · [LMX adapter: text.lm2:3656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3656)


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

**Call shape [`gb_free`](../os.lm2#L5066):**

```lm2
os\memory\gb\free(input_a input_ptr)
```

**Implementation in header:** [gb.h:4033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4033) · [LMX adapter: os.lm2:5060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5060)

Source: [gb.h:1119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1119) · [LMX adapter: os.lm2:5060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5060)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1119 (gb: gb_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1119) · [LMX adapter: os.lm2:5060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5060)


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

**Call shape [`gb_free_all`](../os.lm2#L4867):**

```lm2
os\memory\gb\free_all(input_a)
```

**Implementation in header:** [gb.h:4034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4034) · [LMX adapter: os.lm2:4863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4863)

Source: [gb.h:1120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1120) · [LMX adapter: os.lm2:4863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4863)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1120 (gb: gb_free_all)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1120) · [LMX adapter: os.lm2:4863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4863)


<a id="method-capi_aef628cdfdcea739"></a>
## `gb_free_list_allocator`

Allocation Types: alloc, free, free_all, resize

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fl` | `@gbFreeList` | Free-list allocator state containing available blocks and allocation accounting. † |

**LMX result type:** `gbAllocator`.

```c
GB_DEF gbAllocator gb_free_list_allocator ( gbFreeList * fl )
```

**Native result:** `gbAllocator`.

**Call shape [`gb_free_list_allocator`](../os.lm2#L5391):**

```lm2
os\memory\gb\free_list_allocator(input_fl)
```

**Implementation in header:** [gb.h:5571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5571) · [LMX adapter: os.lm2:5385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5385)

Source: [gb.h:1266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1266) · [LMX adapter: os.lm2:5385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5385) · [gb.h:1267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1267) · [LMX adapter: os.lm2:5385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5385)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1267 (gb: gb_free_list_allocator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1267) · [LMX adapter: os.lm2:5385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5385)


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

**Call shape [`gb_free_list_allocator_proc`](../os.lm2#L5150):**

```lm2
os\memory\gb\free_list_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
```

Source: [gb.h:1268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1268) · [LMX adapter: os.lm2:5123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5123)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1268 (gb: gb_free_list_allocator_proc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1268) · [LMX adapter: os.lm2:5123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5123)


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

**Call shape [`gb_free_list_init`](../os.lm2#L5306):**

```lm2
os\memory\gb\free_list_init(input_fl input_start input_size)
```

**Implementation in header:** [gb.h:5553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5553) · [LMX adapter: os.lm2:5298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5298)

Source: [gb.h:1263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1263) · [LMX adapter: os.lm2:5298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5298)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1263 (gb: gb_free_list_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1263) · [LMX adapter: os.lm2:5298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5298)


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

**Call shape [`gb_free_list_init_from_allocator`](../os.lm2#L5293):**

```lm2
os\memory\gb\free_list_init_from_allocator(input_fl input_backing input_size)
```

**Implementation in header:** [gb.h:5564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5564) · [LMX adapter: os.lm2:5285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5285)

Source: [gb.h:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1264) · [LMX adapter: os.lm2:5285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5285)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1264 (gb: gb_free_list_init_from_allocator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1264) · [LMX adapter: os.lm2:5285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5285)


<a id="method-capi_37586b9166e0c1d4"></a>
## `gb_heap_allocator`

Probably use a custom heap allocator system that doesn't depend on malloc/free Base it off TCMalloc or something else? Or something entirely custom?

### Arguments

No arguments.

**LMX result type:** `gbAllocator`.

```c
GB_DEF gbAllocator gb_heap_allocator ( void )
```

**Native result:** `gbAllocator`.

**Call shape [`gb_heap_allocator`](../os.lm2#L5346):**

```lm2
os\memory\gb\heap_allocator()
```

**Implementation in header:** [gb.h:4878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4878) · [LMX adapter: os.lm2:5339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5339)

Source: [gb.h:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1142) · [LMX adapter: os.lm2:5339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5339) · [gb.h:1144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1144) · [LMX adapter: os.lm2:5339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5339)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1144 (gb: gb_heap_allocator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1144) · [LMX adapter: os.lm2:5339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5339)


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

**Call shape [`gb_heap_allocator_proc`](../os.lm2#L5161):**

```lm2
os\memory\gb\heap_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
```

Source: [gb.h:1145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1145) · [LMX adapter: os.lm2:5123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5123)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1145 (gb: gb_heap_allocator_proc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1145) · [LMX adapter: os.lm2:5123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5123)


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

**Call shape [`gb_hex_digit_to_int`](../os.lm2#L2155):**

```lm2
os\gb\hex_digit_to_int(input_c)
```

**Implementation in header:** [gb.h:6055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6055) · [LMX adapter: os.lm2:2145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2145)

Source: [gb.h:1360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1360) · [LMX adapter: os.lm2:2145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2145)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1360 (gb: gb_hex_digit_to_int)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1360) · [LMX adapter: os.lm2:2145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2145)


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

**Call shape [`gb_i64_to_str`](../os.lm2#L2573):**

```lm2
os\gb\i64_to_str(input_value input_string input_base)
```

**Implementation in header:** [gb.h:6403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6403) · [LMX adapter: os.lm2:2565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2565)

Source: [gb.h:1392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1392) · [LMX adapter: os.lm2:2565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2565)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1392 (gb: gb_i64_to_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1392) · [LMX adapter: os.lm2:2565](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2565)


<a id="method-capi_f7a5b65cecd0b080"></a>
## `gb_ini_error_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `const: gbIniError` | INI parser error value whose explanatory text is requested. † |

**LMX result type:** `const: @char`.

```c
char const * gb_ini_error_string ( gbIniError const err )
```

**Native result:** `char const *`.

**Call shape [`gb_ini_error_string`](../document.lm2#L23159):**

```lm2
document\config\gb\ini_error_string(input_err)
```

**Implementation in header:** [gb_ini.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-245) · [LMX adapter: document.lm2:23154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23154)

Source: [gb_ini.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-245) · [LMX adapter: document.lm2:23154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23154)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb_ini.h:245 (gb: gb_ini_error_string)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-245) · [LMX adapter: document.lm2:23154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23154)


<a id="method-capi_1c8fd6913e4e8f25"></a>
## `gb_ini_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `handler_func` | `@gbIniHandler` | Callback receiving each parsed INI section, key and value. † |
| `data` | `@` | Application context passed to the INI entry callback. † |

**LMX result type:** `gbIniError`.

```c
gbIniError gb_ini_parse ( char const * filename , gbIniHandler * handler_func , void * data )
```

**Native result:** `gbIniError`.

**Call shape [`gb_ini_parse`](../document.lm2#L23185):**

```lm2
document\config\gb\ini_parse(input_filename input_handler_func input_data)
```

**Implementation in header:** [gb_ini.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-333) · [LMX adapter: document.lm2:23176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23176)

Source: [gb_ini.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-242) · [LMX adapter: document.lm2:23176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23176)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb_ini.h:242 (gb: gb_ini_parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-242) · [LMX adapter: document.lm2:23176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23176)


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

**Call shape [`gb_ini_parse_file`](../document.lm2#L23199):**

```lm2
document\config\gb\ini_parse_file(input_file input_handler_func input_data)
```

**Implementation in header:** [gb_ini.h:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-347) · [LMX adapter: document.lm2:23190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23190)

Source: [gb_ini.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-243) · [LMX adapter: document.lm2:23190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23190)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb_ini.h:243 (gb: gb_ini_parse_file)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb_ini.h&lang=en#line-243) · [LMX adapter: document.lm2:23190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-23190)


<a id="method-capi_9969bf89bc7a0aef"></a>
## `gb_is_power_of_two`

/////////////////////////////////////////////////////////////

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `isize` | Integer tested for being a positive power of two. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_is_power_of_two ( isize x )
```

**Native result:** `b32`.

**Call shape [`gb_is_power_of_two`](../os.lm2#L2464):**

```lm2
os\gb\is_power_of_two(input_x)
```

<details>
<summary>Details from the library documentation</summary>

Memory

</details>

**Implementation in header:** [gb.h:3632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3632) · [LMX adapter: os.lm2:2458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2458)

Source: [gb.h:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-792) · [LMX adapter: os.lm2:2458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2458) · [gb.h:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-799) · [LMX adapter: os.lm2:2458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2458)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:799 (gb: gb_is_power_of_two)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-799) · [LMX adapter: os.lm2:2458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2458)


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

**Call shape [`gb_key_state_update`](../os.lm2#L2699):**

```lm2
os\gb\key_state_update(input_s input_is_down)
```

**Implementation in header:** [gb.h:9042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9042) · [LMX adapter: os.lm2:2693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2693)

Source: [gb.h:2314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2314) · [LMX adapter: os.lm2:2693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2693)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2314 (gb: gb_key_state_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2314) · [LMX adapter: os.lm2:2693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2693)


<a id="method-capi_acc12f29d47aa774"></a>
## `gb_lfence`

### Arguments

No arguments.

```c
GB_DEF void gb_lfence ( void )
```

**Native result:** `void`.

**Call shape [`gb_lfence`](../os.lm2#L2916):**

```lm2
os\gb\lfence()
```

**Implementation in header:** [gb.h:4575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4575) · [LMX adapter: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2912)

Source: [gb.h:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-917) · [LMX adapter: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2912)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:917 (gb: gb_lfence)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-917) · [LMX adapter: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2912)


<a id="method-capi_4a1aef0335fe53ea"></a>
## `gb_memchr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Memory range searched for the requested byte. † |
| `byte_value` | `u8` | Byte value sought in the memory range. † |
| `size` | `isize` | Number of bytes in the memory operation. † |

**LMX result type:** `const: @`.

```c
GB_DEF void const * gb_memchr ( void const * data , u8 byte_value , isize size )
```

**Native result:** `void const *`.

**Call shape [`gb_memchr`](../os.lm2#L4966):**

```lm2
os\memory\gb\memchr(input_data input_byte_value input_size)
```

**Implementation in header:** [gb.h:3994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3994) · [LMX adapter: os.lm2:4957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4957)

Source: [gb.h:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-821) · [LMX adapter: os.lm2:4957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4957)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:821 (gb: gb_memchr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-821) · [LMX adapter: os.lm2:4957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4957)


<a id="method-capi_513c04371e168498"></a>
## `gb_memcompare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `const: @` | One of the two memory ranges compared byte by byte. † |
| `s2` | `const: @` | One of the two memory ranges compared byte by byte. † |
| `size` | `isize` | Number of bytes in the memory operation. † |

**LMX result type:** `i32`.

```c
GB_DEF i32 gb_memcompare ( void const * s1 , void const * s2 , isize size )
```

**Native result:** `i32`.

**Call shape [`gb_memcompare`](../os.lm2#L4952):**

```lm2
os\memory\gb\memcompare(input_s1 input_s2 input_size)
```

**Implementation in header:** [gb.h:3938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3938) · [LMX adapter: os.lm2:4944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4944)

Source: [gb.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-819) · [LMX adapter: os.lm2:4944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4944)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:819 (gb: gb_memcompare)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-819) · [LMX adapter: os.lm2:4944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4944)


<a id="method-capi_7b4269e649637d2f"></a>
## `gb_memcopy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@` | Destination storage for the operation result. † |
| `source` | `const: @` | Source data used by the operation. † |
| `size` | `isize` | Number of bytes in the memory operation. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_memcopy ( void * dest , void const * source , isize size )
```

**Native result:** `void *`.

**Call shape [`gb_memcopy`](../os.lm2#L5111):**

```lm2
os\memory\gb\memcopy(input_dest input_source input_size)
```

**Implementation in header:** [gb.h:3662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3662) · [LMX adapter: os.lm2:5102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5102)

Source: [gb.h:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-816) · [LMX adapter: os.lm2:5102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5102)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:816 (gb: gb_memcopy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-816) · [LMX adapter: os.lm2:5102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5102)


<a id="method-capi_0be80850377bfa5d"></a>
## `gb_memmove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@` | Destination storage for the operation result. † |
| `source` | `const: @` | Source data used by the operation. † |
| `size` | `isize` | Number of bytes in the memory operation. † |

**LMX result type:** `@`.

```c
GB_DEF void * gb_memmove ( void * dest , void const * source , isize size )
```

**Native result:** `void *`.

**Call shape [`gb_memmove`](../os.lm2#L5118):**

```lm2
os\memory\gb\memmove(input_dest input_source input_size)
```

**Implementation in header:** [gb.h:3822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3822) · [LMX adapter: os.lm2:5102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5102)

Source: [gb.h:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-817) · [LMX adapter: os.lm2:5102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5102)

**Further reading:** [DevDocs: memmove (related C operation)](https://devdocs.io/c/string/byte/memmove) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:817 (gb: gb_memmove)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-817) · [LMX adapter: os.lm2:5102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5102)


<a id="method-capi_420b6e009dcbd52d"></a>
## `gb_memrchr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Memory range searched for the requested byte. † |
| `byte_value` | `u8` | Byte value sought in the memory range. † |
| `size` | `isize` | Number of bytes in the memory operation. † |

**LMX result type:** `const: @`.

```c
GB_DEF void const * gb_memrchr ( void const * data , u8 byte_value , isize size )
```

**Native result:** `void const *`.

**Call shape [`gb_memrchr`](../os.lm2#L4973):**

```lm2
os\memory\gb\memrchr(input_data input_byte_value input_size)
```

**Implementation in header:** [gb.h:4020](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4020) · [LMX adapter: os.lm2:4957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4957)

Source: [gb.h:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-822) · [LMX adapter: os.lm2:4957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4957)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:822 (gb: gb_memrchr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-822) · [LMX adapter: os.lm2:4957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4957)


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

**Call shape [`gb_memset`](../os.lm2#L5211):**

```lm2
os\memory\gb\memset(input_data input_byte_value input_size)
```

**Implementation in header:** [gb.h:3869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3869) · [LMX adapter: os.lm2:5202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5202)

Source: [gb.h:818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-818) · [LMX adapter: os.lm2:5202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5202)

**Further reading:** [DevDocs: memset (related C operation)](https://devdocs.io/c/string/byte/memset) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:818 (gb: gb_memset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-818) · [LMX adapter: os.lm2:5202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5202)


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

**Call shape [`gb_memswap`](../os.lm2#L5197):**

```lm2
os\memory\gb\memswap(input_i input_j input_size)
```

**Implementation in header:** [gb.h:3956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3956) · [LMX adapter: os.lm2:5190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5190)

Source: [gb.h:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-820) · [LMX adapter: os.lm2:5190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5190)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:820 (gb: gb_memswap)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-820) · [LMX adapter: os.lm2:5190](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5190)


<a id="method-capi_5efe38b7599bceb1"></a>
## `gb_mfence`

### Arguments

No arguments.

```c
GB_DEF void gb_mfence ( void )
```

**Native result:** `void`.

**Call shape [`gb_mfence`](../os.lm2#L2921):**

```lm2
os\gb\mfence()
```

**Implementation in header:** [gb.h:4551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4551) · [LMX adapter: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2912)

Source: [gb.h:915](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-915) · [LMX adapter: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2912)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:915 (gb: gb_mfence)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-915) · [LMX adapter: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2912)


<a id="method-capi_ea445baed02fcc86"></a>
## `gb_murmur32`

Default seed of 0x9747b28c NOTE(bill): I prefer using murmur64 for most hashes

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Input byte sequence used to calculate the checksum or hash. † |
| `len` | `isize` | Number of input bytes included in the checksum or hash. † |

**LMX result type:** `u32`.

```c
GB_EXTERN u32 gb_murmur32 ( void const * data , isize len )
```

**Native result:** `u32`.

**Call shape [`gb_murmur32`](../hash.lm2#L541):**

```lm2
hash\gb\murmur32(input_data input_len)
```

**Implementation in header:** [gb.h:7288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7288) · [LMX adapter: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

Source: [gb.h:1766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1766) · [LMX adapter: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508) · [gb.h:1768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1768) · [LMX adapter: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1768 (gb: gb_murmur32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1768) · [LMX adapter: hash.lm2:508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-508)


<a id="method-capi_ffec062d3029a113"></a>
## `gb_murmur32_seed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Input byte sequence used to calculate the checksum or hash. † |
| `len` | `isize` | Number of input bytes included in the checksum or hash. † |
| `seed` | `u32` | Seed mixed into the hash calculation. † |

**LMX result type:** `u32`.

```c
GB_EXTERN u32 gb_murmur32_seed ( void const * data , isize len , u32 seed )
```

**Native result:** `u32`.

**Call shape [`gb_murmur32_seed`](../hash.lm2#L584):**

```lm2
hash\gb\murmur32_seed(input_data input_len input_seed)
```

**Implementation in header:** [gb.h:7291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7291) · [LMX adapter: hash.lm2:575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-575)

Source: [gb.h:1771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1771) · [LMX adapter: hash.lm2:575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-575)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1771 (gb: gb_murmur32_seed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1771) · [LMX adapter: hash.lm2:575](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-575)


<a id="method-capi_64d25dae16efa046"></a>
## `gb_murmur64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Input byte sequence used to calculate the checksum or hash. † |
| `len` | `isize` | Number of input bytes included in the checksum or hash. † |

**LMX result type:** `u64`.

```c
GB_EXTERN u64 gb_murmur64 ( void const * data , isize len )
```

**Native result:** `u64`.

**Call shape [`gb_murmur64`](../hash.lm2#L570):**

```lm2
hash\gb\murmur64(input_data input_len)
```

**Implementation in header:** [gb.h:7289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7289) · [LMX adapter: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)

Source: [gb.h:1769](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1769) · [LMX adapter: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1769 (gb: gb_murmur64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1769) · [LMX adapter: hash.lm2:545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-545)


<a id="method-capi_02a24b418363c8e0"></a>
## `gb_murmur64_seed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Input byte sequence used to calculate the checksum or hash. † |
| `len` | `isize` | Number of input bytes included in the checksum or hash. † |
| `seed` | `u64` | Seed mixed into the hash calculation. † |

**LMX result type:** `u64`.

```c
GB_EXTERN u64 gb_murmur64_seed ( void const * data , isize len , u64 seed )
```

**Native result:** `u64`.

**Call shape [`gb_murmur64_seed`](../hash.lm2#L598):**

```lm2
hash\gb\murmur64_seed(input_data input_len input_seed)
```

**Implementation in header:** [gb.h:7338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7338) · [LMX adapter: hash.lm2:589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-589)

Source: [gb.h:1772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1772) · [LMX adapter: hash.lm2:589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-589)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1772 (gb: gb_murmur64_seed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1772) · [LMX adapter: hash.lm2:589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-589)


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

**Call shape [`gb_mutex_destroy`](../os.lm2#L12093):**

```lm2
os\thread\gb\mutex_destroy(input_m)
```

**Implementation in header:** [gb.h:4622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4622) · [LMX adapter: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12089)

Source: [gb.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-948) · [LMX adapter: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12089)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:948 (gb: gb_mutex_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-948) · [LMX adapter: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12089)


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

**Call shape [`gb_mutex_init`](../os.lm2#L12098):**

```lm2
os\thread\gb\mutex_init(input_m)
```

**Implementation in header:** [gb.h:4612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4612) · [LMX adapter: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12089)

Source: [gb.h:947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-947) · [LMX adapter: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12089)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:947 (gb: gb_mutex_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-947) · [LMX adapter: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12089)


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

**Call shape [`gb_mutex_lock`](../os.lm2#L12103):**

```lm2
os\thread\gb\mutex_lock(input_m)
```

**Implementation in header:** [gb.h:4630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4630) · [LMX adapter: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12089)

Source: [gb.h:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-949) · [LMX adapter: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12089)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:949 (gb: gb_mutex_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-949) · [LMX adapter: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12089)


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

**Call shape [`gb_mutex_try_lock`](../os.lm2#L12085):**

```lm2
os\thread\gb\mutex_try_lock(input_m)
```

**Implementation in header:** [gb.h:4638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4638) · [LMX adapter: os.lm2:12080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12080)

Source: [gb.h:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-950) · [LMX adapter: os.lm2:12080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12080)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:950 (gb: gb_mutex_try_lock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-950) · [LMX adapter: os.lm2:12080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12080)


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

**Call shape [`gb_mutex_unlock`](../os.lm2#L12108):**

```lm2
os\thread\gb\mutex_unlock(input_m)
```

**Implementation in header:** [gb.h:4646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4646) · [LMX adapter: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12089)

Source: [gb.h:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-951) · [LMX adapter: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12089)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:951 (gb: gb_mutex_unlock)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-951) · [LMX adapter: os.lm2:12089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12089)


<a id="method-capi_cef96ba1ccdeae90"></a>
## `gb_path_base_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `const: @char`.

```c
GB_DEF char const * gb_path_base_name ( char const * path )
```

**Native result:** `char const *`.

**Call shape [`gb_path_base_name`](../os.lm2#L6613):**

```lm2
os\path\gb\path_base_name(input_path)
```

**Implementation in header:** [gb.h:8100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8100) · [LMX adapter: os.lm2:6608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6608)

Source: [gb.h:2075](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2075) · [LMX adapter: os.lm2:6608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6608)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2075 (gb: gb_path_base_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2075) · [LMX adapter: os.lm2:6608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6608)


<a id="method-capi_59646a54d139ce76"></a>
## `gb_path_extension`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `const: @char`.

```c
GB_DEF char const * gb_path_extension ( char const * path )
```

**Native result:** `char const *`.

**Call shape [`gb_path_extension`](../os.lm2#L6618):**

```lm2
os\path\gb\path_extension(input_path)
```

**Implementation in header:** [gb.h:8107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8107) · [LMX adapter: os.lm2:6608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6608)

Source: [gb.h:2076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2076) · [LMX adapter: os.lm2:6608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6608)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2076 (gb: gb_path_extension)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2076) · [LMX adapter: os.lm2:6608](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6608)


<a id="method-capi_cf6a39c5d0630973"></a>
## `gb_path_get_full_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `@char`.

```c
GB_DEF char * gb_path_get_full_name ( gbAllocator a , char const * path )
```

**Native result:** `char *`.

**Call shape [`gb_path_get_full_name`](../os.lm2#L6661):**

```lm2
os\path\gb\path_get_full_name(input_a input_path)
```

**Implementation in header:** [gb.h:8120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8120) · [LMX adapter: os.lm2:6654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6654)

Source: [gb.h:2077](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2077) · [LMX adapter: os.lm2:6654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6654)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2077 (gb: gb_path_get_full_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2077) · [LMX adapter: os.lm2:6654](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6654)


<a id="method-capi_c9b0aa026bb86e6c"></a>
## `gb_path_is_absolute`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_path_is_absolute ( char const * path )
```

**Native result:** `b32`.

**Call shape [`gb_path_is_absolute`](../os.lm2#L6627):**

```lm2
os\path\gb\path_is_absolute(input_path)
```

**Implementation in header:** [gb.h:8074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8074) · [LMX adapter: os.lm2:6622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6622)

Source: [gb.h:2072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2072) · [LMX adapter: os.lm2:6622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6622)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2072 (gb: gb_path_is_absolute)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2072) · [LMX adapter: os.lm2:6622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6622)


<a id="method-capi_a69b55a5b09feb5f"></a>
## `gb_path_is_relative`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_path_is_relative ( char const * path )
```

**Native result:** `b32`.

**Call shape [`gb_path_is_relative`](../os.lm2#L6632):**

```lm2
os\path\gb\path_is_relative(input_path)
```

**Implementation in header:** [gb.h:8087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8087) · [LMX adapter: os.lm2:6622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6622)

Source: [gb.h:2073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2073) · [LMX adapter: os.lm2:6622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6622)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2073 (gb: gb_path_is_relative)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2073) · [LMX adapter: os.lm2:6622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6622)


<a id="method-capi_250eecade7aaaa9f"></a>
## `gb_path_is_root`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_path_is_root ( char const * path )
```

**Native result:** `b32`.

**Call shape [`gb_path_is_root`](../os.lm2#L6637):**

```lm2
os\path\gb\path_is_root(input_path)
```

**Implementation in header:** [gb.h:8089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8089) · [LMX adapter: os.lm2:6622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6622)

Source: [gb.h:2074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2074) · [LMX adapter: os.lm2:6622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6622)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2074 (gb: gb_path_is_root)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2074) · [LMX adapter: os.lm2:6622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6622)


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

**Call shape [`gb_platform_destroy`](../os.lm2#L2981):**

```lm2
os\gb\platform_destroy(input_p)
```

**Implementation in header — source variants:** [gb.h:9805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9805) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977) · [gb.h:10624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10624) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977)

Source: [gb.h:2509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2509) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2509 (gb: gb_platform_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2509) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977)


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

**Call shape [`gb_platform_display`](../os.lm2#L2986):**

```lm2
os\gb\platform_display(input_p)
```

**Implementation in header — source variants:** [gb.h:9782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9782) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977) · [gb.h:10605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10605) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977)

Source: [gb.h:2508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2508) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2508 (gb: gb_platform_display)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2508) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977)


<a id="method-capi_0dcd4905f95fa95e"></a>
## `gb_platform_get_clipboard_text`

Handle UTF-8

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |

**LMX result type:** `@char`.

```c
GB_DEF char * gb_platform_get_clipboard_text ( gbPlatform * p , gbAllocator a )
```

**Native result:** `char *`.

**Call shape [`gb_platform_get_clipboard_text`](../os.lm2#L2787):**

```lm2
os\gb\platform_get_clipboard_text(input_p input_a)
```

**Implementation in header — source variants:** [gb.h:10015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10015) · [LMX adapter: os.lm2:2779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2779) · [gb.h:10665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10665) · [LMX adapter: os.lm2:2779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2779)

Source: [gb.h:10014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10014) · [LMX adapter: os.lm2:2779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2779) · [gb.h:2515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2515) · [LMX adapter: os.lm2:2779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2779)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2515 (gb: gb_platform_get_clipboard_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2515) · [LMX adapter: os.lm2:2779](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2779)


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

**Call shape [`gb_platform_has_clipboard_text`](../os.lm2#L2973):**

```lm2
os\gb\platform_has_clipboard_text(input_p)
```

**Implementation in header — source variants:** [gb.h:9962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9962) · [LMX adapter: os.lm2:2968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2968) · [gb.h:10656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10656) · [LMX adapter: os.lm2:2968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2968)

Source: [gb.h:2513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2513) · [LMX adapter: os.lm2:2968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2968)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2513 (gb: gb_platform_has_clipboard_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2513) · [LMX adapter: os.lm2:2968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2968)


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

**Call shape [`gb_platform_hide_window`](../os.lm2#L2991):**

```lm2
os\gb\platform_hide_window(input_p)
```

**Implementation in header — source variants:** [gb.h:9936](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9936) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977) · [gb.h:10702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10702) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977)

Source: [gb.h:2522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2522) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2522 (gb: gb_platform_hide_window)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2522) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977)


<a id="method-capi_e1e5e145624e3aff"></a>
## `gb_platform_init_with_opengl`

OpenGL Rendering

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |
| `window_title` | `const: @char` | Initial window-title text. † |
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

**Native result:** `b32`.

**Call shape [`gb_platform_init_with_opengl`](../os.lm2#L2774):**

```lm2
os\gb\platform_init_with_opengl(input_p input_window_title input_width input_height input_window_flags input_major input_minor input_core input_compatible)
```

**Implementation in header — source variants:** [gb.h:9547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9547) · [LMX adapter: os.lm2:2755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2755) · [gb.h:10283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10283) · [LMX adapter: os.lm2:2755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2755)

Source: [gb.h:2505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2505) · [LMX adapter: os.lm2:2755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2755) · [gb.h:2506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2506) · [LMX adapter: os.lm2:2755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2755)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2506 (gb: gb_platform_init_with_opengl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2506) · [LMX adapter: os.lm2:2755](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2755)


<a id="method-capi_299576d7081d5a85"></a>
## `gb_platform_init_with_software`

Software rendering

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |
| `window_title` | `const: @char` | Initial window-title text. † |
| `width` | `i32` | Requested display or window width in pixels. † |
| `height` | `i32` | Requested display or window height in pixels. † |
| `window_flags` | `u32` | Window-creation flags selecting visibility, decoration and display behaviour. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_platform_init_with_software ( gbPlatform * p , char const * window_title , i32 width , i32 height , u32 window_flags )
```

**Native result:** `b32`.

**Call shape [`gb_platform_init_with_software`](../os.lm2#L2750):**

```lm2
os\gb\platform_init_with_software(input_p input_window_title input_width input_height input_window_flags)
```

**Implementation in header — source variants:** [gb.h:9538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9538) · [LMX adapter: os.lm2:2737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2737) · [gb.h:10278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10278) · [LMX adapter: os.lm2:2737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2737)

Source: [gb.h:10277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10277) · [LMX adapter: os.lm2:2737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2737) · [gb.h:2504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2504) · [LMX adapter: os.lm2:2737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2737)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2504 (gb: gb_platform_init_with_software)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2504) · [LMX adapter: os.lm2:2737](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2737)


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

**Call shape [`gb_platform_make_opengl_context_current`](../os.lm2#L2996):**

```lm2
os\gb\platform_make_opengl_context_current(input_p)
```

**Implementation in header — source variants:** [gb.h:9925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9925) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977) · [gb.h:10694](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10694) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977)

Source: [gb.h:2520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2520) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2520 (gb: gb_platform_make_opengl_context_current)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2520) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977)


<a id="method-capi_7b3588b522889912"></a>
## `gb_platform_set_clipboard_text`

Handle UTF-8

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

```c
GB_DEF void gb_platform_set_clipboard_text ( gbPlatform * p , char const * str )
```

**Native result:** `void`.

**Call shape [`gb_platform_set_clipboard_text`](../os.lm2#L2732):**

```lm2
os\gb\platform_set_clipboard_text(input_p input_str)
```

**Implementation in header — source variants:** [gb.h:9985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9985) · [LMX adapter: os.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2725) · [gb.h:10661](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10661) · [LMX adapter: os.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2725)

Source: [gb.h:9984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9984) · [LMX adapter: os.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2725) · [gb.h:2514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2514) · [LMX adapter: os.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2725)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2514 (gb: gb_platform_set_clipboard_text)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2514) · [LMX adapter: os.lm2:2725](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2725)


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

**Call shape [`gb_platform_set_controller_vibration`](../os.lm2#L2820):**

```lm2
os\gb\platform_set_controller_vibration(input_p input_index input_left_motor input_right_motor)
```

**Implementation in header — source variants:** [gb.h:9833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9833) · [LMX adapter: os.lm2:2811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2811) · [gb.h:10652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10652) · [LMX adapter: os.lm2:2811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2811)

Source: [gb.h:2512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2512) · [LMX adapter: os.lm2:2811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2811)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2512 (gb: gb_platform_set_controller_vibration)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2512) · [LMX adapter: os.lm2:2811](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2811)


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

**Call shape [`gb_platform_set_mouse_position`](../os.lm2#L2799):**

```lm2
os\gb\platform_set_mouse_position(input_p input_x input_y)
```

**Implementation in header — source variants:** [gb.h:9820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9820) · [LMX adapter: os.lm2:2792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2792) · [gb.h:10644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10644) · [LMX adapter: os.lm2:2792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2792)

Source: [gb.h:2511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2511) · [LMX adapter: os.lm2:2792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2792)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2511 (gb: gb_platform_set_mouse_position)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2511) · [LMX adapter: os.lm2:2792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2792)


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

**Call shape [`gb_platform_set_window_position`](../os.lm2#L2806):**

```lm2
os\gb\platform_set_window_position(input_p input_x input_y)
```

**Implementation in header — source variants:** [gb.h:9846](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9846) · [LMX adapter: os.lm2:2792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2792) · [gb.h:10670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10670) · [LMX adapter: os.lm2:2792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2792)

Source: [gb.h:2516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2516) · [LMX adapter: os.lm2:2792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2792)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2516 (gb: gb_platform_set_window_position)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2516) · [LMX adapter: os.lm2:2792](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2792)


<a id="method-capi_29a693d83677efb4"></a>
## `gb_platform_set_window_title`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@gbPlatform` | Platform/window context containing window and input state. † |
| `title` | `const: @char` | Text displayed as the title of the UI element or window. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
GB_DEF void gb_platform_set_window_title ( gbPlatform * p , char const * title , ... ) GB_PRINTF_ARGS ( 2 )
```

**Native result:** `void`.

**Call form `gb_platform_set_window_title`:** variadic arguments require a finite typed specialization

**Implementation in header — source variants:** [gb.h:9856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9856) · [LMX description: bundles_extra_gb.lmx:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-562) · [gb.h:10674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10674) · [LMX description: bundles_extra_gb.lmx:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-562)

Source: [gb.h:2517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2517) · [LMX description: bundles_extra_gb.lmx:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-562)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2517 (gb: gb_platform_set_window_title)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2517) · [LMX description: bundles_extra_gb.lmx:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-562)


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

**Call shape [`gb_platform_show_cursor`](../os.lm2#L2720):**

```lm2
os\gb\platform_show_cursor(input_p input_show)
```

**Implementation in header — source variants:** [gb.h:9815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9815) · [LMX adapter: os.lm2:2714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2714) · [gb.h:10636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10636) · [LMX adapter: os.lm2:2714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2714)

Source: [gb.h:2510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2510) · [LMX adapter: os.lm2:2714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2714)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2510 (gb: gb_platform_show_cursor)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2510) · [LMX adapter: os.lm2:2714](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2714)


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

**Call shape [`gb_platform_show_window`](../os.lm2#L3001):**

```lm2
os\gb\platform_show_window(input_p)
```

**Implementation in header — source variants:** [gb.h:9931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9931) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977) · [gb.h:10698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10698) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977)

Source: [gb.h:2521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2521) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2521 (gb: gb_platform_show_window)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2521) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977)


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

**Call shape [`gb_platform_toggle_borderless`](../os.lm2#L3006):**

```lm2
os\gb\platform_toggle_borderless(input_p)
```

**Implementation in header — source variants:** [gb.h:9910](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9910) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977) · [gb.h:10690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10690) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977)

Source: [gb.h:2519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2519) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2519 (gb: gb_platform_toggle_borderless)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2519) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977)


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

**Call shape [`gb_platform_toggle_fullscreen`](../os.lm2#L2710):**

```lm2
os\gb\platform_toggle_fullscreen(input_p input_fullscreen_desktop)
```

**Implementation in header — source variants:** [gb.h:9869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9869) · [LMX adapter: os.lm2:2704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2704) · [gb.h:10686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10686) · [LMX adapter: os.lm2:2704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2704)

Source: [gb.h:2518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2518) · [LMX adapter: os.lm2:2704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2704)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2518 (gb: gb_platform_toggle_fullscreen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2518) · [LMX adapter: os.lm2:2704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2704)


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

**Call shape [`gb_platform_update`](../os.lm2#L3011):**

```lm2
os\gb\platform_update(input_p)
```

**Implementation in header — source variants:** [gb.h:9604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9604) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977) · [gb.h:10488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10488) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977)

Source: [gb.h:2507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2507) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2507 (gb: gb_platform_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2507) · [LMX adapter: os.lm2:2977](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2977)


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

**Call shape [`gb_pointer_add`](../os.lm2#L2628):**

```lm2
os\gb\pointer_add(input_ptr input_bytes)
```

**Implementation in header:** [gb.h:3649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3649) · [LMX adapter: os.lm2:2621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2621)

Source: [gb.h:803](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-803) · [LMX adapter: os.lm2:2621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2621)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:803 (gb: gb_pointer_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-803) · [LMX adapter: os.lm2:2621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2621)


<a id="method-capi_b47bbfd09d3e424e"></a>
## `gb_pointer_add_const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `const: @` | Base address to which a byte displacement is added or from which it is subtracted. † |
| `bytes` | `isize` | Amount of data measured in bytes. † |

**LMX result type:** `const: @`.

```c
GB_DEF void const * gb_pointer_add_const ( void const * ptr , isize bytes )
```

**Native result:** `void const *`.

**Call shape [`gb_pointer_add_const`](../os.lm2#L2494):**

```lm2
os\gb\pointer_add_const(input_ptr input_bytes)
```

**Implementation in header:** [gb.h:3651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3651) · [LMX adapter: os.lm2:2487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2487)

Source: [gb.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-805) · [LMX adapter: os.lm2:2487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2487)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:805 (gb: gb_pointer_add_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-805) · [LMX adapter: os.lm2:2487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2487)


<a id="method-capi_af22a50486b74cda"></a>
## `gb_pointer_diff`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `begin` | `const: @` | Starting address of the byte-distance calculation. † |
| `end` | `const: @` | Ending address of the byte-distance calculation. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_pointer_diff ( void const * begin , void const * end )
```

**Native result:** `isize`.

**Call shape [`gb_pointer_diff`](../os.lm2#L2194):**

```lm2
os\gb\pointer_diff(input_begin input_end)
```

**Implementation in header:** [gb.h:3653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3653) · [LMX adapter: os.lm2:2188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2188)

Source: [gb.h:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-807) · [LMX adapter: os.lm2:2188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2188)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:807 (gb: gb_pointer_diff)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-807) · [LMX adapter: os.lm2:2188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2188)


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

**Call shape [`gb_pointer_sub`](../os.lm2#L2634):**

```lm2
os\gb\pointer_sub(input_ptr input_bytes)
```

**Implementation in header:** [gb.h:3650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3650) · [LMX adapter: os.lm2:2621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2621)

Source: [gb.h:804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-804) · [LMX adapter: os.lm2:2621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2621)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:804 (gb: gb_pointer_sub)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-804) · [LMX adapter: os.lm2:2621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2621)


<a id="method-capi_4fdb629e8e8feb63"></a>
## `gb_pointer_sub_const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `const: @` | Base address to which a byte displacement is added or from which it is subtracted. † |
| `bytes` | `isize` | Amount of data measured in bytes. † |

**LMX result type:** `const: @`.

```c
GB_DEF void const * gb_pointer_sub_const ( void const * ptr , isize bytes )
```

**Native result:** `void const *`.

**Call shape [`gb_pointer_sub_const`](../os.lm2#L2500):**

```lm2
os\gb\pointer_sub_const(input_ptr input_bytes)
```

**Implementation in header:** [gb.h:3652](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3652) · [LMX adapter: os.lm2:2487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2487)

Source: [gb.h:806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-806) · [LMX adapter: os.lm2:2487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2487)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:806 (gb: gb_pointer_sub_const)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-806) · [LMX adapter: os.lm2:2487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2487)


<a id="method-capi_2e7399b32ed5df54"></a>
## `gb_pool_allocator`

Allocation Types: alloc, free

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@gbPool` | Fixed-size allocation pool. † |

**LMX result type:** `gbAllocator`.

```c
GB_DEF gbAllocator gb_pool_allocator ( gbPool * pool )
```

**Native result:** `gbAllocator`.

**Call shape [`gb_pool_allocator`](../os.lm2#L5402):**

```lm2
os\memory\gb\pool_allocator(input_pool)
```

**Implementation in header:** [gb.h:5476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5476) · [LMX adapter: os.lm2:5396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5396)

Source: [gb.h:1214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1214) · [LMX adapter: os.lm2:5396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5396) · [gb.h:1215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1215) · [LMX adapter: os.lm2:5396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5396)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1215 (gb: gb_pool_allocator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1215) · [LMX adapter: os.lm2:5396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5396)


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

**Call shape [`gb_pool_allocator_proc`](../os.lm2#L5172):**

```lm2
os\memory\gb\pool_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
```

Source: [gb.h:1216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1216) · [LMX adapter: os.lm2:5123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5123)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1216 (gb: gb_pool_allocator_proc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1216) · [LMX adapter: os.lm2:5123](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5123)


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

**Call shape [`gb_pool_free`](../os.lm2#L5410):**

```lm2
os\memory\gb\pool_free(input_pool)
```

**Implementation in header:** [gb.h:5469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5469) · [LMX adapter: os.lm2:5406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5406)

Source: [gb.h:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1212) · [LMX adapter: os.lm2:5406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5406)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1212 (gb: gb_pool_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1212) · [LMX adapter: os.lm2:5406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5406)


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

**Call shape [`gb_pool_init`](../os.lm2#L5320):**

```lm2
os\memory\gb\pool_init(input_pool input_backing input_num_blocks input_block_size)
```

**Implementation in header:** [gb.h:5434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5434) · [LMX adapter: os.lm2:5311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5311)

Source: [gb.h:1210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1210) · [LMX adapter: os.lm2:5311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5311)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1210 (gb: gb_pool_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1210) · [LMX adapter: os.lm2:5311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5311)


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

**Call shape [`gb_pool_init_align`](../os.lm2#L5335):**

```lm2
os\memory\gb\pool_init_align(input_pool input_backing input_num_blocks input_block_size input_block_align)
```

**Implementation in header:** [gb.h:5438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5438) · [LMX adapter: os.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5325)

Source: [gb.h:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1211) · [LMX adapter: os.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5325)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1211 (gb: gb_pool_init_align)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1211) · [LMX adapter: os.lm2:5325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5325)


<a id="method-capi_fe8b9f640540bb87"></a>
## `gb_printf`

/////////////////////////////////////////////////////////////

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `isize`.

```c
GB_DEF isize gb_printf ( char const * fmt , ... ) GB_PRINTF_ARGS ( 1 )
```

**Native result:** `isize`.

**Call form `gb_printf`:** variadic arguments require a finite typed specialization

<details>
<summary>Details from the library documentation</summary>

Printing

</details>

**Implementation in header:** [gb.h:8188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8188) · [LMX description: bundles_extra_gb.lmx:578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-578)

Source: [gb.h:2080](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2080) · [LMX description: bundles_extra_gb.lmx:578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-578) · [gb.h:2086](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2086) · [LMX description: bundles_extra_gb.lmx:578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-578)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2086 (gb: gb_printf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2086) · [LMX description: bundles_extra_gb.lmx:578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-578)


<a id="method-capi_fb6e0e7cad74521d"></a>
## `gb_printf_err`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `isize`.

```c
GB_DEF isize gb_printf_err ( char const * fmt , ... ) GB_PRINTF_ARGS ( 1 )
```

**Native result:** `isize`.

**Call form `gb_printf_err`:** variadic arguments require a finite typed specialization

**Implementation in header:** [gb.h:8198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8198) · [LMX description: bundles_extra_gb.lmx:579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-579)

Source: [gb.h:2088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2088) · [LMX description: bundles_extra_gb.lmx:579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-579)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2088 (gb: gb_printf_err)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2088) · [LMX description: bundles_extra_gb.lmx:579](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-579)


<a id="method-capi_e7b0847eb18b859d"></a>
## `gb_printf_err_va`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `va` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_printf_err_va ( char const * fmt , va_list va )
```

**Native result:** `isize`.

**Call shape [`gb_printf_err_va`](../text.lm2#L3413):**

```lm2
text\gb\printf_err_va(input_fmt input_va)
```

**Implementation in header:** [gb.h:8240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8240) · [LMX adapter: text.lm2:3406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3406)

Source: [gb.h:2089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2089) · [LMX adapter: text.lm2:3406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3406)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2089 (gb: gb_printf_err_va)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2089) · [LMX adapter: text.lm2:3406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3406)


<a id="method-capi_fead2e0709cc710a"></a>
## `gb_printf_va`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `va` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_printf_va ( char const * fmt , va_list va )
```

**Native result:** `isize`.

**Call shape [`gb_printf_va`](../text.lm2#L3419):**

```lm2
text\gb\printf_va(input_fmt input_va)
```

**Implementation in header:** [gb.h:8236](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8236) · [LMX adapter: text.lm2:3406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3406)

Source: [gb.h:2087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2087) · [LMX adapter: text.lm2:3406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3406)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2087 (gb: gb_printf_va)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2087) · [LMX adapter: text.lm2:3406](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3406)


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

**Call shape [`gb_radix_sort_u16`](../seq.lm2#L2451):**

```lm2
seq\gb\radix_sort_u16(input_items input_temp input_count)
```

Source: [gb.h:1331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1331) · [LMX adapter: seq.lm2:2444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2444)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1331 (gb: gb_radix_sort_u16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1331) · [LMX adapter: seq.lm2:2444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2444)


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

**Call shape [`gb_radix_sort_u32`](../seq.lm2#L2463):**

```lm2
seq\gb\radix_sort_u32(input_items input_temp input_count)
```

Source: [gb.h:1332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1332) · [LMX adapter: seq.lm2:2456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2456)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1332 (gb: gb_radix_sort_u32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1332) · [LMX adapter: seq.lm2:2456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2456)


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

**Call shape [`gb_radix_sort_u64`](../seq.lm2#L2475):**

```lm2
seq\gb\radix_sort_u64(input_items input_temp input_count)
```

Source: [gb.h:1333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1333) · [LMX adapter: seq.lm2:2468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2468)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1333 (gb: gb_radix_sort_u64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1333) · [LMX adapter: seq.lm2:2468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2468)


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

**Call shape [`gb_radix_sort_u8`](../seq.lm2#L2487):**

```lm2
seq\gb\radix_sort_u8(input_items input_temp input_count)
```

Source: [gb.h:1330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1330) · [LMX adapter: seq.lm2:2480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2480)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1330 (gb: gb_radix_sort_u8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1330) · [LMX adapter: seq.lm2:2480](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2480)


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

**Call shape [`gb_random_gen_isize`](../random.lm2#L414):**

```lm2
random\gb\random_gen_isize(input_r)
```

<a id="worked-capi_bb1d9da401702747"></a>
**LMX example · `gb_random_gen_isize`**

Collect the inputs of `random_gen_isize` in one method description.

```lm2
ReadRandomGenIsize:
    @random\gb\gbRandom: r
    return: random\gb\isize
    run:
        return: random\gb\random_gen_isize(r)
```

Calling `run` yields a `isize` value that another method of the same input type can receive.

**Implementation in header:** [gb.h:8906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8906) · [LMX adapter: random.lm2:409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-409)

Source: [gb.h:2140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2140) · [LMX adapter: random.lm2:409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-409)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2140 (gb: gb_random_gen_isize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2140) · [LMX adapter: random.lm2:409](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-409)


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

**Call shape [`gb_random_gen_u32`](../random.lm2#L423):**

```lm2
random\gb\random_gen_u32(input_r)
```

**Implementation in header:** [gb.h:8875](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8875) · [LMX adapter: random.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-418)

Source: [gb.h:2137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2137) · [LMX adapter: random.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-418)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2137 (gb: gb_random_gen_u32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2137) · [LMX adapter: random.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-418)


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

**Call shape [`gb_random_gen_u32_unique`](../random.lm2#L428):**

```lm2
random\gb\random_gen_u32_unique(input_r)
```

**Implementation in header:** [gb.h:8890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8890) · [LMX adapter: random.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-418)

Source: [gb.h:2138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2138) · [LMX adapter: random.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-418)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2138 (gb: gb_random_gen_u32_unique)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2138) · [LMX adapter: random.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-418)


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

**Call shape [`gb_random_gen_u64`](../random.lm2#L437):**

```lm2
random\gb\random_gen_u64(input_r)
```

**Implementation in header:** [gb.h:8901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8901) · [LMX adapter: random.lm2:432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-432)

Source: [gb.h:2139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2139) · [LMX adapter: random.lm2:432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-432)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2139 (gb: gb_random_gen_u64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2139) · [LMX adapter: random.lm2:432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-432)


<a id="method-capi_f6763c5bd52734f8"></a>
## `gb_random_init`

Generates from numerous sources to produce a decent pseudo-random seed

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@gbRandom` | Pseudorandom-number generator state. † |

```c
GB_DEF void gb_random_init ( gbRandom * r )
```

**Native result:** `void`.

**Call shape [`gb_random_init`](../random.lm2#L446):**

```lm2
random\gb\random_init(input_r)
```

**Implementation in header:** [gb.h:8851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8851) · [LMX adapter: random.lm2:441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-441)

Source: [gb.h:2135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2135) · [LMX adapter: random.lm2:441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-441) · [gb.h:2136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2136) · [LMX adapter: random.lm2:441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-441)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2136 (gb: gb_random_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2136) · [LMX adapter: random.lm2:441](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-441)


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

**Call shape [`gb_random_range_f64`](../random.lm2#L378):**

```lm2
random\gb\random_range_f64(input_r input_lower_inc input_higher_inc)
```

**Implementation in header:** [gb.h:8959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8959) · [LMX adapter: random.lm2:370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-370)

Source: [gb.h:2143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2143) · [LMX adapter: random.lm2:370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-370)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2143 (gb: gb_random_range_f64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2143) · [LMX adapter: random.lm2:370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-370)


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

**Call shape [`gb_random_range_i64`](../random.lm2#L391):**

```lm2
random\gb\random_range_i64(input_r input_lower_inc input_higher_inc)
```

**Implementation in header:** [gb.h:8914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8914) · [LMX adapter: random.lm2:383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-383)

Source: [gb.h:2141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2141) · [LMX adapter: random.lm2:383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-383)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2141 (gb: gb_random_range_i64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2141) · [LMX adapter: random.lm2:383](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-383)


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

**Call shape [`gb_random_range_isize`](../random.lm2#L404):**

```lm2
random\gb\random_range_isize(input_r input_lower_inc input_higher_inc)
```

**Implementation in header:** [gb.h:8923](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8923) · [LMX adapter: random.lm2:396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-396)

Source: [gb.h:2142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2142) · [LMX adapter: random.lm2:396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-396)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2142 (gb: gb_random_range_isize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2142) · [LMX adapter: random.lm2:396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-396)


<a id="method-capi_7dd6c36530deb284"></a>
## `gb_rdtsc`

/////////////////////////////////////////////////////////////

### Arguments

No arguments.

**LMX result type:** `u64`.

```c
GB_DEF u64 gb_rdtsc ( void )
```

**Native result:** `u64`.

**Call shape [`gb_rdtsc`](../os.lm2#L2904):**

```lm2
os\gb\rdtsc()
```

<details>
<summary>Details from the library documentation</summary>

Time

</details>

**Implementation in header — source variants:** [gb.h:8683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8683) · [LMX adapter: os.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2898) · [gb.h:8685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8685) · [LMX adapter: os.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2898) · [gb.h:8691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8691) · [LMX adapter: os.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2898) · [gb.h:8697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8697) · [LMX adapter: os.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2898)

Source: [gb.h:2112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2112) · [LMX adapter: os.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2898) · [gb.h:2118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2118) · [LMX adapter: os.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2898)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2118 (gb: gb_rdtsc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2118) · [LMX adapter: os.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2898)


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

**Call shape [`gb_resize`](../os.lm2#L5081):**

```lm2
os\memory\gb\resize(input_a input_ptr input_old_size input_new_size)
```

**Implementation in header:** [gb.h:4035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4035) · [LMX adapter: os.lm2:5071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5071)

Source: [gb.h:1121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1121) · [LMX adapter: os.lm2:5071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5071)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1121 (gb: gb_resize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1121) · [LMX adapter: os.lm2:5071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5071)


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

**Call shape [`gb_resize_align`](../os.lm2#L5097):**

```lm2
os\memory\gb\resize_align(input_a input_ptr input_old_size input_new_size input_alignment)
```

**Implementation in header:** [gb.h:4036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4036) · [LMX adapter: os.lm2:5086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5086)

Source: [gb.h:1122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1122) · [LMX adapter: os.lm2:5086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5086)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1122 (gb: gb_resize_align)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1122) · [LMX adapter: os.lm2:5086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5086)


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

**Call shape [`gb_reverse`](../os.lm2#L2656):**

```lm2
os\gb\reverse(input_base input_count input_size)
```

**Implementation in header:** [gb.h:5985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5985) · [LMX adapter: os.lm2:2649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2649)

Source: [gb.h:1344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1344) · [LMX adapter: os.lm2:2649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2649)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1344 (gb: gb_reverse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1344) · [LMX adapter: os.lm2:2649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2649)


<a id="method-capi_9ae8f54c876bbf9a"></a>
## `gb_scratch_allocator`

Allocation Types: alloc, free, free_all, resize

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@gbScratchMemory` | Scratch-memory allocator state retaining the ring-buffer storage and allocation positions. † |

**LMX result type:** `gbAllocator`.

```c
GB_DEF gbAllocator gb_scratch_allocator ( gbScratchMemory * s )
```

**Native result:** `gbAllocator`.

**Call shape [`gb_scratch_allocator`](../os.lm2#L3023):**

```lm2
os\gb\scratch_allocator(input_s)
```

<a id="worked-capi_9ae8f54c876bbf9a"></a>
**LMX example · `gb_scratch_allocator`**

Collect the inputs of `scratch_allocator` in one method description.

```lm2
ReadScratchAllocator:
    @os\gb\gbScratchMemory: s
    return: os\gb\gbAllocator
    run:
        return: os\gb\scratch_allocator(s)
```

Calling `run` yields a `gbAllocator` value that another method of the same input type can receive.

**Implementation in header:** [gb.h:5715](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5715) · [LMX adapter: os.lm2:3016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3016)

Source: [gb.h:1287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1287) · [LMX adapter: os.lm2:3016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3016) · [gb.h:1288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1288) · [LMX adapter: os.lm2:3016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3016)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1288 (gb: gb_scratch_allocator)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1288) · [LMX adapter: os.lm2:3016](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3016)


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

**Call shape [`gb_scratch_allocator_proc`](../os.lm2#L2594):**

```lm2
os\gb\scratch_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
```

Source: [gb.h:1289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1289) · [LMX adapter: os.lm2:2578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2578)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1289 (gb: gb_scratch_allocator_proc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1289) · [LMX adapter: os.lm2:2578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2578)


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

**Call shape [`gb_scratch_memory_init`](../os.lm2#L2847):**

```lm2
os\gb\scratch_memory_init(input_s input_start input_size)
```

<a id="worked-capi_383a53f98977704b"></a>
**LMX example · `gb_scratch_memory_init`**

Call `scratch_memory_init` only after a settings change.

```lm2
if: settingsChanged
    os\gb\scratch_memory_init(s start size)
    settingsChanged := 0
```

The next pass skips the call. Set the flag again when the settings change.

**Implementation in header:** [gb.h:5699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5699) · [LMX adapter: os.lm2:2838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2838)

Source: [gb.h:1283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1283) · [LMX adapter: os.lm2:2838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2838)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1283 (gb: gb_scratch_memory_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1283) · [LMX adapter: os.lm2:2838](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2838)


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

**Call shape [`gb_scratch_memory_is_in_use`](../os.lm2#L2833):**

```lm2
os\gb\scratch_memory_is_in_use(input_s input_ptr)
```

**Implementation in header:** [gb.h:5707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5707) · [LMX adapter: os.lm2:2825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2825)

Source: [gb.h:1284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1284) · [LMX adapter: os.lm2:2825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2825)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1284 (gb: gb_scratch_memory_is_in_use)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1284) · [LMX adapter: os.lm2:2825](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2825)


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

**Call shape [`gb_semaphore_destroy`](../os.lm2#L12117):**

```lm2
os\thread\gb\semaphore_destroy(input_s)
```

**Implementation in header — source variants:** [gb.h:4592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4592) · [LMX adapter: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12113) · [gb.h:4598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4598) · [LMX adapter: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12113) · [gb.h:4604](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4604) · [LMX adapter: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12113)

Source: [gb.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-931) · [LMX adapter: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12113)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:931 (gb: gb_semaphore_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-931) · [LMX adapter: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12113)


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

**Call shape [`gb_semaphore_init`](../os.lm2#L12122):**

```lm2
os\thread\gb\semaphore_init(input_s)
```

**Implementation in header — source variants:** [gb.h:4591](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4591) · [LMX adapter: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12113) · [gb.h:4597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4597) · [LMX adapter: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12113) · [gb.h:4603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4603) · [LMX adapter: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12113)

Source: [gb.h:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-930) · [LMX adapter: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12113)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:930 (gb: gb_semaphore_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-930) · [LMX adapter: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12113)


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

**Call shape [`gb_semaphore_post`](../os.lm2#L11932):**

```lm2
os\thread\gb\semaphore_post(input_s input_count)
```

**Implementation in header — source variants:** [gb.h:4593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4593) · [LMX adapter: os.lm2:11926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11926) · [gb.h:4599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4599) · [LMX adapter: os.lm2:11926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11926) · [gb.h:4605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4605) · [LMX adapter: os.lm2:11926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11926)

Source: [gb.h:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-932) · [LMX adapter: os.lm2:11926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11926)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:932 (gb: gb_semaphore_post)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-932) · [LMX adapter: os.lm2:11926](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11926)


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

**Call shape [`gb_semaphore_release`](../os.lm2#L12127):**

```lm2
os\thread\gb\semaphore_release(input_s)
```

**Implementation in header:** [gb.h:4588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4588) · [LMX adapter: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12113)

Source: [gb.h:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-933) · [LMX adapter: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12113)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:933 (gb: gb_semaphore_release)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-933) · [LMX adapter: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12113)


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

**Call shape [`gb_semaphore_wait`](../os.lm2#L12132):**

```lm2
os\thread\gb\semaphore_wait(input_s)
```

**Implementation in header — source variants:** [gb.h:4594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4594) · [LMX adapter: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12113) · [gb.h:4600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4600) · [LMX adapter: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12113) · [gb.h:4606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4606) · [LMX adapter: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12113)

Source: [gb.h:934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-934) · [LMX adapter: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12113)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Semaphore (programming)](https://en.wikipedia.org/wiki/Semaphore_%28programming%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:934 (gb: gb_semaphore_wait)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-934) · [LMX adapter: os.lm2:12113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12113)


<a id="method-capi_f56591458d7bf7d7"></a>
## `gb_set_env`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const: @char` | Environment-variable name to assign or remove. † |
| `value` | `const: @char` | New textual value of the environment variable. † |

```c
GB_DEF void gb_set_env ( char const * name , char const * value )
```

**Native result:** `void`.

**Call shape [`gb_set_env`](../os.lm2#L2183):**

```lm2
os\gb\set_env(input_name input_value)
```

**Implementation in header:** [gb.h:8984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8984) · [LMX adapter: os.lm2:2178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2178)

Source: [gb.h:2150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2150) · [LMX adapter: os.lm2:2178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2178)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2150 (gb: gb_set_env)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2150) · [LMX adapter: os.lm2:2178](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2178)


<a id="method-capi_127fa273d07a6247"></a>
## `gb_sfence`

### Arguments

No arguments.

```c
GB_DEF void gb_sfence ( void )
```

**Native result:** `void`.

**Call shape [`gb_sfence`](../os.lm2#L2926):**

```lm2
os\gb\sfence()
```

**Implementation in header:** [gb.h:4563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4563) · [LMX adapter: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2912)

Source: [gb.h:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-916) · [LMX adapter: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2912)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:916 (gb: gb_sfence)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-916) · [LMX adapter: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2912)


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

**Call shape [`gb_shuffle`](../os.lm2#L2663):**

```lm2
os\gb\shuffle(input_base input_count input_size)
```

**Implementation in header:** [gb.h:5972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5972) · [LMX adapter: os.lm2:2649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2649)

Source: [gb.h:1341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1341) · [LMX adapter: os.lm2:2649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2649)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1341 (gb: gb_shuffle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1341) · [LMX adapter: os.lm2:2649](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2649)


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

**Call shape [`gb_sleep_ms`](../os.lm2#L3093):**

```lm2
os\gb\sleep_ms(input_ms)
```

**Implementation in header — source variants:** [gb.h:8745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8745) · [LMX adapter: os.lm2:3089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3089) · [gb.h:8795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8795) · [LMX adapter: os.lm2:3089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3089)

Source: [gb.h:2121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2121) · [LMX adapter: os.lm2:3089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3089)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2121 (gb: gb_sleep_ms)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2121) · [LMX adapter: os.lm2:3089](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3089)


<a id="method-capi_74ffa131aa7d55ca"></a>
## `gb_snprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@char` | Character data processed by this text operation. † |
| `n` | `isize` | Capacity of the formatted-output destination in bytes. † |
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `isize`.

```c
GB_DEF isize gb_snprintf ( char * str , isize n , char const * fmt , ... ) GB_PRINTF_ARGS ( 3 )
```

**Native result:** `isize`.

**Call form `gb_snprintf`:** variadic arguments require a finite typed specialization

**Implementation in header:** [gb.h:8225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8225) · [LMX description: bundles_extra_gb.lmx:615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-615)

Source: [gb.h:2095](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2095) · [LMX description: bundles_extra_gb.lmx:615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-615)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2095 (gb: gb_snprintf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2095) · [LMX description: bundles_extra_gb.lmx:615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-615)


<a id="method-capi_dcc9df44a241286a"></a>
## `gb_snprintf_va`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@char` | Character data processed by this text operation. † |
| `n` | `isize` | Capacity of the formatted-output destination in bytes. † |
| `fmt` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `va` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_snprintf_va ( char * str , isize n , char const * fmt , va_list va )
```

**Native result:** `isize`.

**Call shape [`gb_snprintf_va`](../text.lm2#L3651):**

```lm2
text\gb\snprintf_va(input_str input_n input_fmt input_va)
```

**Implementation in header:** [gb.h:8461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8461) · [LMX adapter: text.lm2:3640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3640)

Source: [gb.h:2096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2096) · [LMX adapter: text.lm2:3640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3640)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2096 (gb: gb_snprintf_va)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2096) · [LMX adapter: text.lm2:3640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3640)


<a id="method-capi_3010a1a4b04d877e"></a>
## `gb_sort`

Better sorting algorithms NOTE(bill): Uses quick sort for large arrays but insertion sort for small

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

**Native result:** `void`.

**Call shape [`gb_sort`](../seq.lm2#L2439):**

```lm2
seq\gb\sort(input_base input_count input_size input_compare_proc)
```

**Implementation in header:** [gb.h:5862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5862) · [LMX adapter: seq.lm2:2429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2429)

Source: [gb.h:1321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1321) · [LMX adapter: seq.lm2:2429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2429) · [gb.h:1324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1324) · [LMX adapter: seq.lm2:2429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2429)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1324 (gb: gb_sort)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1324) · [LMX adapter: seq.lm2:2429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2429)


<a id="method-capi_767bad30d6031f5e"></a>
## `gb_str_concat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | Destination storage for the operation result. † |
| `dest_len` | `isize` | Length or extent of the data referenced by `dest`. † |
| `src_a` | `const: @char` | First string segment copied into the concatenation result. † |
| `src_a_len` | `isize` | Length or extent of the data referenced by `src_a`. † |
| `src_b` | `const: @char` | Second string segment appended after the first. † |
| `src_b_len` | `isize` | Length or extent of the data referenced by `src_b`. † |

```c
GB_DEF void gb_str_concat ( char * dest , isize dest_len , char const * src_a , isize src_a_len , char const * src_b , isize src_b_len )
```

**Native result:** `void`.

**Call shape [`gb_str_concat`](../text.lm2#L3635):**

```lm2
text\gb\str_concat(input_dest input_dest_len input_src_a input_src_a_len input_src_b input_src_b_len)
```

**Implementation in header:** [gb.h:6284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6284) · [LMX adapter: text.lm2:3621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3621)

Source: [gb.h:1384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1384) · [LMX adapter: text.lm2:3621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3621)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1384 (gb: gb_str_concat)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1384) · [LMX adapter: text.lm2:3621](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3621)


<a id="method-capi_57ec3afb230fcc1a"></a>
## `gb_str_has_prefix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `prefix` | `const: @char` | Text that must match the start of the input string. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_str_has_prefix ( char const * str , char const * prefix )
```

**Native result:** `b32`.

**Call shape [`gb_str_has_prefix`](../text.lm2#L3152):**

```lm2
text\gb\str_has_prefix(input_str input_prefix)
```

**Implementation in header:** [gb.h:6239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6239) · [LMX adapter: text.lm2:3146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3146)

Source: [gb.h:1378](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1378) · [LMX adapter: text.lm2:3146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3146)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1378 (gb: gb_str_has_prefix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1378) · [LMX adapter: text.lm2:3146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3146)


<a id="method-capi_8dba916a44c03beb"></a>
## `gb_str_has_suffix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `suffix` | `const: @char` | Text that must match the end of the input string. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_str_has_suffix ( char const * str , char const * suffix )
```

**Native result:** `b32`.

**Call shape [`gb_str_has_suffix`](../text.lm2#L3162):**

```lm2
text\gb\str_has_suffix(input_str input_suffix)
```

**Implementation in header:** [gb.h:6248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6248) · [LMX adapter: text.lm2:3156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3156)

Source: [gb.h:1379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1379) · [LMX adapter: text.lm2:3156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3156)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1379 (gb: gb_str_has_suffix)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1379) · [LMX adapter: text.lm2:3156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3156)


<a id="method-capi_e0a79d9ca70bd0e9"></a>
## `gb_str_to_f32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `end_ptr` | `@@char` | Receives a pointer to the first character not consumed by number parsing. † |

**LMX result type:** `f32`.

```c
GB_DEF f32 gb_str_to_f32 ( char const * str , char * * end_ptr )
```

**Native result:** `f32`.

**Call shape [`gb_str_to_f32`](../text.lm2#L3362):**

```lm2
text\gb\str_to_f32(input_str input_end_ptr)
```

**Implementation in header:** [gb.h:6445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6445) · [LMX adapter: text.lm2:3355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3355)

Source: [gb.h:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1390) · [LMX adapter: text.lm2:3355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3355)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1390 (gb: gb_str_to_f32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1390) · [LMX adapter: text.lm2:3355](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3355)


<a id="method-capi_18c392bb3b23d5f9"></a>
## `gb_str_to_f64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `end_ptr` | `@@char` | Receives a pointer to the first character not consumed by number parsing. † |

**LMX result type:** `f64`.

```c
GB_DEF f64 gb_str_to_f64 ( char const * str , char * * end_ptr )
```

**Native result:** `f64`.

**Call shape [`gb_str_to_f64`](../text.lm2#L3373):**

```lm2
text\gb\str_to_f64(input_str input_end_ptr)
```

**Implementation in header:** [gb.h:6451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6451) · [LMX adapter: text.lm2:3366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3366)

Source: [gb.h:1391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1391) · [LMX adapter: text.lm2:3366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3366)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1391 (gb: gb_str_to_f64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1391) · [LMX adapter: text.lm2:3366](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3366)


<a id="method-capi_09c2eeffd17a9b50"></a>
## `gb_str_to_i64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `end_ptr` | `@@char` | Receives a pointer to the first character not consumed by number parsing. † |
| `base` | `i32` | Numeral radix used for integer formatting or parsing. † |

**LMX result type:** `i64`.

```c
GB_DEF i64 gb_str_to_i64 ( char const * str , char * * end_ptr , i32 base )
```

**Native result:** `i64`.

**Call shape [`gb_str_to_i64`](../text.lm2#L3387):**

```lm2
text\gb\str_to_i64(input_str input_end_ptr input_base)
```

**Implementation in header:** [gb.h:6379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6379) · [LMX adapter: text.lm2:3378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3378)

Source: [gb.h:1389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1389) · [LMX adapter: text.lm2:3378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3378)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1389 (gb: gb_str_to_i64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1389) · [LMX adapter: text.lm2:3378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3378)


<a id="method-capi_ae75548ca9d4ef6b"></a>
## `gb_str_to_lower`

ASCII only

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@char` | Character data processed by this text operation. † |

```c
GB_DEF void gb_str_to_lower ( char * str )
```

**Native result:** `void`.

**Call shape [`gb_str_to_lower`](../text.lm2#L3684):**

```lm2
text\gb\str_to_lower(input_str)
```

**Implementation in header:** [gb.h:6068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6068) · [LMX adapter: text.lm2:3679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3679)

Source: [gb.h:1362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1362) · [LMX adapter: text.lm2:3679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3679) · [gb.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1363) · [LMX adapter: text.lm2:3679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3679)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1363 (gb: gb_str_to_lower)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1363) · [LMX adapter: text.lm2:3679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3679)


<a id="method-capi_33bbfba2dc5ca20f"></a>
## `gb_str_to_u64`

Make better

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `end_ptr` | `@@char` | Receives a pointer to the first character not consumed by number parsing. † |
| `base` | `i32` | Numeral radix used for integer formatting or parsing. † |

**LMX result type:** `u64`.

```c
GB_DEF u64 gb_str_to_u64 ( char const * str , char * * end_ptr , i32 base )
```

**Native result:** `u64`.

**Call shape [`gb_str_to_u64`](../text.lm2#L3401):**

```lm2
text\gb\str_to_u64(input_str input_end_ptr input_base)
```

**Implementation in header:** [gb.h:6362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6362) · [LMX adapter: text.lm2:3391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3391)

Source: [gb.h:6361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6361) · [LMX adapter: text.lm2:3391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3391) · [gb.h:1388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1388) · [LMX adapter: text.lm2:3391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3391)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1388 (gb: gb_str_to_u64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1388) · [LMX adapter: text.lm2:3391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3391)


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

**Call shape [`gb_str_to_upper`](../text.lm2#L3689):**

```lm2
text\gb\str_to_upper(input_str)
```

**Implementation in header:** [gb.h:6076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6076) · [LMX adapter: text.lm2:3679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3679)

Source: [gb.h:1364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1364) · [LMX adapter: text.lm2:3679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3679)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1364 (gb: gb_str_to_upper)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1364) · [LMX adapter: text.lm2:3679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3679)


<a id="method-capi_1d5586ee8f9f0df3"></a>
## `gb_strcmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `const: @char` | One of the two strings compared lexicographically. † |
| `s2` | `const: @char` | One of the two strings compared lexicographically. † |

**LMX result type:** `i32`.

```c
GB_DEF i32 gb_strcmp ( char const * s1 , char const * s2 )
```

**Native result:** `i32`.

**Call shape [`gb_strcmp`](../text.lm2#L3142):**

```lm2
text\gb\strcmp(input_s1 input_s2)
```

**Implementation in header:** [gb.h:6149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6149) · [LMX adapter: text.lm2:3136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3136)

Source: [gb.h:1368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1368) · [LMX adapter: text.lm2:3136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3136)

**Further reading:** [DevDocs: strcmp (related C operation)](https://devdocs.io/c/string/byte/strcmp) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1368 (gb: gb_strcmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1368) · [LMX adapter: text.lm2:3136](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3136)


<a id="method-capi_a552847d2b016ece"></a>
## `gb_strcpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | Destination storage for the operation result. † |
| `source` | `const: @char` | Source data used by the operation. † |

**LMX result type:** `@char`.

```c
GB_DEF char * gb_strcpy ( char * dest , char const * source )
```

**Native result:** `char *`.

**Call shape [`gb_strcpy`](../text.lm2#L3576):**

```lm2
text\gb\strcpy(input_dest input_source)
```

**Implementation in header:** [gb.h:6156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6156) · [LMX adapter: text.lm2:3569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3569)

Source: [gb.h:1370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1370) · [LMX adapter: text.lm2:3569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3569)

**Further reading:** [DevDocs: strcpy (related C operation)](https://devdocs.io/c/string/byte/strcpy) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1370 (gb: gb_strcpy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1370) · [LMX adapter: text.lm2:3569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3569)


<a id="method-capi_7ee94d32bf1689aa"></a>
## `gb_string_allocation_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: gbString` | Dynamically allocated string managed by the gb library. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_string_allocation_size ( gbString const str )
```

**Native result:** `isize`.

**Call shape [`gb_string_allocation_size`](../text.lm2#L3274):**

```lm2
text\gb\string_allocation_size(input_str)
```

<a id="worked-capi_7ee94d32bf1689aa"></a>
**LMX example · `gb_string_allocation_size`**

Collect the inputs of `string_allocation_size` in one method description.

```lm2
ReadStringAllocationSize:
    const: text\gb\gbString: str
    return: text\gb\isize
    run:
        return: text\gb\string_allocation_size(str)
```

Calling `run` yields a `isize` value that another method of the same input type can receive.

**Implementation in header:** [gb.h:6685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6685) · [LMX adapter: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3269)

Source: [gb.h:1540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1540) · [LMX adapter: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3269)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1540 (gb: gb_string_allocation_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1540) · [LMX adapter: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3269)


<a id="method-capi_7e4aad9d53d1a70b"></a>
## `gb_string_append`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `gbString` | Dynamically allocated string managed by the gb library. † |
| `other` | `const: gbString` | Dynamically allocated string managed by the gb library. † |

**LMX result type:** `gbString`.

```c
GB_DEF gbString gb_string_append ( gbString str , gbString const other )
```

**Native result:** `gbString`.

**Call shape [`gb_string_append`](../text.lm2#L3552):**

```lm2
text\gb\string_append(input_str input_other)
```

**Implementation in header:** [gb.h:6594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6594) · [LMX adapter: text.lm2:3545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3545)

Source: [gb.h:1533](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1533) · [LMX adapter: text.lm2:3545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3545)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1533 (gb: gb_string_append)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1533) · [LMX adapter: text.lm2:3545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3545)


<a id="method-capi_65b4a0d41341f720"></a>
## `gb_string_append_fmt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `gbString` | Dynamically allocated string managed by the gb library. † |
| `fmt` | `const: @char` | Format string describing the text to append. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `gbString`.

```c
GB_DEF gbString gb_string_append_fmt ( gbString str , char const * fmt , ... )
```

**Native result:** `gbString`.

**Call form `gb_string_append_fmt`:** variadic arguments require a finite typed specialization

**Implementation in header:** [gb.h:6625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6625) · [LMX description: bundles_extra_gb.lmx:633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-633)

Source: [gb.h:1537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1537) · [LMX description: bundles_extra_gb.lmx:633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-633)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1537 (gb: gb_string_append_fmt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1537) · [LMX description: bundles_extra_gb.lmx:633](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbundles_extra_gb.lmx&lang=en#line-633)


<a id="method-capi_606c6d997b2cd81f"></a>
## `gb_string_append_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `gbString` | Dynamically allocated string managed by the gb library. † |
| `other` | `const: @` | Source text or byte sequence to append to the dynamic string. † |
| `num_bytes` | `isize` | Amount of data measured in bytes. † |

**LMX result type:** `gbString`.

```c
GB_DEF gbString gb_string_append_length ( gbString str , void const * other , isize num_bytes )
```

**Native result:** `gbString`.

**Call shape [`gb_string_append_length`](../text.lm2#L3540):**

```lm2
text\gb\string_append_length(input_str input_other input_num_bytes)
```

**Implementation in header:** [gb.h:6596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6596) · [LMX adapter: text.lm2:3531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3531)

Source: [gb.h:1534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1534) · [LMX adapter: text.lm2:3531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3531)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1534 (gb: gb_string_append_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1534) · [LMX adapter: text.lm2:3531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3531)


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

**Call shape [`gb_string_append_rune`](../text.lm2#L3492):**

```lm2
text\gb\string_append_rune(input_str input_r)
```

**Implementation in header:** [gb.h:6616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6616) · [LMX adapter: text.lm2:3485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3485)

Source: [gb.h:1536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1536) · [LMX adapter: text.lm2:3485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3485)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1536 (gb: gb_string_append_rune)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1536) · [LMX adapter: text.lm2:3485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3485)


<a id="method-capi_1a8916caeac40b05"></a>
## `gb_string_appendc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `gbString` | Dynamically allocated string managed by the gb library. † |
| `other` | `const: @char` | Source text or byte sequence to append to the dynamic string. † |

**LMX result type:** `gbString`.

```c
GB_DEF gbString gb_string_appendc ( gbString str , char const * other )
```

**Native result:** `gbString`.

**Call shape [`gb_string_appendc`](../text.lm2#L3526):**

```lm2
text\gb\string_appendc(input_str input_other)
```

**Implementation in header:** [gb.h:6612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6612) · [LMX adapter: text.lm2:3519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3519)

Source: [gb.h:1535](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1535) · [LMX adapter: text.lm2:3519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3519)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1535 (gb: gb_string_appendc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1535) · [LMX adapter: text.lm2:3519](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3519)


<a id="method-capi_8697b21451608327"></a>
## `gb_string_are_equal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lhs` | `const: gbString` | Dynamically allocated string managed by the gb library. † |
| `rhs` | `const: gbString` | Dynamically allocated string managed by the gb library. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_string_are_equal ( gbString const lhs , gbString const rhs )
```

**Native result:** `b32`.

**Call shape [`gb_string_are_equal`](../text.lm2#L3265):**

```lm2
text\gb\string_are_equal(input_lhs input_rhs)
```

**Implementation in header:** [gb.h:6691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6691) · [LMX adapter: text.lm2:3259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3259)

Source: [gb.h:1541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1541) · [LMX adapter: text.lm2:3259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3259)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1541 (gb: gb_string_are_equal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1541) · [LMX adapter: text.lm2:3259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3259)


<a id="method-capi_78e6105312da72fc"></a>
## `gb_string_available_space`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: gbString` | Dynamically allocated string managed by the gb library. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_string_available_space ( gbString const str )
```

**Native result:** `isize`.

**Call shape [`gb_string_available_space`](../text.lm2#L3279):**

```lm2
text\gb\string_available_space(input_str)
```

**Implementation in header:** [gb.h:6583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6583) · [LMX adapter: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3269)

Source: [gb.h:1531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1531) · [LMX adapter: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3269)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1531 (gb: gb_string_available_space)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1531) · [LMX adapter: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3269)


<a id="method-capi_b8862383050ce3d6"></a>
## `gb_string_capacity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: gbString` | Dynamically allocated string managed by the gb library. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_string_capacity ( gbString const str )
```

**Native result:** `isize`.

**Call shape [`gb_string_capacity`](../text.lm2#L3284):**

```lm2
text\gb\string_capacity(input_str)
```

**Implementation in header:** [gb.h:6581](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6581) · [LMX adapter: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3269)

Source: [gb.h:1530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1530) · [LMX adapter: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3269)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1530 (gb: gb_string_capacity)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1530) · [LMX adapter: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3269)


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

**Call shape [`gb_string_clear`](../text.lm2#L3249):**

```lm2
text\gb\string_clear(input_str)
```

**Implementation in header:** [gb.h:6592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6592) · [LMX adapter: text.lm2:3245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3245)

Source: [gb.h:1532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1532) · [LMX adapter: text.lm2:3245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3245)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1532 (gb: gb_string_clear)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1532) · [LMX adapter: text.lm2:3245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3245)


<a id="method-capi_f0ec5dc28dff3e1d"></a>
## `gb_string_duplicate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `str` | `const: gbString` | Dynamically allocated string managed by the gb library. † |

**LMX result type:** `gbString`.

```c
GB_DEF gbString gb_string_duplicate ( gbAllocator a , gbString const str )
```

**Native result:** `gbString`.

**Call shape [`gb_string_duplicate`](../text.lm2#L3468):**

```lm2
text\gb\string_duplicate(input_a input_str)
```

**Implementation in header:** [gb.h:6578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6578) · [LMX adapter: text.lm2:3461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3461)

Source: [gb.h:1528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1528) · [LMX adapter: text.lm2:3461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3461)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1528 (gb: gb_string_duplicate)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1528) · [LMX adapter: text.lm2:3461](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3461)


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

**Call shape [`gb_string_free`](../text.lm2#L3254):**

```lm2
text\gb\string_free(input_str)
```

**Implementation in header:** [gb.h:6570](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6570) · [LMX adapter: text.lm2:3245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3245)

Source: [gb.h:1527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1527) · [LMX adapter: text.lm2:3245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3245)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1527 (gb: gb_string_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1527) · [LMX adapter: text.lm2:3245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3245)


<a id="method-capi_cf1b3d794194c742"></a>
## `gb_string_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: gbString` | Dynamically allocated string managed by the gb library. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_string_length ( gbString const str )
```

**Native result:** `isize`.

**Call shape [`gb_string_length`](../text.lm2#L3289):**

```lm2
text\gb\string_length(input_str)
```

**Implementation in header:** [gb.h:6580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6580) · [LMX adapter: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3269)

Source: [gb.h:1529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1529) · [LMX adapter: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3269)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1529 (gb: gb_string_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1529) · [LMX adapter: text.lm2:3269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3269)


<a id="method-capi_49cac947d39ce7ab"></a>
## `gb_string_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `gbString`.

```c
GB_DEF gbString gb_string_make ( gbAllocator a , char const * str )
```

**Native result:** `gbString`.

**Call shape [`gb_string_make`](../text.lm2#L3442):**

```lm2
text\gb\string_make(input_a input_str)
```

**Implementation in header:** [gb.h:6542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6542) · [LMX adapter: text.lm2:3435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3435)

Source: [gb.h:1525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1525) · [LMX adapter: text.lm2:3435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3435)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1525 (gb: gb_string_make)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1525) · [LMX adapter: text.lm2:3435](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3435)

<a id="scenario-more_systems_gb_string_growth"></a>
**Grow a string that owns its storage**

Create “Moon” with a gb allocator and append “ base”. Growing the string may move its storage, so retain the returned address.

```lm3
include: "../bindings/os.lm2"
include: "../bindings/text.lm2"
include: "../bindings/standard.lm2"

MoreSystemsGbStringGrowth:
    return: int
    run:
        text\gb\gbString: caption := text\gb\string_make(os\memory\gb\heap_allocator() "Moon")
        Standard\assert(caption != 0)
        caption := text\gb\string_appendc(caption " base")
        Standard\assert(caption != 0 && text\gb\string_length(caption) = 9)
        Standard\assert(Standard\strcmp(caption "Moon base") = 0)
        text\gb\string_free(caption)
        Standard\puts("gb string = Moon base; length = 9")
        return: 0
```

The result is “Moon base”, nine bytes long. Release it with gb_string_free, which uses the allocator stored with the string.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_gb_string_growth.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_gb_string_growth.lm3&lang=en&ref=main#line-1)


<a id="method-capi_d98125c1d20d1e5a"></a>
## `gb_string_make_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `gbAllocator` | Memory allocator interface and its associated user state. † |
| `str` | `const: @` | Input bytes copied into the new dynamic string. † |
| `num_bytes` | `isize` | Amount of data measured in bytes. † |

**LMX result type:** `gbString`.

```c
GB_DEF gbString gb_string_make_length ( gbAllocator a , void const * str , isize num_bytes )
```

**Native result:** `gbString`.

**Call shape [`gb_string_make_length`](../text.lm2#L3456):**

```lm2
text\gb\string_make_length(input_a input_str input_num_bytes)
```

**Implementation in header:** [gb.h:6547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6547) · [LMX adapter: text.lm2:3447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3447)

Source: [gb.h:1526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1526) · [LMX adapter: text.lm2:3447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3447)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1526 (gb: gb_string_make_length)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1526) · [LMX adapter: text.lm2:3447](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3447)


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

**Call shape [`gb_string_make_reserve`](../text.lm2#L3480):**

```lm2
text\gb\string_make_reserve(input_a input_capacity)
```

**Implementation in header:** [gb.h:6521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6521) · [LMX adapter: text.lm2:3473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3473)

Source: [gb.h:1524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1524) · [LMX adapter: text.lm2:3473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3473)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1524 (gb: gb_string_make_reserve)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1524) · [LMX adapter: text.lm2:3473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3473)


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

**Call shape [`gb_string_make_space_for`](../text.lm2#L3564):**

```lm2
text\gb\string_make_space_for(input_str input_add_len)
```

**Implementation in header:** [gb.h:6655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6655) · [LMX adapter: text.lm2:3557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3557)

Source: [gb.h:1539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1539) · [LMX adapter: text.lm2:3557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3557)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1539 (gb: gb_string_make_space_for)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1539) · [LMX adapter: text.lm2:3557](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3557)


<a id="method-capi_d7619a4dec9efe60"></a>
## `gb_string_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `gbString` | Dynamically allocated string managed by the gb library. † |
| `cstr` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `gbString`.

```c
GB_DEF gbString gb_string_set ( gbString str , char const * cstr )
```

**Native result:** `gbString`.

**Call shape [`gb_string_set`](../text.lm2#L3504):**

```lm2
text\gb\string_set(input_str input_cstr)
```

**Implementation in header:** [gb.h:6637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6637) · [LMX adapter: text.lm2:3497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3497)

Source: [gb.h:1538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1538) · [LMX adapter: text.lm2:3497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3497)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1538 (gb: gb_string_set)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1538) · [LMX adapter: text.lm2:3497](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3497)


<a id="method-capi_12c22550d462ce20"></a>
## `gb_string_trim`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `gbString` | Dynamically allocated string managed by the gb library. † |
| `cut_set` | `const: @char` | Set of characters removed from both ends of the string. † |

**LMX result type:** `gbString`.

```c
GB_DEF gbString gb_string_trim ( gbString str , char const * cut_set )
```

**Native result:** `gbString`.

**Call shape [`gb_string_trim`](../text.lm2#L3515):**

```lm2
text\gb\string_trim(input_str input_cut_set)
```

**Implementation in header:** [gb.h:6709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6709) · [LMX adapter: text.lm2:3508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3508)

Source: [gb.h:1542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1542) · [LMX adapter: text.lm2:3508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3508)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1542 (gb: gb_string_trim)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1542) · [LMX adapter: text.lm2:3508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3508)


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

**Call shape [`gb_string_trim_space`](../text.lm2#L3241):**

```lm2
text\gb\string_trim_space(input_str)
```

**Implementation in header:** [gb.h:6734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6734) · [LMX adapter: text.lm2:3236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3236)

Source: [gb.h:1543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1543) · [LMX adapter: text.lm2:3236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3236)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1543 (gb: gb_string_trim_space)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1543) · [LMX adapter: text.lm2:3236](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3236)


<a id="method-capi_0d1429514e532727"></a>
## `gb_strlcpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | Destination storage for the operation result. † |
| `source` | `const: @char` | Source data used by the operation. † |
| `len` | `isize` | Destination capacity including space for the terminating zero. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_strlcpy ( char * dest , char const * source , isize len )
```

**Native result:** `isize`.

**Call shape [`gb_strlcpy`](../text.lm2#L3616):**

```lm2
text\gb\strlcpy(input_dest input_source input_len)
```

**Implementation in header:** [gb.h:6182](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6182) · [LMX adapter: text.lm2:3607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3607)

Source: [gb.h:1372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1372) · [LMX adapter: text.lm2:3607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3607)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1372 (gb: gb_strlcpy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1372) · [LMX adapter: text.lm2:3607](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3607)


<a id="method-capi_a6600473b2590246"></a>
## `gb_strlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_strlen ( char const * str )
```

**Native result:** `isize`.

**Call shape [`gb_strlen`](../text.lm2#L3171):**

```lm2
text\gb\strlen(input_str)
```

**Implementation in header:** [gb.h:6085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6085) · [LMX adapter: text.lm2:3166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3166)

Source: [gb.h:1366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1366) · [LMX adapter: text.lm2:3166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3166)

**Further reading:** [DevDocs: strlen (related C operation)](https://devdocs.io/c/string/byte/strlen) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1366 (gb: gb_strlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1366) · [LMX adapter: text.lm2:3166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3166)


<a id="method-capi_608a47ff2673f4f5"></a>
## `gb_strncmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `const: @char` | One of the two strings compared lexicographically. † |
| `s2` | `const: @char` | One of the two strings compared lexicographically. † |
| `len` | `isize` | Maximum number of character bytes to compare. † |

**LMX result type:** `i32`.

```c
GB_DEF i32 gb_strncmp ( char const * s1 , char const * s2 , isize len )
```

**Native result:** `i32`.

**Call shape [`gb_strncmp`](../text.lm2#L3338):**

```lm2
text\gb\strncmp(input_s1 input_s2 input_len)
```

**Implementation in header:** [gb.h:6217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6217) · [LMX adapter: text.lm2:3330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3330)

Source: [gb.h:1369](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1369) · [LMX adapter: text.lm2:3330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3330)

**Further reading:** [DevDocs: strncmp (related C operation)](https://devdocs.io/c/string/byte/strncmp) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1369 (gb: gb_strncmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1369) · [LMX adapter: text.lm2:3330](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3330)


<a id="method-capi_6a7064eff66fc27a"></a>
## `gb_strncpy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | Destination storage for the operation result. † |
| `source` | `const: @char` | Source data used by the operation. † |
| `len` | `isize` | Number of destination character positions copied or zero-padded. † |

**LMX result type:** `@char`.

```c
GB_DEF char * gb_strncpy ( char * dest , char const * source , isize len )
```

**Native result:** `char *`.

**Call shape [`gb_strncpy`](../text.lm2#L3603):**

```lm2
text\gb\strncpy(input_dest input_source input_len)
```

**Implementation in header:** [gb.h:6166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6166) · [LMX adapter: text.lm2:3594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3594)

Source: [gb.h:1371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1371) · [LMX adapter: text.lm2:3594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3594)

**Further reading:** [DevDocs: strncpy (related C operation)](https://devdocs.io/c/string/byte/strncpy) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1371 (gb: gb_strncpy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1371) · [LMX adapter: text.lm2:3594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3594)


<a id="method-capi_ffb6610e92d49c9f"></a>
## `gb_strnlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `max_len` | `isize` | Maximum number of input bytes to inspect. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_strnlen ( char const * str , isize max_len )
```

**Native result:** `isize`.

**Call shape [`gb_strnlen`](../text.lm2#L3350):**

```lm2
text\gb\strnlen(input_str input_max_len)
```

**Implementation in header:** [gb.h:6107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6107) · [LMX adapter: text.lm2:3343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3343)

Source: [gb.h:1367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1367) · [LMX adapter: text.lm2:3343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3343)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1367 (gb: gb_strnlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1367) · [LMX adapter: text.lm2:3343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3343)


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

**Call shape [`gb_strrev`](../text.lm2#L3675):**

```lm2
text\gb\strrev(input_str)
```

**Implementation in header:** [gb.h:6202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6202) · [LMX adapter: text.lm2:3670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3670)

Source: [gb.h:1373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1373) · [LMX adapter: text.lm2:3670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3670)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1373 (gb: gb_strrev)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1373) · [LMX adapter: text.lm2:3670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3670)


<a id="method-capi_03c141618fd14d3b"></a>
## `gb_strtok`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `output` | `@char` | Destination buffer for the next token's text. † |
| `src` | `const: @char` | Input string position from which token scanning begins. † |
| `delimit` | `const: @char` | Set of separator characters delimiting tokens. † |

**LMX result type:** `const: @char`.

```c
GB_DEF char const * gb_strtok ( char * output , char const * src , char const * delimit )
```

**Native result:** `char const *`.

**Call shape [`gb_strtok`](../text.lm2#L3589):**

```lm2
text\gb\strtok(input_output input_src input_delimit)
```

**Implementation in header:** [gb.h:6230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6230) · [LMX adapter: text.lm2:3581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3581)

Source: [gb.h:1376](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1376) · [LMX adapter: text.lm2:3581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3581)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1376 (gb: gb_strtok)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1376) · [LMX adapter: text.lm2:3581](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-3581)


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

**Call shape [`gb_sync_destroy`](../os.lm2#L12150):**

```lm2
os\thread\gb\sync_destroy(input_s)
```

**Implementation in header:** [gb.h:4811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4811) · [LMX adapter: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12146)

Source: [gb.h:1011](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1011) · [LMX adapter: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12146)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1011 (gb: gb_sync_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1011) · [LMX adapter: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12146)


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

**Call shape [`gb_sync_init`](../os.lm2#L12155):**

```lm2
os\thread\gb\sync_init(input_s)
```

**Implementation in header:** [gb.h:4804](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4804) · [LMX adapter: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12146)

Source: [gb.h:1010](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1010) · [LMX adapter: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1010 (gb: gb_sync_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1010) · [LMX adapter: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12146)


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

**Call shape [`gb_sync_reach`](../os.lm2#L12142):**

```lm2
os\thread\gb\sync_reach(input_s)
```

<a id="worked-capi_d2e04f9d115524eb"></a>
**LMX example · `gb_sync_reach`**

Collect the inputs of `sync_reach` in one method description.

```lm2
ReadSyncReach:
    @os\thread\gb\gbSync: s
    return: os\thread\gb\i32
    run:
        return: os\thread\gb\sync_reach(s)
```

Calling `run` yields a `i32` value that another method of the same input type can receive.

**Implementation in header:** [gb.h:4840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4840) · [LMX adapter: os.lm2:12137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12137)

Source: [gb.h:1014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1014) · [LMX adapter: os.lm2:12137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12137)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1014 (gb: gb_sync_reach)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1014) · [LMX adapter: os.lm2:12137](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12137)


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

**Call shape [`gb_sync_reach_and_wait`](../os.lm2#L12160):**

```lm2
os\thread\gb\sync_reach_and_wait(input_s)
```

**Implementation in header:** [gb.h:4851](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4851) · [LMX adapter: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12146)

Source: [gb.h:1015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1015) · [LMX adapter: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1015 (gb: gb_sync_reach_and_wait)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1015) · [LMX adapter: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12146)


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

**Call shape [`gb_sync_release`](../os.lm2#L12165):**

```lm2
os\thread\gb\sync_release(input_s)
```

**Implementation in header:** [gb.h:4831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4831) · [LMX adapter: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12146)

Source: [gb.h:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1013) · [LMX adapter: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1013 (gb: gb_sync_release)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1013) · [LMX adapter: os.lm2:12146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12146)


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

**Call shape [`gb_sync_set_target`](../os.lm2#L11943):**

```lm2
os\thread\gb\sync_set_target(input_s input_count)
```

**Implementation in header:** [gb.h:4820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4820) · [LMX adapter: os.lm2:11937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11937)

Source: [gb.h:1012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1012) · [LMX adapter: os.lm2:11937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11937)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1012 (gb: gb_sync_set_target)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1012) · [LMX adapter: os.lm2:11937](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11937)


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

**Call shape [`gb_temp_arena_memory_begin`](../os.lm2#L2963):**

```lm2
os\gb\temp_arena_memory_begin(input_arena)
```

**Implementation in header:** [gb.h:5410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5410) · [LMX adapter: os.lm2:2958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2958)

Source: [gb.h:1187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1187) · [LMX adapter: os.lm2:2958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2958)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1187 (gb: gb_temp_arena_memory_begin)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1187) · [LMX adapter: os.lm2:2958](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2958)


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

**Call shape [`gb_temp_arena_memory_end`](../os.lm2#L2356):**

```lm2
os\gb\temp_arena_memory_end(input_tmp_mem)
```

**Implementation in header:** [gb.h:5418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5418) · [LMX adapter: os.lm2:2352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2352)

Source: [gb.h:1188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1188) · [LMX adapter: os.lm2:2352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2352)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1188 (gb: gb_temp_arena_memory_end)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1188) · [LMX adapter: os.lm2:2352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2352)


<a id="method-capi_c4106ad4f180cac5"></a>
## `gb_thread_current_id`

### Arguments

No arguments.

**LMX result type:** `u32`.

```c
GB_DEF u32 gb_thread_current_id ( void )
```

**Native result:** `u32`.

**Call shape [`gb_thread_current_id`](../os.lm2#L11991):**

```lm2
os\thread\gb\thread_current_id()
```

**Implementation in header:** [gb.h:4742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4742) · [LMX adapter: os.lm2:11986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11986)

Source: [gb.h:994](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-994) · [LMX adapter: os.lm2:11986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11986)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:994 (gb: gb_thread_current_id)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-994) · [LMX adapter: os.lm2:11986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11986)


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

**Call shape [`gb_thread_destroy`](../os.lm2#L12174):**

```lm2
os\thread\gb\thread_destroy(input_t)
```

**Implementation in header:** [gb.h:4670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4670) · [LMX adapter: os.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12170)

Source: [gb.h:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-989) · [LMX adapter: os.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12170)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:989 (gb: gb_thread_destroy)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-989) · [LMX adapter: os.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12170)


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

**Call shape [`gb_thread_init`](../os.lm2#L12179):**

```lm2
os\thread\gb\thread_init(input_t)
```

**Implementation in header:** [gb.h:4660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4660) · [LMX adapter: os.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12170)

Source: [gb.h:988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-988) · [LMX adapter: os.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12170)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:988 (gb: gb_thread_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-988) · [LMX adapter: os.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12170)


<a id="method-capi_56245a4511cc5950"></a>
## `gb_thread_is_running`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `const: @gbThread` | Thread object and its execution state. † |

**LMX result type:** `b32`.

```c
GB_DEF b32 gb_thread_is_running ( gbThread const * t )
```

**Native result:** `b32`.

**Call shape [`gb_thread_is_running`](../os.lm2#L12194):**

```lm2
os\thread\gb\thread_is_running(input_t)
```

**Implementation in header:** [gb.h:4740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4740) · [LMX adapter: os.lm2:12189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12189)

Source: [gb.h:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-993) · [LMX adapter: os.lm2:12189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12189)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:993 (gb: gb_thread_is_running)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-993) · [LMX adapter: os.lm2:12189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12189)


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

**Call shape [`gb_thread_join`](../os.lm2#L12184):**

```lm2
os\thread\gb\thread_join(input_t)
```

**Implementation in header:** [gb.h:4726](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4726) · [LMX adapter: os.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12170)

Source: [gb.h:992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-992) · [LMX adapter: os.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12170)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:992 (gb: gb_thread_join)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-992) · [LMX adapter: os.lm2:12170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-12170)


<a id="method-capi_3382350793807fd4"></a>
## `gb_thread_set_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@gbThread` | Thread object and its execution state. † |
| `name` | `const: @char` | Human-readable thread name assigned for diagnostics. † |

```c
GB_DEF void gb_thread_set_name ( gbThread * t , char const * name )
```

**Native result:** `void`.

**Call shape [`gb_thread_set_name`](../os.lm2#L11954):**

```lm2
os\thread\gb\thread_set_name(input_t input_name)
```

**Implementation in header:** [gb.h:4768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4768) · [LMX adapter: os.lm2:11948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11948)

Source: [gb.h:995](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-995) · [LMX adapter: os.lm2:11948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11948)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:995 (gb: gb_thread_set_name)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-995) · [LMX adapter: os.lm2:11948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11948)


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

**Call shape [`gb_thread_start`](../os.lm2#L11967):**

```lm2
os\thread\gb\thread_start(input_t input_proc input_data)
```

**Implementation in header:** [gb.h:4697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4697) · [LMX adapter: os.lm2:11959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11959)

Source: [gb.h:990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-990) · [LMX adapter: os.lm2:11959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11959)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:990 (gb: gb_thread_start)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-990) · [LMX adapter: os.lm2:11959](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11959)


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

**Call shape [`gb_thread_start_with_stack`](../os.lm2#L11982):**

```lm2
os\thread\gb\thread_start_with_stack(input_t input_proc input_data input_stack_size)
```

**Implementation in header:** [gb.h:4699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4699) · [LMX adapter: os.lm2:11972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11972)

Source: [gb.h:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-991) · [LMX adapter: os.lm2:11972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11972)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:991 (gb: gb_thread_start_with_stack)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-991) · [LMX adapter: os.lm2:11972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-11972)


<a id="method-capi_fe7bf01dad07fbb7"></a>
## `gb_time_now`

### Arguments

No arguments.

**LMX result type:** `f64`.

```c
GB_DEF f64 gb_time_now ( void )
```

**Native result:** `f64`.

**Call shape [`gb_time_now`](../os.lm2#L14530):**

```lm2
os\time\gb\time_now()
```

**Implementation in header — source variants:** [gb.h:8719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8719) · [LMX adapter: os.lm2:14525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14525) · [gb.h:8752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8752) · [LMX adapter: os.lm2:14525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14525)

Source: [gb.h:2119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2119) · [LMX adapter: os.lm2:14525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14525)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2119 (gb: gb_time_now)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2119) · [LMX adapter: os.lm2:14525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-14525)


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

**Call shape [`gb_u64_to_str`](../os.lm2#L2886):**

```lm2
os\gb\u64_to_str(input_value input_string input_base)
```

**Implementation in header:** [gb.h:6429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6429) · [LMX adapter: os.lm2:2878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2878)

Source: [gb.h:1393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1393) · [LMX adapter: os.lm2:2878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2878)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1393 (gb: gb_u64_to_str)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1393) · [LMX adapter: os.lm2:2878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2878)


<a id="method-capi_e830254c2dc3628b"></a>
## `gb_ucs2_to_utf8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@u8` | Destination for UTF-8 encoded bytes and the terminating zero. † |
| `len` | `isize` | Capacity of the UTF-8 destination in bytes. † |
| `str` | `const: @u16` | Zero-terminated sequence of 16-bit character units to encode as UTF-8. † |

**LMX result type:** `@u8`.

```c
GB_DEF u8 * gb_ucs2_to_utf8 ( u8 * buffer , isize len , u16 const * str )
```

**Native result:** `u8 *`.

**Call shape [`gb_ucs2_to_utf8`](../os.lm2#L2873):**

```lm2
os\gb\ucs2_to_utf8(input_buffer input_len input_str)
```

**Implementation in header:** [gb.h:6810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6810) · [LMX adapter: os.lm2:2864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2864)

Source: [gb.h:1408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1408) · [LMX adapter: os.lm2:2864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2864)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1408 (gb: gb_ucs2_to_utf8)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1408) · [LMX adapter: os.lm2:2864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2864)


<a id="method-capi_17c6a93c9c3793df"></a>
## `gb_ucs2_to_utf8_buf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @u16` | Zero-terminated sequence of 16-bit character units to encode as UTF-8. † |

**LMX result type:** `@u8`.

```c
GB_DEF u8 * gb_ucs2_to_utf8_buf ( u16 const * str )
```

**Native result:** `u8 *`.

**Call shape [`gb_ucs2_to_utf8_buf`](../os.lm2#L3033):**

```lm2
os\gb\ucs2_to_utf8_buf(input_str)
```

**Implementation in header:** [gb.h:6854](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6854) · [LMX adapter: os.lm2:3028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3028)

Source: [gb.h:1410](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1410) · [LMX adapter: os.lm2:3028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3028)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1410 (gb: gb_ucs2_to_utf8_buf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1410) · [LMX adapter: os.lm2:3028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3028)


<a id="method-capi_2d35e76072c95fdd"></a>
## `gb_unset_env`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const: @char` | Environment-variable name to assign or remove. † |

```c
GB_DEF void gb_unset_env ( char const * name )
```

**Native result:** `void`.

**Call shape [`gb_unset_env`](../os.lm2#L2174):**

```lm2
os\gb\unset_env(input_name)
```

**Implementation in header:** [gb.h:8993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8993) · [LMX adapter: os.lm2:2170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2170)

Source: [gb.h:2151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2151) · [LMX adapter: os.lm2:2170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2170)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2151 (gb: gb_unset_env)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2151) · [LMX adapter: os.lm2:2170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2170)


<a id="method-capi_21eb697661654123"></a>
## `gb_utc_time_now`

### Arguments

No arguments.

**LMX result type:** `u64`.

```c
GB_DEF u64 gb_utc_time_now ( void )
```

**Native result:** `u64`.

**Call shape [`gb_utc_time_now`](../os.lm2#L2909):**

```lm2
os\gb\utc_time_now()
```

**Implementation in header — source variants:** [gb.h:8734](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8734) · [LMX adapter: os.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2898) · [gb.h:8778](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8778) · [LMX adapter: os.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2898)

Source: [gb.h:2120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2120) · [LMX adapter: os.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2898)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2120 (gb: gb_utc_time_now)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2120) · [LMX adapter: os.lm2:2898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2898)


<a id="method-capi_b6b84074b4d9a383"></a>
## `gb_utf8_codepoint_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @u8` | UTF-8 byte sequence to inspect, decode or count. † |
| `str_len` | `isize` | Length or extent of the data referenced by `str`. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_utf8_codepoint_size ( u8 const * str , isize str_len )
```

**Native result:** `isize`.

**Call shape [`gb_utf8_codepoint_size`](../text.lm2#L10020):**

```lm2
text\unicode\gb\utf8_codepoint_size(input_str input_str_len)
```

**Implementation in header:** [gb.h:6958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6958) · [LMX adapter: text.lm2:10013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10013)

Source: [gb.h:1414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1414) · [LMX adapter: text.lm2:10013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10013)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1414 (gb: gb_utf8_codepoint_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1414) · [LMX adapter: text.lm2:10013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10013)


<a id="method-capi_9b8bf49592e22b60"></a>
## `gb_utf8_decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @u8` | UTF-8 byte sequence to inspect, decode or count. † |
| `str_len` | `isize` | Length or extent of the data referenced by `str`. † |
| `codepoint` | `@Rune` | Receives the Unicode code point decoded from the first UTF-8 sequence. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_utf8_decode ( u8 const * str , isize str_len , Rune * codepoint )
```

**Native result:** `isize`.

**Call shape [`gb_utf8_decode`](../text.lm2#L10034):**

```lm2
text\unicode\gb\utf8_decode(input_str input_str_len input_codepoint)
```

**Implementation in header:** [gb.h:6894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6894) · [LMX adapter: text.lm2:10025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10025)

Source: [gb.h:1413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1413) · [LMX adapter: text.lm2:10025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10025)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1413 (gb: gb_utf8_decode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1413) · [LMX adapter: text.lm2:10025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10025)


<a id="method-capi_8527b4eb59ec7881"></a>
## `gb_utf8_encode_rune`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@[]u8` | Destination with room for up to four UTF-8 bytes encoding one code point. † |
| `r` | `Rune` | Unicode code point to encode as UTF-8. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_utf8_encode_rune ( u8 buf [ 4 ] , Rune r )
```

**Native result:** `isize`.

**Call shape [`gb_utf8_encode_rune`](../text.lm2#L10046):**

```lm2
text\unicode\gb\utf8_encode_rune(input_buf input_r)
```

**Implementation in header:** [gb.h:6967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6967) · [LMX adapter: text.lm2:10039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10039)

Source: [gb.h:1415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1415) · [LMX adapter: text.lm2:10039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10039)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1415 (gb: gb_utf8_encode_rune)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1415) · [LMX adapter: text.lm2:10039](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10039)


<a id="method-capi_842915c2c0b900ee"></a>
## `gb_utf8_strlen`

/////////////////////////////////////////////////////////////

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @u8` | UTF-8 byte sequence to inspect, decode or count. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_utf8_strlen ( u8 const * str )
```

**Native result:** `isize`.

**Call shape [`gb_utf8_strlen`](../text.lm2#L10057):**

```lm2
text\unicode\gb\utf8_strlen(input_str)
```

<details>
<summary>Details from the library documentation</summary>

UTF-8 Handling

NOTE(bill): Does not check if utf-8 string is valid

</details>

**Implementation in header:** [gb.h:6115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6115) · [LMX adapter: text.lm2:10051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10051)

Source: [gb.h:1396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1396) · [LMX adapter: text.lm2:10051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10051) · [gb.h:1403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1403) · [LMX adapter: text.lm2:10051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10051)

**Further reading:** [DevDocs: strlen (related C operation)](https://devdocs.io/c/string/byte/strlen) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1403 (gb: gb_utf8_strlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1403) · [LMX adapter: text.lm2:10051](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10051)


<a id="method-capi_9ca4fb80693dddb9"></a>
## `gb_utf8_strnlen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @u8` | UTF-8 byte sequence to inspect, decode or count. † |
| `max_len` | `isize` | Maximum number of input bytes to inspect. † |

**LMX result type:** `isize`.

```c
GB_DEF isize gb_utf8_strnlen ( u8 const * str , isize max_len )
```

**Native result:** `isize`.

**Call shape [`gb_utf8_strnlen`](../text.lm2#L10009):**

```lm2
text\unicode\gb\utf8_strnlen(input_str input_max_len)
```

**Implementation in header:** [gb.h:6131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6131) · [LMX adapter: text.lm2:10002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10002)

Source: [gb.h:1404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1404) · [LMX adapter: text.lm2:10002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10002)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1404 (gb: gb_utf8_strnlen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1404) · [LMX adapter: text.lm2:10002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10002)


<a id="method-capi_06ef0a0dbb1f479c"></a>
## `gb_utf8_to_ucs2`

/////////////////////////////////////////////////////////////

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@u16` | Destination for 16-bit character units and their terminating zero. † |
| `len` | `isize` | Capacity of the destination measured in 16-bit character units. † |
| `str` | `const: @u8` | Zero-terminated UTF-8 text to decode into 16-bit character units. † |

**LMX result type:** `@u16`.

```c
GB_DEF u16 * gb_utf8_to_ucs2 ( u16 * buffer , isize len , u8 const * str )
```

**Native result:** `u16 *`.

**Call shape [`gb_utf8_to_ucs2`](../text.lm2#L9997):**

```lm2
text\unicode\gb\utf8_to_ucs2(input_buffer input_len input_str)
```

<details>
<summary>Details from the library documentation</summary>

Windows UTF-8 Handling

</details>

**Implementation in header:** [gb.h:6746](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6746) · [LMX adapter: text.lm2:9987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9987)

Source: [gb.h:6739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6739) · [LMX adapter: text.lm2:9987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9987) · [gb.h:1407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1407) · [LMX adapter: text.lm2:9987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1407 (gb: gb_utf8_to_ucs2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1407) · [LMX adapter: text.lm2:9987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9987)


<a id="method-capi_e69b748cc1d51c04"></a>
## `gb_utf8_to_ucs2_buf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @u8` | Zero-terminated UTF-8 text to decode into 16-bit character units. † |

**LMX result type:** `@u16`.

```c
GB_DEF u16 * gb_utf8_to_ucs2_buf ( u8 const * str )
```

**Native result:** `u16 *`.

**Call shape [`gb_utf8_to_ucs2_buf`](../text.lm2#L10066):**

```lm2
text\unicode\gb\utf8_to_ucs2_buf(input_str)
```

**Implementation in header:** [gb.h:6849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-6849) · [LMX adapter: text.lm2:10061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10061)

Source: [gb.h:1409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1409) · [LMX adapter: text.lm2:10061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10061)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1409 (gb: gb_utf8_to_ucs2_buf)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1409) · [LMX adapter: text.lm2:10061](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-10061)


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

**Call shape [`gb_video_mode`](../os.lm2#L2429):**

```lm2
os\gb\video_mode(input_width input_height input_bits_per_pixel)
```

**Implementation in header:** [gb.h:10763](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10763) · [LMX adapter: os.lm2:2422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2422)

Source: [gb.h:2495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2495) · [LMX adapter: os.lm2:2422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2422)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2495 (gb: gb_video_mode)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2495) · [LMX adapter: os.lm2:2422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2422)


<a id="method-capi_8279e7a9a52a15c4"></a>
## `gb_video_mode_get_desktop`

### Arguments

No arguments.

**LMX result type:** `gbVideoMode`.

```c
GB_DEF gbVideoMode gb_video_mode_get_desktop ( void )
```

**Native result:** `gbVideoMode`.

**Call shape [`gb_video_mode_get_desktop`](../os.lm2#L2895):**

```lm2
os\gb\video_mode_get_desktop()
```

<a id="worked-capi_8279e7a9a52a15c4"></a>
**LMX example · `gb_video_mode_get_desktop`**

Collect the inputs of `video_mode_get_desktop` in one method description.

```lm2
ReadVideoModeGetDesktop:
    return: os\gb\gbVideoMode
    run:
        return: os\gb\video_mode_get_desktop()
```

Calling `run` yields a `gbVideoMode` value that another method of the same input type can receive.

**Implementation in header — source variants:** [gb.h:9941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9941) · [LMX adapter: os.lm2:2890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2890) · [gb.h:10728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10728) · [LMX adapter: os.lm2:2890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2890)

Source: [gb.h:2497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2497) · [LMX adapter: os.lm2:2890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2890)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2497 (gb: gb_video_mode_get_desktop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2497) · [LMX adapter: os.lm2:2890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2890)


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

**Call shape [`gb_video_mode_get_fullscreen_modes`](../os.lm2#L2859):**

```lm2
os\gb\video_mode_get_fullscreen_modes(input_modes input_max_mode_count)
```

**Implementation in header — source variants:** [gb.h:9947](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-9947) · [LMX adapter: os.lm2:2852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2852) · [gb.h:10736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10736) · [LMX adapter: os.lm2:2852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2852)

Source: [gb.h:2498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2498) · [LMX adapter: os.lm2:2852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2852)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2498 (gb: gb_video_mode_get_fullscreen_modes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2498) · [LMX adapter: os.lm2:2852](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2852)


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

**Call shape [`gb_video_mode_is_valid`](../os.lm2#L2378):**

```lm2
os\gb\video_mode_is_valid(input_mode)
```

<a id="worked-capi_c9110a952cdb67a9"></a>
**LMX example · `gb_video_mode_is_valid`**

Collect the inputs of `video_mode_is_valid` in one method description.

```lm2
ReadVideoModeIsValid:
    os\gb\gbVideoMode: mode
    return: os\gb\b32
    run:
        return: os\gb\video_mode_is_valid(mode)
```

Calling `run` yields a `b32` value that another method of the same input type can receive.

**Implementation in header:** [gb.h:10771](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-10771) · [LMX adapter: os.lm2:2373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2373)

Source: [gb.h:2496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2496) · [LMX adapter: os.lm2:2373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2373)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2496 (gb: gb_video_mode_is_valid)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2496) · [LMX adapter: os.lm2:2373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2373)


<a id="method-capi_513f092ec8b81038"></a>
## `gb_virtual_memory`

/////////////////////////////////////////////////////////////

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | Base address of the virtual-memory region represented by the returned descriptor. † |
| `size` | `isize` | Size in bytes of the virtual-memory region to describe, allocate or retain. † |

**LMX result type:** `gbVirtualMemory`.

```c
GB_DEF gbVirtualMemory gb_virtual_memory ( void * data , isize size )
```

**Native result:** `gbVirtualMemory`.

**Call shape [`gb_virtual_memory`](../os.lm2#L5185):**

```lm2
os\memory\gb\virtual_memory(input_data input_size)
```

<details>
<summary>Details from the library documentation</summary>

Virtual Memory

</details>

**Implementation in header:** [gb.h:5181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5181) · [LMX adapter: os.lm2:5177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5177)

Source: [gb.h:5175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5175) · [LMX adapter: os.lm2:5177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5177) · [gb.h:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1068) · [LMX adapter: os.lm2:5177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5177)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1068 (gb: gb_virtual_memory)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1068) · [LMX adapter: os.lm2:5177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5177)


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

**Call shape [`gb_virtual_memory_page_size`](../os.lm2#L5420):**

```lm2
os\memory\gb\virtual_memory_page_size(input_alignment_out)
```

**Implementation in header — source variants:** [gb.h:5238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5238) · [LMX adapter: os.lm2:5415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5415) · [gb.h:5285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5285) · [LMX adapter: os.lm2:5415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5415)

Source: [gb.h:1073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1073) · [LMX adapter: os.lm2:5415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5415)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1073 (gb: gb_virtual_memory_page_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1073) · [LMX adapter: os.lm2:5415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5415)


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

**Call shape [`gb_vm_alloc`](../os.lm2#L2606):**

```lm2
os\gb\vm_alloc(input_addr input_size)
```

**Implementation in header — source variants:** [gb.h:5190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5190) · [LMX adapter: os.lm2:2599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2599) · [gb.h:5251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5251) · [LMX adapter: os.lm2:2599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2599)

Source: [gb.h:1069](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1069) · [LMX adapter: os.lm2:2599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2599)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1069 (gb: gb_vm_alloc)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1069) · [LMX adapter: os.lm2:2599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2599)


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

**Call shape [`gb_vm_free`](../os.lm2#L2400):**

```lm2
os\gb\vm_free(input_vm)
```

**Implementation in header — source variants:** [gb.h:5198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5198) · [LMX adapter: os.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2395) · [gb.h:5259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5259) · [LMX adapter: os.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2395)

Source: [gb.h:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1070) · [LMX adapter: os.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2395)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1070 (gb: gb_vm_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1070) · [LMX adapter: os.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2395)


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

**Call shape [`gb_vm_purge`](../os.lm2#L2405):**

```lm2
os\gb\vm_purge(input_vm)
```

**Implementation in header — source variants:** [gb.h:5232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5232) · [LMX adapter: os.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2395) · [gb.h:5280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5280) · [LMX adapter: os.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2395)

Source: [gb.h:1072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1072) · [LMX adapter: os.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2395)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1072 (gb: gb_vm_purge)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1072) · [LMX adapter: os.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2395)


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

**Call shape [`gb_vm_trim`](../os.lm2#L2560):**

```lm2
os\gb\vm_trim(input_vm input_lead_size input_size)
```

**Implementation in header — source variants:** [gb.h:5216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5216) · [LMX adapter: os.lm2:2552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2552) · [gb.h:5264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5264) · [LMX adapter: os.lm2:2552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2552)

Source: [gb.h:1071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1071) · [LMX adapter: os.lm2:2552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2552)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1071 (gb: gb_vm_trim)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1071) · [LMX adapter: os.lm2:2552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2552)


<a id="method-capi_477df23ada38cdb7"></a>
## `gb_yield`

### Arguments

No arguments.

```c
GB_DEF void gb_yield ( void )
```

**Native result:** `void`.

**Call shape [`gb_yield`](../os.lm2#L2931):**

```lm2
os\gb\yield()
```

**Implementation in header:** [gb.h:8976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8976) · [LMX adapter: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2912)

Source: [gb.h:2149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2149) · [LMX adapter: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2912)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2149 (gb: gb_yield)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2149) · [LMX adapter: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2912)


<a id="method-capi_b8d5d5bcb3d52dc2"></a>
## `gb_yield_thread`

Fences

### Arguments

No arguments.

```c
GB_DEF void gb_yield_thread ( void )
```

**Native result:** `void`.

**Call shape [`gb_yield_thread`](../os.lm2#L2937):**

```lm2
os\gb\yield_thread()
```

**Implementation in header:** [gb.h:4539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4539) · [LMX adapter: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2912)

Source: [gb.h:913](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-913) · [LMX adapter: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2912) · [gb.h:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-914) · [LMX adapter: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2912)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:914 (gb: gb_yield_thread)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-914) · [LMX adapter: os.lm2:2912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2912)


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

**Call shape [`gb_zero_size`](../os.lm2#L2644):**

```lm2
os\gb\zero_size(input_ptr input_size)
```

**Implementation in header:** [gb.h:3655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3655) · [LMX adapter: os.lm2:2638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2638)

Source: [gb.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-810) · [LMX adapter: os.lm2:2638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2638)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:810 (gb: gb_zero_size)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-810) · [LMX adapter: os.lm2:2638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-2638)
