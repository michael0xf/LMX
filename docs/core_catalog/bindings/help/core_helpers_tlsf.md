# core_helpers:tlsf — method reference

Pinned source version: `3.1 header API; pinned snapshot 2020-03-29`. License: BSD-3-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_a4a44249e1e80267"></a>
## `tlsf_add_pool`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tlsf` | `tlsf_t` | Parameter of the source C declaration. |
| `mem` | `void *` | Parameter of the source C declaration. |
| `bytes` | `size_t` | Parameter of the source C declaration. |

```c
pool_t tlsf_add_pool ( tlsf_t tlsf , void * mem , size_t bytes )
```

Add/remove memory pools.

**Native result:** `pool_t`.

**Call shape:**

```lm2
os\memory\tlsf\tlsf_add_pool(tlsf := input_tlsf; mem := input_mem; bytes := input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tlsf.h:58](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L58) · [tlsf.h:59](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L59)


<a id="method-capi_3fc7eeb5bb58776d"></a>
## `tlsf_align_size`

### Arguments

No arguments.

```c
size_t tlsf_align_size ( void )
```

**Native result:** `size_t`.

**LMX example:**

```lm2
os\memory\tlsf\tlsf_align_size()
```

Source-grounded example from the component help. Expected result: 8. Execution: NOT_RUN.

**Call shape:**

```lm2
os\memory\tlsf\tlsf_align_size()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [tlsf.h:73](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L73)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_77116bb8edac684c"></a>
## `tlsf_alloc_overhead`

### Arguments

No arguments.

```c
size_t tlsf_alloc_overhead ( void )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
os\memory\tlsf\tlsf_alloc_overhead()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [tlsf.h:77](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L77)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f0d9f2e58c0cf353"></a>
## `tlsf_block_size`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ptr` | `void *` | Parameter of the source C declaration. |

```c
size_t tlsf_block_size ( void * ptr )
```

Returns internal block size, not original request size

**Native result:** `size_t`.

**Call shape:**

```lm2
os\memory\tlsf\tlsf_block_size(ptr := input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tlsf.h:68](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L68) · [tlsf.h:69](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L69)


<a id="method-capi_f0d9dcc7295e2083"></a>
## `tlsf_block_size_max`

### Arguments

No arguments.

```c
size_t tlsf_block_size_max ( void )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
os\memory\tlsf\tlsf_block_size_max()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [tlsf.h:75](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L75)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7cae2946c705ca8a"></a>
## `tlsf_block_size_min`

### Arguments

No arguments.

```c
size_t tlsf_block_size_min ( void )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
os\memory\tlsf\tlsf_block_size_min()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [tlsf.h:74](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L74)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6cd6e0531a558856"></a>
## `tlsf_check`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tlsf` | `tlsf_t` | Parameter of the source C declaration. |

```c
int tlsf_check ( tlsf_t tlsf )
```

Returns nonzero if any internal consistency check fails.

**Native result:** `int`.

**Call shape:**

```lm2
os\memory\tlsf\tlsf_check(tlsf := input_tlsf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tlsf.h:82](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L82) · [tlsf.h:83](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L83)


<a id="method-capi_dbe1c9de6b052ea6"></a>
## `tlsf_check_pool`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pool` | `pool_t` | Parameter of the source C declaration. |

```c
int tlsf_check_pool ( pool_t pool )
```

**Native result:** `int`.

**Call shape:**

```lm2
os\memory\tlsf\tlsf_check_pool(pool := input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tlsf.h:84](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L84)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1ee0a5cb384c014b"></a>
## `tlsf_create`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mem` | `void *` | Parameter of the source C declaration. |

```c
tlsf_t tlsf_create ( void * mem )
```

Create/destroy a memory pool.

**Native result:** `tlsf_t`.

**Call shape:**

```lm2
os\memory\tlsf\tlsf_create(mem := input_mem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tlsf.h:52](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L52) · [tlsf.h:53](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L53)


<a id="method-capi_2240c27fdeb3c84b"></a>
## `tlsf_create_with_pool`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `mem` | `void *` | Parameter of the source C declaration. |
| `bytes` | `size_t` | Parameter of the source C declaration. |

```c
tlsf_t tlsf_create_with_pool ( void * mem , size_t bytes )
```

**Native result:** `tlsf_t`.

**Call shape:**

```lm2
os\memory\tlsf\tlsf_create_with_pool(mem := input_mem; bytes := input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tlsf.h:54](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L54)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7f5bb61fc008155c"></a>
## `tlsf_destroy`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tlsf` | `tlsf_t` | Parameter of the source C declaration. |

```c
void tlsf_destroy ( tlsf_t tlsf )
```

**Native result:** `void`.

**Call shape:**

```lm2
os\memory\tlsf\tlsf_destroy(tlsf := input_tlsf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tlsf.h:55](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L55)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_31a02f439095fba3"></a>
## `tlsf_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tlsf` | `tlsf_t` | Parameter of the source C declaration. |
| `ptr` | `void *` | Parameter of the source C declaration. |

```c
void tlsf_free ( tlsf_t tlsf , void * ptr )
```

**Native result:** `void`.

**Call shape:**

```lm2
os\memory\tlsf\tlsf_free(tlsf := input_tlsf; ptr := input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tlsf.h:66](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1444dfad5bbe19a9"></a>
## `tlsf_get_pool`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tlsf` | `tlsf_t` | Parameter of the source C declaration. |

```c
pool_t tlsf_get_pool ( tlsf_t tlsf )
```

**Native result:** `pool_t`.

**Call shape:**

```lm2
os\memory\tlsf\tlsf_get_pool(tlsf := input_tlsf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tlsf.h:56](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_461df9bc6b916efa"></a>
## `tlsf_malloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tlsf` | `tlsf_t` | Parameter of the source C declaration. |
| `bytes` | `size_t` | Parameter of the source C declaration. |

```c
void * tlsf_malloc ( tlsf_t tlsf , size_t bytes )
```

malloc/memalign/realloc/free replacements.

**Native result:** `void *`.

**Call shape:**

```lm2
os\memory\tlsf\tlsf_malloc(tlsf := input_tlsf; bytes := input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tlsf.h:62](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L62) · [tlsf.h:63](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L63)


<a id="method-capi_95e289a10228409f"></a>
## `tlsf_memalign`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tlsf` | `tlsf_t` | Parameter of the source C declaration. |
| `align` | `size_t` | Parameter of the source C declaration. |
| `bytes` | `size_t` | Parameter of the source C declaration. |

```c
void * tlsf_memalign ( tlsf_t tlsf , size_t align , size_t bytes )
```

**Native result:** `void *`.

**Call shape:**

```lm2
os\memory\tlsf\tlsf_memalign(tlsf := input_tlsf; align := input_align; bytes := input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tlsf.h:64](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L64)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2bbccca5cf0ba6e6"></a>
## `tlsf_pool_overhead`

### Arguments

No arguments.

```c
size_t tlsf_pool_overhead ( void )
```

* Overhead of the TLSF structures in a given memory block passed to * tlsf_add_pool, equal to the overhead of a free block and the * sentinel block.

**Native result:** `size_t`.

**Call shape:**

```lm2
os\memory\tlsf\tlsf_pool_overhead()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [tlsf.c:965](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.c#L965) · [tlsf.h:76](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L76)


<a id="method-capi_c81c88dc3c771f71"></a>
## `tlsf_realloc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tlsf` | `tlsf_t` | Parameter of the source C declaration. |
| `ptr` | `void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
void * tlsf_realloc ( tlsf_t tlsf , void * ptr , size_t size )
```

* The TLSF block information provides us with enough information to * provide a reasonably intelligent implementation of realloc, growing or * shrinking the currently allocated block as required. * * This routine handles the somewhat esoteric edge cases of realloc: * - a non-zero size with a null pointer will behave like malloc * - a zero size with a non-null pointer will behave like free * - a request that cannot be satisfied will leave the original buffer * untouched * - an extended buffer size will leave the newly-allocated area with * contents undefined

**Native result:** `void *`.

**Call shape:**

```lm2
os\memory\tlsf\tlsf_realloc(tlsf := input_tlsf; ptr := input_ptr; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tlsf.c:1195](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.c#L1195) · [tlsf.h:65](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L65)


<a id="method-capi_d7ec2c6ba1a89a6f"></a>
## `tlsf_remove_pool`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `tlsf` | `tlsf_t` | Parameter of the source C declaration. |
| `pool` | `pool_t` | Parameter of the source C declaration. |

```c
void tlsf_remove_pool ( tlsf_t tlsf , pool_t pool )
```

**Native result:** `void`.

**Call shape:**

```lm2
os\memory\tlsf\tlsf_remove_pool(tlsf := input_tlsf; pool := input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tlsf.h:60](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L60)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3d226a183b34852d"></a>
## `tlsf_size`

### Arguments

No arguments.

```c
size_t tlsf_size ( void )
```

Overheads/limits of internal structures.

* Size of the TLSF structures in a given memory block passed to
* tlsf_create, equal to the size of a control_t

**Native result:** `size_t`.

**Call shape:**

```lm2
os\memory\tlsf\tlsf_size()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [tlsf.c:941](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.c#L941) · [tlsf.h:71](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L71) · [tlsf.h:72](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L72)


<a id="method-capi_d07765b0f992f17d"></a>
## `tlsf_walk_pool`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pool` | `pool_t` | Parameter of the source C declaration. |
| `walker` | `tlsf_walker` | Parameter of the source C declaration. |
| `user` | `void *` | Parameter of the source C declaration. |

```c
void tlsf_walk_pool ( pool_t pool , tlsf_walker walker , void * user )
```

**Native result:** `void`.

**Call shape:**

```lm2
os\memory\tlsf\tlsf_walk_pool(pool := input_pool; walker := input_walker; user := input_user)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tlsf.h:81](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L81)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
