# core_helpers:tlsf — method reference

Pinned source version: `3.1 header API; pinned snapshot 2020-03-29`. License: BSD-3-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_a4a44249e1e80267"></a>
## `tlsf_add_pool`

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

Add/remove memory pools.

**Native result:** `pool_t`.

**Call shape [`tlsf_add_pool`](../os.lm2#L5636):**

```lm2
os\memory\tlsf\tlsf_add_pool(input_tlsf input_mem input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tlsf.c:980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-980)

Source: [tlsf.h:58](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L58) · [tlsf.h:59](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L59)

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

Source-grounded example from the component help. Expected result: 8. Execution: NOT_RUN.

**Call shape [`tlsf_align_size`](../os.lm2#L5689):**

```lm2
os\memory\tlsf\tlsf_align_size()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [tlsf.c:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-950)

Source: [tlsf.h:73](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L73)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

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

**Call shape [`tlsf_alloc_overhead`](../os.lm2#L5694):**

```lm2
os\memory\tlsf\tlsf_alloc_overhead()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [tlsf.c:975](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-975)

Source: [tlsf.h:77](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L77)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_f0d9f2e58c0cf353"></a>
## `tlsf_block_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `@` | Allocated block whose internal usable block size is requested. † |

**LMX result type:** `size_t`.

```c
size_t tlsf_block_size ( void * ptr )
```

Returns internal block size, not original request size

**Native result:** `size_t`.

**Call shape [`tlsf_block_size`](../os.lm2#L5758):**

```lm2
os\memory\tlsf\tlsf_block_size(input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tlsf.c:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-921)

Source: [tlsf.h:68](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L68) · [tlsf.h:69](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L69)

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

**Call shape [`tlsf_block_size_max`](../os.lm2#L5699):**

```lm2
os\memory\tlsf\tlsf_block_size_max()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [tlsf.c:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-960)

Source: [tlsf.h:75](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L75)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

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

**Call shape [`tlsf_block_size_min`](../os.lm2#L5704):**

```lm2
os\memory\tlsf\tlsf_block_size_min()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [tlsf.c:955](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-955)

Source: [tlsf.h:74](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L74)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_6cd6e0531a558856"></a>
## `tlsf_check`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tlsf` | `tlsf_t` | Allocator control object holding the free-list indexes and registered memory pools. † |

**LMX result type:** `int`.

```c
int tlsf_check ( tlsf_t tlsf )
```

Returns nonzero if any internal consistency check fails.

**Native result:** `int`.

**Call shape [`tlsf_check`](../os.lm2#L5779):**

```lm2
os\memory\tlsf\tlsf_check(input_tlsf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tlsf.c:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-844)

Source: [tlsf.h:82](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L82) · [tlsf.h:83](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L83)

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

**Call shape [`tlsf_check_pool`](../os.lm2#L5737):**

```lm2
os\memory\tlsf\tlsf_check_pool(input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tlsf.c:932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-932)

Source: [tlsf.h:84](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L84)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_1ee0a5cb384c014b"></a>
## `tlsf_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `@` | Caller-provided storage for the allocator's control structure. † |

**LMX result type:** `tlsf_t`.

```c
tlsf_t tlsf_create ( void * mem )
```

Create/destroy a memory pool.

**Native result:** `tlsf_t`.

**Call shape [`tlsf_create`](../os.lm2#L5748):**

```lm2
os\memory\tlsf\tlsf_create(input_mem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tlsf.c:1076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1076)

Source: [tlsf.h:52](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L52) · [tlsf.h:53](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L53)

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

**Call shape [`tlsf_create_with_pool`](../os.lm2#L5599):**

```lm2
os\memory\tlsf\tlsf_create_with_pool(input_mem input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tlsf.c:1097](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1097)

Source: [tlsf.h:54](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L54)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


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

**Call shape [`tlsf_destroy`](../os.lm2#L5796):**

```lm2
os\memory\tlsf\tlsf_destroy(input_tlsf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tlsf.c:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1104)

Source: [tlsf.h:55](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L55)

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

**Call shape [`tlsf_free`](../os.lm2#L5621):**

```lm2
os\memory\tlsf\tlsf_free(input_tlsf input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tlsf.c:1180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1180)

Source: [tlsf.h:66](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L66)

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

**Call shape [`tlsf_get_pool`](../os.lm2#L5788):**

```lm2
os\memory\tlsf\tlsf_get_pool(input_tlsf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tlsf.c:1110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1110)

Source: [tlsf.h:56](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L56)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_461df9bc6b916efa"></a>
## `tlsf_malloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tlsf` | `tlsf_t` | Allocator control object holding the free-list indexes and registered memory pools. † |
| `bytes` | `size_t` | Amount of data measured in bytes. † |

**LMX result type:** `@`.

```c
void * tlsf_malloc ( tlsf_t tlsf , size_t bytes )
```

malloc/memalign/realloc/free replacements.

**Native result:** `void *`.

**Call shape [`tlsf_malloc`](../os.lm2#L5666):**

```lm2
os\memory\tlsf\tlsf_malloc(input_tlsf input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tlsf.c:1115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1115)

Source: [tlsf.h:62](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L62) · [tlsf.h:63](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L63)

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

**Call shape [`tlsf_memalign`](../os.lm2#L5680):**

```lm2
os\memory\tlsf\tlsf_memalign(input_tlsf input_align input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tlsf.c:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1123)

Source: [tlsf.h:64](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L64)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_2bbccca5cf0ba6e6"></a>
## `tlsf_pool_overhead`

### Arguments

No arguments.

**LMX result type:** `size_t`.

```c
size_t tlsf_pool_overhead ( void )
```

* Overhead of the TLSF structures in a given memory block passed to * tlsf_add_pool, equal to the overhead of a free block and the * sentinel block.

**Native result:** `size_t`.

**Call shape [`tlsf_pool_overhead`](../os.lm2#L5711):**

```lm2
os\memory\tlsf\tlsf_pool_overhead()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [tlsf.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-970)

Source: [tlsf.c:965](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.c#L965) · [tlsf.h:76](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L76)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_c81c88dc3c771f71"></a>
## `tlsf_realloc`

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

* The TLSF block information provides us with enough information to * provide a reasonably intelligent implementation of realloc, growing or * shrinking the currently allocated block as required. * * This routine handles the somewhat esoteric edge cases of realloc: * - a non-zero size with a null pointer will behave like malloc * - a zero size with a non-null pointer will behave like free * - a request that cannot be satisfied will leave the original buffer * untouched * - an extended buffer size will leave the newly-allocated area with * contents undefined

**Native result:** `void *`.

**Call shape [`tlsf_realloc`](../os.lm2#L5653):**

```lm2
os\memory\tlsf\tlsf_realloc(input_tlsf input_ptr input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tlsf.c:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1208)

Source: [tlsf.c:1195](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.c#L1195) · [tlsf.h:65](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L65)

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

**Call shape [`tlsf_remove_pool`](../os.lm2#L5610):**

```lm2
os\memory\tlsf\tlsf_remove_pool(input_tlsf input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tlsf.c:1029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1029)

Source: [tlsf.h:60](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L60)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)


<a id="method-capi_3d226a183b34852d"></a>
## `tlsf_size`

### Arguments

No arguments.

**LMX result type:** `size_t`.

```c
size_t tlsf_size ( void )
```

Overheads/limits of internal structures.

* Size of the TLSF structures in a given memory block passed to
* tlsf_create, equal to the size of a control_t

**Native result:** `size_t`.

**Call shape [`tlsf_size`](../os.lm2#L5717):**

```lm2
os\memory\tlsf\tlsf_size()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [tlsf.c:945](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-945)

Source: [tlsf.c:941](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.c#L941) · [tlsf.h:71](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L71) · [tlsf.h:72](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L72)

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

**Call shape [`tlsf_walk_pool`](../os.lm2#L5587):**

```lm2
os\memory\tlsf\tlsf_walk_pool(input_pool input_walker input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [tlsf.c:904](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-904)

Source: [tlsf.h:81](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L81)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)
