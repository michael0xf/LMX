# core_helpers:tlsf — method reference

Pinned source version: `3.1 header API; pinned snapshot 2020-03-29`. License: BSD-3-Clause.

<a id="example"></a>
## LMX example · `tlsf_align_size`

Ask TLSF how to align the address of a memory pool.

```lm2
PoolAlignment:
    return: size_t
    run:
        return: os\memory\tlsf\tlsf_align_size()
```

The required alignment is 4 or 8 bytes depending on word size. The starting address must be divisible by that value.

[`tlsf_align_size`](#method-capi_3fc7eeb5bb58776d)

## Practical examples

- [Resize an allocation inside a private pool](#scenario-more_systems_tlsf_resize)

## Function examples

[`tlsf_check`](#worked-capi_6cd6e0531a558856) · [`tlsf_size`](#worked-capi_3d226a183b34852d)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_a4a44249e1e80267"></a>
## `tlsf_add_pool`

Add/remove memory pools.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tlsf` | `tlsf_t` | Allocator control object holding the free-list indexes and registered memory pools. † |
| `mem` | `@` | Aligned backing storage to register as an additional allocation pool. † |
| `bytes` | `size_t` | Amount of data measured in bytes. † |

**LMX result type:** `pool_t`.

```c
pool_t tlsf_add_pool ( tlsf_t tlsf , void * mem , size_t bytes )
```

**Native result:** `pool_t`.

**Call shape [`tlsf_add_pool`](../os.lm2#L5610):**

```lm2
os\memory\tlsf\tlsf_add_pool(input_tlsf input_mem input_bytes)
```

**C implementation:** [tlsf.c:980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-980)

Source: [tlsf.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-58) · [LMX adapter: os.lm2:5600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5600) · [tlsf.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-59) · [LMX adapter: os.lm2:5600](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5600)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_3fc7eeb5bb58776d"></a>
## `tlsf_align_size`

### Arguments

No arguments.

**LMX result type:** `size_t`.

```c
size_t tlsf_align_size ( void )
```

**Native result:** `size_t`.

**LMX example:**

```lm2
os\memory\tlsf\tlsf_align_size()
```

Expected result — `8`.

**Call shape [`tlsf_align_size`](../os.lm2#L5663):**

```lm2
os\memory\tlsf\tlsf_align_size()
```

**C implementation:** [tlsf.c:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-950)

Source: [tlsf.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-73) · [LMX adapter: os.lm2:5658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5658)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_77116bb8edac684c"></a>
## `tlsf_alloc_overhead`

### Arguments

No arguments.

**LMX result type:** `size_t`.

```c
size_t tlsf_alloc_overhead ( void )
```

**Native result:** `size_t`.

**Call shape [`tlsf_alloc_overhead`](../os.lm2#L5668):**

```lm2
os\memory\tlsf\tlsf_alloc_overhead()
```

**C implementation:** [tlsf.c:975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-975)

Source: [tlsf.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-77) · [LMX adapter: os.lm2:5658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5658)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_f0d9f2e58c0cf353"></a>
## `tlsf_block_size`

Returns internal block size, not original request size

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `@` | Allocated block whose internal usable block size is requested. † |

**LMX result type:** `size_t`.

```c
size_t tlsf_block_size ( void * ptr )
```

**Native result:** `size_t`.

**Call shape [`tlsf_block_size`](../os.lm2#L5732):**

```lm2
os\memory\tlsf\tlsf_block_size(input_ptr)
```

**C implementation:** [tlsf.c:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-921)

Source: [tlsf.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-68) · [LMX adapter: os.lm2:5726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5726) · [tlsf.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-69) · [LMX adapter: os.lm2:5726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5726)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_f0d9dcc7295e2083"></a>
## `tlsf_block_size_max`

### Arguments

No arguments.

**LMX result type:** `size_t`.

```c
size_t tlsf_block_size_max ( void )
```

**Native result:** `size_t`.

**Call shape [`tlsf_block_size_max`](../os.lm2#L5673):**

```lm2
os\memory\tlsf\tlsf_block_size_max()
```

**C implementation:** [tlsf.c:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-960)

Source: [tlsf.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-75) · [LMX adapter: os.lm2:5658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5658)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_7cae2946c705ca8a"></a>
## `tlsf_block_size_min`

### Arguments

No arguments.

**LMX result type:** `size_t`.

```c
size_t tlsf_block_size_min ( void )
```

**Native result:** `size_t`.

**Call shape [`tlsf_block_size_min`](../os.lm2#L5678):**

```lm2
os\memory\tlsf\tlsf_block_size_min()
```

**C implementation:** [tlsf.c:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-955)

Source: [tlsf.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-74) · [LMX adapter: os.lm2:5658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5658)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_6cd6e0531a558856"></a>
## `tlsf_check`

Returns nonzero if any internal consistency check fails.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tlsf` | `tlsf_t` | Allocator control object holding the free-list indexes and registered memory pools. † |

**LMX result type:** `int`.

```c
int tlsf_check ( tlsf_t tlsf )
```

**Native result:** `int`.

**Call shape [`tlsf_check`](../os.lm2#L5753):**

```lm2
os\memory\tlsf\tlsf_check(input_tlsf)
```

<a id="worked-capi_6cd6e0531a558856"></a>
**LMX example · `tlsf_check`**

Compare the result of `tlsf_check` with a reference value `expected` of the same type.

```lm2
int: observed := os\memory\tlsf\tlsf_check(tlsf)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [tlsf.c:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-844)

Source: [tlsf.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-82) · [LMX adapter: os.lm2:5747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5747) · [tlsf.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-83) · [LMX adapter: os.lm2:5747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5747)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_dbe1c9de6b052ea6"></a>
## `tlsf_check_pool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `pool_t` | Registered memory-pool region whose blocks are checked, removed or visited. † |

**LMX result type:** `int`.

```c
int tlsf_check_pool ( pool_t pool )
```

**Native result:** `int`.

**Call shape [`tlsf_check_pool`](../os.lm2#L5711):**

```lm2
os\memory\tlsf\tlsf_check_pool(input_pool)
```

**C implementation:** [tlsf.c:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-932)

Source: [tlsf.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-84) · [LMX adapter: os.lm2:5706](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5706)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_1ee0a5cb384c014b"></a>
## `tlsf_create`

Create/destroy a memory pool.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `@` | Caller-provided storage for the allocator's control structure. † |

**LMX result type:** `tlsf_t`.

```c
tlsf_t tlsf_create ( void * mem )
```

**Native result:** `tlsf_t`.

**Call shape [`tlsf_create`](../os.lm2#L5722):**

```lm2
os\memory\tlsf\tlsf_create(input_mem)
```

**C implementation:** [tlsf.c:1076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1076)

Source: [tlsf.h:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-52) · [LMX adapter: os.lm2:5716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5716) · [tlsf.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-53) · [LMX adapter: os.lm2:5716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5716)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_2240c27fdeb3c84b"></a>
## `tlsf_create_with_pool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `@` | Caller-provided storage containing both allocator control data and its initial pool. † |
| `bytes` | `size_t` | Amount of data measured in bytes. † |

**LMX result type:** `tlsf_t`.

```c
tlsf_t tlsf_create_with_pool ( void * mem , size_t bytes )
```

**Native result:** `tlsf_t`.

**Call shape [`tlsf_create_with_pool`](../os.lm2#L5573):**

```lm2
os\memory\tlsf\tlsf_create_with_pool(input_mem input_bytes)
```

**C implementation:** [tlsf.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1097)

Source: [tlsf.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-54) · [LMX adapter: os.lm2:5566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5566)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

<a id="scenario-more_systems_tlsf_resize"></a>
**Resize an allocation inside a private pool**

Give TLSF 8192 bytes and store a message in a small allocation. A pool is a memory region from which the allocator supplies individual blocks.

```lm3
include: "../bindings/os.lm2"
include: "../bindings/standard.lm2"

MoreSystemsTlsfResize:
    return: int
    run:
        @: storage := Standard\malloc(8192)
        Standard\assert(storage != 0)
        os\memory\tlsf\tlsf_t: pool := os\memory\tlsf\tlsf_create_with_pool(storage 8192)
        Standard\assert(pool != 0)
        @char: text := os\memory\tlsf\tlsf_malloc(pool 16)
        Standard\assert(text != 0)
        Standard\memcpy(text "saved message" 14)
        @char: larger := os\memory\tlsf\tlsf_realloc(pool text 128)
        Standard\assert(larger != 0 && Standard\strcmp(larger "saved message") = 0)
        Standard\assert(os\memory\tlsf\tlsf_block_size(larger) >= 128)
        os\memory\tlsf\tlsf_free(pool larger)
        Standard\assert(os\memory\tlsf\tlsf_check(pool) = 0)
        os\memory\tlsf\tlsf_destroy(pool)
        Standard\free(storage)
        Standard\puts("TLSF: message preserved after growth")
        return: 0
```

Growing the allocation to 128 bytes preserves the message. After freeing it, the pool consistency check reports no errors.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tlsf_resize.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tlsf_resize.lm3&lang=en&ref=main#line-1)


<a id="method-capi_7f5bb61fc008155c"></a>
## `tlsf_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tlsf` | `tlsf_t` | Allocator control object holding the free-list indexes and registered memory pools. † |

```c
void tlsf_destroy ( tlsf_t tlsf )
```

**Native result:** `void`.

**Call shape [`tlsf_destroy`](../os.lm2#L5770):**

```lm2
os\memory\tlsf\tlsf_destroy(input_tlsf)
```

**C implementation:** [tlsf.c:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1104)

Source: [tlsf.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-55) · [LMX adapter: os.lm2:5766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5766)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_31a02f439095fba3"></a>
## `tlsf_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tlsf` | `tlsf_t` | Allocator control object holding the free-list indexes and registered memory pools. † |
| `ptr` | `@` | Allocated block to return to this allocator. † |

```c
void tlsf_free ( tlsf_t tlsf , void * ptr )
```

**Native result:** `void`.

**Call shape [`tlsf_free`](../os.lm2#L5595):**

```lm2
os\memory\tlsf\tlsf_free(input_tlsf input_ptr)
```

**C implementation:** [tlsf.c:1180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1180)

Source: [tlsf.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-66) · [LMX adapter: os.lm2:5589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5589)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_1444dfad5bbe19a9"></a>
## `tlsf_get_pool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tlsf` | `tlsf_t` | Allocator control object holding the free-list indexes and registered memory pools. † |

**LMX result type:** `pool_t`.

```c
pool_t tlsf_get_pool ( tlsf_t tlsf )
```

**Native result:** `pool_t`.

**Call shape [`tlsf_get_pool`](../os.lm2#L5762):**

```lm2
os\memory\tlsf\tlsf_get_pool(input_tlsf)
```

**C implementation:** [tlsf.c:1110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1110)

Source: [tlsf.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-56) · [LMX adapter: os.lm2:5757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5757)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_461df9bc6b916efa"></a>
## `tlsf_malloc`

malloc/memalign/realloc/free replacements.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tlsf` | `tlsf_t` | Allocator control object holding the free-list indexes and registered memory pools. † |
| `bytes` | `size_t` | Amount of data measured in bytes. † |

**LMX result type:** `@`.

```c
void * tlsf_malloc ( tlsf_t tlsf , size_t bytes )
```

**Native result:** `void *`.

**Call shape [`tlsf_malloc`](../os.lm2#L5640):**

```lm2
os\memory\tlsf\tlsf_malloc(input_tlsf input_bytes)
```

**C implementation:** [tlsf.c:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1115)

Source: [tlsf.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-62) · [LMX adapter: os.lm2:5632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5632) · [tlsf.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-63) · [LMX adapter: os.lm2:5632](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5632)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_95e289a10228409f"></a>
## `tlsf_memalign`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tlsf` | `tlsf_t` | Allocator control object holding the free-list indexes and registered memory pools. † |
| `align` | `size_t` | Required power-of-two byte alignment of the returned allocation. † |
| `bytes` | `size_t` | Amount of data measured in bytes. † |

**LMX result type:** `@`.

```c
void * tlsf_memalign ( tlsf_t tlsf , size_t align , size_t bytes )
```

**Native result:** `void *`.

**Call shape [`tlsf_memalign`](../os.lm2#L5654):**

```lm2
os\memory\tlsf\tlsf_memalign(input_tlsf input_align input_bytes)
```

**C implementation:** [tlsf.c:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1123)

Source: [tlsf.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-64) · [LMX adapter: os.lm2:5645](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5645)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_2bbccca5cf0ba6e6"></a>
## `tlsf_pool_overhead`

* Overhead of the TLSF structures in a given memory block passed to * tlsf_add_pool, equal to the overhead of a free block and the * sentinel block.

### Arguments

No arguments.

**LMX result type:** `size_t`.

```c
size_t tlsf_pool_overhead ( void )
```

**Native result:** `size_t`.

**Call shape [`tlsf_pool_overhead`](../os.lm2#L5685):**

```lm2
os\memory\tlsf\tlsf_pool_overhead()
```

**C implementation:** [tlsf.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-970)

Source: [tlsf.c:965](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-965) · [tlsf.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-76) · [LMX adapter: os.lm2:5658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5658)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_c81c88dc3c771f71"></a>
## `tlsf_realloc`

* The TLSF block information provides us with enough information to * provide a reasonably intelligent implementation of realloc, growing or * shrinking the currently allocated block as required. * * This routine handles the somewhat esoteric edge cases of realloc: * - a non-zero size with a null pointer will behave like malloc * - a zero size with a non-null pointer will behave like free * - a request that cannot be satisfied will leave the original buffer * untouched * - an extended buffer size will leave the newly-allocated area with * contents undefined

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tlsf` | `tlsf_t` | Allocator control object holding the free-list indexes and registered memory pools. † |
| `ptr` | `@` | Existing allocated block to resize, or null to request a new allocation. † |
| `size` | `size_t` | Requested new payload size in bytes; zero releases a non-null block. † |

**LMX result type:** `@`.

```c
void * tlsf_realloc ( tlsf_t tlsf , void * ptr , size_t size )
```

**Native result:** `void *`.

**Call shape [`tlsf_realloc`](../os.lm2#L5627):**

```lm2
os\memory\tlsf\tlsf_realloc(input_tlsf input_ptr input_size)
```

**C implementation:** [tlsf.c:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1208)

Source: [tlsf.c:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1195) · [tlsf.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-65) · [LMX adapter: os.lm2:5614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5614)

**Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_d7ec2c6ba1a89a6f"></a>
## `tlsf_remove_pool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tlsf` | `tlsf_t` | Allocator control object holding the free-list indexes and registered memory pools. † |
| `pool` | `pool_t` | Registered memory-pool region whose blocks are checked, removed or visited. † |

```c
void tlsf_remove_pool ( tlsf_t tlsf , pool_t pool )
```

**Native result:** `void`.

**Call shape [`tlsf_remove_pool`](../os.lm2#L5584):**

```lm2
os\memory\tlsf\tlsf_remove_pool(input_tlsf input_pool)
```

**C implementation:** [tlsf.c:1029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1029)

Source: [tlsf.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-60) · [LMX adapter: os.lm2:5578](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5578)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_3d226a183b34852d"></a>
## `tlsf_size`

Overheads/limits of internal structures.

### Arguments

No arguments.

**LMX result type:** `size_t`.

```c
size_t tlsf_size ( void )
```

**Native result:** `size_t`.

**Call shape [`tlsf_size`](../os.lm2#L5691):**

```lm2
os\memory\tlsf\tlsf_size()
```

<a id="worked-capi_3d226a183b34852d"></a>
**LMX example · `tlsf_size`**

Compare the result of `tlsf_size` with a threshold of 16, including the boundary.

```lm2
size_t: measured := os\memory\tlsf\tlsf_size()
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

<details>
<summary>Details from the library documentation</summary>

* Size of the TLSF structures in a given memory block passed to
* tlsf_create, equal to the size of a control_t

</details>

**C implementation:** [tlsf.c:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-945)

Source: [tlsf.c:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-941) · [tlsf.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-71) · [LMX adapter: os.lm2:5658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5658) · [tlsf.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-72) · [LMX adapter: os.lm2:5658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5658)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_d07765b0f992f17d"></a>
## `tlsf_walk_pool`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `pool_t` | Registered memory-pool region whose blocks are checked, removed or visited. † |
| `walker` | `tlsf_walker` | Callback receiving each pool block's address, size and allocation status. † |
| `user` | `@` | Application context forwarded to the block-walking callback. † |

```c
void tlsf_walk_pool ( pool_t pool , tlsf_walker walker , void * user )
```

**Native result:** `void`.

**Call shape [`tlsf_walk_pool`](../os.lm2#L5561):**

```lm2
os\memory\tlsf\tlsf_walk_pool(input_pool input_walker input_user)
```

**C implementation:** [tlsf.c:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-904)

Source: [tlsf.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-81) · [LMX adapter: os.lm2:5553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5553)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)
