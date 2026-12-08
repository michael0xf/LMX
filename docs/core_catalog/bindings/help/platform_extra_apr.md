# platform_extra:apr — method reference

Pinned source version: `1.7.6`. License: Apache-2.0; bundled permissive notices retained.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_82781adb4160f8d7"></a>
## `apr_allocator_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `allocator` | `@apr_allocator_t` | The allocator from which to the memory would be allocated |
| `size` | `apr_size_t` | The size to align |

**LMX result type:** `apr_size_t`.

```c
APR_DECLARE ( apr_size_t ) apr_allocator_align ( apr_allocator_t * allocator , apr_size_t size )
```

Get the true size that would be allocated for the given size (including the header and alignment).

**Result:** The aligned size (or zero on apr_size_t overflow)

**Call shape [`apr_allocator_align`](../os.lm2#L3494):**

```lm2
os\memory\apr\allocator_align(input_allocator input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_allocator.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L107) · [apr_allocator.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L114)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_318d11e9d0f69b86"></a>
## `apr_allocator_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `allocator` | `@apr_allocator_t` | The allocator to allocate from |
| `size` | `apr_size_t` | The size of the mem to allocate (excluding the memnode structure) |

**LMX result type:** `@apr_memnode_t`.

```c
APR_DECLARE ( apr_memnode_t * ) apr_allocator_alloc ( apr_allocator_t * allocator , apr_size_t size ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Allocate a block of mem from the allocator

**Native result:** `apr_memnode_t *`.

**Call shape [`apr_allocator_alloc`](../os.lm2#L3506):**

```lm2
os\memory\apr\allocator_alloc(input_allocator input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_allocator.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L86) · [apr_allocator.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L92)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_875643dd310abb71"></a>
## `apr_allocator_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `allocator` | `@@apr_allocator_t` | The allocator we have just created. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_allocator_create ( apr_allocator_t * * allocator ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Create a new allocator

**Native result:** `apr_status_t`.

**Call shape [`apr_allocator_create`](../os.lm2#L4213):**

```lm2
os\memory\apr\allocator_create(input_allocator)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_allocator.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L69) · [apr_allocator.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L74)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f3aaa74a489016b3"></a>
## `apr_allocator_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `allocator` | `@apr_allocator_t` | The allocator to be destroyed |

```c
APR_DECLARE ( void ) apr_allocator_destroy ( apr_allocator_t * allocator ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Destroy an allocator Any memnodes not given back to the allocator prior to destroying will _not_ be free()d.

**Native result:** `void`.

**Call shape [`apr_allocator_destroy`](../os.lm2#L4065):**

```lm2
os\memory\apr\allocator_destroy(input_allocator)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_allocator.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L77) · [apr_allocator.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L83)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_270d86c1591665e0"></a>
## `apr_allocator_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `allocator` | `@apr_allocator_t` | The allocator to give the mem back to |
| `memnode` | `@apr_memnode_t` | The memory node to return |

```c
APR_DECLARE ( void ) apr_allocator_free ( apr_allocator_t * allocator , apr_memnode_t * memnode ) __attribute__ ( ( nonnull ( 1 , 2 ) ) )
```

Free a list of blocks of mem, giving them back to the allocator. The list is typically terminated by a memnode with its next field set to NULL.

**Native result:** `void`.

**Call shape [`apr_allocator_free`](../os.lm2#L3530):**

```lm2
os\memory\apr\allocator_free(input_allocator input_memnode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_allocator.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L96) · [apr_allocator.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L103)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_833d8e9dc148ec00"></a>
## `apr_allocator_max_free_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `allocator` | `@apr_allocator_t` | The allocator to set the threshold on |
| `size` | `apr_size_t` | The threshold.  0 == unlimited. |

```c
APR_DECLARE ( void ) apr_allocator_max_free_set ( apr_allocator_t * allocator , apr_size_t size ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Set the current threshold at which the allocator should start giving blocks back to the system.

**Native result:** `void`.

**Call shape [`apr_allocator_max_free_set`](../os.lm2#L3517):**

```lm2
os\memory\apr\allocator_max_free_set(input_allocator input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_allocator.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L141) · [apr_allocator.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L147)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e44fc3456354c4f3"></a>
## `apr_allocator_mutex_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `allocator` | `@apr_allocator_t` | The allocator |

**LMX result type:** `@apr_thread_mutex_t`.

```c
APR_DECLARE ( apr_thread_mutex_t * ) apr_allocator_mutex_get ( apr_allocator_t * allocator ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Get the mutex currently set for the allocator

**Native result:** `apr_thread_mutex_t *`.

**Call shape [`apr_allocator_mutex_get`](../os.lm2#L4056):**

```lm2
os\memory\apr\allocator_mutex_get(input_allocator)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_allocator.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L163) · [apr_allocator.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L167)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0b8c6b15c455b603"></a>
## `apr_allocator_mutex_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `allocator` | `@apr_allocator_t` | The allocator to set the mutex for |
| `mutex` | `@apr_thread_mutex_t` | The mutex |

```c
APR_DECLARE ( void ) apr_allocator_mutex_set ( apr_allocator_t * allocator , apr_thread_mutex_t * mutex ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Set a mutex for the allocator to use

**Native result:** `void`.

**Call shape [`apr_allocator_mutex_set`](../os.lm2#L3555):**

```lm2
os\memory\apr\allocator_mutex_set(input_allocator input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_allocator.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L154) · [apr_allocator.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L159)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8a0710ee47396f9b"></a>
## `apr_allocator_owner_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `allocator` | `@apr_allocator_t` | The allocator to get the owner from |

**LMX result type:** `@apr_pool_t`.

```c
APR_DECLARE ( apr_pool_t * ) apr_allocator_owner_get ( apr_allocator_t * allocator ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Get the current owner of the allocator

**Native result:** `apr_pool_t *`.

**Call shape [`apr_allocator_owner_get`](../os.lm2#L4046):**

```lm2
os\memory\apr\allocator_owner_get(input_allocator)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_allocator.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L134) · [apr_allocator.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L138)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_74411d37e3b45a0f"></a>
## `apr_allocator_owner_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `allocator` | `@apr_allocator_t` | APR allocator managing reusable memory nodes for its owner pool. † |
| `pool` | `@apr_pool_t` | APR memory pool that owns allocations and registered cleanup actions for this operation. † |

```c
APR_DECLARE ( void ) apr_allocator_owner_set ( apr_allocator_t * allocator , apr_pool_t * pool ) __attribute__ ( ( nonnull ( 1 ) ) )
```

XXX: see if we can come up with something a bit better. Currently you can make a pool an owner, but if the pool doesn't use the allocator the allocator will never be destroyed.

**Native result:** `void`.

**Call shape [`apr_allocator_owner_set`](../os.lm2#L3543):**

```lm2
os\memory\apr\allocator_owner_set(input_allocator input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_allocator.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L125) · [apr_allocator.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L130)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fce9271aefbeb732"></a>
## `apr_app_initialize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `argc` | `@int` | Pointer to the argc that may be corrected |
| `argv` | `const_char_ptr_const_ptr_ptr` | Pointer to the argv that may be corrected |
| `env` | `const_char_ptr_const_ptr_ptr` | Pointer to the env that may be corrected, may be NULL |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_app_initialize ( int * argc , char const * const * * argv , char const * const * * env )
```

Set up an application with normalized argc, argv (and optionally env) in order to deal with platform-specific oddities, such as Win32 services, code pages and signals. This must be the first function called for any APR program. See apr_initialize() if this is a library consumer of apr. Otherwise, this call is identical to apr_initialize(), and must be closed with a call to apr_terminate() at the end of program execution.

**Native result:** `apr_status_t`.

**Call shape [`apr_app_initialize`](../os.lm2#L1051):**

```lm2
os\apr\app_initialize(input_argc input_argv input_env)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_general.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L186) · [apr_general.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L198)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_12f730edb47f9831"></a>
## `apr_array_append`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate the new array out of |
| `first` | `@const_apr_array_header_t` | The array to put first in the new array. |
| `second` | `@const_apr_array_header_t` | The array to put second in the new array. |

**LMX result type:** `@apr_array_header_t`.

```c
APR_DECLARE ( apr_array_header_t * ) apr_array_append ( apr_pool_t * p , const apr_array_header_t * first , const apr_array_header_t * second )
```

Append one array to the end of another, creating a new array in the process.

**Result:** A new array containing the data from the two arrays passed in.

**Call shape [`apr_array_append`](../seq.lm2#L351):**

```lm2
seq\apr\array_append(input_p input_first input_second)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L199) · [apr_tables.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L206)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a806ec14dcd21d8c"></a>
## `apr_array_cat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@apr_array_header_t` | The destination array, and the one to go first in the combined array |
| `src` | `@const_apr_array_header_t` | The source array to add to the destination array |

```c
APR_DECLARE ( void ) apr_array_cat ( apr_array_header_t * dst , const apr_array_header_t * src )
```

Concatenate two arrays together.

**Native result:** `void`.

**Call shape [`apr_array_cat`](../seq.lm2#L165):**

```lm2
seq\apr\array_cat(input_dst input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L168) · [apr_tables.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L174)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d8495f5f495dc06a"></a>
## `apr_array_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `@apr_array_header_t` | The array to remove all elements from. |

```c
APR_DECLARE ( void ) apr_array_clear ( apr_array_header_t * arr )
```

Remove all elements from an array. As the underlying storage is allocated from a pool, no memory is freed by this operation, but is available for reuse.

**Native result:** `void`.

**Call shape [`apr_array_clear`](../seq.lm2#L631):**

```lm2
seq\apr\array_clear(input_arr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L160) · [apr_tables.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L166)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6ce4f2cbf944e471"></a>
## `apr_array_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate the copy of the array out of |
| `arr` | `@const_apr_array_header_t` | The array to copy |

**LMX result type:** `@apr_array_header_t`.

```c
APR_DECLARE ( apr_array_header_t * ) apr_array_copy ( apr_pool_t * p , const apr_array_header_t * arr )
```

Copy the entire array. The alternate apr_array_copy_hdr() copies only the header, and arranges for the elements to be copied if (and only if) the code subsequently does a push or arraycat.

**Result:** An exact copy of the array passed in

**Call shape [`apr_array_copy`](../seq.lm2#L308):**

```lm2
seq\apr\array_copy(input_p input_arr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L177) · [apr_tables.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L186)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f93fd254360b10e0"></a>
## `apr_array_copy_hdr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate the copy of the array out of |
| `arr` | `@const_apr_array_header_t` | The array to copy |

**LMX result type:** `@apr_array_header_t`.

```c
APR_DECLARE ( apr_array_header_t * ) apr_array_copy_hdr ( apr_pool_t * p , const apr_array_header_t * arr )
```

Copy the headers of the array, and arrange for the elements to be copied if and only if the code subsequently does a push or arraycat. The alternate apr_array_copy() copies the *entire* array.

**Result:** An exact copy of the array passed in

**Call shape [`apr_array_copy_hdr`](../seq.lm2#L317):**

```lm2
seq\apr\array_copy_hdr(input_p input_arr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L188) · [apr_tables.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L196)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ec8178bedba39003"></a>
## `apr_array_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate the memory out of |
| `nelts` | `int` | the number of elements in the initial array |
| `elt_size` | `int` | The size of each element in the array. |

**LMX result type:** `@apr_array_header_t`.

```c
APR_DECLARE ( apr_array_header_t * ) apr_array_make ( apr_pool_t * p , int nelts , int elt_size )
```

Create an array.

**Result:** The new array

**Call shape [`apr_array_make`](../seq.lm2#L276):**

```lm2
seq\apr\array_make(input_p input_nelts input_elt_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L114) · [apr_tables.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L121)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_08bc17debf0c4d3b"></a>
## `apr_array_pop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `@apr_array_header_t` | The array to remove an element from. |

**LMX result type:** `@`.

```c
APR_DECLARE ( void * ) apr_array_pop ( apr_array_header_t * arr )
```

Remove an element from an array (as a first-in, last-out stack). If there are no elements in the array, NULL is returned.

**Result:** Location of the element in the array.

**Call shape [`apr_array_pop`](../seq.lm2#L613):**

```lm2
seq\apr\array_pop(input_arr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L152) · [apr_tables.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L158)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f5b61bc87ddf3f13"></a>
## `apr_array_pstrcat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate the string out of |
| `arr` | `@const_apr_array_header_t` | The array to generate the string from |
| `sep` | `const_char` | The separator to use |

**LMX result type:** `@char`.

```c
APR_DECLARE ( char * ) apr_array_pstrcat ( apr_pool_t * p , const apr_array_header_t * arr , const char sep )
```

Generate a new string from the apr_pool_t containing the concatenated sequence of substrings referenced as elements within the array. The string will be empty if all substrings are empty or null, or if there are no elements in the array. If sep is non-NUL, it will be inserted between elements as a separator.

**Result:** A string containing all of the data in the array.

**Call shape [`apr_array_pstrcat`](../seq.lm2#L335):**

```lm2
seq\apr\array_pstrcat(input_p input_arr input_sep)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L210) · [apr_tables.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L221)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a65f7b06606b0c65"></a>
## `apr_array_push`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arr` | `@apr_array_header_t` | The array to add an element to. |

**LMX result type:** `@`.

```c
APR_DECLARE ( void * ) apr_array_push ( apr_array_header_t * arr )
```

Add a new element to an array (as a first-in, last-out stack). If there are no free spots in the array, then this function will allocate new space for the new element.

**Result:** Location for the new element in the array.

**Call shape [`apr_array_push`](../seq.lm2#L621):**

```lm2
seq\apr\array_push(input_arr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L124) · [apr_tables.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L131)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1816d53010ddb39e"></a>
## `apr_atoi64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const_char_ptr` | The string to parse |

**LMX result type:** `apr_int64_t`.

```c
APR_DECLARE ( apr_int64_t ) apr_atoi64 ( const char * buf )
```

parse a base-10 numeric string into a 64-bit numeric value. Equivalent to apr_strtoi64(buf, (char**)NULL, 10).

**Result:** The numeric value of the string.  On overflow, errno is set
to ERANGE.  On success, errno is set to 0.

**Call shape [`apr_atoi64`](../text.lm2#L180):**

```lm2
text\apr\atoi64(input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_strings.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L355) · [apr_strings.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L362)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_77f1eca4c5ef643e"></a>
## `apr_atomic_add32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `@volatile_apr_uint32_t` | pointer to the object |
| `val` | `apr_uint32_t` | amount to add |

**LMX result type:** `apr_uint32_t`.

```c
APR_DECLARE ( apr_uint32_t ) apr_atomic_add32 ( volatile apr_uint32_t * mem , apr_uint32_t val )
```

atomically add 'val' to an apr_uint32_t

**Result:** old value pointed to by mem

**Call shape [`apr_atomic_add32`](../os.lm2#L9532):**

```lm2
os\thread\apr\atomic_add32(input_mem input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_atomic.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L68) · [apr_atomic.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L74)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3b69c55fe7ebdd1a"></a>
## `apr_atomic_add64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `@volatile_apr_uint64_t` | pointer to the object |
| `val` | `apr_uint64_t` | amount to add |

**LMX result type:** `apr_uint64_t`.

```c
APR_DECLARE ( apr_uint64_t ) apr_atomic_add64 ( volatile apr_uint64_t * mem , apr_uint64_t val )
```

atomically add 'val' to an apr_uint64_t

**Result:** old value pointed to by mem

**Call shape [`apr_atomic_add64`](../os.lm2#L9588):**

```lm2
os\thread\apr\atomic_add64(input_mem input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_atomic.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L135) · [apr_atomic.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L141)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_12665e4fc12cd068"></a>
## `apr_atomic_cas32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `@volatile_apr_uint32_t` | pointer to the value |
| `with` | `apr_uint32_t` | what to swap it with |
| `cmp` | `apr_uint32_t` | the value to compare it to |

**LMX result type:** `apr_uint32_t`.

```c
APR_DECLARE ( apr_uint32_t ) apr_atomic_cas32 ( volatile apr_uint32_t * mem , apr_uint32_t with , apr_uint32_t cmp )
```

compare an apr_uint32_t's value with 'cmp'. If they are the same swap the value with 'with'

**Result:** the old value of *mem

**Call shape [`apr_atomic_cas32`](../os.lm2#L9574):**

```lm2
os\thread\apr\atomic_cas32(input_mem input_with input_cmp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_atomic.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L97) · [apr_atomic.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L105)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c1c7ee2bd6f657a8"></a>
## `apr_atomic_cas64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `@volatile_apr_uint64_t` | pointer to the value |
| `with` | `apr_uint64_t` | what to swap it with |
| `cmp` | `apr_uint64_t` | the value to compare it to |

**LMX result type:** `apr_uint64_t`.

```c
APR_DECLARE ( apr_uint64_t ) apr_atomic_cas64 ( volatile apr_uint64_t * mem , apr_uint64_t with , apr_uint64_t cmp )
```

compare an apr_uint64_t's value with 'cmp'. If they are the same swap the value with 'with'

**Result:** the old value of *mem

**Call shape [`apr_atomic_cas64`](../os.lm2#L9630):**

```lm2
os\thread\apr\atomic_cas64(input_mem input_with input_cmp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_atomic.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L164) · [apr_atomic.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L172)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_87f87f4135af563a"></a>
## `apr_atomic_casptr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `volatile_void_ptr_ptr` | pointer to the pointer |
| `with` | `@` | what to swap it with |
| `cmp` | `const_void_ptr` | the value to compare it to |

**LMX result type:** `@`.

```c
APR_DECLARE ( void * ) apr_atomic_casptr ( volatile void * * mem , void * with , const void * cmp )
```

compare the pointer's value with cmp. If they are the same swap the value with 'with'

**Result:** the old value of the pointer

**Call shape [`apr_atomic_casptr`](../os.lm2#L9660):**

```lm2
os\thread\apr\atomic_casptr(input_mem input_with input_cmp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_atomic.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L183) · [apr_atomic.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L191)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_20ae26dad1f950e0"></a>
## `apr_atomic_dec32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `@volatile_apr_uint32_t` | pointer to the atomic value |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_atomic_dec32 ( volatile apr_uint32_t * mem )
```

atomically decrement an apr_uint32_t by 1

**Result:** zero if the value becomes zero on decrement, otherwise non-zero

**Call shape [`apr_atomic_dec32`](../os.lm2#L10020):**

```lm2
os\thread\apr\atomic_dec32(input_mem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_atomic.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L90) · [apr_atomic.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L95)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_cb0cbd1745c47af9"></a>
## `apr_atomic_dec64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `@volatile_apr_uint64_t` | pointer to the atomic value |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_atomic_dec64 ( volatile apr_uint64_t * mem )
```

atomically decrement an apr_uint64_t by 1

**Result:** zero if the value becomes zero on decrement, otherwise non-zero

**Call shape [`apr_atomic_dec64`](../os.lm2#L10049):**

```lm2
os\thread\apr\atomic_dec64(input_mem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_atomic.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L157) · [apr_atomic.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L162)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_87c940f161b9501b"></a>
## `apr_atomic_inc32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `@volatile_apr_uint32_t` | pointer to the object |

**LMX result type:** `apr_uint32_t`.

```c
APR_DECLARE ( apr_uint32_t ) apr_atomic_inc32 ( volatile apr_uint32_t * mem )
```

atomically increment an apr_uint32_t by 1

**Result:** old value pointed to by mem

**Call shape [`apr_atomic_inc32`](../os.lm2#L10003):**

```lm2
os\thread\apr\atomic_inc32(input_mem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_atomic.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L83) · [apr_atomic.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L88)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_62b5b2b442cea557"></a>
## `apr_atomic_inc64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `@volatile_apr_uint64_t` | pointer to the object |

**LMX result type:** `apr_uint64_t`.

```c
APR_DECLARE ( apr_uint64_t ) apr_atomic_inc64 ( volatile apr_uint64_t * mem )
```

atomically increment an apr_uint64_t by 1

**Result:** old value pointed to by mem

**Call shape [`apr_atomic_inc64`](../os.lm2#L10032):**

```lm2
os\thread\apr\atomic_inc64(input_mem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_atomic.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L150) · [apr_atomic.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L155)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2404a740fc7b054d"></a>
## `apr_atomic_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | pool |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_atomic_init ( apr_pool_t * p )
```

this function is required on some platforms to initialize the atomic operation's internal structures Programs do NOT need to call this directly. APR will call this automatically from apr_initialize().

**Result:** APR_SUCCESS on successful completion

**Call shape [`apr_atomic_init`](../os.lm2#L9779):**

```lm2
os\thread\apr\atomic_init(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_atomic.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L38) · [apr_atomic.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L47)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_373b08403921b3b5"></a>
## `apr_atomic_read32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `@volatile_apr_uint32_t` | the pointer |

**LMX result type:** `apr_uint32_t`.

```c
APR_DECLARE ( apr_uint32_t ) apr_atomic_read32 ( volatile apr_uint32_t * mem )
```

atomically read an apr_uint32_t from memory

**Native result:** `apr_uint32_t`.

**Call shape [`apr_atomic_read32`](../os.lm2#L10009):**

```lm2
os\thread\apr\atomic_read32(input_mem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_atomic.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L55) · [apr_atomic.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L59)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_862ad80b30756355"></a>
## `apr_atomic_read64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `@volatile_apr_uint64_t` | the pointer |

**LMX result type:** `apr_uint64_t`.

```c
APR_DECLARE ( apr_uint64_t ) apr_atomic_read64 ( volatile apr_uint64_t * mem )
```

atomically read an apr_uint64_t from memory

**Native result:** `apr_uint64_t`.

**Call shape [`apr_atomic_read64`](../os.lm2#L10038):**

```lm2
os\thread\apr\atomic_read64(input_mem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_atomic.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L122) · [apr_atomic.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L126)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_39316844b3acdee7"></a>
## `apr_atomic_set32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `@volatile_apr_uint32_t` | pointer to the object |
| `val` | `apr_uint32_t` | value that the object will assume |

```c
APR_DECLARE ( void ) apr_atomic_set32 ( volatile apr_uint32_t * mem , apr_uint32_t val )
```

atomically set an apr_uint32_t in memory

**Native result:** `void`.

**Call shape [`apr_atomic_set32`](../os.lm2#L9551):**

```lm2
os\thread\apr\atomic_set32(input_mem input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_atomic.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L61) · [apr_atomic.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L66)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0d093b8e71723400"></a>
## `apr_atomic_set64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `@volatile_apr_uint64_t` | pointer to the object |
| `val` | `apr_uint64_t` | value that the object will assume |

```c
APR_DECLARE ( void ) apr_atomic_set64 ( volatile apr_uint64_t * mem , apr_uint64_t val )
```

atomically set an apr_uint64_t in memory

**Native result:** `void`.

**Call shape [`apr_atomic_set64`](../os.lm2#L9607):**

```lm2
os\thread\apr\atomic_set64(input_mem input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_atomic.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L128) · [apr_atomic.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L133)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_00b136861fbc657a"></a>
## `apr_atomic_sub32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `@volatile_apr_uint32_t` | pointer to the object |
| `val` | `apr_uint32_t` | amount to subtract |

```c
APR_DECLARE ( void ) apr_atomic_sub32 ( volatile apr_uint32_t * mem , apr_uint32_t val )
```

atomically subtract 'val' from an apr_uint32_t

**Native result:** `void`.

**Call shape [`apr_atomic_sub32`](../os.lm2#L9558):**

```lm2
os\thread\apr\atomic_sub32(input_mem input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_atomic.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L76) · [apr_atomic.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L81)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_953ee642f88ce588"></a>
## `apr_atomic_sub64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `@volatile_apr_uint64_t` | pointer to the object |
| `val` | `apr_uint64_t` | amount to subtract |

```c
APR_DECLARE ( void ) apr_atomic_sub64 ( volatile apr_uint64_t * mem , apr_uint64_t val )
```

atomically subtract 'val' from an apr_uint64_t

**Native result:** `void`.

**Call shape [`apr_atomic_sub64`](../os.lm2#L9614):**

```lm2
os\thread\apr\atomic_sub64(input_mem input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_atomic.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L143) · [apr_atomic.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L148)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4b2ccf03812ad8db"></a>
## `apr_atomic_xchg32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `@volatile_apr_uint32_t` | pointer to the value |
| `val` | `apr_uint32_t` | what to swap it with |

**LMX result type:** `apr_uint32_t`.

```c
APR_DECLARE ( apr_uint32_t ) apr_atomic_xchg32 ( volatile apr_uint32_t * mem , apr_uint32_t val )
```

exchange an apr_uint32_t's value with 'val'.

**Result:** the old value of *mem

**Call shape [`apr_atomic_xchg32`](../os.lm2#L9540):**

```lm2
os\thread\apr\atomic_xchg32(input_mem input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_atomic.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L108) · [apr_atomic.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L114)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f12c4351973db402"></a>
## `apr_atomic_xchg64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `@volatile_apr_uint64_t` | pointer to the value |
| `val` | `apr_uint64_t` | what to swap it with |

**LMX result type:** `apr_uint64_t`.

```c
APR_DECLARE ( apr_uint64_t ) apr_atomic_xchg64 ( volatile apr_uint64_t * mem , apr_uint64_t val )
```

exchange an apr_uint64_t's value with 'val'.

**Result:** the old value of *mem

**Call shape [`apr_atomic_xchg64`](../os.lm2#L9596):**

```lm2
os\thread\apr\atomic_xchg64(input_mem input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_atomic.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L175) · [apr_atomic.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L181)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0cbd9ff42723f5c9"></a>
## `apr_atomic_xchgptr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `volatile_void_ptr_ptr` | pointer to the pointer |
| `with` | `@` | what to swap it with |

**LMX result type:** `@`.

```c
APR_DECLARE ( void * ) apr_atomic_xchgptr ( volatile void * * mem , void * with )
```

exchange a pair of pointer values

**Result:** the old value of the pointer

**Call shape [`apr_atomic_xchgptr`](../os.lm2#L9644):**

```lm2
os\thread\apr\atomic_xchgptr(input_mem input_with)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_atomic.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L193) · [apr_atomic.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L199)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Linearizability](https://en.wikipedia.org/wiki/Linearizability) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ac42ff0a28855383"></a>
## `apr_collapse_spaces`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | The destination string.  It is okay to modify the string in place.  Namely dest == src |
| `src` | `const_char_ptr` | The string to rid the spaces from. |

**LMX result type:** `@char`.

```c
APR_DECLARE ( char * ) apr_collapse_spaces ( char * dest , const char * src )
```

Remove all whitespace from a string

**Result:** A pointer to the destination string's null terminator.

**Call shape [`apr_collapse_spaces`](../text.lm2#L962):**

```lm2
text\apr\collapse_spaces(input_dest input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_strings.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L210) · [apr_strings.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L217)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_19c1783d5f276695"></a>
## `apr_cpystrn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@char` | The destination string |
| `src` | `const_char_ptr` | The source string |
| `dst_size` | `apr_size_t` | The space available in dst; dst always receives NUL termination, so if src is longer than dst_size, the actual number of characters copied is dst_size - 1. |

**LMX result type:** `@char`.

```c
APR_DECLARE ( char * ) apr_cpystrn ( char * dst , const char * src , apr_size_t dst_size )
```

Copy up to dst_size characters from src to dst; does not copy past a NUL terminator in src, but always terminates dst with a NUL regardless.

Note the differences between this function and strncpy():
1) strncpy() doesn't always NUL terminate; apr_cpystrn() does.
2) strncpy() pads the destination string with NULs, which is often
unnecessary; apr_cpystrn() does not.
3) strncpy() returns a pointer to the beginning of the dst string;
apr_cpystrn() returns a pointer to the NUL terminator of dst,
to allow a check for truncation.

**Result:** Pointer to the NUL terminator of the destination string, dst

**Call shape [`apr_cpystrn`](../text.lm2#L980):**

```lm2
text\apr\cpystrn(input_dst input_src input_dst_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_strings.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L185) · [apr_strings.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L207)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2138d1aa91721d2c"></a>
## `apr_crypto_sha256_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate from |

**LMX result type:** `@apr_crypto_hash_t`.

```c
APR_DECLARE ( apr_crypto_hash_t * ) apr_crypto_sha256_new ( apr_pool_t * p )
```

Allocate and initialize the SHA-256 context

**Native result:** `apr_crypto_hash_t *`.

**Call shape [`apr_crypto_sha256_new`](../random.lm2#L137):**

```lm2
random\apr\crypto_sha256_new(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_random.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L56) · [apr_random.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L60)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_34cd3dcb19149a75"></a>
## `apr_cstr_atoi`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `@int` | Receives the integer parsed from the input string after range validation. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_cstr_atoi ( int * n , const char * str )
```

Parse the C string `str` into a 32 bit number, and return it in `*n.` Assume that the number is represented in base 10. Raise an error if conversion fails (e.g. due to overflow).

The behaviour otherwise is as described for apr_cstr_strtoi64().

**Native result:** `apr_status_t`.

since: New in 1.6.

**Call shape [`apr_cstr_atoi`](../text.lm2#L1199):**

```lm2
text\apr\cstr_atoi(input_n input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_cstr.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L214) · [apr_cstr.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L223)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_cfe5c5a79504024b"></a>
## `apr_cstr_atoi64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `@apr_int64_t` | Receives the integer parsed from the input string after range validation. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_cstr_atoi64 ( apr_int64_t * n , const char * str )
```

Parse the C string `str` into a 64 bit number, and return it in `*n.` Assume that the number is represented in base 10. Raise an error if conversion fails (e.g. due to overflow).

The behaviour otherwise is as described for apr_cstr_strtoi64().

**Native result:** `apr_status_t`.

since: New in 1.6.

**Call shape [`apr_cstr_atoi64`](../text.lm2#L542):**

```lm2
text\apr\cstr_atoi64(input_n input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_cstr.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L203) · [apr_cstr.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L212)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_11cb29a87809e0b1"></a>
## `apr_cstr_atoui`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `@uint` | Receives the integer parsed from the input string after range validation. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_cstr_atoui ( unsigned int * n , const char * str )
```

Parse the C string `str` into an unsigned 32 bit number, and return it in `*n.` Assume that the number is represented in base 10. Raise an error if conversion fails (e.g. due to overflow).

The behaviour otherwise is as described for apr_cstr_strtoui64(),
including the upper limit of APR_INT64_MAX.

**Native result:** `apr_status_t`.

since: New in 1.6.

**Call shape [`apr_cstr_atoui`](../text.lm2#L1231):**

```lm2
text\apr\cstr_atoui(input_n input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_cstr.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L264) · [apr_cstr.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L274)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ccf274db4b6e1781"></a>
## `apr_cstr_atoui64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `@apr_uint64_t` | Receives the integer parsed from the input string after range validation. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_cstr_atoui64 ( apr_uint64_t * n , const char * str )
```

Parse the C string `str` into an unsigned 64 bit number, and return it in `*n.` Assume that the number is represented in base 10. Raise an error if conversion fails (e.g. due to overflow).

The behaviour otherwise is as described for apr_cstr_strtoui64(),
including the upper limit of APR_INT64_MAX.

**Native result:** `apr_status_t`.

since: New in 1.6.

**Call shape [`apr_cstr_atoui64`](../text.lm2#L910):**

```lm2
text\apr\cstr_atoui64(input_n input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_cstr.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L252) · [apr_cstr.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L262)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_44941b95dfee448e"></a>
## `apr_cstr_casecmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str1` | `const_char_ptr` | One of the two strings compared without regard to letter case. † |
| `str2` | `const_char_ptr` | One of the two strings compared without regard to letter case. † |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_cstr_casecmp ( const char * str1 , const char * str2 )
```

Perform a case-insensitive comparison of two strings `atr1` and `atr2`, treating upper and lower case values of the 26 standard C/POSIX alphabetic characters as equivalent. Extended latin characters outside of this set are treated as unique octets, irrespective of the current locale.

Returns in integer greater than, equal to, or less than 0,
according to whether `str1` is considered greater than, equal to,
or less than `str2.`

**Native result:** `int`.

since: New in 1.6.

**Call shape [`apr_cstr_casecmp`](../text.lm2#L227):**

```lm2
text\apr\cstr_casecmp(input_str1 input_str2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_cstr.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L149) · [apr_cstr.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L161)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_25c75f872f774a49"></a>
## `apr_cstr_casecmpn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str1` | `const_char_ptr` | One of the two strings compared without regard to letter case. † |
| `str2` | `const_char_ptr` | One of the two strings compared without regard to letter case. † |
| `n` | `apr_size_t` | Maximum number of string bytes to compare. † |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_cstr_casecmpn ( const char * str1 , const char * str2 , apr_size_t n )
```

Perform a case-insensitive comparison of two strings `atr1` and `atr2`, treating upper and lower case values of the 26 standard C/POSIX alphabetic characters as equivalent. Extended latin characters outside of this set are treated as unique octets, irrespective of the current locale.

Returns in integer greater than, equal to, or less than 0,
according to whether `str1` is considered greater than, equal to,
or less than `str2.`

**Native result:** `int`.

since: New in 1.6.

**Call shape [`apr_cstr_casecmpn`](../text.lm2#L300):**

```lm2
text\apr\cstr_casecmpn(input_str1 input_str2 input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_cstr.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L163) · [apr_cstr.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L175)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ce193ffa5ddc0802"></a>
## `apr_cstr_count_newlines`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `msg` | `const_char_ptr` | Text whose newline sequences are counted. † |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_cstr_count_newlines ( const char * msg )
```

Return the number of line breaks in `msg`, allowing any kind of newline termination (CR, LF, CRLF, or LFCR), even inconsistent.

**Native result:** `int`.

since: New in 1.6.

**Call shape [`apr_cstr_count_newlines`](../text.lm2#L191):**

```lm2
text\apr\cstr_count_newlines(input_msg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_cstr.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L127) · [apr_cstr.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L133)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_62136220c38a4d21"></a>
## `apr_cstr_match_glob_list`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `list` | `@const_apr_array_header_t` | Array of candidate strings or glob patterns against which the input is tested. † |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_cstr_match_glob_list ( const char * str , const apr_array_header_t * list )
```

Return `TRUE` iff `str` matches any of the elements of `list`, a list of zero or more glob patterns.

**Native result:** `int`.

since: New in 1.6

**Call shape [`apr_cstr_match_glob_list`](../text.lm2#L365):**

```lm2
text\apr\cstr_match_glob_list(input_str input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_cstr.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L99) · [apr_cstr.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L104)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a7de0f68b5cca661"></a>
## `apr_cstr_match_list`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `list` | `@const_apr_array_header_t` | Array of candidate strings or glob patterns against which the input is tested. † |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_cstr_match_list ( const char * str , const apr_array_header_t * list )
```

Return `TRUE` iff `str` exactly matches any of the elements of `list.`

**Native result:** `int`.

since: New in 1.6

**Call shape [`apr_cstr_match_list`](../text.lm2#L372):**

```lm2
text\apr\cstr_match_list(input_str input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_cstr.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L107) · [apr_cstr.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L111)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_75435625dd422052"></a>
## `apr_cstr_skip_prefix`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `prefix` | `const_char_ptr` | String prefix to test and skip at the start of the input. † |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_cstr_skip_prefix ( const char * str , const char * prefix )
```

Skip the common prefix `prefix` from the C string `str`, and return a pointer to the next character after the prefix. Return `NULL` if `str` does not start with `prefix.`

**Native result:** `const char *`.

since: New in 1.6.

**Call shape [`apr_cstr_skip_prefix`](../text.lm2#L240):**

```lm2
text\apr\cstr_skip_prefix(input_str input_prefix)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_cstr.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L276) · [apr_cstr.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L283)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_da04f6f860128155"></a>
## `apr_cstr_split`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_char_ptr` | Input text to split into string fields. † |
| `sep_chars` | `const_char_ptr` | Set of separator characters that delimit the fields. † |
| `chop_whitespace` | `int` | Whether leading and trailing whitespace is removed from each field. † |
| `pool` | `@apr_pool_t` | APR memory pool that owns allocations and registered cleanup actions for this operation. † |

**LMX result type:** `@apr_array_header_t`.

```c
APR_DECLARE ( apr_array_header_t * ) apr_cstr_split ( const char * input , const char * sep_chars , int chop_whitespace , apr_pool_t * pool )
```

Divide `input` into substrings, interpreting any char from `sep` as a token separator.

Return an array of copies of those substrings (plain const char*),
allocating both the array and the copies in `pool.`

None of the elements added to the array contain any of the
characters in `sep_chars`, and none of the new elements are empty
(thus, it is possible that the returned array will have length
zero).

If `chop_whitespace` is TRUE, then remove leading and trailing
whitespace from the returned strings.

**Native result:** `apr_array_header_t *`.

since: New in 1.6

**Call shape [`apr_cstr_split`](../text.lm2#L335):**

```lm2
text\apr\cstr_split(input_input input_sep_chars input_chop_whitespace input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_cstr.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L65) · [apr_cstr.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L81)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fb196e7cfc44af2c"></a>
## `apr_cstr_split_append`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `array` | `@apr_array_header_t` | Existing APR string array to which the split fields are appended. † |
| `input` | `const_char_ptr` | Input text to split into string fields. † |
| `sep_chars` | `const_char_ptr` | Set of separator characters that delimit the fields. † |
| `chop_whitespace` | `int` | Whether leading and trailing whitespace is removed from each field. † |
| `pool` | `@apr_pool_t` | APR memory pool that owns allocations and registered cleanup actions for this operation. † |

```c
APR_DECLARE ( void ) apr_cstr_split_append ( apr_array_header_t * array , const char * input , const char * sep_chars , int chop_whitespace , apr_pool_t * pool )
```

Like apr_cstr_split(), but append to existing `array` instead of creating a new one. Allocate the copied substrings in `pool` (i.e., caller decides whether or not to pass `array`->pool as `pool`).

**Native result:** `void`.

since: New in 1.6

**Call shape [`apr_cstr_split_append`](../text.lm2#L480):**

```lm2
text\apr\cstr_split_append(input_array input_input input_sep_chars input_chop_whitespace input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_cstr.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L86) · [apr_cstr.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L92)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_67a569395887c8c2"></a>
## `apr_cstr_strtoi64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `@apr_int64_t` | Receives the integer parsed from the input string after range validation. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `minval` | `apr_int64_t` | Minimum permitted value of the parsed integer. † |
| `maxval` | `apr_int64_t` | Maximum permitted value of the parsed integer. † |
| `base` | `int` | Radix used to interpret the input integer text. † |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_cstr_strtoi64 ( apr_int64_t * n , const char * str , apr_int64_t minval , apr_int64_t maxval , int base )
```

Parse the C string `str` into a 64 bit number, and return it in `*n.` Assume that the number is represented in base `base.` Raise an error if conversion fails (e.g. due to overflow), or if the converted number is smaller than `minval` or larger than `maxval.`

Leading whitespace in `str` is skipped in a locale-dependent way.
After that, the string may contain an optional '+' (positive, default)
or '-' (negative) character, followed by an optional '0x' prefix if
base is 0 or 16, followed by numeric digits appropriate for the base.
If there are any more characters after the numeric digits, an error is
returned.

If `base` is zero, then a leading '0x' or '0X' prefix means hexadecimal,
else a leading '0' means octal (implemented, though not documented, in
apr_strtoi64() in APR 0.9.0 through 1.5.0), else use base ten.

**Native result:** `apr_status_t`.

since: New in 1.6.

**Call shape [`apr_cstr_strtoi64`](../text.lm2#L563):**

```lm2
text\apr\cstr_strtoi64(input_n input_str input_minval input_maxval input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_cstr.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L179) · [apr_cstr.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L198)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_edd19154dbe31d33"></a>
## `apr_cstr_strtoui64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `@apr_uint64_t` | Receives the integer parsed from the input string after range validation. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `minval` | `apr_uint64_t` | Minimum permitted value of the parsed integer. † |
| `maxval` | `apr_uint64_t` | Maximum permitted value of the parsed integer. † |
| `base` | `int` | Radix used to interpret the input integer text. † |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_cstr_strtoui64 ( apr_uint64_t * n , const char * str , apr_uint64_t minval , apr_uint64_t maxval , int base )
```

Parse the C string `str` into an unsigned 64 bit number, and return it in `*n.` Assume that the number is represented in base `base.` Raise an error if conversion fails (e.g. due to overflow), or if the converted number is smaller than `minval` or larger than `maxval.`

Leading whitespace in `str` is skipped in a locale-dependent way.
After that, the string may contain an optional '+' (positive, default)
or '-' (negative) character, followed by an optional '0x' prefix if
base is 0 or 16, followed by numeric digits appropriate for the base.
If there are any more characters after the numeric digits, an error is
returned.

If `base` is zero, then a leading '0x' or '0X' prefix means hexadecimal,
else a leading '0' means octal (as implemented, though not documented, in
apr_strtoi64(), else use base ten.

**Native result:** `apr_status_t`.

warning: The implementation returns APR_ERANGE if the parsed number
is greater than APR_INT64_MAX, even if it is not greater than `maxval.`

since: New in 1.6.

**Call shape [`apr_cstr_strtoui64`](../text.lm2#L931):**

```lm2
text\apr\cstr_strtoui64(input_n input_str input_minval input_maxval input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_cstr.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L225) · [apr_cstr.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L247)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a61220feb4e1dbd6"></a>
## `apr_cstr_tokenize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sep` | `const_char_ptr` | Set of separator characters used to find successive tokens. † |
| `str` | `@@char` | Address of the mutable text cursor, advanced as tokens are separated in place. † |

**LMX result type:** `@char`.

```c
APR_DECLARE ( char * ) apr_cstr_tokenize ( const char * sep , char * * str )
```

Get the next token from `*str` interpreting any char from `sep` as a token separator. Separators at the beginning of `str` will be skipped. Returns a pointer to the beginning of the first token in `*str` or NULL if no token is left. Modifies `str` such that the next call will return the next token.

**Native result:** `char *`.

note: The content of `*str` may be modified by this function.

since: New in 1.6.

**Call shape [`apr_cstr_tokenize`](../text.lm2#L406):**

```lm2
text\apr\cstr_tokenize(input_sep input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_cstr.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L114) · [apr_cstr.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_cstr.h#L125)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_cb65e57320ae16da"></a>
## `apr_ctime`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date_str` | `@char` | String to write to. |
| `t` | `apr_time_t` | the time to convert |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_ctime ( char * date_str , apr_time_t t )
```

apr_ctime formats dates in the ctime() format in an efficient manner. It is a fixed length format and requires APR_CTIME_LEN bytes of storage including the trailing NUL terminator. Unlike ANSI/ISO C ctime(), apr_ctime() does not include a \\n at the end of the string.

**Native result:** `apr_status_t`.

**Call shape [`apr_ctime`](../os.lm2#L13892):**

```lm2
os\time\apr\ctime(input_date_str input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_time.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L199) · [apr_time.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L209)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3165a34b7313dd81"></a>
## `apr_decode_base16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | The destination string, can be NULL to output in `len` the needed buffer length for decoding. |
| `src` | `const_char_ptr` | The base16 string, can be NULL if `dest` is NULL and `slen` is positive or nul. |
| `slen` | `apr_ssize_t` | The length of the base16 string, or APR_ENCODE_STRING if the actual length should be computed based on NUL termination. |
| `flags` | `int` | If APR_ENCODE_NONE, parse RFC4648 Base 16 Encoding. If APR_ENCODE_COLON, allow tokens to be separated with a colon. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the buffer needed for decoding (including the trailing NUL) if `dest` is NULL, or the actual length of the decoding (excluding the trailing NUL) if `dest` is not NULL. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_decode_base16 ( char * dest , const char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Convert base16 (hex) to text data.

**Result:** APR_SUCCESS, or APR_EINVAL if `slen` is not APR_ENCODE_STRING and
negative, or APR_NOTFOUND if `dest` is not NULL and `src` is NULL, or
APR_ENOSPC if `dest` is NULL and the source length (based on `slen` or
APR_ENCODE_STRING) is too big to decode, or APR_EINCOMPLETE if the source
length (based on `slen` or APR_ENCODE_STRING) is invalid for a base16
encoding, or APR_BADCH if a non base16 character is present and
APR_ENCODE_RELAXED is not specified.

**Call shape [`apr_decode_base16`](../document.lm2#L297):**

```lm2
document\binary\apr\decode_base16(input_dest input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L561) · [apr_encode.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L582)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4c9205777c369a1b"></a>
## `apr_decode_base16_binary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@uchar` | The destination string, can be NULL to output in `len` the needed buffer length for decoding. |
| `src` | `const_char_ptr` | The base16 string, can be NULL if `dest` is NULL and `slen` is positive or nul. |
| `slen` | `apr_ssize_t` | The length of the base16 string, or APR_ENCODE_STRING if the actual length should be computed based on NUL termination. |
| `flags` | `int` | If APR_ENCODE_NONE, parse RFC4648 Base 16 Encoding. If APR_ENCODE_COLON, allow tokens to be separated with a colon. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the buffer needed for decoding (including the trailing NUL) if `dest` is NULL, or the actual length of the decoding (excluding the trailing NUL) if `dest` is not NULL. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_decode_base16_binary ( unsigned char * dest , const char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Convert base16 (hex) to binary data.

**Result:** APR_SUCCESS, or APR_EINVAL if `slen` is not APR_ENCODE_STRING and
negative, or APR_NOTFOUND if `dest` is not NULL and `src` is NULL, or
APR_ENOSPC if `dest` is NULL and the source length (based on `slen` or
APR_ENCODE_STRING) is too big to decode, or APR_EINCOMPLETE if the source
length (based on `slen` or APR_ENCODE_STRING) is invalid for a base16
encoding, or APR_BADCH if a non base16 character is present and
APR_ENCODE_RELAXED is not specified.

**Call shape [`apr_decode_base16_binary`](../document.lm2#L474):**

```lm2
document\binary\apr\decode_base16_binary(input_dest input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L585) · [apr_encode.h:606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L606)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b5c1ce9bec8bffb5"></a>
## `apr_decode_base32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | The destination string, can be NULL to output in `len` the needed buffer length for decoding. |
| `src` | `const_char_ptr` | The base32 string, can be NULL if `dest` is NULL and `slen` is positive or nul. |
| `slen` | `apr_ssize_t` | The length of the base32 string, or APR_ENCODE_STRING if the actual length should be computed based on NUL termination. |
| `flags` | `int` | If APR_ENCODE_NONE, parse RFC4648 Base 32 Encoding. If APR_ENCODE_BASE32HEX, use RFC4648 base32hex Encoding. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the buffer needed for decoding (including the trailing NUL) if `dest` is NULL, or the actual length of the decoding (excluding the trailing NUL) if `dest` is not NULL. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_decode_base32 ( char * dest , const char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Convert base32 or base32hex with or without padding to text data.

**Result:** APR_SUCCESS, or APR_EINVAL if `slen` is not APR_ENCODE_STRING and
negative, or APR_NOTFOUND if `dest` is not NULL and `src` is NULL, or
APR_ENOSPC if `dest` is NULL and the source length (based on `slen` or
APR_ENCODE_STRING) is too big to decode, or APR_EINCOMPLETE if the source
length (based on `slen` or APR_ENCODE_STRING) is invalid for a base32
encoding, or APR_BADCH if a non base32 character is present and
APR_ENCODE_RELAXED is not specified.

**Call shape [`apr_decode_base32`](../document.lm2#L316):**

```lm2
document\binary\apr\decode_base32(input_dest input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L397) · [apr_encode.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L418)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_caef99ffcca2ed3c"></a>
## `apr_decode_base32_binary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@uchar` | The destination string, can be NULL to output in `len` the needed buffer length for decoding. |
| `src` | `const_char_ptr` | The base32 string, can be NULL if `dest` is NULL and `slen` is positive or nul. |
| `slen` | `apr_ssize_t` | The length of the base32 string, or APR_ENCODE_STRING if the actual length should be computed based on NUL termination. |
| `flags` | `int` | If APR_ENCODE_NONE, parse RFC4648 Base 32 Encoding. If APR_ENCODE_BASE32HEX, use RFC4648 base32hex Encoding. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the buffer needed for decoding (including the trailing NUL) if `dest` is NULL, or the actual length of the decoding (excluding the trailing NUL) if `dest` is not NULL. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_decode_base32_binary ( unsigned char * dest , const char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Convert base32 or base32hex with or without padding to binary data.

**Result:** APR_SUCCESS, or APR_EINVAL if `slen` is not APR_ENCODE_STRING and
negative, or APR_NOTFOUND if `dest` is not NULL and `src` is NULL, or
APR_ENOSPC if `dest` is NULL and the source length (based on `slen` or
APR_ENCODE_STRING) is too big to decode, or APR_EINCOMPLETE if the source
length (based on `slen` or APR_ENCODE_STRING) is invalid for a base32
encoding, or APR_BADCH if a non base32 character is present and
APR_ENCODE_RELAXED is not specified.

**Call shape [`apr_decode_base32_binary`](../document.lm2#L494):**

```lm2
document\binary\apr\decode_base32_binary(input_dest input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L421) · [apr_encode.h:442](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L442)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_688b34c38afc3349"></a>
## `apr_decode_base64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | The destination string, can be NULL to output in `len` the needed buffer length for decoding. |
| `src` | `const_char_ptr` | The base64 string, can be NULL if `dest` is NULL and `slen` is positive or nul. |
| `slen` | `apr_ssize_t` | The length of the base64 string, or APR_ENCODE_STRING if the actual length should be computed based on NUL termination. |
| `flags` | `int` | If APR_ENCODE_NONE, attempt to decode the full base64 string, and return NULL if any bad character is detected. If APR_ENCODE_RELAXED, decode until the first non base64/base64url character. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the buffer needed for decoding (including the trailing NUL) if `dest` is NULL, or the actual length of the decoding (excluding the trailing NUL) if `dest` is not NULL. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_decode_base64 ( char * dest , const char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Convert base64 or base64url with or without padding to text data.

**Result:** APR_SUCCESS, or APR_EINVAL if `slen` is not APR_ENCODE_STRING and
negative, or APR_NOTFOUND if `dest` is not NULL and `src` is NULL, or
APR_ENOSPC if `dest` is NULL and the source length (based on `slen` or
APR_ENCODE_STRING) is too big to decode, or APR_EINCOMPLETE if the source
length (based on `slen` or APR_ENCODE_STRING) is invalid for a base64
encoding, or APR_BADCH if a non base64 character is present and
APR_ENCODE_RELAXED is not specified.

**Call shape [`apr_decode_base64`](../document.lm2#L335):**

```lm2
document\binary\apr\decode_base64(input_dest input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L228) · [apr_encode.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L250)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_83e08e9cb4cb5d5d"></a>
## `apr_decode_base64_binary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@uchar` | The destination string, can be NULL to output in `len` the needed buffer length for decoding. |
| `src` | `const_char_ptr` | The base64 string, can be NULL if `dest` is NULL and `slen` is positive or nul. |
| `slen` | `apr_ssize_t` | The length of the base64 string, or APR_ENCODE_STRING if the actual length should be computed based on NUL termination. |
| `flags` | `int` | If APR_ENCODE_NONE, attempt to decode the full base64 string, and return NULL if any bad character is detected. If APR_ENCODE_RELAXED, decode until the first non base64/base64url character. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the buffer needed for decoding (including the trailing NUL) if `dest` is NULL, or the actual length of the decoding (excluding the trailing NUL) if `dest` is not NULL. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_decode_base64_binary ( unsigned char * dest , const char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Convert base64 or base64url with or without padding to binary data.

**Result:** APR_SUCCESS, or APR_EINVAL if `slen` is not APR_ENCODE_STRING and
negative, or APR_NOTFOUND if `dest` is not NULL and `src` is NULL, or
APR_ENOSPC if `dest` is NULL and the source length (based on `slen` or
APR_ENCODE_STRING) is too big to decode, or APR_EINCOMPLETE if the source
length (based on `slen` or APR_ENCODE_STRING) is invalid for a base64
encoding, or APR_BADCH if a non base64 character is present and
APR_ENCODE_RELAXED is not specified.

**Call shape [`apr_decode_base64_binary`](../document.lm2#L514):**

```lm2
document\binary\apr\decode_base64_binary(input_dest input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L253) · [apr_encode.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L275)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_520432253d0f410c"></a>
## `apr_dir_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thedir` | `@apr_dir_t` | the directory descriptor to close. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_dir_close ( apr_dir_t * thedir )
```

close the specified directory.

**Native result:** `apr_status_t`.

**Call shape [`apr_dir_close`](../fs.lm2#L1042):**

```lm2
fs\apr\dir_close(input_thedir)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_info.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L248) · [apr_file_info.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L252)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d0740ae945ca9a98"></a>
## `apr_dir_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | the path for the directory to be created. (use / on all systems) |
| `perm` | `apr_fileperms_t` | Permissions for the new directory. |
| `pool` | `@apr_pool_t` | the pool to use. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_dir_make ( const char * path , apr_fileperms_t perm , apr_pool_t * pool )
```

Create a new directory on the file system.

**Native result:** `apr_status_t`.

**Call shape [`apr_dir_make`](../fs.lm2#L262):**

```lm2
fs\apr\dir_make(input_path input_perm input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L895) · [apr_file_io.h:901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L901)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9f33f97e584c1b1a"></a>
## `apr_dir_make_recursive`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | the path for the directory to be created. (use / on all systems) |
| `perm` | `apr_fileperms_t` | Permissions for the new directory. |
| `pool` | `@apr_pool_t` | the pool to use. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_dir_make_recursive ( const char * path , apr_fileperms_t perm , apr_pool_t * pool )
```

Creates a new directory on the file system, but behaves like 'mkdir -p'. Creates intermediate directories as required. No error will be reported if PATH already exists.

**Native result:** `apr_status_t`.

**Call shape [`apr_dir_make_recursive`](../fs.lm2#L271):**

```lm2
fs\apr\dir_make_recursive(input_path input_perm input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L904) · [apr_file_io.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L911)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_58d3f8992031c0ae"></a>
## `apr_dir_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `new_dir` | `@@apr_dir_t` | The opened directory descriptor. |
| `dirname` | `const_char_ptr` | The full path to the directory (use / on all systems) |
| `pool` | `@apr_pool_t` | The pool to use. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_dir_open ( apr_dir_t * * new_dir , const char * dirname , apr_pool_t * pool )
```

Open the specified directory.

**Native result:** `apr_status_t`.

**Call shape [`apr_dir_open`](../fs.lm2#L790):**

```lm2
fs\apr\dir_open(input_new_dir input_dirname input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_info.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L238) · [apr_file_info.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L244)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4ed769e871310094"></a>
## `apr_dir_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `finfo` | `@apr_finfo_t` | the file info structure and filled in by apr_dir_read |
| `wanted` | `apr_int32_t` | The desired apr_finfo_t fields, as a bit flag of APR_FINFO_ values |
| `thedir` | `@apr_dir_t` | the directory descriptor returned from apr_dir_open |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_dir_read ( apr_finfo_t * finfo , apr_int32_t wanted , apr_dir_t * thedir )
```

Read the next entry from the specified directory. No ordering is guaranteed for the entries read.

**Native result:** `apr_status_t`.

note: If `APR_INCOMPLETE` is returned all the fields in `finfo` may
not be filled in, and you need to check the `finfo`->valid bitmask
to verify that what you're looking for is there. When no more
entries are available, APR_ENOENT is returned.

**Call shape [`apr_dir_read`](../fs.lm2#L668):**

```lm2
fs\apr\dir_read(input_finfo input_wanted input_thedir)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_info.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L254) · [apr_file_info.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L267)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_be557cc404fa2da8"></a>
## `apr_dir_remove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | the path for the directory to be removed. (use / on all systems) |
| `pool` | `@apr_pool_t` | the pool to use. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_dir_remove ( const char * path , apr_pool_t * pool )
```

Remove directory from the file system. Removing a directory which is in-use (e.g., the current working directory, or during apr_dir_read, or with an open file) is not portable.

**Native result:** `apr_status_t`.

**Call shape [`apr_dir_remove`](../fs.lm2#L419):**

```lm2
fs\apr\dir_remove(input_path input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L915) · [apr_file_io.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L922)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8e52ae2a98e41d7b"></a>
## `apr_dir_rewind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thedir` | `@apr_dir_t` | the directory descriptor to rewind. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_dir_rewind ( apr_dir_t * thedir )
```

Rewind the directory to the first entry.

**Native result:** `apr_status_t`.

**Call shape [`apr_dir_rewind`](../fs.lm2#L1048):**

```lm2
fs\apr\dir_rewind(input_thedir)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_info.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L270) · [apr_file_info.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L274)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_67188f2b45dcc57e"></a>
## `apr_dso_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dso` | `@apr_dso_handle_t` | The dso handle that has been opened |
| `buf` | `@char` | Location to store the dso error |
| `bufsize` | `apr_size_t` | The size of the provided buffer |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_dso_error ( apr_dso_handle_t * dso , char * buf , apr_size_t bufsize )
```

Report more information when a DSO function fails.

**Native result:** `const char *`.

**Call shape [`apr_dso_error`](../os.lm2#L541):**

```lm2
os\apr\dso_error(input_dso input_buf input_bufsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_dso.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L78) · [apr_dso.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L84)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ff55f1bc0152a70c"></a>
## `apr_dso_load`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `res_handle` | `@@apr_dso_handle_t` | Location to store new handle for the DSO. |
| `path` | `const_char_ptr` | Path to the DSO library |
| `ctx` | `@apr_pool_t` | Pool to use. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_dso_load ( apr_dso_handle_t * * res_handle , const char * path , apr_pool_t * ctx )
```

Load a DSO library. We aught to provide an alternative to RTLD_GLOBAL, which is the only supported method of loading DSOs today.

**Native result:** `apr_status_t`.

**Call shape [`apr_dso_load`](../os.lm2#L1097):**

```lm2
os\apr\dso_load(input_res_handle input_path input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_dso.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L51) · [apr_dso.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L59)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_536eed7b2f3a1871"></a>
## `apr_dso_sym`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ressym` | `@apr_dso_handle_sym_t` | Location to store the loaded symbol |
| `handle` | `@apr_dso_handle_t` | handle to load the symbol from. |
| `symname` | `const_char_ptr` | Name of the symbol to load. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_dso_sym ( apr_dso_handle_sym_t * ressym , apr_dso_handle_t * handle , const char * symname )
```

Load a symbol from a DSO handle.

**Native result:** `apr_status_t`.

**Call shape [`apr_dso_sym`](../os.lm2#L526):**

```lm2
os\apr\dso_sym(input_ressym input_handle input_symname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_dso.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L68) · [apr_dso.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L74)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6bb665cf0f04d669"></a>
## `apr_dso_unload`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `@apr_dso_handle_t` | handle to close. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_dso_unload ( apr_dso_handle_t * handle )
```

Close a DSO library.

**Native result:** `apr_status_t`.

**Call shape [`apr_dso_unload`](../os.lm2#L1466):**

```lm2
os\apr\dso_unload(input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_dso.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L62) · [apr_dso.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_dso.h#L66)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9db2edfa2a75cd61"></a>
## `apr_encode_base16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | The destination string, can be NULL to output in `len` the needed buffer length for encoding. |
| `src` | `const_char_ptr` | The original string, can be NULL if `dest` is NULL and `slen` is positive or nul. |
| `slen` | `apr_ssize_t` | The length of the original string, or APR_ENCODE_STRING if the actual length should be computed based on NUL termination. |
| `flags` | `int` | If APR_ENCODE_NONE, emit RFC4648 Base 16 Encoding. If APR_ENCODE_COLON, separate each token with a colon. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the buffer needed for encoding (including the trailing NUL) if `dest` is NULL, or the actual length of the encoding (excluding the trailing NUL) if `dest` is not NULL. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_encode_base16 ( char * dest , const char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Convert text data to base16 (hex).

**Result:** APR_SUCCESS, or APR_EINVAL if `slen` is not APR_ENCODE_STRING and
negative, or APR_NOTFOUND if `dest` is not NULL and `src` is NULL, or
APR_ENOSPC if `dest` is NULL and the source length (based on `slen` or
APR_ENCODE_STRING) is too big to encode.

**Call shape [`apr_encode_base16`](../document.lm2#L352):**

```lm2
document\binary\apr\encode_base16(input_dest input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L483) · [apr_encode.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L501)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_707f4b5ed133e322"></a>
## `apr_encode_base16_binary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | The destination string, can be NULL to output in `len` the needed buffer length for encoding. |
| `src` | `const_uchar_ptr` | The original buffer, can be NULL if `dest` is NULL. |
| `slen` | `apr_ssize_t` | The length of the original buffer. |
| `flags` | `int` | If APR_ENCODE_NONE, emit RFC4648 Base 16 Encoding. If APR_ENCODE_COLON, separate each token with a colon. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the buffer needed for encoding (including the trailing NUL) if `dest` is NULL, or the actual length of the encoding (excluding the trailing NUL) if `dest` is not NULL. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_encode_base16_binary ( char * dest , const unsigned char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Convert binary data to base16 (hex).

**Result:** APR_SUCCESS, or APR_EINVAL if `slen` is negative, or APR_NOTFOUND
if `dest` is not NULL and `src` is NULL, or APR_ENOSPC if `dest` is NULL
and the source length (based on `slen` or APR_ENCODE_STRING) is too big to
encode.

**Call shape [`apr_encode_base16_binary`](../document.lm2#L412):**

```lm2
document\binary\apr\encode_base16_binary(input_dest input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L504) · [apr_encode.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L520)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d72d6aac7a7af5e2"></a>
## `apr_encode_base32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | The destination string, can be NULL to output in `len` the needed buffer length for encoding. |
| `src` | `const_char_ptr` | The original string, can be NULL if `dest` is NULL and `slen` is positive or nul. |
| `slen` | `apr_ssize_t` | The length of the original string, or APR_ENCODE_STRING if the actual length should be computed based on NUL termination. |
| `flags` | `int` | If APR_ENCODE_NONE, emit RFC4648 Base 32 Encoding. If APR_ENCODE_NOPADDING, omit the = padding character.	If APR_ENCODE_BASE32HEX, use RFC4648 base32hex Encoding. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the buffer needed for encoding (including the trailing NUL) if `dest` is NULL, or the actual length of the encoding (excluding the trailing NUL) if `dest` is not NULL. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_encode_base32 ( char * dest , const char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Convert text data to base32.

**Result:** APR_SUCCESS, or APR_EINVAL if `slen` is not APR_ENCODE_STRING and
negative, or APR_NOTFOUND if `dest` is not NULL and `src` is NULL, or
APR_ENOSPC if `dest` is NULL and the source length (based on `slen` or
APR_ENCODE_STRING) is too big to encode.

**Call shape [`apr_encode_base32`](../document.lm2#L369):**

```lm2
document\binary\apr\encode_base32(input_dest input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L318) · [apr_encode.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L337)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_05475446fd031b31"></a>
## `apr_encode_base32_binary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | The destination string, can be NULL to output in `len` the needed buffer length for encoding. |
| `src` | `const_uchar_ptr` | The original buffer, can be NULL if `dest` is NULL. |
| `slen` | `apr_ssize_t` | The length of the original buffer. |
| `flags` | `int` | If APR_ENCODE_NONE, emit RFC4648 Base 32 Encoding. If APR_ENCODE_NOPADDING, omit the = padding character.	If APR_ENCODE_BASE32HEX, use RFC4648 base32hex Encoding. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the buffer needed for encoding (including the trailing NUL) if `dest` is NULL, or the actual length of the encoding (excluding the trailing NUL) if `dest` is not NULL. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_encode_base32_binary ( char * dest , const unsigned char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Convert binary data to base32.

**Result:** APR_SUCCESS, or APR_EINVAL if `slen` is negative, or APR_NOTFOUND
if `dest` is not NULL and `src` is NULL, or APR_ENOSPC if `dest` is NULL
and the source length (based on `slen` or APR_ENCODE_STRING) is too big to
encode.

**Call shape [`apr_encode_base32_binary`](../document.lm2#L428):**

```lm2
document\binary\apr\encode_base32_binary(input_dest input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L340) · [apr_encode.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L357)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c6abc19fc9e0d94b"></a>
## `apr_encode_base64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | The destination string, can be NULL to output in `len` the needed buffer length for encoding. |
| `src` | `const_char_ptr` | The original string, can be NULL if `dest` is NULL and `slen` is positive or nul. |
| `slen` | `apr_ssize_t` | The length of the original string, or APR_ENCODE_STRING if the actual length should be computed based on NUL termination. |
| `flags` | `int` | If APR_ENCODE_NONE, emit RFC4648 Base 64 Encoding. If APR_ENCODE_NOPADDING, omit the = padding character.	If APR_ENCODE_URL, use RFC4648 Base 64 Encoding with URL and Filename Safe Alphabet. If APR_ENCODE_BASE64URL, use RFC7515 base64url Encoding. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the buffer needed for encoding (including the trailing NUL) if `dest` is NULL, or the actual length of the encoding (excluding the trailing NUL) if `dest` is not NULL. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_encode_base64 ( char * dest , const char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Convert text data to base64.

**Result:** APR_SUCCESS, or APR_EINVAL if `slen` is not APR_ENCODE_STRING and
negative, or APR_NOTFOUND if `dest` is not NULL and `src` is NULL, or
APR_ENOSPC if `dest` is NULL and the source length (based on `slen` or
APR_ENCODE_STRING) is too big to encode.

**Call shape [`apr_encode_base64`](../document.lm2#L387):**

```lm2
document\binary\apr\encode_base64(input_dest input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L147) · [apr_encode.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L167)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4bddd0d97753e159"></a>
## `apr_encode_base64_binary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | The destination string, can be NULL to output in `len` the needed buffer length for encoding. |
| `src` | `const_uchar_ptr` | The original buffer, can be NULL if `dest` is NULL. |
| `slen` | `apr_ssize_t` | The length of the original buffer. |
| `flags` | `int` | If APR_ENCODE_NONE, emit RFC4648 Base 64 Encoding. If APR_ENCODE_NOPADDING, omit the = padding character.	If APR_ENCODE_URL, use RFC4648 Base 64 Encoding with URL and Filename Safe Alphabet. If APR_ENCODE_BASE64URL, use RFC7515 base64url Encoding. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the buffer needed for encoding (including the trailing NUL) if `dest` is NULL, or the actual length of the encoding (excluding the trailing NUL) if `dest` is not NULL. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_encode_base64_binary ( char * dest , const unsigned char * src , apr_ssize_t slen , int flags , apr_size_t * len )
```

Convert binary data to base64.

**Result:** APR_SUCCESS, or APR_EINVAL if `slen` is negative, or APR_NOTFOUND
if `dest` is not NULL and `src` is NULL, or APR_ENOSPC if `dest` is NULL
and the source length (based on `slen` or APR_ENCODE_STRING) is too big to
encode.

**Call shape [`apr_encode_base64_binary`](../document.lm2#L445):**

```lm2
document\binary\apr\encode_base64_binary(input_dest input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L170) · [apr_encode.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L188)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_07eebfbbe25f6baf"></a>
## `apr_env_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `envvar` | `const_char_ptr` | the name of the environment variable |
| `pool` | `@apr_pool_t` | where to allocate temporary storage from |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_env_delete ( const char * envvar , apr_pool_t * pool )
```

Delete a variable from the environment

**Native result:** `apr_status_t`.

**Call shape [`apr_env_delete`](../os.lm2#L496):**

```lm2
os\apr\env_delete(input_envvar input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_env.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L54) · [apr_env.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L59)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ba986ba3495420e2"></a>
## `apr_env_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `value` | `@@char` | the returned value, allocated from `pool` |
| `envvar` | `const_char_ptr` | the name of the environment variable |
| `pool` | `@apr_pool_t` | where to allocate `value` and any temporary storage from |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_env_get ( char * * value , const char * envvar , apr_pool_t * pool )
```

Get the value of an environment variable

**Native result:** `apr_status_t`.

**Call shape [`apr_env_get`](../os.lm2#L1392):**

```lm2
os\apr\env_get(input_value input_envvar input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_env.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L36) · [apr_env.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L42)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a171191e79501ac3"></a>
## `apr_env_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `envvar` | `const_char_ptr` | the name of the environment variable |
| `value` | `const_char_ptr` | the value to set |
| `pool` | `@apr_pool_t` | where to allocate temporary storage from |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_env_set ( const char * envvar , const char * value , apr_pool_t * pool )
```

Set the value of an environment variable

**Native result:** `apr_status_t`.

**Call shape [`apr_env_set`](../os.lm2#L469):**

```lm2
os\apr\env_set(input_envvar input_value input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_env.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L45) · [apr_env.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_env.h#L51)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c75ccc117ee11c48"></a>
## `apr_escape_echo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `escaped` | `@char` | Optional buffer to write the encoded string, can be NULL |
| `str` | `const_char_ptr` | The original string |
| `slen` | `apr_ssize_t` | The length of the original string, or APR_ESCAPE_STRING |
| `quote` | `int` | If non zero, encode double quotes |
| `len` | `@apr_size_t` | If present, returns the length of the string |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_escape_echo ( char * escaped , const char * str , apr_ssize_t slen , int quote , apr_size_t * len )
```

Escape control characters in a string, as performed by the shell's 'echo' command. Characters are replaced as follows: \`alert` (bell), \`backspace`, \\f form feed, \\n new line, \\r carriage return, \\t horizontal tab, \\v vertical tab, \\ backslash.

Any non ascii character will be encoded as '\\xHH', where HH is the hex
code of the character.

If quote is not zero, the double quote character will also be escaped.

**Result:** APR_SUCCESS, or APR_NOTFOUND if no changes to the string were
detected or the string was NULL

**Call shape [`apr_escape_echo`](../text.lm2#L1049):**

```lm2
text\apr\escape_echo(input_escaped input_str input_slen input_quote input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_escape.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L303) · [apr_escape.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L322)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f75cd60bbac14859"></a>
## `apr_escape_entity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `escaped` | `@char` | Optional buffer to write the encoded string, can be NULL |
| `str` | `const_char_ptr` | The original string |
| `slen` | `apr_ssize_t` | The length of the original string, or APR_ESCAPE_STRING |
| `toasc` | `int` | If non zero, encode non ascii characters |
| `len` | `@apr_size_t` | If present, returns the length of the string |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_escape_entity ( char * escaped , const char * str , apr_ssize_t slen , int toasc , apr_size_t * len )
```

Apply entity encoding to a string. Characters are replaced as follows: '<' becomes '\<', '>' becomes '\>', '&' becomes '\&', the double quote becomes '\"" and the single quote becomes '\''.

If toasc is not zero, any non ascii character will be encoded as
'%\#ddd;', where ddd is the decimal code of the character.

**Result:** APR_SUCCESS, or APR_NOTFOUND if no changes to the string were
detected or the string was NULL

**Call shape [`apr_escape_entity`](../text.lm2#L1069):**

```lm2
text\apr\escape_entity(input_escaped input_str input_slen input_toasc input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_escape.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L237) · [apr_escape.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L253)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9feb97c3afad6cd3"></a>
## `apr_escape_hex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | The destination buffer, can be NULL |
| `src` | `const_void_ptr` | The original buffer |
| `srclen` | `apr_size_t` | The length of the original buffer |
| `colon` | `int` | If not zero, insert colon characters between hex digits. |
| `len` | `@apr_size_t` | If present, returns the length of the string |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_escape_hex ( char * dest , const void * src , apr_size_t srclen , int colon , apr_size_t * len )
```

Convert binary data to a hex encoding.

**Result:** APR_SUCCESS, or APR_NOTFOUND if the string was NULL

**Call shape [`apr_escape_hex`](../text.lm2#L1165):**

```lm2
text\apr\escape_hex(input_dest input_src input_srclen input_colon input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_escape.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L345) · [apr_escape.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L354)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ce0dbe7f794cfc9d"></a>
## `apr_escape_ldap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@char` | The destination buffer, can be NULL |
| `src` | `const_void_ptr` | The original buffer |
| `srclen` | `apr_ssize_t` | The length of the original buffer |
| `flags` | `int` | APR_ESCAPE_LDAP_DN for RFC4514, APR_ESCAPE_LDAP_FILTER for RFC4515, APR_ESCAPE_LDAP_ALL for both |
| `len` | `@apr_size_t` | If present, returns the length of the string |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_escape_ldap ( char * dest , const void * src , apr_ssize_t srclen , int flags , apr_size_t * len )
```

Apply LDAP escaping to binary data. Characters from RFC4514 and RFC4515 are escaped with their hex equivalents.

**Result:** APR_SUCCESS, or APR_NOTFOUND if the string was NULL

**Call shape [`apr_escape_ldap`](../text.lm2#L1185):**

```lm2
text\apr\escape_ldap(input_dest input_src input_srclen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_escape.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L397) · [apr_escape.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L408)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1776000e12102593"></a>
## `apr_escape_path`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `escaped` | `@char` | Optional buffer to write the encoded string, can be NULL |
| `path` | `const_char_ptr` | The original string |
| `slen` | `apr_ssize_t` | The length of the original string, or APR_ESCAPE_STRING |
| `partial` | `int` | If non zero, suppresses the prepending of "./" |
| `len` | `@apr_size_t` | If present, returns the length of the string |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_escape_path ( char * escaped , const char * path , apr_ssize_t slen , int partial , apr_size_t * len )
```

Converts an OS path to a URL, in an OS dependent way, as defined in RFC1808. In all cases if a ':' occurs before the first '/' in the URL, the URL should be prefixed with "./" (or the ':' escaped). In the case of Unix, this means leaving '/' alone, but otherwise doing what escape_path_segment() does. For efficiency reasons, we don't use escape_path_segment(), which is provided for reference. Again, RFC 1808 is where this stuff is defined.

If partial is set, os_escape_path() assumes that the path will be appended to
something with a '/' in it (and thus does not prefix "./").

**Result:** APR_SUCCESS, or APR_NOTFOUND if no changes to the string were
detected or if the string was NULL

**Call shape [`apr_escape_path`](../text.lm2#L1028):**

```lm2
text\apr\escape_path(input_escaped input_path input_slen input_partial input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_escape.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L168) · [apr_escape.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L187)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_72e952d197f1cf64"></a>
## `apr_escape_path_segment`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `escaped` | `@char` | Optional buffer to write the encoded string, can be NULL |
| `str` | `const_char_ptr` | The original string |
| `slen` | `apr_ssize_t` | The length of the original string, or APR_ESCAPE_STRING |
| `len` | `@apr_size_t` | If present, returns the length of the string |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_escape_path_segment ( char * escaped , const char * str , apr_ssize_t slen , apr_size_t * len )
```

Escape a path segment, as defined in RFC1808.

**Result:** APR_SUCCESS, or APR_NOTFOUND if no changes to the string were
detected or the string was NULL

**Call shape [`apr_escape_path_segment`](../text.lm2#L1087):**

```lm2
text\apr\escape_path_segment(input_escaped input_str input_slen input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_escape.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L144) · [apr_escape.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L154)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0460221c9d7632a6"></a>
## `apr_escape_shell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `escaped` | `@char` | Optional buffer to write the encoded string, can be NULL |
| `str` | `const_char_ptr` | The original string |
| `slen` | `apr_ssize_t` | The length of the original string, or APR_ESCAPE_STRING |
| `len` | `@apr_size_t` | If present, returns the length of the string |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_escape_shell ( char * escaped , const char * str , apr_ssize_t slen , apr_size_t * len )
```

Perform shell escaping on the provided string.

Shell escaping causes characters to be prefixed with a '\' character.

**Result:** APR_SUCCESS, or APR_NOTFOUND if no changes to the string were
detected or the string was NULL

**Call shape [`apr_escape_shell`](../text.lm2#L1097):**

```lm2
text\apr\escape_shell(input_escaped input_str input_slen input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_escape.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L73) · [apr_escape.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L85)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_bab85f5ed6b14f12"></a>
## `apr_escape_urlencoded`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `escaped` | `@char` | Optional buffer to write the encoded string, can be NULL |
| `str` | `const_char_ptr` | The original string |
| `slen` | `apr_ssize_t` | The length of the original string, or APR_ESCAPE_STRING |
| `len` | `@apr_size_t` | If present, returns the length of the string |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_escape_urlencoded ( char * escaped , const char * str , apr_ssize_t slen , apr_size_t * len )
```

Urlencode a string, as defined in http://www.w3.org/TR/html401/interact/forms.html#h-17.13.4.1.

**Result:** APR_SUCCESS, or APR_NOTFOUND if no changes to the string were
detected or if the stirng was NULL

**Call shape [`apr_escape_urlencoded`](../text.lm2#L1107):**

```lm2
text\apr\escape_urlencoded(input_escaped input_str input_slen input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_escape.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L211) · [apr_escape.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L222)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_81ded4b79e7ab9c0"></a>
## `apr_file_append`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `from_path` | `const_char_ptr` | The full path to the source file (use / on all systems) |
| `to_path` | `const_char_ptr` | The full path to the destination file (use / on all systems) |
| `perms` | `apr_fileperms_t` | Access permissions for the destination file if it is created. In place of the usual or'd combination of file permissions, the value #APR_FPROT_FILE_SOURCE_PERMS may be given, in which case the source file's permissions are copied. |
| `pool` | `@apr_pool_t` | The pool to use. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_append ( const char * from_path , const char * to_path , apr_fileperms_t perms , apr_pool_t * pool )
```

Append the specified file to another file. The new file does not need to exist, it will be created if required. Note that advanced filesystem permissions such as ACLs are not duplicated by this API. The target permissions (including duplicating the source file permissions) are assigned only when the target file does not yet exist.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_append`](../fs.lm2#L307):**

```lm2
fs\apr\file_append(input_from_path input_to_path input_perms input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L308) · [apr_file_io.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L323)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b082afbc4ce7eb92"></a>
## `apr_file_attrs_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fname` | `const_char_ptr` | The full path to the file (using / on all systems) |
| `attributes` | `apr_fileattrs_t` | Or'd combination of |
| `attr_mask` | `apr_fileattrs_t` | Mask of valid bits in attributes. |
| `pool` | `@apr_pool_t` | the pool to use. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_attrs_set ( const char * fname , apr_fileattrs_t attributes , apr_fileattrs_t attr_mask , apr_pool_t * pool )
```

Set attributes of the specified file. #APR_FILE_ATTR_READONLY - make the file readonly #APR_FILE_ATTR_EXECUTABLE - make the file executable #APR_FILE_ATTR_HIDDEN - make the file hidden This function should be used in preference to explicit manipulation of the file permissions, because the operations to provide these attributes are platform specific and may involve more than simply setting permission bits.

**Native result:** `apr_status_t`.

warning: Platforms which do not implement this feature will return
#APR_ENOTIMPL.

**Call shape [`apr_file_attrs_set`](../fs.lm2#L220):**

```lm2
fs\apr\file_attrs_set(input_fname input_attributes input_attr_mask input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L862) · [apr_file_io.h:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L878)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ac9e30e222cf1ef1"></a>
## `apr_file_buffer_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thefile` | `@apr_file_t` | The file handle that is to be modified |
| `buffer` | `@char` | The buffer |
| `bufsize` | `apr_size_t` | The size of the buffer |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_buffer_set ( apr_file_t * thefile , char * buffer , apr_size_t bufsize )
```

Give the specified apr file handle a new buffer It is possible to add a buffer to previously unbuffered file handles, the #APR_FOPEN_BUFFERED flag will be added to the file handle's flags. Likewise, with buffer=NULL and bufsize=0 arguments it is possible to make a previously buffered file handle unbuffered.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_buffer_set`](../fs.lm2#L623):**

```lm2
fs\apr\file_buffer_set(input_thefile input_buffer input_bufsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L655) · [apr_file_io.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L666)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2e8365ad0dce8f9f"></a>
## `apr_file_buffer_size_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thefile` | `@apr_file_t` | The file handle |

**LMX result type:** `apr_size_t`.

```c
APR_DECLARE ( apr_size_t ) apr_file_buffer_size_get ( apr_file_t * thefile )
```

Get the size of any buffer for the specified apr file handle

**Native result:** `apr_size_t`.

**Call shape [`apr_file_buffer_size_get`](../fs.lm2#L1090):**

```lm2
fs\apr\file_buffer_size_get(input_thefile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L670) · [apr_file_io.h:674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L674)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4fc11637ae78cc36"></a>
## `apr_file_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@apr_file_t` | The file descriptor to close. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_close ( apr_file_t * file )
```

Close the specified file.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_close`](../fs.lm2#L1070):**

```lm2
fs\apr\file_close(input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L254) · [apr_file_io.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L258)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_622f6a0911a2975c"></a>
## `apr_file_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `from_path` | `const_char_ptr` | The full path to the original file (using / on all systems) |
| `to_path` | `const_char_ptr` | The full path to the new file (using / on all systems) |
| `perms` | `apr_fileperms_t` | Access permissions for the new file if it is created. In place of the usual or'd combination of file permissions, the value #APR_FPROT_FILE_SOURCE_PERMS may be given, in which case the source file's permissions are copied. |
| `pool` | `@apr_pool_t` | The pool to use. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_copy ( const char * from_path , const char * to_path , apr_fileperms_t perms , apr_pool_t * pool )
```

Copy the specified file to another file. The new file does not need to exist, it will be created if required.

**Native result:** `apr_status_t`.

warning: If the new file already exists, its contents will be overwritten.

**Call shape [`apr_file_copy`](../fs.lm2#L318):**

```lm2
fs\apr\file_copy(input_from_path input_to_path input_perms input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L291) · [apr_file_io.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L303)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9492d6c0968a0290"></a>
## `apr_file_data_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@@` | The user data associated with the file. |
| `key` | `const_char_ptr` | The key to use for retrieving data associated with this file. |
| `file` | `@apr_file_t` | The currently open file. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_data_get ( void * * data , const char * key , apr_file_t * file )
```

Return the data associated with the current file.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_data_get`](../fs.lm2#L759):**

```lm2
fs\apr\file_data_get(input_data input_key input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L816) · [apr_file_io.h:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L822)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1b34cac6d3ac8dda"></a>
## `apr_file_data_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@apr_file_t` | The currently open file. |
| `data` | `@` | The user data to associate with the file. |
| `key` | `const_char_ptr` | The key to use for associating data with the file. |
| `cleanup` | `apr_file_data_set_cleanup_callback` | The cleanup routine to use when the file is destroyed. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_data_set ( apr_file_t * file , void * data , const char * key , apr_status_t ( * cleanup ) ( void * ) )
```

Set the data associated with the current file.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_data_set`](../fs.lm2#L559):**

```lm2
fs\apr\file_data_set(input_file input_data input_key input_cleanup)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L825) · [apr_file_io.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L832)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0a844364560d5893"></a>
## `apr_file_datasync`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thefile` | `@apr_file_t` | The file descriptor to sync |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_datasync ( apr_file_t * thefile )
```

Transfer all file modified data to disk.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_datasync`](../fs.lm2#L1100):**

```lm2
fs\apr\file_datasync(input_thefile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L611) · [apr_file_io.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L615)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c0b7800318bdd098"></a>
## `apr_file_dup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `new_file` | `@@apr_file_t` | The structure to duplicate into. |
| `old_file` | `@apr_file_t` | The file to duplicate. |
| `p` | `@apr_pool_t` | The pool to use for the new file. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_dup ( apr_file_t * * new_file , apr_file_t * old_file , apr_pool_t * p )
```

Duplicate the specified file descriptor. *new_file must point to a valid apr_file_t, or point to NULL.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_dup`](../fs.lm2#L861):**

```lm2
fs\apr\file_dup(input_new_file input_old_file input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L617) · [apr_file_io.h:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L624)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ec633c45883679ca"></a>
## `apr_file_dup2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `new_file` | `@apr_file_t` | The old file that is to be closed and reused |
| `old_file` | `@apr_file_t` | The file to duplicate |
| `p` | `@apr_pool_t` | The pool to use for the new file |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_dup2 ( apr_file_t * new_file , apr_file_t * old_file , apr_pool_t * p )
```

Duplicate the specified file descriptor and close the original new_file MUST point at a valid apr_file_t. It cannot be NULL.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_dup2`](../fs.lm2#L593):**

```lm2
fs\apr\file_dup2(input_new_file input_old_file input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L628) · [apr_file_io.h:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L636)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ac8f030924868b5c"></a>
## `apr_file_eof`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fptr` | `@apr_file_t` | The apr file we are testing. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_eof ( apr_file_t * fptr )
```

Are we at the end of the file Returns #APR_EOF if we are at the end of file, #APR_SUCCESS otherwise.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_eof`](../fs.lm2#L1080):**

```lm2
fs\apr\file_eof(input_fptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L328) · [apr_file_io.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L333)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1046752e221e8a0b"></a>
## `apr_file_flags_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@apr_file_t` | Open APR file object holding its native handle, access flags, buffering and pool association. † |

**LMX result type:** `apr_int32_t`.

```c
APR_DECLARE ( apr_int32_t ) apr_file_flags_get ( apr_file_t * f )
```

Retrieve the flags that were passed into apr_file_open() when the file was opened.

**Result:** apr_int32_t the flags

**Call shape [`apr_file_flags_get`](../fs.lm2#L1060):**

```lm2
fs\apr\file_flags_get(input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L943) · [apr_file_io.h:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L948)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_16b398c43792622f"></a>
## `apr_file_flush`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thefile` | `@apr_file_t` | The file descriptor to flush |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_flush ( apr_file_t * thefile )
```

Flush the file's buffer.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_flush`](../fs.lm2#L1106):**

```lm2
fs\apr\file_flush(input_thefile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L599) · [apr_file_io.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L603)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_19695abc2f106907"></a>
## `apr_file_getc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `@char` | The character to read into |
| `thefile` | `@apr_file_t` | The file descriptor to read from |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_getc ( char * ch , apr_file_t * thefile )
```

Read a character from the specified file.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_getc`](../fs.lm2#L730):**

```lm2
fs\apr\file_getc(input_ch input_thefile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L567) · [apr_file_io.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L572)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d47bd9b96bb6d82a"></a>
## `apr_file_gets`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@char` | The buffer to store the string in. |
| `len` | `int` | The length of the string |
| `thefile` | `@apr_file_t` | The file descriptor to read from |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_gets ( char * str , int len , apr_file_t * thefile )
```

Read a line from the specified file The buffer will be NUL-terminated if any characters are stored. The newline at the end of the line will not be stripped.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_gets`](../fs.lm2#L717):**

```lm2
fs\apr\file_gets(input_str input_len input_thefile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L581) · [apr_file_io.h:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L589)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_52bf3629dbf4a40b"></a>
## `apr_file_info_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `finfo` | `@apr_finfo_t` | Where to store the information about the file. |
| `wanted` | `apr_int32_t` | The desired apr_finfo_t fields, as a bit flag of APR_FINFO_* values |
| `thefile` | `@apr_file_t` | The file to get information about. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_info_get ( apr_finfo_t * finfo , apr_int32_t wanted , apr_file_t * thefile )
```

get the specified file's stats.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_info_get`](../fs.lm2#L683):**

```lm2
fs\apr\file_info_get(input_finfo input_wanted input_thefile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L924) · [apr_file_io.h:930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L930)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7a67f89a6fdcaa8e"></a>
## `apr_file_link`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `from_path` | `const_char_ptr` | The full path to the original file (using / on all systems) |
| `to_path` | `const_char_ptr` | The full path to the new file (using / on all systems) |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_link ( const char * from_path , const char * to_path )
```

Create a hard link to the specified file. Both files must reside on the same device.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_link`](../fs.lm2#L170):**

```lm2
fs\apr\file_link(input_from_path input_to_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L282) · [apr_file_io.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L288)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a143e04bc1047cbc"></a>
## `apr_file_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thefile` | `@apr_file_t` | The file to lock. |
| `type` | `int` | The type of lock to establish on the file. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_lock ( apr_file_t * thefile , int type )
```

Establish a lock on the specified, open file. The lock may be advisory or mandatory, at the discretion of the platform. The lock applies to the file as a whole, rather than a specific range. Locks are established on a per-thread/process basis; a second lock by the same thread will not block.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_lock`](../fs.lm2#L522):**

```lm2
fs\apr\file_lock(input_thefile input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L789) · [apr_file_io.h:798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L798)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d52131b97f4ac852"></a>
## `apr_file_mktemp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@@apr_file_t` | The apr file to use as a temporary file. |
| `templ` | `@char` | The template to use when creating a temp file. |
| `flags` | `apr_int32_t` | The flags to open the file with. If this is zero, the file is opened with #APR_FOPEN_CREATE \| #APR_FOPEN_READ \| #APR_FOPEN_WRITE \| #APR_FOPEN_EXCL \| #APR_FOPEN_DELONCLOSE |
| `p` | `@apr_pool_t` | The pool to allocate the file out of. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_mktemp ( apr_file_t * * fp , char * templ , apr_int32_t flags , apr_pool_t * p )
```

Open a temporary file

This function  generates  a unique temporary file name from template.
The last six characters of template must be XXXXXX and these are replaced
with a string that makes the filename unique. Since it will  be  modified,
template must not be a string constant, but should be declared as a character
array.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_mktemp`](../fs.lm2#L918):**

```lm2
fs\apr\file_mktemp(input_fp input_templ input_flags input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L966) · [apr_file_io.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L983)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_bdefca3781d3a09d"></a>
## `apr_file_mtime_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fname` | `const_char_ptr` | The full path to the file (using / on all systems) |
| `mtime` | `apr_time_t` | The mtime to apply to the file. |
| `pool` | `@apr_pool_t` | The pool to use. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_mtime_set ( const char * fname , apr_time_t mtime , apr_pool_t * pool )
```

Set the mtime of the specified file.

**Native result:** `apr_status_t`.

warning: Platforms which do not implement this feature will return
#APR_ENOTIMPL.

**Call shape [`apr_file_mtime_set`](../fs.lm2#L286):**

```lm2
fs\apr\file_mtime_set(input_fname input_mtime input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L883) · [apr_file_io.h:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L891)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5bd3395cb8ed3871"></a>
## `apr_file_name_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `new_path` | `const_char_ptr_ptr` | The path of the file. |
| `thefile` | `@apr_file_t` | The currently open file. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_name_get ( const char * * new_path , apr_file_t * thefile )
```

return the file name of the current file.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_name_get`](../fs.lm2#L367):**

```lm2
fs\apr\file_name_get(input_new_path input_thefile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L808) · [apr_file_io.h:813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L813)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_62db23e9835d74ca"></a>
## `apr_file_namedpipe_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_char_ptr` | The filename of the named pipe |
| `perm` | `apr_fileperms_t` | The permissions for the newly created pipe. |
| `pool` | `@apr_pool_t` | The pool to operate on. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_namedpipe_create ( const char * filename , apr_fileperms_t perm , apr_pool_t * pool )
```

Create a named pipe.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_namedpipe_create`](../fs.lm2#L248):**

```lm2
fs\apr\file_namedpipe_create(input_filename input_perm input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L760) · [apr_file_io.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L766)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d1827ef6050e00ff"></a>
## `apr_file_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `newf` | `@@apr_file_t` | The opened file descriptor. |
| `fname` | `const_char_ptr` | The full path to the file (using / on all systems) |
| `flag` | `apr_int32_t` | Or'ed value of: |
| `perm` | `apr_fileperms_t` | Access permissions for file. |
| `pool` | `@apr_pool_t` | The pool to use. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_open ( apr_file_t * * newf , const char * fname , apr_int32_t flag , apr_fileperms_t perm , apr_pool_t * pool )
```

Open the specified file. #APR_FOPEN_READ open for reading #APR_FOPEN_WRITE open for writing #APR_FOPEN_CREATE create the file if not there #APR_FOPEN_APPEND file ptr is set to end prior to all writes #APR_FOPEN_TRUNCATE set length to zero if file exists #APR_FOPEN_BINARY not a text file #APR_FOPEN_BUFFERED buffer the data. Default is non-buffered #APR_FOPEN_EXCL return error if #APR_FOPEN_CREATE and file exists #APR_FOPEN_DELONCLOSE delete the file after closing #APR_FOPEN_XTHREAD Platform dependent tag to open the file for use across multiple threads #APR_FOPEN_SHARELOCK Platform dependent support for higher level locked read/write access to support writes across process/machines #APR_FOPEN_NOCLEANUP Do not register a cleanup with the pool passed in on the `pool` argument (see below) #APR_FOPEN_SENDFILE_ENABLED Open with appropriate platform semantics for sendfile operations. Advisory only, apr_socket_sendfile does not check this flag #APR_FOPEN_LARGEFILE Platform dependent flag to enable large file support, see WARNING below #APR_FOPEN_SPARSE Platform dependent flag to enable sparse file support, see WARNING below #APR_FOPEN_NONBLOCK Platform dependent flag to enable non blocking file io If perm is #APR_FPROT_OS_DEFAULT and the file is being created, appropriate default permissions will be used. By default, the returned file descriptor will not be inherited by child processes created by apr_proc_create(). This can be changed using apr_file_inherit_set().

**Native result:** `apr_status_t`.

**Call shape [`apr_file_open`](../fs.lm2#L846):**

```lm2
fs\apr\file_open(input_newf input_fname input_flag input_perm input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L212) · [apr_file_io.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L250)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_60246772f8fee89f"></a>
## `apr_file_open_flags_stderr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thefile` | `@@apr_file_t` | The apr file to use as stderr. |
| `flags` | `apr_int32_t` | The flags to open the file with. Only the |
| `pool` | `@apr_pool_t` | The pool to allocate the file out of. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_open_flags_stderr ( apr_file_t * * thefile , apr_int32_t flags , apr_pool_t * pool )
```

open standard error as an apr file pointer, with flags. #APR_FOPEN_EXCL #APR_FOPEN_BUFFERED #APR_FOPEN_XTHREAD #APR_FOPEN_SHARELOCK #APR_FOPEN_SENDFILE_ENABLED #APR_FOPEN_LARGEFILE

flags should be used. The #APR_FOPEN_WRITE flag will
be set unconditionally.
See remarks for apr_file_open_stderr().

**Native result:** `apr_status_t`.

**Call shape [`apr_file_open_flags_stderr`](../fs.lm2#L806):**

```lm2
fs\apr\file_open_flags_stderr(input_thefile input_flags input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L373) · [apr_file_io.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L390)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5e9c73078a15e3a1"></a>
## `apr_file_open_flags_stdin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thefile` | `@@apr_file_t` | The apr file to use as stdin. |
| `flags` | `apr_int32_t` | The flags to open the file with. Only the |
| `pool` | `@apr_pool_t` | The pool to allocate the file out of. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_open_flags_stdin ( apr_file_t * * thefile , apr_int32_t flags , apr_pool_t * pool )
```

open standard input as an apr file pointer, with flags. #APR_FOPEN_EXCL #APR_FOPEN_BUFFERED #APR_FOPEN_XTHREAD #APR_FOPEN_SHARELOCK #APR_FOPEN_SENDFILE_ENABLED #APR_FOPEN_LARGEFILE

flags should be used. The #APR_FOPEN_WRITE flag will
be set unconditionally.
See remarks for apr_file_open_stderr().

**Native result:** `apr_status_t`.

**Call shape [`apr_file_open_flags_stdin`](../fs.lm2#L815):**

```lm2
fs\apr\file_open_flags_stdin(input_thefile input_flags input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L415) · [apr_file_io.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L432)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4690aacf9a0e88a0"></a>
## `apr_file_open_flags_stdout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thefile` | `@@apr_file_t` | The apr file to use as stdout. |
| `flags` | `apr_int32_t` | The flags to open the file with. Only the |
| `pool` | `@apr_pool_t` | The pool to allocate the file out of. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_open_flags_stdout ( apr_file_t * * thefile , apr_int32_t flags , apr_pool_t * pool )
```

open standard output as an apr file pointer, with flags. #APR_FOPEN_EXCL #APR_FOPEN_BUFFERED #APR_FOPEN_XTHREAD #APR_FOPEN_SHARELOCK #APR_FOPEN_SENDFILE_ENABLED #APR_FOPEN_LARGEFILE

flags should be used. The #APR_FOPEN_WRITE flag will
be set unconditionally.
See remarks for apr_file_open_stderr().

**Native result:** `apr_status_t`.

**Call shape [`apr_file_open_flags_stdout`](../fs.lm2#L824):**

```lm2
fs\apr\file_open_flags_stdout(input_thefile input_flags input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L394) · [apr_file_io.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L411)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_31b5660a33f5ad6b"></a>
## `apr_file_open_stderr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thefile` | `@@apr_file_t` | The apr file to use as stderr. |
| `pool` | `@apr_pool_t` | The pool to allocate the file out of. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_open_stderr ( apr_file_t * * thefile , apr_pool_t * pool )
```

Open standard error as an apr file pointer. The only reason that the apr_file_open_std* functions exist is that you may not always have a stderr/out/in on Windows. This is generally a problem with newer versions of Windows and services.

The other problem is that the C library functions generally work
differently on Windows and Unix.  So, by using apr_file_open_std*
functions, you can get a handle to an APR struct that works with
the APR functions which are supposed to work identically on all
platforms.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_open_stderr`](../fs.lm2#L886):**

```lm2
fs\apr\file_open_stderr(input_thefile input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L335) · [apr_file_io.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L350)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9ad779bc6b9d0370"></a>
## `apr_file_open_stdin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thefile` | `@@apr_file_t` | The apr file to use as stdin. |
| `pool` | `@apr_pool_t` | The pool to allocate the file out of. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_open_stdin ( apr_file_t * * thefile , apr_pool_t * pool )
```

open standard input as an apr file pointer. See remarks for apr_file_open_stderr().

**Native result:** `apr_status_t`.

**Call shape [`apr_file_open_stdin`](../fs.lm2#L893):**

```lm2
fs\apr\file_open_stdin(input_thefile input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L363) · [apr_file_io.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L370)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fb0dab6eaaeb4e6c"></a>
## `apr_file_open_stdout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thefile` | `@@apr_file_t` | The apr file to use as stdout. |
| `pool` | `@apr_pool_t` | The pool to allocate the file out of. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_open_stdout ( apr_file_t * * thefile , apr_pool_t * pool )
```

open standard output as an apr file pointer. See remarks for apr_file_open_stderr().

**Native result:** `apr_status_t`.

**Call shape [`apr_file_open_stdout`](../fs.lm2#L900):**

```lm2
fs\apr\file_open_stdout(input_thefile input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L353) · [apr_file_io.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L360)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_57f929965ebd4766"></a>
## `apr_file_perms_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fname` | `const_char_ptr` | The file (name) to apply the permissions to. |
| `perms` | `apr_fileperms_t` | The permission bits to apply to the file. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_perms_set ( const char * fname , apr_fileperms_t perms )
```

set the specified file's permission bits.

**Native result:** `apr_status_t`.

warning: Some platforms may not be able to apply all of the
available permission bits; #APR_INCOMPLETE will be returned if some
permissions are specified which could not be set.

warning: Platforms which do not implement this feature will return
#APR_ENOTIMPL.

**Call shape [`apr_file_perms_set`](../fs.lm2#L233):**

```lm2
fs\apr\file_perms_set(input_fname input_perms)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L847) · [apr_file_io.h:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L859)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7a96ecbcbc374075"></a>
## `apr_file_pipe_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `@@apr_file_t` | The newly created pipe's file for reading. |
| `out` | `@@apr_file_t` | The newly created pipe's file for writing. |
| `pool` | `@apr_pool_t` | The pool to operate on. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_pipe_create ( apr_file_t * * in , apr_file_t * * out , apr_pool_t * pool )
```

Create an anonymous pipe. By default, the returned file descriptors will be inherited by child processes created using apr_proc_create(). This can be changed using apr_file_inherit_unset(). Some platforms cannot toggle between blocking and nonblocking, and when passing a pipe as a standard handle to an application which does not expect it, a non-blocking stream will fluxor the client app.

**Native result:** `apr_status_t`.

deprecated: @see apr_file_pipe_create_pools()

**Call shape [`apr_file_pipe_create`](../fs.lm2#L978):**

```lm2
fs\apr\file_pipe_create(input_in input_out input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L691) · [apr_file_io.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L704)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_cc8a7d22733b4991"></a>
## `apr_file_pipe_create_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `@@apr_file_t` | The newly created pipe's file for reading. |
| `out` | `@@apr_file_t` | The newly created pipe's file for writing. |
| `blocking` | `apr_int32_t` | one of these values defined in apr_thread_proc.h; |
| `pool` | `@apr_pool_t` | The pool to operate on. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_pipe_create_ex ( apr_file_t * * in , apr_file_t * * out , apr_int32_t blocking , apr_pool_t * pool )
```

Create an anonymous pipe which portably supports async timeout options. #APR_FULL_BLOCK #APR_READ_BLOCK #APR_WRITE_BLOCK #APR_FULL_NONBLOCK By default, the returned file descriptors will be inherited by child processes created using apr_proc_create(). This can be changed using apr_file_inherit_unset(). Some platforms cannot toggle between blocking and nonblocking, and when passing a pipe as a standard handle to an application which does not expect it, a non-blocking stream will fluxor the client app. Use this function rather than apr_file_pipe_create() to create pipes where one or both ends require non-blocking semantics.

**Native result:** `apr_status_t`.

deprecated: @see apr_file_pipe_create_pools()

**Call shape [`apr_file_pipe_create_ex`](../fs.lm2#L938):**

```lm2
fs\apr\file_pipe_create_ex(input_in input_out input_blocking input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L708) · [apr_file_io.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L728)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0901a5455c854fd6"></a>
## `apr_file_pipe_create_pools`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `@@apr_file_t` | The newly created pipe's file for reading. |
| `out` | `@@apr_file_t` | The newly created pipe's file for writing. |
| `blocking` | `apr_int32_t` | one of these values defined in apr_thread_proc.h; |
| `pool_in` | `@apr_pool_t` | The pool for the reading pipe. |
| `pool_out` | `@apr_pool_t` | The pool for the writing pipe. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_pipe_create_pools ( apr_file_t * * in , apr_file_t * * out , apr_int32_t blocking , apr_pool_t * pool_in , apr_pool_t * pool_out )
```

Create an anonymous pipe which portably supports async timeout options, placing each side of the pipe in a different pool. #APR_FULL_BLOCK #APR_READ_BLOCK #APR_WRITE_BLOCK #APR_FULL_NONBLOCK By default, the returned file descriptors will be inherited by child processes created using apr_proc_create(). This can be changed using apr_file_inherit_unset(). Some platforms cannot toggle between blocking and nonblocking, and when passing a pipe as a standard handle to an application which does not expect it, a non-blocking stream will fluxor the client app. Use this function rather than apr_file_pipe_create() to create pipes where one or both ends require non-blocking semantics.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_pipe_create_pools`](../fs.lm2#L960):**

```lm2
fs\apr\file_pipe_create_pools(input_in input_out input_blocking input_pool_in input_pool_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L733) · [apr_file_io.h:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L754)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_12df88ef2f19ba88"></a>
## `apr_file_pipe_timeout_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thepipe` | `@apr_file_t` | The pipe we are getting a timeout for. |
| `timeout` | `@apr_interval_time_t` | The current timeout value in microseconds. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_pipe_timeout_get ( apr_file_t * thepipe , apr_interval_time_t * timeout )
```

Get the timeout value for a pipe or manipulate the blocking state.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_pipe_timeout_get`](../fs.lm2#L606):**

```lm2
fs\apr\file_pipe_timeout_get(input_thepipe input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L770) · [apr_file_io.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L775)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_dab7da466f853bde"></a>
## `apr_file_pipe_timeout_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thepipe` | `@apr_file_t` | The pipe we are setting a timeout on. |
| `timeout` | `apr_interval_time_t` | The timeout value in microseconds.  Values < 0 mean wait forever, 0 means do not wait at all. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_pipe_timeout_set ( apr_file_t * thepipe , apr_interval_time_t timeout )
```

Set the timeout value for a pipe or manipulate the blocking state.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_pipe_timeout_set`](../fs.lm2#L440):**

```lm2
fs\apr\file_pipe_timeout_set(input_thepipe input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L778) · [apr_file_io.h:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L784)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6556b8497bfb4ee7"></a>
## `apr_file_printf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fptr` | `@apr_file_t` | The file to write to. |
| `format` | `const_char_ptr` | The format string |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
APR_DECLARE_NONSTD ( int ) apr_file_printf ( apr_file_t * fptr , const char * format , ... ) __attribute__ ( ( format ( printf , 2 , 3 ) ) )
```

Write a string to a file using a printf format. ... The values to substitute in the format string

**Result:** The number of bytes written

**Call form `apr_file_printf`:** variadic arguments require a finite typed specialization

Source: [apr_file_io.h:836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L836) · [apr_file_io.h:843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L843)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_dabc8e32d904d8aa"></a>
## `apr_file_putc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `char` | The character to write. |
| `thefile` | `@apr_file_t` | The file descriptor to write to |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_putc ( char ch , apr_file_t * thefile )
```

Write a character into the specified file.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_putc`](../fs.lm2#L193):**

```lm2
fs\apr\file_putc(input_ch input_thefile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L560) · [apr_file_io.h:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L565)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8b179abc63941d00"></a>
## `apr_file_puts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | The string to write. |
| `thefile` | `@apr_file_t` | The file descriptor to write to |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_puts ( const char * str , apr_file_t * thefile )
```

Write the string into the specified file.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_puts`](../fs.lm2#L393):**

```lm2
fs\apr\file_puts(input_str input_thefile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L592) · [apr_file_io.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L597)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7316e6875aa50689"></a>
## `apr_file_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thefile` | `@apr_file_t` | The file descriptor to read from. |
| `buf` | `@` | The buffer to store the data to. |
| `nbytes` | `@apr_size_t` | On entry, the number of bytes to read; on exit, the number of bytes read. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_read ( apr_file_t * thefile , void * buf , apr_size_t * nbytes )
```

Read data from the specified file. apr_file_read() will read up to the specified number of bytes, but never more. If there isn't enough data to fill that number of bytes, all of the available data is read. The third argument is modified to reflect the number of bytes read. If a char was put back into the stream via ungetc, it will be the first character returned.

It is not possible for both bytes to be read and an #APR_EOF
or other error to be returned.  #APR_EINTR is never returned.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_read`](../fs.lm2#L577):**

```lm2
fs\apr\file_read(input_thefile input_buf input_nbytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L436) · [apr_file_io.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L453)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_df6e4d6aaea5281c"></a>
## `apr_file_read_full`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thefile` | `@apr_file_t` | The file descriptor to read from. |
| `buf` | `@` | The buffer to store the data to. |
| `nbytes` | `apr_size_t` | The number of bytes to read. |
| `bytes_read` | `@apr_size_t` | If non-NULL, this will contain the number of bytes read. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_read_full ( apr_file_t * thefile , void * buf , apr_size_t nbytes , apr_size_t * bytes_read )
```

Read data from the specified file, ensuring that the buffer is filled before returning. apr_file_read_full() will read up to the specified number of bytes, but never more. If there isn't enough data to fill that number of bytes, then the process/thread will block until it is available or EOF is reached. If a char was put back into the stream via ungetc, it will be the first character returned.

It is possible for both bytes to be read and an error to be
returned.  And if *bytes_read is less than nbytes, an accompanying
error is _always_ returned.

#APR_EINTR is never returned.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_read_full`](../fs.lm2#L542):**

```lm2
fs\apr\file_read_full(input_thefile input_buf input_nbytes input_bytes_read)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L493) · [apr_file_io.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L513)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_70800fd3450d4b86"></a>
## `apr_file_remove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | The full path to the file (using / on all systems) |
| `pool` | `@apr_pool_t` | The pool to use. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_remove ( const char * path , apr_pool_t * pool )
```

Delete the specified file. If the file is open, it won't be removed until all instances are closed.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_remove`](../fs.lm2#L426):**

```lm2
fs\apr\file_remove(input_path input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L260) · [apr_file_io.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L267)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_03437c3735bb5f9b"></a>
## `apr_file_rename`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `from_path` | `const_char_ptr` | The full path to the original file (using / on all systems) |
| `to_path` | `const_char_ptr` | The full path to the new file (using / on all systems) |
| `pool` | `@apr_pool_t` | The pool to use. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_rename ( const char * from_path , const char * to_path , apr_pool_t * pool )
```

Rename the specified file.

**Native result:** `apr_status_t`.

warning: If a file exists at the new location, then it will be
overwritten.  Moving files or directories across devices may not be
possible.

**Call shape [`apr_file_rename`](../fs.lm2#L333):**

```lm2
fs\apr\file_rename(input_from_path input_to_path input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L269) · [apr_file_io.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L278)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_12cbfb044421a2ec"></a>
## `apr_file_seek`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thefile` | `@apr_file_t` | The file descriptor |
| `where` | `apr_seek_where_t` | How to move the pointer, one of: |
| `offset` | `@apr_off_t` | The offset to move the pointer to. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_seek ( apr_file_t * thefile , apr_seek_where_t where , apr_off_t * offset )
```

Move the read/write file offset to a specified byte within a file. #APR_SET -- set the offset to offset #APR_CUR -- add the offset to the current position #APR_END -- add the offset to the current file size The third argument is modified to be the offset the pointer was actually moved to.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_seek`](../fs.lm2#L470):**

```lm2
fs\apr\file_seek(input_thefile input_where input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L676) · [apr_file_io.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L687)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_27b8c0e3e4ff41ed"></a>
## `apr_file_setaside`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `new_file` | `@@apr_file_t` | Pointer in which to return the new apr_file_t |
| `old_file` | `@apr_file_t` | The file to move |
| `p` | `@apr_pool_t` | The pool to which the descriptor is to be moved |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_setaside ( apr_file_t * * new_file , apr_file_t * old_file , apr_pool_t * p )
```

Move the specified file descriptor to a new pool Unlike apr_file_dup2(), this function doesn't do an OS dup() operation on the underlying descriptor; it just moves the descriptor's apr_file_t wrapper to a new pool. The new pool need not be an ancestor of old_file's pool. After calling this function, old_file may not be used

**Native result:** `apr_status_t`.

**Call shape [`apr_file_setaside`](../fs.lm2#L871):**

```lm2
fs\apr\file_setaside(input_new_file input_old_file input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L640) · [apr_file_io.h:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L651)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2eba101bfc2753c6"></a>
## `apr_file_sync`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thefile` | `@apr_file_t` | The file descriptor to sync |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_sync ( apr_file_t * thefile )
```

Transfer all file modified data and metadata to disk.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_sync`](../fs.lm2#L1112):**

```lm2
fs\apr\file_sync(input_thefile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L605) · [apr_file_io.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L609)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c74c947e0c5d767e"></a>
## `apr_file_trunc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fp` | `@apr_file_t` | The file to truncate |
| `offset` | `apr_off_t` | The offset to truncate to. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_trunc ( apr_file_t * fp , apr_off_t offset )
```

Truncate the file's length to the specified offset The read/write file offset is repositioned to offset.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_trunc`](../fs.lm2#L453):**

```lm2
fs\apr\file_trunc(input_fp input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L935) · [apr_file_io.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L941)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_077f3893eb90d63e"></a>
## `apr_file_ungetc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ch` | `char` | The character to write. |
| `thefile` | `@apr_file_t` | The file descriptor to write to |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_ungetc ( char ch , apr_file_t * thefile )
```

Put a character back onto a specified stream.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_ungetc`](../fs.lm2#L200):**

```lm2
fs\apr\file_ungetc(input_ch input_thefile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L574) · [apr_file_io.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L579)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_bb8e3cd0d573fbdb"></a>
## `apr_file_unlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thefile` | `@apr_file_t` | The file to unlock. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_unlock ( apr_file_t * thefile )
```

Remove any outstanding locks on the file.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_unlock`](../fs.lm2#L1118):**

```lm2
fs\apr\file_unlock(input_thefile)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L800) · [apr_file_io.h:804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L804)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_bb33ed27d5708a6e"></a>
## `apr_file_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thefile` | `@apr_file_t` | The file descriptor to write to. |
| `buf` | `const_void_ptr` | The buffer which contains the data. |
| `nbytes` | `@apr_size_t` | On entry, the number of bytes to write; on exit, the number of bytes written. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_write ( apr_file_t * thefile , const void * buf , apr_size_t * nbytes )
```

Write data to the specified file. apr_file_write() will write up to the specified number of bytes, but never more. If the OS cannot write that many bytes, it will write as many as it can. The third argument is modified to reflect the * number of bytes written.

It is possible for both bytes to be written and an error to
be returned.  #APR_EINTR is never returned.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_write`](../fs.lm2#L507):**

```lm2
fs\apr\file_write(input_thefile input_buf input_nbytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L456) · [apr_file_io.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L471)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_defbdecafd6ab312"></a>
## `apr_file_write_full`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thefile` | `@apr_file_t` | The file descriptor to write to. |
| `buf` | `const_void_ptr` | The buffer which contains the data. |
| `nbytes` | `apr_size_t` | The number of bytes to write. |
| `bytes_written` | `@apr_size_t` | If non-NULL, set to the number of bytes written. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_write_full ( apr_file_t * thefile , const void * buf , apr_size_t nbytes , apr_size_t * bytes_written )
```

Write data to the specified file, ensuring that all of the data is written before returning. apr_file_write_full() will write up to the specified number of bytes, but never more. If the OS cannot write that many bytes, the process/thread will block until they can be written. Exceptional error such as "out of space" or "pipe closed" will terminate with an error.

It is possible for both bytes to be written and an error to
be returned.  And if *bytes_written is less than nbytes, an
accompanying error is _always_ returned.

#APR_EINTR is never returned.

**Native result:** `apr_status_t`.

**Call shape [`apr_file_write_full`](../fs.lm2#L490):**

```lm2
fs\apr\file_write_full(input_thefile input_buf input_nbytes input_bytes_written)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L517) · [apr_file_io.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L537)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3886f11bc50ef52a"></a>
## `apr_file_writev`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thefile` | `@apr_file_t` | The file descriptor to write to. |
| `vec` | `@const_struct_iovec` | The array from which to get the data to write to the file. |
| `nvec` | `apr_size_t` | The number of elements in the struct iovec array. This must be smaller than #APR_MAX_IOVEC_SIZE.  If it isn't, the function will fail with #APR_EINVAL. |
| `nbytes` | `@apr_size_t` | The number of bytes written. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_writev ( apr_file_t * thefile , const struct iovec * vec , apr_size_t nvec , apr_size_t * nbytes )
```

Write data from iovec array to the specified file. It is possible for both bytes to be written and an error to be returned. #APR_EINTR is never returned.

apr_file_writev() is available even if the underlying
operating system doesn't provide writev().

**Native result:** `apr_status_t`.

**Call shape [`apr_file_writev`](../fs.lm2#L642):**

```lm2
fs\apr\file_writev(input_thefile input_vec input_nvec input_nbytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L474) · [apr_file_io.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L489)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_263aea955ed78401"></a>
## `apr_file_writev_full`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thefile` | `@apr_file_t` | The file descriptor to write to. |
| `vec` | `@const_struct_iovec` | The array from which to get the data to write to the file. |
| `nvec` | `apr_size_t` | The number of elements in the struct iovec array. This must be smaller than #APR_MAX_IOVEC_SIZE.  If it isn't, the function will fail with #APR_EINVAL. |
| `nbytes` | `@apr_size_t` | The number of bytes written. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_file_writev_full ( apr_file_t * thefile , const struct iovec * vec , apr_size_t nvec , apr_size_t * nbytes )
```

Write data from iovec array to the specified file, ensuring that all of the data is written before returning. apr_file_writev_full() is available even if the underlying operating system doesn't provide writev().

**Native result:** `apr_status_t`.

**Call shape [`apr_file_writev_full`](../fs.lm2#L653):**

```lm2
fs\apr\file_writev_full(input_thefile input_vec input_nvec input_nbytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L543) · [apr_file_io.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L556)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b1a5a55affbcff30"></a>
## `apr_filepath_encoding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `style` | `@int` | points to a variable which receives the encoding style flag |
| `p` | `@apr_pool_t` | the pool to allocate any working storage |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_filepath_encoding ( int * style , apr_pool_t * p )
```

Determine the encoding used internally by the FilePath functions Use apr_os_locale_encoding() and/or apr_os_default_encoding() to get the name of the path encoding if it's not UTF-8.

**Native result:** `apr_status_t`.

**Call shape [`apr_filepath_encoding`](../fs.lm2#L744):**

```lm2
fs\apr\filepath_encoding(input_style input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_info.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L412) · [apr_file_info.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L419)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f433b74409a52857"></a>
## `apr_filepath_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `@@char` | the default path string returned |
| `flags` | `apr_int32_t` | optional flag APR_FILEPATH_NATIVE to retrieve the default file path in os-native format. |
| `p` | `@apr_pool_t` | the pool to allocate the default path string from |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_filepath_get ( char * * path , apr_int32_t flags , apr_pool_t * p )
```

Return the default file path (for relative file names)

**Native result:** `apr_status_t`.

**Call shape [`apr_filepath_get`](../fs.lm2#L993):**

```lm2
fs\apr\filepath_get(input_path input_flags input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_info.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L386) · [apr_file_info.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L393)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ffb64ba2016ab025"></a>
## `apr_filepath_list_merge`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `liststr` | `@@char` | the returned search path; may be NULL if `pathelts` is empty |
| `pathelts` | `@apr_array_header_t` | the components of the search path |
| `p` | `@apr_pool_t` | the pool to allocate the search path from |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_filepath_list_merge ( char * * liststr , apr_array_header_t * pathelts , apr_pool_t * p )
```

Merge a list of search path components into a single search path emtpy strings in the source array are ignored. the path separator in `liststr` is system specific; e.g., ':' on Unix, ';' on Windows, etc.

**Native result:** `apr_status_t`.

**Call shape [`apr_filepath_list_merge`](../fs.lm2#L1031):**

```lm2
fs\apr\filepath_list_merge(input_liststr input_pathelts input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_info.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L373) · [apr_file_info.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L382)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9095b6d45911e65b"></a>
## `apr_filepath_list_split`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pathelts` | `@@apr_array_header_t` | the returned components of the search path |
| `liststr` | `const_char_ptr` | the search path (e.g., <tt>getenv("PATH")</tt>) |
| `p` | `@apr_pool_t` | the pool to allocate the array and path components from |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_filepath_list_split ( apr_array_header_t * * pathelts , const char * liststr , apr_pool_t * p )
```

Split a search path into separate components empty path components do not become part of `pathelts.` the path separator in `liststr` is system specific; e.g., ':' on Unix, ';' on Windows, etc.

**Native result:** `apr_status_t`.

**Call shape [`apr_filepath_list_split`](../fs.lm2#L775):**

```lm2
fs\apr\filepath_list_split(input_pathelts input_liststr input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_info.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L360) · [apr_file_info.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L369)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d5706720145d03e1"></a>
## `apr_filepath_merge`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `newpath` | `@@char` | the merged paths returned |
| `rootpath` | `const_char_ptr` | the root file path (NULL uses the current working path) |
| `addpath` | `const_char_ptr` | the path to add to the root path |
| `flags` | `apr_int32_t` | the desired APR_FILEPATH_ rules to apply when merging |
| `p` | `@apr_pool_t` | the pool to allocate the new path string from |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_filepath_merge ( char * * newpath , const char * rootpath , const char * addpath , apr_int32_t flags , apr_pool_t * p )
```

Merge additional file path onto the previously processed rootpath if the flag APR_FILEPATH_TRUENAME is given, and the addpath contains wildcard characters ('*', '?') on platforms that don't support such characters within filenames, the paths will be merged, but the result code will be APR_EPATHWILD, and all further segments will not reflect the true filenames including the wildcard and following segments.

**Native result:** `apr_status_t`.

**Call shape [`apr_filepath_merge`](../fs.lm2#L1015):**

```lm2
fs\apr\filepath_merge(input_newpath input_rootpath input_addpath input_flags input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_info.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L341) · [apr_file_info.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L354)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f37ebe768a936a24"></a>
## `apr_filepath_name_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pathname` | `const_char_ptr` | The path to get the final element of |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_filepath_name_get ( const char * pathname )
```

return the final element of the pathname

For example:
"/foo/bar/gum"    -> "gum"
"/foo/bar/gum/"   -> ""
"gum"             -> "gum"
"bs\\path\\stuff" -> "stuff"

**Result:** the final element of the path

**Call shape [`apr_filepath_name_get`](../text.lm2#L202):**

```lm2
text\apr\filepath_name_get(input_pathname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_lib.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L71) · [apr_lib.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L84)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fe4c4aa63578b8c6"></a>
## `apr_filepath_root`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rootpath` | `const_char_ptr_ptr` | the root file path returned with APR_SUCCESS or APR_EINCOMPLETE |
| `filepath` | `const_char_ptr_ptr` | the pathname to parse for its root component |
| `flags` | `apr_int32_t` | the desired rules to apply, from  APR_FILEPATH_NATIVE    Use native path separators (e.g. '\' on Win32) APR_FILEPATH_TRUENAME  Tests that the root exists, and makes it proper |
| `p` | `@apr_pool_t` | the pool to allocate the new path string from |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_filepath_root ( const char * * rootpath , const char * * filepath , apr_int32_t flags , apr_pool_t * p )
```

Extract the rootpath from the given filepath on return, filepath points to the first non-root character in the given filepath. In the simplest example, given a filepath of "/foo", returns the rootpath of "/" and filepath points at "foo". This is far more complex on other platforms, which will canonicalize the root form to a consistant format, given the APR_FILEPATH_TRUENAME flag, and also test for the validity of that root (e.g., that a drive d:/ or network share //machine/foovol/). The function returns APR_ERELATIVE if filepath isn't rooted (an error), APR_EINCOMPLETE if the root path is ambiguous (but potentially legitimate, e.g. "/" on Windows is incomplete because it doesn't specify the drive letter), or APR_EBADPATH if the root is simply invalid. APR_SUCCESS is returned if filepath is an absolute path.

**Native result:** `apr_status_t`.

**Call shape [`apr_filepath_root`](../fs.lm2#L354):**

```lm2
fs\apr\filepath_root(input_rootpath input_filepath input_flags input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_info.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L313) · [apr_file_info.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L336)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1ec7bf2314b39b02"></a>
## `apr_filepath_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `path` | `const_char_ptr` | the default path returned |
| `p` | `@apr_pool_t` | the pool to allocate any working storage |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_filepath_set ( const char * path , apr_pool_t * p )
```

Set the default file path (for relative file names)

**Native result:** `apr_status_t`.

**Call shape [`apr_filepath_set`](../fs.lm2#L406):**

```lm2
fs\apr\filepath_set(input_path input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_info.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L396) · [apr_file_info.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L401)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c503ed2843a35086"></a>
## `apr_fnmatch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pattern` | `const_char_ptr` | The pattern to match to |
| `strings` | `const_char_ptr` | The string we are trying to match |
| `flags` | `int` | flags to use in the match.  Bitwise OR of:  APR_FNM_NOESCAPE       Disable backslash escaping APR_FNM_PATHNAME       Slash must be matched by slash APR_FNM_PERIOD         Period must be matched by period APR_FNM_CASE_BLIND     Compare characters case-insensitively. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_fnmatch ( const char * pattern , const char * strings , int flags )
```

Try to match the string to the given pattern, return APR_SUCCESS if match, else return APR_FNM_NOMATCH. Note that there is no such thing as an illegal pattern.

With all flags unset, a pattern is interpreted as such:

PATTERN: Backslash followed by any character, including another
backslash.
MATCHES: That character exactly.

PATTERN: ?
MATCHES: Any single character.

PATTERN: *
MATCHES: Any sequence of zero or more characters. (Note that multiple
*s in a row are equivalent to one.)

PATTERN: Any character other than \?*[ or a \ at the end of the pattern
MATCHES: That character exactly. (Case sensitive.)

PATTERN: [ followed by a class description followed by ]
MATCHES: A single character described by the class description.
(Never matches, if the class description reaches until the
end of the string without a ].) If the first character of
the class description is ^ or !, the sense of the description
is reversed.  The rest of the class description is a list of
single characters or pairs of characters separated by -. Any
of those characters can have a backslash in front of them,
which is ignored; this lets you use the characters ] and -
in the character class, as well as ^ and ! at the
beginning.  The pattern matches a single character if it
is one of the listed characters or falls into one of the
listed ranges (inclusive, case sensitive).  Ranges with
the first character larger than the second are legal but
never match. Edge cases: [] never matches, and [^] and [!]
always match without consuming a character.

Note that these patterns attempt to match the entire string, not
just find a substring matching the pattern.

**Native result:** `apr_status_t`.

**Call shape [`apr_fnmatch`](../text.lm2#L318):**

```lm2
text\apr\fnmatch(input_pattern input_strings input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_fnmatch.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L65) · [apr_fnmatch.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L120)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_02268407ea42fabc"></a>
## `apr_fnmatch_test`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pattern` | `const_char_ptr` | The pattern to search for glob characters. |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_fnmatch_test ( const char * pattern )
```

Determine if the given pattern is a regular expression.

**Result:** non-zero if pattern has any glob characters in it

**Call shape [`apr_fnmatch_test`](../text.lm2#L213):**

```lm2
text\apr\fnmatch_test(input_pattern)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_fnmatch.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L123) · [apr_fnmatch.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L128)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_83f41cb3509e3af4"></a>
## `apr_generate_random_bytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@uchar` | Buffer to fill with random bytes |
| `length` | `apr_size_t` | Length of buffer in bytes |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_generate_random_bytes ( unsigned char * buf , apr_size_t length )
```

Generate random bytes.

**Native result:** `apr_status_t`.

**Call shape [`apr_generate_random_bytes`](../os.lm2#L1405):**

```lm2
os\apr\generate_random_bytes(input_buf input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_general.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L236) · [apr_general.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L241)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5e8566fa2a5ac576"></a>
## `apr_gethostname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@char` | A buffer to store the hostname in. |
| `len` | `int` | The maximum length of the hostname that can be stored in the buffer provided.  The suggested length is APRMAXHOSTLEN + 1. |
| `cont` | `@apr_pool_t` | The pool to use. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_gethostname ( char * buf , int len , apr_pool_t * cont )
```

Get name of the current machine If the buffer was not large enough, an error will be returned.

**Native result:** `apr_status_t`.

**Call shape [`apr_gethostname`](../net.lm2#L670):**

```lm2
net\apr\gethostname(input_buf input_len input_cont)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L519) · [apr_network_io.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L527)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e2d93950766f3614"></a>
## `apr_getnameinfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hostname` | `@@char` | The hostname. |
| `sa` | `@apr_sockaddr_t` | The apr_sockaddr_t. |
| `flags` | `apr_int32_t` | Special processing flags. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_getnameinfo ( char * * hostname , apr_sockaddr_t * sa , apr_int32_t flags )
```

Look up the host name from an apr_sockaddr_t. Results can vary significantly between platforms when processing wildcard socket addresses.

**Native result:** `apr_status_t`.

**Call shape [`apr_getnameinfo`](../net.lm2#L844):**

```lm2
net\apr\getnameinfo(input_hostname input_sa input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L471) · [apr_network_io.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L479)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_cb3298ea05feb940"></a>
## `apr_getopt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `os` | `@apr_getopt_t` | The apr_opt_t structure returned by apr_getopt_init() |
| `opts` | `const_char_ptr` | A string of characters that are acceptable options to the program.  Characters followed by ":" are required to have an option associated |
| `option_ch` | `@char` | The next option character parsed |
| `option_arg` | `const_char_ptr_ptr` | The argument following the option character: |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_getopt ( apr_getopt_t * os , const char * opts , char * option_ch , const char * * option_arg )
```

Parse the options initialized by apr_getopt_init().

**Result:** There are four potential status values on exit. They are:

APR_EOF      --  No more options to parse
APR_BADCH    --  Found a bad option character
APR_BADARG   --  No argument followed the option flag
APR_SUCCESS  --  The next option was found.

**Call shape [`apr_getopt`](../text.lm2#L501):**

```lm2
text\apr\getopt(input_os input_opts input_option_ch input_option_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_getopt.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L106) · [apr_getopt.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L122)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2d9d7b53a30c3592"></a>
## `apr_getopt_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `os` | `@@apr_getopt_t` | The options structure created for apr_getopt() |
| `cont` | `@apr_pool_t` | The pool to operate on |
| `argc` | `int` | The number of arguments to parse |
| `argv` | `const_char_ptr_const_ptr` | The array of arguments to parse |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_getopt_init ( apr_getopt_t * * os , apr_pool_t * cont , int argc , const char * const * argv )
```

Initialize the arguments for parsing by apr_getopt(). Arguments 3 and 4 are most commonly argc and argv from main(argc, argv) The (*os)->errfn is initialized to fprintf(stderr... but may be overridden.

**Native result:** `apr_status_t`.

**Call shape [`apr_getopt_init`](../text.lm2#L1217):**

```lm2
text\apr\getopt_init(input_os input_cont input_argc input_argv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_getopt.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L94) · [apr_getopt.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L103)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0c1366c721fc4af2"></a>
## `apr_getopt_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `os` | `@apr_getopt_t` | The apr_getopt_t structure created by apr_getopt_init() |
| `opts` | `@const_apr_getopt_option_t` | A pointer to a list of apr_getopt_option_t structures, which can be initialized with { "name", optch, has_args }.  has_args is nonzero if the option requires an argument.  A structure with an optch value of 0 terminates the list. |
| `option_ch` | `@int` | Receives the value of "optch" from the apr_getopt_option_t structure corresponding to the next option matched. |
| `option_arg` | `const_char_ptr_ptr` | Receives the argument following the option, if any. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_getopt_long ( apr_getopt_t * os , const apr_getopt_option_t * opts , int * option_ch , const char * * option_arg )
```

Parse the options initialized by apr_getopt_init(), accepting long options beginning with "--" in addition to single-character options beginning with "-".

**Result:** There are four potential status values on exit.   They are:

APR_EOF      --  No more options to parse
APR_BADCH    --  Found a bad option character
APR_BADARG   --  No argument followed the option flag
APR_SUCCESS  --  The next option was found.

When APR_SUCCESS is returned, os->ind gives the index of the first
non-option argument.  On error, a message will be printed to stdout unless
os->err is set to 0.  If os->interleave is set to nonzero, options can come
after arguments, and os->argv will be permuted to leave non-option arguments
at the end (the original argv is unaffected).

**Call shape [`apr_getopt_long`](../text.lm2#L528):**

```lm2
text\apr\getopt_long(input_os input_opts input_option_ch input_option_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_getopt.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L125) · [apr_getopt.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_getopt.h#L150)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ff63549b30fa3571"></a>
## `apr_getservbyname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sockaddr` | `@apr_sockaddr_t` | The apr_sockaddr_t that will have its port set |
| `servname` | `const_char_ptr` | The name of the service you wish to use |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_getservbyname ( apr_sockaddr_t * sockaddr , const char * servname )
```

Given an apr_sockaddr_t and a service name, set the port for the service

**Native result:** `apr_status_t`.

**Call shape [`apr_getservbyname`](../net.lm2#L247):**

```lm2
net\apr\getservbyname(input_sockaddr input_servname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L812) · [apr_network_io.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L817)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_af828884b3263df4"></a>
## `apr_gid_compare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `left` | `apr_gid_t` | One gid to test |
| `right` | `apr_gid_t` | Another gid to test |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_gid_compare ( apr_gid_t left , apr_gid_t right )
```

Compare two group identifiers for equality. This function is available only if APR_HAS_USER is defined.

**Result:** APR_SUCCESS if the apr_gid_t structures identify the same group,
APR_EMISMATCH if not, APR_BADARG if an apr_gid_t is invalid.

**Call shape [`apr_gid_compare`](../os.lm2#L77):**

```lm2
os\apr\gid_compare(input_left input_right)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_user.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L136) · [apr_user.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L145)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4bed8b3e6db7ab4d"></a>
## `apr_gid_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `groupid` | `@apr_gid_t` | Pointer to the group id (on output) |
| `groupname` | `const_char_ptr` | The group name to look up |
| `p` | `@apr_pool_t` | The pool from which to allocate the string |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_gid_get ( apr_gid_t * groupid , const char * groupname , apr_pool_t * p )
```

Get the groupid for a specified group name This function is available only if APR_HAS_USER is defined.

**Native result:** `apr_status_t`.

**Call shape [`apr_gid_get`](../os.lm2#L556):**

```lm2
os\apr\gid_get(input_groupid input_groupname input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_user.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L126) · [apr_user.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L133)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_dac79a01a564236f"></a>
## `apr_gid_name_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `groupname` | `@@char` | Pointer to new string containing group name (on output) |
| `groupid` | `apr_gid_t` | The groupid |
| `p` | `@apr_pool_t` | The pool from which to allocate the string |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_gid_name_get ( char * * groupname , apr_gid_t groupid , apr_pool_t * p )
```

Get the group name for a specified groupid This function is available only if APR_HAS_USER is defined.

**Native result:** `apr_status_t`.

**Call shape [`apr_gid_name_get`](../os.lm2#L1348):**

```lm2
os\apr\gid_name_get(input_groupname input_groupid input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_user.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L116) · [apr_user.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L123)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f694402fb04517e4"></a>
## `apr_global_mutex_child_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@@apr_global_mutex_t` | The newly re-opened mutex structure. |
| `fname` | `const_char_ptr` | A file name to use if the mutex mechanism requires one.  This argument should always be provided.  The mutex code itself will determine if it should be used.  This filename should be the same one that was passed to apr_global_mutex_create(). |
| `pool` | `@apr_pool_t` | The pool to operate on. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_global_mutex_child_init ( apr_global_mutex_t * * mutex , const char * fname , apr_pool_t * pool )
```

Re-open a mutex in a child process. This function must be called to maintain portability, even if the underlying lock mechanism does not require it.

**Native result:** `apr_status_t`.

**Call shape [`apr_global_mutex_child_init`](../os.lm2#L9312):**

```lm2
os\thread\apr\global_mutex_child_init(input_mutex input_fname input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_global_mutex.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L81) · [apr_global_mutex.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L92)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_24327330ee56849b"></a>
## `apr_global_mutex_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@@apr_global_mutex_t` | the memory address where the newly created mutex will be stored. |
| `fname` | `const_char_ptr` | A file name to use if the lock mechanism requires one.  This argument should always be provided.  The lock code itself will determine if it should be used. |
| `mech` | `apr_lockmech_e` | The mechanism to use for the interprocess lock, if any; one of  APR_LOCK_FCNTL APR_LOCK_FLOCK APR_LOCK_SYSVSEM APR_LOCK_POSIXSEM APR_LOCK_PROC_PTHREAD APR_LOCK_DEFAULT     pick the default mechanism for the platform APR_LOCK_DEFAULT_TIMED pick the default timed mechanism |
| `pool` | `@apr_pool_t` | the pool from which to allocate the mutex. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_global_mutex_create ( apr_global_mutex_t * * mutex , const char * fname , apr_lockmech_e mech , apr_pool_t * pool )
```

Create and initialize a mutex that can be used to synchronize both processes and threads. Note: There is considerable overhead in using this API if only cross-process or cross-thread mutual exclusion is required. See apr_proc_mutex.h and apr_thread_mutex.h for more specialized lock routines.

**Native result:** `apr_status_t`.

warning: Check APR_HAS_foo_SERIALIZE defines to see if the platform supports
APR_LOCK_foo.  Only APR_LOCK_DEFAULT is portable.

**Call shape [`apr_global_mutex_create`](../os.lm2#L9294):**

```lm2
os\thread\apr\global_mutex_create(input_mutex input_fname input_mech input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_global_mutex.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L51) · [apr_global_mutex.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L76)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_adc78b75b2e28bfe"></a>
## `apr_global_mutex_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@apr_global_mutex_t` | the mutex to destroy. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_global_mutex_destroy ( apr_global_mutex_t * mutex )
```

Destroy the mutex and free the memory associated with the lock.

**Native result:** `apr_status_t`.

**Call shape [`apr_global_mutex_destroy`](../os.lm2#L9728):**

```lm2
os\thread\apr\global_mutex_destroy(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_global_mutex.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L130) · [apr_global_mutex.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L134)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_effb615d036cda06"></a>
## `apr_global_mutex_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@apr_global_mutex_t` | the mutex on which to acquire the lock. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_global_mutex_lock ( apr_global_mutex_t * mutex )
```

Acquire the lock for the given mutex. If the mutex is already locked, the current thread will be put to sleep until the lock becomes available.

**Native result:** `apr_status_t`.

**Call shape [`apr_global_mutex_lock`](../os.lm2#L9735):**

```lm2
os\thread\apr\global_mutex_lock(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_global_mutex.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L97) · [apr_global_mutex.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L102)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0dca1ba254f0e266"></a>
## `apr_global_mutex_lockfile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@apr_global_mutex_t` | APR process/global mutex object whose native lock or lock-file association is queried. † |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_global_mutex_lockfile ( apr_global_mutex_t * mutex )
```

Return the name of the lockfile for the mutex, or NULL if the mutex doesn't use a lock file

**Native result:** `const char *`.

**Call shape [`apr_global_mutex_lockfile`](../os.lm2#L9759):**

```lm2
os\thread\apr\global_mutex_lockfile(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_global_mutex.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L136) · [apr_global_mutex.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L140)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_67d5333986d167b6"></a>
## `apr_global_mutex_mech`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@apr_global_mutex_t` | the mutex to get the mechanism from. |

**LMX result type:** `apr_lockmech_e`.

```c
APR_DECLARE ( apr_lockmech_e ) apr_global_mutex_mech ( apr_global_mutex_t * mutex )
```

Get the mechanism of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.

**Native result:** `apr_lockmech_e`.

**Call shape [`apr_global_mutex_mech`](../os.lm2#L9718):**

```lm2
os\thread\apr\global_mutex_mech(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_global_mutex.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L142) · [apr_global_mutex.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L147)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e700231df22454ca"></a>
## `apr_global_mutex_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@apr_global_mutex_t` | the mutex to get the mechanism's name from. |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_global_mutex_name ( apr_global_mutex_t * mutex )
```

Get the mechanism's name of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.

**Native result:** `const char *`.

**Call shape [`apr_global_mutex_name`](../os.lm2#L9766):**

```lm2
os\thread\apr\global_mutex_name(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_global_mutex.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L149) · [apr_global_mutex.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L154)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_11510d4af85e2399"></a>
## `apr_global_mutex_timedlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@apr_global_mutex_t` | the mutex on which to attempt the lock acquiring. |
| `timeout` | `apr_interval_time_t` | the relative timeout (microseconds). |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_global_mutex_timedlock ( apr_global_mutex_t * mutex , apr_interval_time_t timeout )
```

Attempt to acquire the lock for the given mutex until timeout expires. If the acquisition time outs, the call returns with APR_TIMEUP.

**Native result:** `apr_status_t`.

note: A negative or nul timeout means immediate attempt, returning
APR_TIMEUP without blocking if it the lock is already acquired.

**Call shape [`apr_global_mutex_timedlock`](../os.lm2#L8754):**

```lm2
os\thread\apr\global_mutex_timedlock(input_mutex input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_global_mutex.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L113) · [apr_global_mutex.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L121)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_71e3667a6b2b301f"></a>
## `apr_global_mutex_trylock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@apr_global_mutex_t` | the mutex on which to attempt the lock acquiring. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_global_mutex_trylock ( apr_global_mutex_t * mutex )
```

Attempt to acquire the lock for the given mutex. If the mutex has already been acquired, the call returns immediately with APR_EBUSY. Note: it is important that the APR_STATUS_IS_EBUSY(s) macro be used to determine if the return value was APR_EBUSY, for portability reasons.

**Native result:** `apr_status_t`.

**Call shape [`apr_global_mutex_trylock`](../os.lm2#L9743):**

```lm2
os\thread\apr\global_mutex_trylock(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_global_mutex.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L104) · [apr_global_mutex.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L111)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e94506c0fe66291d"></a>
## `apr_global_mutex_unlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@apr_global_mutex_t` | the mutex from which to release the lock. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_global_mutex_unlock ( apr_global_mutex_t * mutex )
```

Release the lock for the given mutex.

**Native result:** `apr_status_t`.

**Call shape [`apr_global_mutex_unlock`](../os.lm2#L9749):**

```lm2
os\thread\apr\global_mutex_unlock(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_global_mutex.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L124) · [apr_global_mutex.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L128)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ae0e1cb0f7483546"></a>
## `apr_hash_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ht` | `@apr_hash_t` | The hash table |

```c
APR_DECLARE ( void ) apr_hash_clear ( apr_hash_t * ht )
```

Clear any key/value pairs in the hash table.

**Native result:** `void`.

**Call shape [`apr_hash_clear`](../seq.lm2#L697):**

```lm2
seq\apr\hash_clear(input_ht)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_hash.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L198) · [apr_hash.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L202)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8040cde72831c5c5"></a>
## `apr_hash_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool from which to allocate the new hash table |
| `h` | `@const_apr_hash_t` | The hash table to clone |

**LMX result type:** `@apr_hash_t`.

```c
APR_DECLARE ( apr_hash_t * ) apr_hash_copy ( apr_pool_t * pool , const apr_hash_t * h )
```

Make a copy of a hash table Makes a shallow copy

**Result:** The hash table just created

**Call shape [`apr_hash_copy`](../seq.lm2#L365):**

```lm2
seq\apr\hash_copy(input_pool input_h)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_hash.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L89) · [apr_hash.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L96)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3abbbeae1e474cb4"></a>
## `apr_hash_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ht` | `@apr_hash_t` | The hash table |

**LMX result type:** `uint`.

```c
APR_DECLARE ( unsigned int ) apr_hash_count ( apr_hash_t * ht )
```

Get the number of key/value pairs in the hash table.

**Result:** The number of key/value pairs in the hash table.

**Call shape [`apr_hash_count`](../seq.lm2#L688):**

```lm2
seq\apr\hash_count(input_ht)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_hash.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L191) · [apr_hash.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L196)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_72cffc27c1115af5"></a>
## `apr_hash_do`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `comp` | `@apr_hash_do_callback_fn_t` | The function to run |
| `rec` | `@` | The data to pass as the first argument to the function |
| `ht` | `@const_apr_hash_t` | The hash table to iterate over |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_hash_do ( apr_hash_do_callback_fn_t * comp , void * rec , const apr_hash_t * ht )
```

Iterate over a hash table running the provided function once for every element in the hash table. The `comp` function will be invoked for every element in the hash table.

**Result:** FALSE if one of the comp() iterations returned zero; TRUE if all
iterations returned non-zero

see: apr_hash_do_callback_fn_t

**Call shape [`apr_hash_do`](../seq.lm2#L182):**

```lm2
seq\apr\hash_do(input_comp input_rec input_ht)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_hash.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L257) · [apr_hash.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L269)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4d92d2fd83c6a60e"></a>
## `apr_hash_first`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate the apr_hash_index_t iterator. If this pool is NULL, then an internal, non-thread-safe iterator is used. |
| `ht` | `@apr_hash_t` | The hash table |

**LMX result type:** `@apr_hash_index_t`.

```c
APR_DECLARE ( apr_hash_index_t * ) apr_hash_first ( apr_pool_t * p , apr_hash_t * ht )
```

Start iterating over the entries in a hash table. There is no restriction on adding or deleting hash entries during an iteration (although the results may be unpredictable unless all you do is delete the current entry) and multiple iterations can be in progress at the same time.

Example:

**Result:** The iteration state

**Upstream example:**

```c
int sum_values(apr_pool_t *p, apr_hash_t *ht)
{
    apr_hash_index_t *hi;
    void *val;
    int sum = 0;
    for (hi = apr_hash_first(p, ht); hi; hi = apr_hash_next(hi)) {
        apr_hash_this(hi, NULL, NULL, &val);
        sum += *(int *)val;
    }
    return sum;
}
```

Example included in the pinned source documentation; not executed here.

**Call shape [`apr_hash_first`](../seq.lm2#L293):**

```lm2
seq\apr\hash_first(input_p input_ht)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_hash.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L121) · [apr_hash.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L148)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ca121922ef57bf4f"></a>
## `apr_hash_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ht` | `@apr_hash_t` | The hash table |
| `key` | `const_void_ptr` | Pointer to the key |
| `klen` | `apr_ssize_t` | Length of the key. Can be APR_HASH_KEY_STRING to use the string length. |

**LMX result type:** `@`.

```c
APR_DECLARE ( void * ) apr_hash_get ( apr_hash_t * ht , const void * key , apr_ssize_t klen )
```

Look up the value associated with a key in a hash table.

**Result:** Returns NULL if the key is not present.

**Call shape [`apr_hash_get`](../seq.lm2#L215):**

```lm2
seq\apr\hash_get(input_ht input_key input_klen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_hash.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L111) · [apr_hash.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L118)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_beac14c3a147531e"></a>
## `apr_hash_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool to allocate the hash table out of |

**LMX result type:** `@apr_hash_t`.

```c
APR_DECLARE ( apr_hash_t * ) apr_hash_make ( apr_pool_t * pool )
```

Create a hash table.

**Result:** The hash table just created

**Call shape [`apr_hash_make`](../seq.lm2#L709):**

```lm2
seq\apr\hash_make(input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_hash.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L73) · [apr_hash.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L78)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f5b411137a6b1ad1"></a>
## `apr_hash_make_custom`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool to allocate the hash table out of |
| `hash_func` | `apr_hashfunc_t` | A custom hash function. |

**LMX result type:** `@apr_hash_t`.

```c
APR_DECLARE ( apr_hash_t * ) apr_hash_make_custom ( apr_pool_t * pool , apr_hashfunc_t hash_func )
```

Create a hash table with a custom hash function

**Result:** The hash table just created

**Call shape [`apr_hash_make_custom`](../seq.lm2#L246):**

```lm2
seq\apr\hash_make_custom(input_pool input_hash_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_hash.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L80) · [apr_hash.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L86)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_54ec0da7d783f923"></a>
## `apr_hash_merge`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to use for the new hash table |
| `h1` | `@const_apr_hash_t` | The first of the tables to merge |
| `h2` | `@const_apr_hash_t` | The second of the tables to merge |
| `merger` | `apr_hash_merge_merger_callback` | A callback function to merge values, or NULL to make values from h1 override values from h2 (same semantics as apr_hash_overlay()) |
| `data` | `const_void_ptr` | Client data to pass to the merger function |

**LMX result type:** `@apr_hash_t`.

```c
APR_DECLARE ( apr_hash_t * ) apr_hash_merge ( apr_pool_t * p , const apr_hash_t * h1 , const apr_hash_t * h2 , void * ( * merger ) ( apr_pool_t * p , const void * key , apr_ssize_t klen , const void * h1_val , const void * h2_val , const void * data ) , const void * data )
```

Merge two hash tables into one new hash table. If the same key is present in both tables, call the supplied merge function to produce a merged value for the key in the new table. Both hash tables must use the same hash function.

**Result:** A new hash table containing all of the data from the two passed in

**Call shape [`apr_hash_merge`](../seq.lm2#L406):**

```lm2
seq\apr\hash_merge(input_p input_h1 input_h2 input_merger input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_hash.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L217) · [apr_hash.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L231)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ed19e17ca820ddc0"></a>
## `apr_hash_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hi` | `@apr_hash_index_t` | The iteration state |

**LMX result type:** `@apr_hash_index_t`.

```c
APR_DECLARE ( apr_hash_index_t * ) apr_hash_next ( apr_hash_index_t * hi )
```

Continue iterating over the entries in a hash table.

**Result:** a pointer to the updated iteration state.  NULL if there are no more
entries.

**Call shape [`apr_hash_next`](../seq.lm2#L643):**

```lm2
seq\apr\hash_next(input_hi)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_hash.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L150) · [apr_hash.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L156)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f9f4864d3b10d2f9"></a>
## `apr_hash_overlay`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to use for the new hash table |
| `overlay` | `@const_apr_hash_t` | The table to add to the initial table |
| `base` | `@const_apr_hash_t` | The table that represents the initial values of the new table |

**LMX result type:** `@apr_hash_t`.

```c
APR_DECLARE ( apr_hash_t * ) apr_hash_overlay ( apr_pool_t * p , const apr_hash_t * overlay , const apr_hash_t * base )
```

Merge two hash tables into one new hash table. The values of the overlay hash override the values of the base if both have the same key. Both hash tables must use the same hash function.

**Result:** A new hash table containing all of the data from the two passed in

**Call shape [`apr_hash_overlay`](../seq.lm2#L382):**

```lm2
seq\apr\hash_overlay(input_p input_overlay input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_hash.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L204) · [apr_hash.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L213)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7b5b408b917fc627"></a>
## `apr_hash_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ht` | `@apr_hash_t` | The hash table |
| `key` | `const_void_ptr` | Pointer to the key |
| `klen` | `apr_ssize_t` | Length of the key. Can be APR_HASH_KEY_STRING to use the string length. |
| `val` | `const_void_ptr` | Value to associate with the key |

```c
APR_DECLARE ( void ) apr_hash_set ( apr_hash_t * ht , const void * key , apr_ssize_t klen , const void * val )
```

Associate a value with a key in a hash table. If the value is NULL the hash entry is deleted. The key is stored as is, and so must have a lifetime at least as long as the hash table's pool.

**Native result:** `void`.

**Call shape [`apr_hash_set`](../seq.lm2#L232):**

```lm2
seq\apr\hash_set(input_ht input_key input_klen input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_hash.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L99) · [apr_hash.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L108)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_169e0646294fbf4d"></a>
## `apr_hash_this`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hi` | `@apr_hash_index_t` | The iteration state |
| `key` | `const_void_ptr_ptr` | Return pointer for the pointer to the key. |
| `klen` | `@apr_ssize_t` | Return pointer for the key length. |
| `val` | `@@` | Return pointer for the associated value. |

```c
APR_DECLARE ( void ) apr_hash_this ( apr_hash_index_t * hi , const void * * key , apr_ssize_t * klen , void * * val )
```

Get the current entry's details from the iteration state. The return pointers should point to a variable that will be set to the corresponding data, or they may be NULL if the data isn't interesting.

**Native result:** `void`.

**Call shape [`apr_hash_this`](../seq.lm2#L199):**

```lm2
seq\apr\hash_this(input_hi input_key input_klen input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_hash.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L158) · [apr_hash.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L167)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_45b03df6b0cd8b54"></a>
## `apr_hash_this_key`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hi` | `@apr_hash_index_t` | The iteration state |

**LMX result type:** `const_void_ptr`.

```c
APR_DECLARE ( const void * ) apr_hash_this_key ( apr_hash_index_t * hi )
```

Get the current entry's key from the iteration state.

**Result:** The pointer to the key

**Call shape [`apr_hash_this_key`](../seq.lm2#L665):**

```lm2
seq\apr\hash_this_key(input_hi)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_hash.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L170) · [apr_hash.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L175)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7c0ae68a74e0cf63"></a>
## `apr_hash_this_key_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hi` | `@apr_hash_index_t` | The iteration state |

**LMX result type:** `apr_ssize_t`.

```c
APR_DECLARE ( apr_ssize_t ) apr_hash_this_key_len ( apr_hash_index_t * hi )
```

Get the current entry's key length from the iteration state.

**Result:** The key length

**Call shape [`apr_hash_this_key_len`](../seq.lm2#L654):**

```lm2
seq\apr\hash_this_key_len(input_hi)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_hash.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L177) · [apr_hash.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L182)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e08e2974b22f92b6"></a>
## `apr_hash_this_val`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hi` | `@apr_hash_index_t` | The iteration state |

**LMX result type:** `@`.

```c
APR_DECLARE ( void * ) apr_hash_this_val ( apr_hash_index_t * hi )
```

Get the current entry's value from the iteration state.

**Result:** The pointer to the value

**Call shape [`apr_hash_this_val`](../seq.lm2#L676):**

```lm2
seq\apr\hash_this_val(input_hi)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_hash.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L184) · [apr_hash.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L189)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d934674398779f9b"></a>
## `apr_hashfunc_default`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `const_char_ptr` | Key bytes from which the default APR hash is computed. † |
| `klen` | `@apr_ssize_t` | Key length in bytes; APR_HASH_KEY_STRING requests string-length detection and is replaced with the detected length. † |

**LMX result type:** `uint`.

```c
APR_DECLARE_NONSTD ( unsigned int ) apr_hashfunc_default ( const char * key , apr_ssize_t * klen )
```

The default hash function.

**Native result:** `unsigned int`.

**Call shape [`apr_hashfunc_default`](../seq.lm2#L153):**

```lm2
seq\apr\hashfunc_default(input_key input_klen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_hash.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L67) · [apr_hash.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_hash.h#L70)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ec6699cedc87f849"></a>
## `apr_initialize`

### Arguments

No arguments.

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_initialize ( void )
```

Setup any APR internal data structures. This MUST be the first function called for any APR library. It is safe to call apr_initialize several times as long as apr_terminate() is called the same number of times. See apr_app_initialize() if this is an application, rather than a library consumer of apr.

**Native result:** `apr_status_t`.

**Call shape [`apr_initialize`](../os.lm2#L1426):**

```lm2
os\apr\initialize()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [apr_general.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L177) · [apr_general.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L184)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ca6dfa9394dae105"></a>
## `apr_ipsubnet_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ipsub` | `@@apr_ipsubnet_t` | The new ip-subnet representation |
| `ipstr` | `const_char_ptr` | The input IP address string |
| `mask_or_numbits` | `const_char_ptr` | The input netmask or number-of-bits string, or NULL |
| `p` | `@apr_pool_t` | The pool to allocate from |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_ipsubnet_create ( apr_ipsubnet_t * * ipsub , const char * ipstr , const char * mask_or_numbits , apr_pool_t * p )
```

Build an ip-subnet representation from an IP address and optional netmask or number-of-bits.

**Native result:** `apr_status_t`.

**Call shape [`apr_ipsubnet_create`](../net.lm2#L722):**

```lm2
net\apr\ipsubnet_create(input_ipsub input_ipstr input_mask_or_numbits input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L819) · [apr_network_io.h:827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L827)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_401e2c0c4bc33c57"></a>
## `apr_ipsubnet_test`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ipsub` | `@apr_ipsubnet_t` | The ip-subnet representation |
| `sa` | `@apr_sockaddr_t` | The socket address to test |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_ipsubnet_test ( apr_ipsubnet_t * ipsub , apr_sockaddr_t * sa )
```

Test the IP address in an apr_sockaddr_t against a pre-built ip-subnet representation.

**Result:** non-zero if the socket address is within the subnet, 0 otherwise

**Call shape [`apr_ipsubnet_test`](../net.lm2#L221):**

```lm2
net\apr\ipsubnet_test(input_ipsub input_sa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L832) · [apr_network_io.h:839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L839)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_694533da2ba3c66f"></a>
## `apr_is_empty_array`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@const_apr_array_header_t` | The array to check |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_is_empty_array ( const apr_array_header_t * a )
```

Determine if the array is empty (either NULL or having no elements).

**Result:** True if empty, False otherwise

**Call shape [`apr_is_empty_array`](../seq.lm2#L731):**

```lm2
seq\apr\is_empty_array(input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L107) · [apr_tables.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L112)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4a9e6d7a999572b9"></a>
## `apr_is_empty_table`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@const_apr_table_t` | The table to check |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_is_empty_table ( const apr_table_t * t )
```

Determine if the table is empty (either NULL or having no elements).

**Result:** True if empty, False otherwise

**Call shape [`apr_is_empty_table`](../seq.lm2#L743):**

```lm2
seq\apr\is_empty_table(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L100) · [apr_tables.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L105)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_169b2b30c2c15c0e"></a>
## `apr_itoa`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool from which to allocate |
| `n` | `int` | The number to format |

**LMX result type:** `@char`.

```c
APR_DECLARE ( char * ) apr_itoa ( apr_pool_t * p , int n )
```

create a string representation of an int, allocated from a pool

**Result:** The string representation of the number

**Call shape [`apr_itoa`](../text.lm2#L864):**

```lm2
text\apr\itoa(input_p input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_strings.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L295) · [apr_strings.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L301)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ba5a73ada0e04b16"></a>
## `apr_ltoa`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool from which to allocate |
| `n` | `long` | The number to format |

**LMX result type:** `@char`.

```c
APR_DECLARE ( char * ) apr_ltoa ( apr_pool_t * p , long n )
```

create a string representation of a long, allocated from a pool

**Result:** The string representation of the number

**Call shape [`apr_ltoa`](../text.lm2#L878):**

```lm2
text\apr\ltoa(input_p input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_strings.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L303) · [apr_strings.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L309)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1b1e1cff6f6941f6"></a>
## `apr_match_glob`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dir_pattern` | `const_char_ptr` | The pattern to use for finding files, appended to the search directory.  The pattern is anything following the final forward or backward slash in the parameter.  If no slash is found, the current directory is searched. |
| `result` | `@@apr_array_header_t` | Array to use when storing the results |
| `p` | `@apr_pool_t` | The pool to use. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_match_glob ( const char * dir_pattern , apr_array_header_t * * result , apr_pool_t * p )
```

Find all files that match a specified pattern in a directory. The returned array may be empty even if APR_SUCCESS was returned.

**Result:** APR_SUCCESS if no processing errors occurred, APR error
code otherwise

**Call shape [`apr_match_glob`](../text.lm2#L391):**

```lm2
text\apr\match_glob(input_dir_pattern input_result input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_fnmatch.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L130) · [apr_fnmatch.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_fnmatch.h#L143)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_48b2b3ca93f52e41"></a>
## `apr_mcast_hops`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The socket to set the multicast ttl |
| `ttl` | `apr_byte_t` | Time to live to Assign. 0-255, default=1 |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_mcast_hops ( apr_socket_t * sock , apr_byte_t ttl )
```

Set the Multicast Time to Live (ttl) for a multicast transmission. If the TTL is 0, packets will only be seen by sockets on the local machine, and only when multicast loopback is enabled.

**Native result:** `apr_status_t`.

**Call shape [`apr_mcast_hops`](../net.lm2#L293):**

```lm2
net\apr\mcast_hops(input_sock input_ttl)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L917) · [apr_network_io.h:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L924)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_dae6b0fe645c8d5b"></a>
## `apr_mcast_interface`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The socket to set the multicast interface on |
| `iface` | `@apr_sockaddr_t` | Address of the interface to use for Multicast |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_mcast_interface ( apr_socket_t * sock , apr_sockaddr_t * iface )
```

Set the Interface to be used for outgoing Multicast Transmissions.

**Native result:** `apr_status_t`.

**Call shape [`apr_mcast_interface`](../net.lm2#L462):**

```lm2
net\apr\mcast_interface(input_sock input_iface)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L936) · [apr_network_io.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L941)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8c5fc94e10bc8139"></a>
## `apr_mcast_join`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The socket to join a multicast group |
| `join` | `@apr_sockaddr_t` | The address of the multicast group to join |
| `iface` | `@apr_sockaddr_t` | Address of the interface to use.  If NULL is passed, the default multicast interface will be used. (OS Dependent) |
| `source` | `@apr_sockaddr_t` | Source Address to accept transmissions from (non-NULL implies Source-Specific Multicast) |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_mcast_join ( apr_socket_t * sock , apr_sockaddr_t * join , apr_sockaddr_t * iface , apr_sockaddr_t * source )
```

Join a Multicast Group

**Native result:** `apr_status_t`.

**Call shape [`apr_mcast_join`](../net.lm2#L537):**

```lm2
net\apr\mcast_join(input_sock input_join input_iface input_source)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:888](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L888) · [apr_network_io.h:897](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L897)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_98b532e76cbbeb59"></a>
## `apr_mcast_leave`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The socket to leave a multicast group |
| `addr` | `@apr_sockaddr_t` | The address of the multicast group to leave |
| `iface` | `@apr_sockaddr_t` | Address of the interface to use.  If NULL is passed, the default multicast interface will be used. (OS Dependent) |
| `source` | `@apr_sockaddr_t` | Source Address to accept transmissions from (non-NULL implies Source-Specific Multicast) |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_mcast_leave ( apr_socket_t * sock , apr_sockaddr_t * addr , apr_sockaddr_t * iface , apr_sockaddr_t * source )
```

Leave a Multicast Group. All arguments must be the same as apr_mcast_join.

**Native result:** `apr_status_t`.

**Call shape [`apr_mcast_leave`](../net.lm2#L519):**

```lm2
net\apr\mcast_leave(input_sock input_addr input_iface input_source)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L902) · [apr_network_io.h:912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L912)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ba2ca022e9b87077"></a>
## `apr_mcast_loopback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The socket to set multicast loopback |
| `opt` | `apr_byte_t` | 0=disable, 1=enable |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_mcast_loopback ( apr_socket_t * sock , apr_byte_t opt )
```

Toggle IP Multicast Loopback

**Native result:** `apr_status_t`.

**Call shape [`apr_mcast_loopback`](../net.lm2#L280):**

```lm2
net\apr\mcast_loopback(input_sock input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L927) · [apr_network_io.h:932](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_bcbf43e70d2837b3"></a>
## `apr_mmap_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `newmmap` | `@@apr_mmap_t` | The newly created mmap'ed file. |
| `file` | `@apr_file_t` | The file to turn into an mmap. |
| `offset` | `apr_off_t` | The offset into the file to start the data pointer at. |
| `size` | `apr_size_t` | The size of the file |
| `flag` | `apr_int32_t` | bit-wise or of:  APR_MMAP_READ       MMap opened for reading APR_MMAP_WRITE      MMap opened for writing |
| `cntxt` | `@apr_pool_t` | The pool to use when creating the mmap. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_mmap_create ( apr_mmap_t * * newmmap , apr_file_t * file , apr_off_t offset , apr_size_t size , apr_int32_t flag , apr_pool_t * cntxt )
```

Create a new mmap'ed file out of an existing APR file.

**Native result:** `apr_status_t`.

**Call shape [`apr_mmap_create`](../os.lm2#L3791):**

```lm2
os\memory\apr\mmap_create(input_newmmap input_file input_offset input_size input_flag input_cntxt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_mmap.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L120) · [apr_mmap.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L133)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e551359168b3cee5"></a>
## `apr_mmap_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mm` | `@apr_mmap_t` | The mmap'ed file. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_mmap_delete ( apr_mmap_t * mm )
```

Remove a mmap'ed.

**Native result:** `apr_status_t`.

**Call shape [`apr_mmap_delete`](../os.lm2#L4076):**

```lm2
os\memory\apr\mmap_delete(input_mm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_mmap.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L148) · [apr_mmap.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L152)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c72ae732ffed8e59"></a>
## `apr_mmap_dup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `new_mmap` | `@@apr_mmap_t` | The structure to duplicate into. |
| `old_mmap` | `@apr_mmap_t` | The mmap to duplicate. |
| `p` | `@apr_pool_t` | The pool to use for new_mmap. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_mmap_dup ( apr_mmap_t * * new_mmap , apr_mmap_t * old_mmap , apr_pool_t * p )
```

Duplicate the specified MMAP.

**Native result:** `apr_status_t`.

**Call shape [`apr_mmap_dup`](../os.lm2#L3806):**

```lm2
os\memory\apr\mmap_dup(input_new_mmap input_old_mmap input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_mmap.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L138) · [apr_mmap.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L144)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_62eede0a35b0dac0"></a>
## `apr_mmap_offset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `addr` | `@@` | The pointer to the offset specified. |
| `mm` | `@apr_mmap_t` | The mmap'ed file. |
| `offset` | `apr_off_t` | The offset to move to. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_mmap_offset ( void * * addr , apr_mmap_t * mm , apr_off_t offset )
```

Move the pointer into the mmap'ed file to the specified offset.

**Native result:** `apr_status_t`.

**Call shape [`apr_mmap_offset`](../os.lm2#L3769):**

```lm2
os\memory\apr\mmap_offset(input_addr input_mm input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_mmap.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L154) · [apr_mmap.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L160)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2ef87a3e55c4c66f"></a>
## `apr_off_t_toa`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool from which to allocate |
| `n` | `apr_off_t` | The number to format |

**LMX result type:** `@char`.

```c
APR_DECLARE ( char * ) apr_off_t_toa ( apr_pool_t * p , apr_off_t n )
```

create a string representation of an apr_off_t, allocated from a pool

**Result:** The string representation of the number

**Call shape [`apr_off_t_toa`](../text.lm2#L599):**

```lm2
text\apr\off_t_toa(input_p input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_strings.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L311) · [apr_strings.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L317)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4bcb529e3576d5b1"></a>
## `apr_os_default_encoding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | the pool to allocate the name from, if needed |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_os_default_encoding ( apr_pool_t * pool )
```

Get the name of the system default character set.

**Native result:** `const char *`.

**Call shape [`apr_os_default_encoding`](../os.lm2#L1477):**

```lm2
os\apr\os_default_encoding(input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L528) · [apr_portable.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L532)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_da2abbbe615049f4"></a>
## `apr_os_dir_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thedir` | `@@apr_os_dir_t` | The os specific dir we are converting to |
| `dir` | `@apr_dir_t` | The apr dir to convert. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_dir_get ( apr_os_dir_t * * thedir , apr_dir_t * dir )
```

convert the dir from apr type to os specific type.

**Native result:** `apr_status_t`.

**Call shape [`apr_os_dir_get`](../os.lm2#L1162):**

```lm2
os\apr\os_dir_get(input_thedir input_dir)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L234) · [apr_portable.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L239)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_21b2a10c25aad6b2"></a>
## `apr_os_dir_put`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dir` | `@@apr_dir_t` | The apr dir we are converting to. |
| `thedir` | `@apr_os_dir_t` | The os specific dir to convert |
| `cont` | `@apr_pool_t` | The pool to use when creating to apr directory. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_dir_put ( apr_dir_t * * dir , apr_os_dir_t * thedir , apr_pool_t * cont )
```

convert the dir from os specific type to apr type.

**Native result:** `apr_status_t`.

**Call shape [`apr_os_dir_put`](../os.lm2#L1066):**

```lm2
os\apr\os_dir_put(input_dir input_thedir input_cont)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L392) · [apr_portable.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L398)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a73adf254f0a530a"></a>
## `apr_os_dso_handle_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dso` | `@apr_os_dso_handle_t` | The os specific dso to return |
| `aprdso` | `@apr_dso_handle_t` | The apr dso handle to convert |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_dso_handle_get ( apr_os_dso_handle_t * dso , apr_dso_handle_t * aprdso )
```

convert the apr dso handle into an os specific one

**Native result:** `apr_status_t`.

**Call shape [`apr_os_dso_handle_get`](../os.lm2#L569):**

```lm2
os\apr\os_dso_handle_get(input_dso input_aprdso)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L508) · [apr_portable.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L513)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e5f269d6ae4657e4"></a>
## `apr_os_dso_handle_put`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dso` | `@@apr_dso_handle_t` | The apr handle we are converting to |
| `thedso` | `apr_os_dso_handle_t` | the os specific handle to convert |
| `pool` | `@apr_pool_t` | the pool to use if it is needed |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_dso_handle_put ( apr_dso_handle_t * * dso , apr_os_dso_handle_t thedso , apr_pool_t * pool )
```

convert the dso handle from os specific to apr

**Native result:** `apr_status_t`.

**Call shape [`apr_os_dso_handle_put`](../os.lm2#L1081):**

```lm2
os\apr\os_dso_handle_put(input_dso input_thedso input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L498) · [apr_portable.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L504)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2e1c40dc84105770"></a>
## `apr_os_exp_time_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ostime` | `@@apr_os_exp_time_t` | the native time format |
| `aprtime` | `@apr_time_exp_t` | the time to convert |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_exp_time_get ( apr_os_exp_time_t * * ostime , apr_time_exp_t * aprtime )
```

Get the exploded time in the platforms native format.

**Native result:** `apr_status_t`.

**Call shape [`apr_os_exp_time_get`](../os.lm2#L1175):**

```lm2
os\apr\os_exp_time_get(input_ostime input_aprtime)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L271) · [apr_portable.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L276)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2646947f72102820"></a>
## `apr_os_exp_time_put`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aprtime` | `@apr_time_exp_t` | the APR time format |
| `ostime` | `@@apr_os_exp_time_t` | the time to convert |
| `cont` | `@apr_pool_t` | the pool to use if necessary |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_exp_time_put ( apr_time_exp_t * aprtime , apr_os_exp_time_t * * ostime , apr_pool_t * cont )
```

Put the exploded time in the APR format.

**Native result:** `apr_status_t`.

**Call shape [`apr_os_exp_time_put`](../os.lm2#L986):**

```lm2
os\apr\os_exp_time_put(input_aprtime input_ostime input_cont)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L469) · [apr_portable.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L475)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_63495d02455c9e5a"></a>
## `apr_os_file_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thefile` | `@apr_os_file_t` | The os specific file we are converting to |
| `file` | `@apr_file_t` | The apr file to convert. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_file_get ( apr_os_file_t * thefile , apr_file_t * file )
```

convert the file from apr type to os specific type. On Unix, it is only possible to get a file descriptor from an apr file type.

**Native result:** `apr_status_t`.

**Call shape [`apr_os_file_get`](../os.lm2#L583):**

```lm2
os\apr\os_file_get(input_thefile input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L224) · [apr_portable.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L231)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7dc2d0b9efe37212"></a>
## `apr_os_file_put`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@@apr_file_t` | The apr file we are converting to. |
| `thefile` | `@apr_os_file_t` | The os specific file to convert |
| `flags` | `apr_int32_t` | The flags that were used to open this file. |
| `cont` | `@apr_pool_t` | The pool to use if it is needed. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_file_put ( apr_file_t * * file , apr_os_file_t * thefile , apr_int32_t flags , apr_pool_t * cont )
```

convert the file from os specific type to apr type. On Unix, it is only possible to put a file descriptor into an apr file type.

**Native result:** `apr_status_t`.

**Call shape [`apr_os_file_put`](../os.lm2#L1115):**

```lm2
os\apr\os_file_put(input_file input_thefile input_flags input_cont)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L352) · [apr_portable.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L361)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ca489cd225ebd756"></a>
## `apr_os_global_mutex_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ospmutex` | `@apr_os_global_mutex_t` | Receives the native OS representation of the APR global mutex. † |
| `pmutex` | `@apr_global_mutex_t` | APR process/global mutex object whose native lock or lock-file association is queried. † |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_global_mutex_get ( apr_os_global_mutex_t * ospmutex , apr_global_mutex_t * pmutex )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_os_global_mutex_get`](../os.lm2#L595):**

```lm2
os\apr\os_global_mutex_get(input_ospmutex input_pmutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L219)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a016da5902164ea8"></a>
## `apr_os_imp_time_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ostime` | `@@apr_os_imp_time_t` | the native time format |
| `aprtime` | `@apr_time_t` | the time to convert |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_imp_time_get ( apr_os_imp_time_t * * ostime , apr_time_t * aprtime )
```

Get the imploded time in the platforms native format.

**Native result:** `apr_status_t`.

**Call shape [`apr_os_imp_time_get`](../os.lm2#L1188):**

```lm2
os\apr\os_imp_time_get(input_ostime input_aprtime)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L279) · [apr_portable.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L284)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1069d2a0e99e7c16"></a>
## `apr_os_imp_time_put`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aprtime` | `@apr_time_t` | the APR time format |
| `ostime` | `@@apr_os_imp_time_t` | the time to convert |
| `cont` | `@apr_pool_t` | the pool to use if necessary |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_imp_time_put ( apr_time_t * aprtime , apr_os_imp_time_t * * ostime , apr_pool_t * cont )
```

Put the imploded time in the APR format.

**Native result:** `apr_status_t`.

**Call shape [`apr_os_imp_time_put`](../os.lm2#L1001):**

```lm2
os\apr\os_imp_time_put(input_aprtime input_ostime input_cont)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L459) · [apr_portable.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L465)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a3844acb91487cb2"></a>
## `apr_os_locale_encoding`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | the pool to allocate the name from, if needed |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_os_locale_encoding ( apr_pool_t * pool )
```

Get the name of the current locale character set. Defers to apr_os_default_encoding() if the current locale's data can't be retrieved on this system.

**Native result:** `const char *`.

**Call shape [`apr_os_locale_encoding`](../os.lm2#L1484):**

```lm2
os\apr\os_locale_encoding(input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L535) · [apr_portable.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L541)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_70414c2b6a6f2fd4"></a>
## `apr_os_pipe_put`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@@apr_file_t` | The apr file we are converting to. |
| `thefile` | `@apr_os_file_t` | The os specific pipe to convert |
| `cont` | `@apr_pool_t` | The pool to use if it is needed. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_pipe_put ( apr_file_t * * file , apr_os_file_t * thefile , apr_pool_t * cont )
```

convert the file from os specific type to apr type. On Unix, it is only possible to put a file descriptor into an apr file type.

**Native result:** `apr_status_t`.

**Call shape [`apr_os_pipe_put`](../os.lm2#L1149):**

```lm2
os\apr\os_pipe_put(input_file input_thefile input_cont)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L365) · [apr_portable.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L373)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1ce656e6b232e2fc"></a>
## `apr_os_pipe_put_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@@apr_file_t` | The apr file we are converting to. |
| `thefile` | `@apr_os_file_t` | The os specific pipe to convert |
| `register_cleanup` | `int` | A cleanup will be registered on the apr_file_t to issue apr_file_close(). |
| `cont` | `@apr_pool_t` | The pool to use if it is needed. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_pipe_put_ex ( apr_file_t * * file , apr_os_file_t * thefile , int register_cleanup , apr_pool_t * cont )
```

convert the file from os specific type to apr type. On Unix, it is only possible to put a file descriptor into an apr file type.

**Native result:** `apr_status_t`.

**Call shape [`apr_os_pipe_put_ex`](../os.lm2#L1133):**

```lm2
os\apr\os_pipe_put_ex(input_file input_thefile input_register_cleanup input_cont)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L377) · [apr_portable.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L387)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f73beff92e8eee36"></a>
## `apr_os_proc_mutex_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ospmutex` | `@apr_os_proc_mutex_t` | The os specific proc mutex we are converting to. |
| `pmutex` | `@apr_proc_mutex_t` | The apr proc mutex to convert. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_proc_mutex_get ( apr_os_proc_mutex_t * ospmutex , apr_proc_mutex_t * pmutex )
```

Convert the proc mutex from apr type to os specific type

**Native result:** `apr_status_t`.

**Call shape [`apr_os_proc_mutex_get`](../os.lm2#L608):**

```lm2
os\apr\os_proc_mutex_get(input_ospmutex input_pmutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L250) · [apr_portable.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L255)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_103e1f21caace1ff"></a>
## `apr_os_proc_mutex_get_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ospmutex` | `@apr_os_proc_mutex_t` | The os specific proc mutex we are converting to. |
| `pmutex` | `@apr_proc_mutex_t` | The apr proc mutex to convert. |
| `mech` | `@apr_lockmech_e` | The mechanism used by the apr proc mutex (if not NULL). |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_proc_mutex_get_ex ( apr_os_proc_mutex_t * ospmutex , apr_proc_mutex_t * pmutex , apr_lockmech_e * mech )
```

Convert the proc mutex from apr type to os specific type, also providing the mechanism used by the apr mutex. Allows for disambiguation for platforms with multiple mechanisms available.

**Native result:** `apr_status_t`.

**Call shape [`apr_os_proc_mutex_get_ex`](../os.lm2#L624):**

```lm2
os\apr\os_proc_mutex_get_ex(input_ospmutex input_pmutex input_mech)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L258) · [apr_portable.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L267)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_380e841a4697e681"></a>
## `apr_os_proc_mutex_put`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pmutex` | `@@apr_proc_mutex_t` | The apr proc mutex we are converting to. |
| `ospmutex` | `@apr_os_proc_mutex_t` | The os specific proc mutex to convert. |
| `cont` | `@apr_pool_t` | The pool to use if it is needed. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_proc_mutex_put ( apr_proc_mutex_t * * pmutex , apr_os_proc_mutex_t * ospmutex , apr_pool_t * cont )
```

Convert the proc mutex from os specific type to apr type

**Native result:** `apr_status_t`.

**Call shape [`apr_os_proc_mutex_put`](../os.lm2#L1237):**

```lm2
os\apr\os_proc_mutex_put(input_pmutex input_ospmutex input_cont)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L431) · [apr_portable.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L437)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_daf00ada496a008e"></a>
## `apr_os_proc_mutex_put_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pmutex` | `@@apr_proc_mutex_t` | The apr proc mutex we are converting to. |
| `ospmutex` | `@apr_os_proc_mutex_t` | The os specific proc mutex to convert. |
| `mech` | `apr_lockmech_e` | The apr mutex locking mechanism |
| `register_cleanup` | `int` | Whether to destroy the os mutex with the apr one (either on explicit destroy or pool cleanup). |
| `cont` | `@apr_pool_t` | The pool to use if it is needed. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_proc_mutex_put_ex ( apr_proc_mutex_t * * pmutex , apr_os_proc_mutex_t * ospmutex , apr_lockmech_e mech , int register_cleanup , apr_pool_t * cont )
```

Convert the proc mutex from os specific type to apr type, using the specified mechanism. Allows for disambiguation for platforms with multiple mechanisms available.

**Native result:** `apr_status_t`.

**Call shape [`apr_os_proc_mutex_put_ex`](../os.lm2#L1222):**

```lm2
os\apr\os_proc_mutex_put_ex(input_pmutex input_ospmutex input_mech input_register_cleanup input_cont)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L441) · [apr_portable.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L453)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_79b6ac03ba25b738"></a>
## `apr_os_shm_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `osshm` | `@apr_os_shm_t` | The os specific shm representation |
| `shm` | `@apr_shm_t` | The apr shm to convert. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_shm_get ( apr_os_shm_t * osshm , apr_shm_t * shm )
```

convert the shm from apr type to os specific type.

**Native result:** `apr_status_t`.

**Call shape [`apr_os_shm_get`](../os.lm2#L637):**

```lm2
os\apr\os_shm_get(input_osshm input_shm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L287) · [apr_portable.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L292)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b3088b1c0338e653"></a>
## `apr_os_shm_put`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `shm` | `@@apr_shm_t` | The apr shm representation of osshm |
| `osshm` | `@apr_os_shm_t` | The os specific shm identity |
| `cont` | `@apr_pool_t` | The pool to use if it is needed. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_shm_put ( apr_shm_t * * shm , apr_os_shm_t * osshm , apr_pool_t * cont )
```

convert the shared memory from os specific type to apr type. On fork()ed architectures, this is typically nothing more than the memory block mapped. On non-fork architectures, this is typically some internal handle to pass the mapping from process to process.

**Native result:** `apr_status_t`.

**Call shape [`apr_os_shm_put`](../os.lm2#L1254):**

```lm2
os\apr\os_shm_put(input_shm input_osshm input_cont)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L479) · [apr_portable.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L488)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2d6b9c56693173de"></a>
## `apr_os_sock_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thesock` | `@apr_os_sock_t` | The socket to convert. |
| `sock` | `@apr_socket_t` | The os specific equivalent of the apr socket.. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_sock_get ( apr_os_sock_t * thesock , apr_socket_t * sock )
```

Convert the socket from an apr type to an OS specific socket

**Native result:** `apr_status_t`.

**Call shape [`apr_os_sock_get`](../os.lm2#L650):**

```lm2
os\apr\os_sock_get(input_thesock input_sock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L242) · [apr_portable.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L247)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0f878120e3651d19"></a>
## `apr_os_sock_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `apr_sock` | `@@apr_socket_t` | The new socket that has been set up |
| `os_sock_info` | `@apr_os_sock_info_t` | The os representation of the socket handle and other characteristics of the socket |
| `cont` | `@apr_pool_t` | The pool to use |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_sock_make ( apr_socket_t * * apr_sock , apr_os_sock_info_t * os_sock_info , apr_pool_t * cont )
```

Create a socket from an existing descriptor and local and remote socket addresses. If you only know the descriptor/handle or if it isn't really a true socket, use apr_os_sock_put() instead.

**Native result:** `apr_status_t`.

**Call shape [`apr_os_sock_make`](../os.lm2#L1285):**

```lm2
os\apr\os_sock_make(input_apr_sock input_os_sock_info input_cont)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L417) · [apr_portable.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L427)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_addce4698f2509eb"></a>
## `apr_os_sock_put`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@@apr_socket_t` | The pool to use. |
| `thesock` | `@apr_os_sock_t` | The socket to convert to. |
| `cont` | `@apr_pool_t` | The socket we are converting to an apr type. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_sock_put ( apr_socket_t * * sock , apr_os_sock_t * thesock , apr_pool_t * cont )
```

Convert a socket from the os specific type to the APR type. If sock points to NULL, a socket will be created from the pool provided. If **sock does not point to NULL, the structure pointed to by sock will be reused and updated with the given socket. If it is a true socket, it is best to call apr_os_sock_make() and provide APR with more information about the socket.

**Native result:** `apr_status_t`.

**Call shape [`apr_os_sock_put`](../os.lm2#L1303):**

```lm2
os\apr\os_sock_put(input_sock input_thesock input_cont)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L402) · [apr_portable.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L413)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c986fd177943dca4"></a>
## `apr_os_thread_current`

### Arguments

No arguments.

**LMX result type:** `apr_os_thread_t`.

```c
APR_DECLARE ( apr_os_thread_t ) apr_os_thread_current ( void )
```

Get the thread ID

**Native result:** `apr_os_thread_t`.

**Call shape [`apr_os_thread_current`](../os.lm2#L1415):**

```lm2
os\apr\os_thread_current()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [apr_portable.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L335) · [apr_portable.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L338)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fe3003a3f58e26b1"></a>
## `apr_os_thread_equal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tid1` | `apr_os_thread_t` | 1st Thread ID to compare |
| `tid2` | `apr_os_thread_t` | 2nd Thread ID to compare |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_os_thread_equal ( apr_os_thread_t tid1 , apr_os_thread_t tid2 )
```

Compare two thread id's

**Result:** non-zero if the two threads are equal, zero otherwise

**Call shape [`apr_os_thread_equal`](../os.lm2#L231):**

```lm2
os\apr\os_thread_equal(input_tid1 input_tid2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L340) · [apr_portable.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L346)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_56457c4e03d0c586"></a>
## `apr_os_thread_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thethd` | `@@apr_os_thread_t` | The apr thread to convert |
| `thd` | `@apr_thread_t` | The os specific thread we are converting to |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_thread_get ( apr_os_thread_t * * thethd , apr_thread_t * thd )
```

convert the thread to os specific type from apr type.

**Native result:** `apr_status_t`.

**Call shape [`apr_os_thread_get`](../os.lm2#L1201):**

```lm2
os\apr\os_thread_get(input_thethd input_thd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L300) · [apr_portable.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L305)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7e833a27ba316837"></a>
## `apr_os_thread_put`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thd` | `@@apr_thread_t` | The apr thread we are converting to. |
| `thethd` | `@apr_os_thread_t` | The os specific thread to convert |
| `cont` | `@apr_pool_t` | The pool to use if it is needed. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_thread_put ( apr_thread_t * * thd , apr_os_thread_t * thethd , apr_pool_t * cont )
```

convert the thread from os specific type to apr type.

**Native result:** `apr_status_t`.

**Call shape [`apr_os_thread_put`](../os.lm2#L1318):**

```lm2
os\apr\os_thread_put(input_thd input_thethd input_cont)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L316) · [apr_portable.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L322)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3aebe013c1f5ae7c"></a>
## `apr_os_threadkey_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thekey` | `@apr_os_threadkey_t` | The apr handle we are converting from. |
| `key` | `@apr_threadkey_t` | The os specific handle we are converting to. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_threadkey_get ( apr_os_threadkey_t * thekey , apr_threadkey_t * key )
```

convert the thread private memory key to os specific type from an apr type.

**Native result:** `apr_status_t`.

**Call shape [`apr_os_threadkey_get`](../os.lm2#L663):**

```lm2
os\apr\os_threadkey_get(input_thekey input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L308) · [apr_portable.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L313)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_49cdbfa2a44f2147"></a>
## `apr_os_threadkey_put`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `@@apr_threadkey_t` | The apr handle we are converting to. |
| `thekey` | `@apr_os_threadkey_t` | The os specific handle to convert |
| `cont` | `@apr_pool_t` | The pool to use if it is needed. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_threadkey_put ( apr_threadkey_t * * key , apr_os_threadkey_t * thekey , apr_pool_t * cont )
```

convert the thread private memory key from os specific type to apr type.

**Native result:** `apr_status_t`.

**Call shape [`apr_os_threadkey_put`](../os.lm2#L1333):**

```lm2
os\apr\os_threadkey_put(input_key input_thekey input_cont)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L326) · [apr_portable.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L332)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_07485b534ce4c6c1"></a>
## `apr_os_uuid_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uuid_data` | `@uchar` | Destination for the 16-byte UUID obtained from the operating system. † |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_os_uuid_get ( unsigned char * uuid_data )
```

Private: apr-util's apr_uuid module when supported by the platform

**Native result:** `apr_status_t`.

**Call shape [`apr_os_uuid_get`](../os.lm2#L1577):**

```lm2
os\apr\os_uuid_get(input_uuid_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_portable.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L521) · [apr_portable.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_portable.h#L524)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4da0de8c89ad291c"></a>
## `apr_palloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate from |
| `size` | `apr_size_t` | The amount of memory to allocate |

**LMX result type:** `@`.

```c
APR_DECLARE ( void * ) apr_palloc ( apr_pool_t * p , apr_size_t size ) __attribute__ ( ( alloc_size ( 2 ) ) ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Allocate a block of memory from a pool

**Result:** The allocated memory

**Call shape [`apr_palloc`](../os.lm2#L3569):**

```lm2
os\memory\apr\palloc(input_p input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L424) · [apr_pools.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L430)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e919df55963b99fa"></a>
## `apr_palloc_debug`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | See: apr_palloc |
| `size` | `apr_size_t` | See: apr_palloc |
| `file_line` | `const_char_ptr` | Where the function is called from. This is usually APR_POOL__FILE_LINE__. |

**LMX result type:** `@`.

```c
APR_DECLARE ( void * ) apr_palloc_debug ( apr_pool_t * p , apr_size_t size , const char * file_line ) __attribute__ ( ( alloc_size ( 2 ) ) ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Debug version of apr_palloc

**Result:** See: apr_palloc

**Call shape [`apr_palloc_debug`](../os.lm2#L3593):**

```lm2
os\memory\apr\palloc_debug(input_p input_size input_file_line)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L436) · [apr_pools.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L444)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3560b40ebcad44fd"></a>
## `apr_parse_addr_port`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `addr` | `@@char` | The new buffer containing just the hostname.  On output, *addr will be NULL if no hostname/IP address was specfied. |
| `scope_id` | `@@char` | The new buffer containing just the scope id.  On output, *scope_id will be NULL if no scope id was specified. |
| `port` | `@apr_port_t` | The port number.  On output, *port will be 0 if no port was specified. ### FIXME: 0 is a legal port (per RFC 1700). this should ### return something besides zero if the port is missing. |
| `str` | `const_char_ptr` | The input string to be parsed. |
| `p` | `@apr_pool_t` | The pool from which *addr and *scope_id are allocated. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_parse_addr_port ( char * * addr , char * * scope_id , apr_port_t * port , const char * str , apr_pool_t * p )
```

Parse hostname/IP address with scope id and port.

Any of the following strings are accepted:
8080                  (just the port number)
www.apache.org        (just the hostname)
www.apache.org:8080   (hostname and port number)
[fe80::1]:80          (IPv6 numeric address string only)
[fe80::1%eth0]        (IPv6 numeric address string and scope id)

Invalid strings:
(empty string)
[abc]                 (not valid IPv6 numeric address string)
abc:65536             (invalid port number)

If scope id shouldn't be allowed, check for scope_id != NULL in
addition to checking the return code.  If addr/hostname should be
required, check for addr == NULL in addition to checking the
return code.

**Native result:** `apr_status_t`.

**Call shape [`apr_parse_addr_port`](../net.lm2#L866):**

```lm2
net\apr\parse_addr_port(input_addr input_scope_id input_port input_str input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L483) · [apr_network_io.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L513)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_08b2fd8c4cf62db8"></a>
## `apr_password_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `prompt` | `const_char_ptr` | The prompt to display |
| `pwbuf` | `@char` | Buffer to store the password |
| `bufsize` | `@apr_size_t` | The length of the password buffer. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_password_get ( const char * prompt , char * pwbuf , apr_size_t * bufsize )
```

Display a prompt and read in the password from stdin. If the password entered must be truncated to fit in the provided buffer, APR_ENAMETOOLONG will be returned. Note that the bufsize paramater is passed by reference for no reason; its value will never be modified by the apr_password_get() function.

**Native result:** `apr_status_t`.

**Call shape [`apr_password_get`](../text.lm2#L352):**

```lm2
text\apr\password_get(input_prompt input_pwbuf input_bufsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_lib.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L178) · [apr_lib.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L189)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ef2fd7c12939a8ae"></a>
## `apr_pcalloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate from |
| `size` | `apr_size_t` | The amount of memory to allocate |

**LMX result type:** `@`.

```c
APR_DECLARE ( void * ) apr_pcalloc ( apr_pool_t * p , apr_size_t size )
```

Allocate a block of memory from a pool and set all of the memory to 0

**Result:** The allocated memory

**Call shape [`apr_pcalloc`](../os.lm2#L3577):**

```lm2
os\memory\apr\pcalloc(input_p input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L456) · [apr_pools.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L463)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_721b6d3df265bbf9"></a>
## `apr_pcalloc_debug`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | See: apr_pcalloc |
| `size` | `apr_size_t` | See: apr_pcalloc |
| `file_line` | `const_char_ptr` | Where the function is called from. This is usually APR_POOL__FILE_LINE__. |

**LMX result type:** `@`.

```c
APR_DECLARE ( void * ) apr_pcalloc_debug ( apr_pool_t * p , apr_size_t size , const char * file_line ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Debug version of apr_pcalloc

**Result:** See: apr_pcalloc

**Call shape [`apr_pcalloc_debug`](../os.lm2#L3602):**

```lm2
os\memory\apr\pcalloc_debug(input_p input_size input_file_line)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L468) · [apr_pools.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L476)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_226196d816cff592"></a>
## `apr_pdecode_base16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from. |
| `src` | `const_char_ptr` | The base16 string to decode. |
| `slen` | `apr_ssize_t` | The length of the original string, or APR_ENCODE_STRING if the actual length should be computed based on NUL termination. |
| `flags` | `int` | If APR_ENCODE_NONE, parse RFC4648 Base 16 Encoding. If APR_ENCODE_COLON, allow tokens to be separated with a colon. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the encoding (excluding the trailing NUL). |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pdecode_base16 ( apr_pool_t * p , const char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Convert base16 (hex) and return the results from a pool.

**Result:** A NUL terminated string allocated from the pool on success,
or NULL if src is NULL or allocation failed or the decoding is not
possible (see apr_decode_base16 errors).

**Call shape [`apr_pdecode_base16`](../document.lm2#L99):**

```lm2
document\binary\apr\pdecode_base16(input_p input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L609) · [apr_encode.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L623)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_cca1eb2b12f2f6c2"></a>
## `apr_pdecode_base16_binary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from. |
| `src` | `const_char_ptr` | The base16 string to decode. |
| `slen` | `apr_ssize_t` | The length of the original string, or APR_ENCODE_STRING if the actual length should be computed based on NUL termination. |
| `flags` | `int` | If APR_ENCODE_NONE, parse RFC4648 Base 16 Encoding. If APR_ENCODE_COLON, allow tokens to be separated with a colon. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the encoding (excluding the trailing NUL). |

**LMX result type:** `const_uchar_ptr`.

```c
APR_DECLARE ( const unsigned char * ) apr_pdecode_base16_binary ( apr_pool_t * p , const char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Convert base16 (hex) to binary data, and return the results from a pool.

**Result:** A NUL terminated string allocated from the pool on success,
or NULL if src is NULL or allocation failed or the decoding is not
possible (see apr_decode_base16_binary errors).

**Call shape [`apr_pdecode_base16_binary`](../document.lm2#L192):**

```lm2
document\binary\apr\pdecode_base16_binary(input_p input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L627) · [apr_encode.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L641)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_297ece0fd111b1f5"></a>
## `apr_pdecode_base32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from. |
| `src` | `const_char_ptr` | The base32 string to decode. |
| `slen` | `apr_ssize_t` | The length of the original string, or APR_ENCODE_STRING if the actual length should be computed based on NUL termination. |
| `flags` | `int` | If APR_ENCODE_NONE, parse RFC4648 Base 32 Encoding. If APR_ENCODE_BASE32HEX, use RFC4648 base32hex Encoding. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the encoding (excluding the trailing NUL). |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pdecode_base32 ( apr_pool_t * p , const char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Convert base32 or base32hex with or without padding to text data, and return the results from a pool.

**Result:** A NUL terminated string allocated from the pool on success,
or NULL if src is NULL or allocation failed or the decoding is not
possible (see apr_decode_base32 errors).

**Call shape [`apr_pdecode_base32`](../document.lm2#L113):**

```lm2
document\binary\apr\pdecode_base32(input_p input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L445) · [apr_encode.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L460)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4c71e00d05c83701"></a>
## `apr_pdecode_base32_binary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from. |
| `src` | `const_char_ptr` | The base32 string to decode. |
| `slen` | `apr_ssize_t` | The length of the original string, or APR_ENCODE_STRING if the actual length should be computed based on NUL termination. |
| `flags` | `int` | If APR_ENCODE_NONE, parse RFC4648 Base 32 Encoding. If APR_ENCODE_BASE32HEX, use RFC4648 base32hex Encoding. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the encoding (excluding the trailing NUL). |

**LMX result type:** `const_uchar_ptr`.

```c
APR_DECLARE ( const unsigned char * ) apr_pdecode_base32_binary ( apr_pool_t * p , const char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Convert base32 or base32hex with or without padding to binary data, and return the results from a pool.

**Result:** A NUL terminated string allocated from the pool on success,
or NULL if src is NULL or allocation failed or the decoding is not
possible (see apr_decode_base32_binary errors).

**Call shape [`apr_pdecode_base32_binary`](../document.lm2#L206):**

```lm2
document\binary\apr\pdecode_base32_binary(input_p input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L464) · [apr_encode.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L479)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d51f3374bdae55f3"></a>
## `apr_pdecode_base64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from. |
| `src` | `const_char_ptr` | The base64 string to decode. |
| `slen` | `apr_ssize_t` | The length of the original string, or APR_ENCODE_STRING if the actual length should be computed based on NUL termination. |
| `flags` | `int` | If APR_ENCODE_NONE, attempt to decode the full original buffer, and return NULL if any bad character is detected. If APR_ENCODE_RELAXED, decode until the first non base64/base64url character. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the decoding (excluding the trailing NUL). |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pdecode_base64 ( apr_pool_t * p , const char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Convert base64 or base64url with or without padding to text data, and return the results from a pool.

**Result:** A NUL terminated string allocated from the pool on success,
or NULL if src is NULL or allocation failed or the decoding is not
possible (see apr_decode_base64_binary errors).

**Call shape [`apr_pdecode_base64`](../document.lm2#L127):**

```lm2
document\binary\apr\pdecode_base64(input_p input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L278) · [apr_encode.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L294)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ce384f583f23f9e5"></a>
## `apr_pdecode_base64_binary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from. |
| `src` | `const_char_ptr` | The base64 string to decode. |
| `slen` | `apr_ssize_t` | The length of the original string, or APR_ENCODE_STRING if the actual length should be computed based on NUL termination. |
| `flags` | `int` | If APR_ENCODE_NONE, attempt to decode the full original buffer, and return NULL if any bad character is detected. If APR_ENCODE_RELAXED, decode until the first non base64/base64url character. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the decoding (excluding the trailing NUL). |

**LMX result type:** `const_uchar_ptr`.

```c
APR_DECLARE ( const unsigned char * ) apr_pdecode_base64_binary ( apr_pool_t * p , const char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Convert base64 or base64url with or without padding to binary data, and return the results from a pool.

**Result:** A NUL terminated string allocated from the pool on success,
or NULL if src is NULL or allocation failed or the decoding is not
possible (see apr_decode_base64_binary errors).

**Call shape [`apr_pdecode_base64_binary`](../document.lm2#L220):**

```lm2
document\binary\apr\pdecode_base64_binary(input_p input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L298) · [apr_encode.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L314)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6faed1cb2468169b"></a>
## `apr_pencode_base16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from. |
| `src` | `const_char_ptr` | The original string. |
| `slen` | `apr_ssize_t` | The length of the original string, or APR_ENCODE_STRING if the actual length should be computed based on NUL termination. |
| `flags` | `int` | If APR_ENCODE_NONE, emit RFC4648 Base 16 Encoding. If APR_ENCODE_COLON, separate each token with a colon. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the encoding (excluding the trailing NUL). |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pencode_base16 ( apr_pool_t * p , const char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Convert text data to base16 (hex), and return the results from a pool.

**Result:** A NUL terminated string allocated from the pool on success,
or NULL if src is NULL or allocation failed or the encoding is not
possible (see apr_encode_base16 errors).

**Call shape [`apr_pencode_base16`](../document.lm2#L141):**

```lm2
document\binary\apr\pencode_base16(input_p input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L524) · [apr_encode.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L539)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5e8dd1c9282f3be7"></a>
## `apr_pencode_base16_binary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from. |
| `src` | `const_uchar_ptr` | The original buffer. |
| `slen` | `apr_ssize_t` | The length of the original buffer. |
| `flags` | `int` | If APR_ENCODE_NONE, emit RFC4648 Base 16 Encoding. If APR_ENCODE_COLON, separate each token with a colon. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the encoding (excluding the trailing NUL). |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pencode_base16_binary ( apr_pool_t * p , const unsigned char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Convert binary data to base16 (hex), and return the results from a pool.

**Result:** A NUL terminated string allocated from the pool on success,
or NULL if src is NULL or allocation failed or the encoding is not
possible (see apr_encode_base16_binary errors).

**Call shape [`apr_pencode_base16_binary`](../document.lm2#L242):**

```lm2
document\binary\apr\pencode_base16_binary(input_p input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L543) · [apr_encode.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L557)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8425c9b9605718ba"></a>
## `apr_pencode_base32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from. |
| `src` | `const_char_ptr` | The original string. |
| `slen` | `apr_ssize_t` | The length of the original string, or APR_ENCODE_STRING if the actual length should be computed based on NUL termination. |
| `flags` | `int` | If APR_ENCODE_NONE, emit RFC4648 Base 32 Encoding. If APR_ENCODE_NOPADDING, omit the = padding character.	If APR_ENCODE_BASE32HEX, use RFC4648 base32hex Encoding. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the encoding (excluding the trailing NUL). |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pencode_base32 ( apr_pool_t * p , const char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Convert text data to base32, and return the results from a pool.

**Result:** A NUL terminated string allocated from the pool on success,
or NULL if src is NULL or allocation failed or the encoding is not
possible (see apr_encode_base32 errors).

**Call shape [`apr_pencode_base32`](../document.lm2#L155):**

```lm2
document\binary\apr\pencode_base32(input_p input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L360) · [apr_encode.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L375)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_df90b5125e8ec03f"></a>
## `apr_pencode_base32_binary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from. |
| `src` | `const_uchar_ptr` | The original buffer. |
| `slen` | `apr_ssize_t` | The length of the original buffer. |
| `flags` | `int` | If APR_ENCODE_NONE, emit RFC4648 Base 32 Encoding. If APR_ENCODE_NOPADDING, omit the = padding character.	If APR_ENCODE_BASE32HEX, use RFC4648 base32hex Encoding. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the encoding (excluding the trailing NUL). |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pencode_base32_binary ( apr_pool_t * p , const unsigned char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Convert binary data to base32, and return the results from a pool.

**Result:** A NUL terminated string allocated from the pool on success,
or NULL if src is NULL or allocation failed or the encoding is not
possible (see apr_encode_base32_binary errors).

**Call shape [`apr_pencode_base32_binary`](../document.lm2#L255):**

```lm2
document\binary\apr\pencode_base32_binary(input_p input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L379) · [apr_encode.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L393)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_68b889904b38692e"></a>
## `apr_pencode_base64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from. |
| `src` | `const_char_ptr` | The original string. |
| `slen` | `apr_ssize_t` | The length of the original string, or APR_ENCODE_STRING if the actual length should be computed based on NUL termination. |
| `flags` | `int` | If APR_ENCODE_NONE, emit RFC4648 Base 64 Encoding. If APR_ENCODE_NOPADDING, omit the = padding character.	If APR_ENCODE_URL, use RFC4648 Base 64 Encoding with URL and Filename Safe Alphabet. If APR_ENCODE_BASE64URL, use RFC7515 base64url Encoding. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the encoding (excluding the trailing NUL). |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pencode_base64 ( apr_pool_t * p , const char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Convert text data to base64, and return the results from a pool.

**Result:** A NUL terminated string allocated from the pool on success,
or NULL if src is NULL or allocation failed or the encoding is not
possible (see apr_encode_base64 errors).

**Call shape [`apr_pencode_base64`](../document.lm2#L170):**

```lm2
document\binary\apr\pencode_base64(input_p input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L191) · [apr_encode.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L207)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8403892f34d54a45"></a>
## `apr_pencode_base64_binary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from. |
| `src` | `const_uchar_ptr` | The original buffer. |
| `slen` | `apr_ssize_t` | The length of the original buffer. |
| `flags` | `int` | If APR_ENCODE_NONE, emit RFC4648 Base 64 Encoding. If APR_ENCODE_NOPADDING, omit the = padding character.	If APR_ENCODE_URL, use RFC4648 Base 64 Encoding with URL and Filename Safe Alphabet. If APR_ENCODE_BASE64URL, use RFC7515 base64url Encoding. |
| `len` | `@apr_size_t` | If not NULL, outputs the length of the encoding (excluding the trailing NUL). |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pencode_base64_binary ( apr_pool_t * p , const unsigned char * src , apr_ssize_t slen , int flags , apr_size_t * len ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Convert binary data to base64, and return the results from a pool.

**Result:** A NUL terminated string allocated from the pool on success,
or NULL if src is NULL or allocation failed or the encoding is not
possible (see apr_encode_base64_binary errors).

**Call shape [`apr_pencode_base64_binary`](../document.lm2#L269):**

```lm2
document\binary\apr\pencode_base64_binary(input_p input_src input_slen input_flags input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_encode.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L210) · [apr_encode.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_encode.h#L225)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_439c88530ec57253"></a>
## `apr_pescape_echo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from |
| `str` | `const_char_ptr` | The original string |
| `quote` | `int` | If non zero, encode double quotes |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pescape_echo ( apr_pool_t * p , const char * str , int quote )
```

Escape control characters in a string, as performed by the shell's 'echo' command, and return the results from a pool. Characters are replaced as follows: \`alert` (bell), \`backspace`, \\f form feed, \\n new line, \\r carriage return, \\t horizontal tab, \\v vertical tab, \\ backslash.

Any non ascii character will be encoded as '\\xHH', where HH is the hex
code of the character.

If quote is not zero, the double quote character will also be escaped.

**Result:** A string allocated from the pool on success, the original string
if no characters are encoded or the string is NULL.

**Call shape [`apr_pescape_echo`](../text.lm2#L744):**

```lm2
text\apr\pescape_echo(input_p input_str input_quote)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_escape.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L325) · [apr_escape.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L342)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ef04623a076492de"></a>
## `apr_pescape_entity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from |
| `str` | `const_char_ptr` | The original string |
| `toasc` | `int` | If non zero, encode non ascii characters |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pescape_entity ( apr_pool_t * p , const char * str , int toasc ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Apply entity encoding to a string, returning the result from a pool. Characters are replaced as follows: '<' becomes '\<', '>' becomes '\>', '&' becomes '\&', the double quote becomes '\"" and the single quote becomes '\''.

**Result:** A string allocated from the pool on success, the original string
if no characters are encoded or the string is NULL.

**Call shape [`apr_pescape_entity`](../text.lm2#L762):**

```lm2
text\apr\pescape_entity(input_p input_str input_toasc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_escape.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L256) · [apr_escape.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L267)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8026b71bc847ee57"></a>
## `apr_pescape_hex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from |
| `src` | `const_void_ptr` | The original buffer |
| `slen` | `apr_size_t` | The length of the original buffer |
| `colon` | `int` | If not zero, insert colon characters between hex digits. |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pescape_hex ( apr_pool_t * p , const void * src , apr_size_t slen , int colon ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Convert binary data to a hex encoding, and return the results from a pool.

**Result:** A zero padded buffer allocated from the pool on success, or
NULL if src was NULL.

**Call shape [`apr_pescape_hex`](../text.lm2#L831):**

```lm2
text\apr\pescape_hex(input_p input_src input_slen input_colon)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_escape.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L357) · [apr_escape.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L367)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_98649d336583e089"></a>
## `apr_pescape_ldap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from |
| `src` | `const_void_ptr` | The original buffer |
| `slen` | `apr_ssize_t` | The length of the original buffer |
| `flags` | `int` | APR_ESCAPE_LDAP_DN for RFC4514, APR_ESCAPE_LDAP_FILTER for RFC4515, APR_ESCAPE_LDAP_ALL for both |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pescape_ldap ( apr_pool_t * p , const void * src , apr_ssize_t slen , int flags ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Apply LDAP escaping to binary data, and return the results from a pool. Characters from RFC4514 and RFC4515 are escaped with their hex equivalents.

**Result:** A zero padded buffer allocated from the pool on success, or
NULL if src was NULL.

**Call shape [`apr_pescape_ldap`](../text.lm2#L850):**

```lm2
text\apr\pescape_ldap(input_p input_src input_slen input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_escape.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L411) · [apr_escape.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L423)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_67f6e595732efb9f"></a>
## `apr_pescape_path`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from |
| `str` | `const_char_ptr` | The original string |
| `partial` | `int` | If non zero, suppresses the prepending of "./" |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pescape_path ( apr_pool_t * p , const char * str , int partial ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Converts an OS path to a URL, in an OS dependent way, as defined in RFC1808, returning the result from a pool.

In all cases if a ':' occurs before the first '/' in the URL, the URL should
be prefixed with "./" (or the ':' escaped). In the case of Unix, this means
leaving '/' alone, but otherwise doing what escape_path_segment() does. For
efficiency reasons, we don't use escape_path_segment(), which is provided for
reference. Again, RFC 1808 is where this stuff is defined.

If partial is set, os_escape_path() assumes that the path will be appended to
something with a '/' in it (and thus does not prefix "./").

**Result:** A string allocated from the pool on success, the original string
if no characters are encoded or if the string was NULL.

**Call shape [`apr_pescape_path`](../text.lm2#L726):**

```lm2
text\apr\pescape_path(input_p input_str input_partial)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_escape.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L190) · [apr_escape.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L208)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5ec4c2fc29c4905b"></a>
## `apr_pescape_path_segment`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from |
| `str` | `const_char_ptr` | String to be escaped |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pescape_path_segment ( apr_pool_t * p , const char * str ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Escape a path segment, as defined in RFC1808, returning the result from a pool.

**Result:** A string allocated from the pool on success, the original string
if no characters are encoded or the string is NULL.

**Call shape [`apr_pescape_path_segment`](../text.lm2#L614):**

```lm2
text\apr\pescape_path_segment(input_p input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_escape.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L157) · [apr_escape.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L165)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e3f5be933867d5a9"></a>
## `apr_pescape_shell`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from |
| `str` | `const_char_ptr` | The original string |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pescape_shell ( apr_pool_t * p , const char * str ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Perform shell escaping on the provided string, returning the result from the pool.

Shell escaping causes characters to be prefixed with a '\' character.

If no characters were escaped, the original string is returned.

**Result:** the encoded string, allocated from the pool, or the original
string if no escaping took place or the string was NULL.

**Call shape [`apr_pescape_shell`](../text.lm2#L623):**

```lm2
text\apr\pescape_shell(input_p input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_escape.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L88) · [apr_escape.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L100)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2f4f6874bb5ca484"></a>
## `apr_pescape_urlencoded`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from |
| `str` | `const_char_ptr` | String to be escaped |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pescape_urlencoded ( apr_pool_t * p , const char * str ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Urlencode a string, as defined in http://www.w3.org/TR/html401/interact/forms.html#h-17.13.4.1, returning the result from a pool.

**Result:** A string allocated from the pool on success, the original string
if no characters are encoded or if the string was NULL.

**Call shape [`apr_pescape_urlencoded`](../text.lm2#L633):**

```lm2
text\apr\pescape_urlencoded(input_p input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_escape.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L225) · [apr_escape.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L234)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f54519932b76938a"></a>
## `apr_pmemdup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate from |
| `m` | `const_void_ptr` | The memory to duplicate |
| `n` | `apr_size_t` | The number of bytes to duplicate |

**LMX result type:** `@`.

```c
APR_DECLARE ( void * ) apr_pmemdup ( apr_pool_t * p , const void * m , apr_size_t n ) __attribute__ ( ( alloc_size ( 3 ) ) )
```

Duplicate a block of memory.

**Result:** The new block of memory or NULL if m == NULL

**Call shape [`apr_pmemdup`](../text.lm2#L813):**

```lm2
text\apr\pmemdup(input_p input_m input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_strings.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L127) · [apr_strings.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L135)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fbbcb3cf99ab7549"></a>
## `apr_poll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `aprset` | `@apr_pollfd_t` | The poll structure we will be using. |
| `numsock` | `apr_int32_t` | The number of descriptors we are polling |
| `nsds` | `@apr_int32_t` | The number of descriptors signalled (output parameter) |
| `timeout` | `apr_interval_time_t` | The amount of time in microseconds to wait.  This is a maximum, not a minimum.  If a descriptor is signalled, the function will return before this time.  If timeout is negative, the function will block until a descriptor is signalled or until apr_pollset_wakeup() has been called. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_poll ( apr_pollfd_t * aprset , apr_int32_t numsock , apr_int32_t * nsds , apr_interval_time_t timeout )
```

Poll the descriptors in the poll structure The number of descriptors signalled is returned in the third argument. This is a blocking call, and it will not return until either a descriptor has been signalled or the timeout has expired. The rtnevents field in the apr_pollfd_t array will only be filled- in if the return value is APR_SUCCESS.

**Native result:** `apr_status_t`.

**Call shape [`apr_poll`](../net.lm2#L9713):**

```lm2
net\event\apr\poll(input_aprset input_numsock input_nsds input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_poll.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L284) · [apr_poll.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L300)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_565872ba9edffc6f"></a>
## `apr_poll_method_defname`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_poll_method_defname ( void )
```

Return a printable representation of the default pollset method (APR_POLLSET_DEFAULT).

**Native result:** `const char *`.

**Call shape [`apr_poll_method_defname`](../net.lm2#L9856):**

```lm2
net\event\apr\poll_method_defname()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [apr_poll.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L310) · [apr_poll.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L314)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5d33fd3aa0ac3aba"></a>
## `apr_pollcb_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pollcb` | `@apr_pollcb_t` | The pollcb to which to add the descriptor |
| `descriptor` | `@apr_pollfd_t` | The descriptor to add |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollcb_add ( apr_pollcb_t * pollcb , apr_pollfd_t * descriptor )
```

Add a socket or file descriptor to a pollcb If you set client_data in the descriptor, that value will be returned in the client_data field whenever this descriptor is signalled in apr_pollcb_poll(). Unlike the apr_pollset API, the descriptor is not copied, and users must retain the memory used by descriptor, as the same pointer will be returned to them from apr_pollcb_poll. Do not add the same socket or file descriptor to the same pollcb multiple times, even if the requested events differ for the different calls to apr_pollcb_add(). If the events of interest for a descriptor change, you must first remove the descriptor from the pollcb with apr_pollcb_remove(), then add it again specifying all requested events.

**Native result:** `apr_status_t`.

**Call shape [`apr_pollcb_add`](../net.lm2#L9682):**

```lm2
net\event\apr\pollcb_add(input_pollcb input_descriptor)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_poll.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L361) · [apr_poll.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L378)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_848f4f22b877663a"></a>
## `apr_pollcb_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pollcb` | `@@apr_pollcb_t` | The pointer in which to return the newly created object |
| `size` | `apr_uint32_t` | The maximum number of descriptors that a single _poll can return. |
| `p` | `@apr_pool_t` | The pool from which to allocate the pollcb |
| `flags` | `apr_uint32_t` | Optional flags to modify the operation of the pollcb. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollcb_create ( apr_pollcb_t * * pollcb , apr_uint32_t size , apr_pool_t * p , apr_uint32_t flags )
```

Set up a pollcb object If flags contains APR_POLLSET_WAKEABLE, then a pollcb is created with an additional internal pipe object used for the apr_pollcb_wakeup() call. The actual size of pollcb is in that case `size` + 1. Pollcb is only supported on some platforms; the apr_pollcb_create() call will fail with APR_ENOTIMPL on platforms where it is not supported.

**Native result:** `apr_status_t`.

**Call shape [`apr_pollcb_create`](../net.lm2#L9781):**

```lm2
net\event\apr\pollcb_create(input_pollcb input_size input_p input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_poll.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L319) · [apr_poll.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L333)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0185c22b8fd3ccd9"></a>
## `apr_pollcb_create_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pollcb` | `@@apr_pollcb_t` | The pointer in which to return the newly created object |
| `size` | `apr_uint32_t` | The maximum number of descriptors that a single _poll can return. |
| `p` | `@apr_pool_t` | The pool from which to allocate the pollcb |
| `flags` | `apr_uint32_t` | Optional flags to modify the operation of the pollcb. |
| `method` | `apr_pollset_method_e` | Poll method to use. See #apr_pollset_method_e.  If this method cannot be used, the default method will be used unless the APR_POLLSET_NODEFAULT flag has been specified. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollcb_create_ex ( apr_pollcb_t * * pollcb , apr_uint32_t size , apr_pool_t * p , apr_uint32_t flags , apr_pollset_method_e method )
```

Set up a pollcb object If flags contains APR_POLLSET_WAKEABLE, then a pollcb is created with an additional internal pipe object used for the apr_pollcb_wakeup() call. The actual size of pollcb is in that case `size` + 1. Pollcb is only supported on some platforms; the apr_pollcb_create_ex() call will fail with APR_ENOTIMPL on platforms where it is not supported.

**Native result:** `apr_status_t`.

**Call shape [`apr_pollcb_create_ex`](../net.lm2#L9803):**

```lm2
net\event\apr\pollcb_create_ex(input_pollcb input_size input_p input_flags input_method)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_poll.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L338) · [apr_poll.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L355)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1cec3b7b8348c78f"></a>
## `apr_pollcb_method_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pollcb` | `@apr_pollcb_t` | The pollcb to use |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pollcb_method_name ( apr_pollcb_t * pollcb )
```

Return a printable representation of the pollcb method.

**Native result:** `const char *`.

**Call shape [`apr_pollcb_method_name`](../net.lm2#L9878):**

```lm2
net\event\apr\pollcb_method_name(input_pollcb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_poll.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L433) · [apr_poll.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L437)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a890da2b8f3e6d30"></a>
## `apr_pollcb_poll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pollcb` | `@apr_pollcb_t` | The pollcb to use |
| `timeout` | `apr_interval_time_t` | The amount of time in microseconds to wait.  This is a maximum, not a minimum.  If a descriptor is signalled, the function will return before this time.  If timeout is negative, the function will block until a descriptor is signalled or until apr_pollcb_wakeup() has been called. |
| `func` | `apr_pollcb_cb_t` | Callback function to call for each active descriptor. |
| `baton` | `@` | Opaque baton passed to the callback function. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollcb_poll ( apr_pollcb_t * pollcb , apr_interval_time_t timeout , apr_pollcb_cb_t func , void * baton )
```

Block for activity on the descriptor(s) in a pollcb Multiple signalled conditions for the same descriptor may be reported in one or more calls to the callback function, depending on the implementation. APR_EINTR will be returned if the pollset has been created with APR_POLLSET_WAKEABLE and apr_pollcb_wakeup() has been called while waiting for activity.

**Native result:** `apr_status_t`.

**Call shape [`apr_pollcb_poll`](../net.lm2#L9666):**

```lm2
net\event\apr\pollcb_poll(input_pollcb input_timeout input_func input_baton)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_poll.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L403) · [apr_poll.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L420)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_612dda35d37ee29b"></a>
## `apr_pollcb_remove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pollcb` | `@apr_pollcb_t` | The pollcb from which to remove the descriptor |
| `descriptor` | `@apr_pollfd_t` | The descriptor to remove |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollcb_remove ( apr_pollcb_t * pollcb , apr_pollfd_t * descriptor )
```

Remove a descriptor from a pollcb If the descriptor is not found, APR_NOTFOUND is returned. apr_pollcb_remove() cannot be used to remove a subset of requested events for a descriptor. The reqevents field in the apr_pollfd_t parameter must contain the same value when removing as when adding.

**Native result:** `apr_status_t`.

**Call shape [`apr_pollcb_remove`](../net.lm2#L9691):**

```lm2
net\event\apr\pollcb_remove(input_pollcb input_descriptor)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_poll.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L380) · [apr_poll.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L389)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8693b60fab130aa4"></a>
## `apr_pollcb_wakeup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pollcb` | `@apr_pollcb_t` | The pollcb to use |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollcb_wakeup ( apr_pollcb_t * pollcb )
```

Interrupt the blocked apr_pollcb_poll() call. If the pollcb was not created with APR_POLLSET_WAKEABLE the return value is APR_EINIT.

**Native result:** `apr_status_t`.

**Call shape [`apr_pollcb_wakeup`](../net.lm2#L9868):**

```lm2
net\event\apr\pollcb_wakeup(input_pollcb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_poll.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L425) · [apr_poll.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L431)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_404ae28788c9ec88"></a>
## `apr_pollset_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pollset` | `@apr_pollset_t` | The pollset to which to add the descriptor |
| `descriptor` | `@const_apr_pollfd_t` | The descriptor to add |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollset_add ( apr_pollset_t * pollset , const apr_pollfd_t * descriptor )
```

Add a socket or file descriptor to a pollset If you set client_data in the descriptor, that value will be returned in the client_data field whenever this descriptor is signalled in apr_pollset_poll(). If the pollset has been created with APR_POLLSET_THREADSAFE and thread T1 is blocked in a call to apr_pollset_poll() for this same pollset that is being modified via apr_pollset_add() in thread T2, the currently executing apr_pollset_poll() call in T1 will either: (1) automatically include the newly added descriptor in the set of descriptors it is watching or (2) return immediately with APR_EINTR. Option (1) is recommended, but option (2) is allowed for implementations where option (1) is impossible or impractical. If the pollset has been created with APR_POLLSET_NOCOPY, the apr_pollfd_t structure referenced by descriptor will not be copied and must have a lifetime at least as long as the pollset. Do not add the same socket or file descriptor to the same pollset multiple times, even if the requested events differ for the different calls to apr_pollset_add(). If the events of interest for a descriptor change, you must first remove the descriptor from the pollset with apr_pollset_remove(), then add it again specifying all requested events.

**Native result:** `apr_status_t`.

**Call shape [`apr_pollset_add`](../net.lm2#L9751):**

```lm2
net\event\apr\pollset_add(input_pollset input_descriptor)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_poll.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L203) · [apr_poll.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L229)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c6f73288fc413dbb"></a>
## `apr_pollset_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pollset` | `@@apr_pollset_t` | The pointer in which to return the newly created object |
| `size` | `apr_uint32_t` | The maximum number of descriptors that this pollset can hold |
| `p` | `@apr_pool_t` | The pool from which to allocate the pollset |
| `flags` | `apr_uint32_t` | Optional flags to modify the operation of the pollset. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollset_create ( apr_pollset_t * * pollset , apr_uint32_t size , apr_pool_t * p , apr_uint32_t flags )
```

Set up a pollset object If flags contains APR_POLLSET_THREADSAFE, then a pollset is created on which it is safe to make concurrent calls to apr_pollset_add(), apr_pollset_remove() and apr_pollset_poll() from separate threads. This feature is only supported on some platforms; the apr_pollset_create() call will fail with APR_ENOTIMPL on platforms where it is not supported. If flags contains APR_POLLSET_WAKEABLE, then a pollset is created with an additional internal pipe object used for the apr_pollset_wakeup() call. The actual size of pollset is in that case `size` + 1. This feature is only supported on some platforms; the apr_pollset_create() call will fail with APR_ENOTIMPL on platforms where it is not supported. If flags contains APR_POLLSET_NOCOPY, then the apr_pollfd_t structures passed to apr_pollset_add() are not copied and must have a lifetime at least as long as the pollset. Some poll methods (including APR_POLLSET_KQUEUE, APR_POLLSET_PORT, and APR_POLLSET_EPOLL) do not have a fixed limit on the size of the pollset. For these methods, the size parameter controls the maximum number of descriptors that will be returned by a single call to apr_pollset_poll().

**Native result:** `apr_status_t`.

**Call shape [`apr_pollset_create`](../net.lm2#L9823):**

```lm2
net\event\apr\pollset_create(input_pollset input_size input_p input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_poll.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L125) · [apr_poll.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L154)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7543601591e1a4f9"></a>
## `apr_pollset_create_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pollset` | `@@apr_pollset_t` | The pointer in which to return the newly created object |
| `size` | `apr_uint32_t` | The maximum number of descriptors that this pollset can hold |
| `p` | `@apr_pool_t` | The pool from which to allocate the pollset |
| `flags` | `apr_uint32_t` | Optional flags to modify the operation of the pollset. |
| `method` | `apr_pollset_method_e` | Poll method to use. See #apr_pollset_method_e.  If this method cannot be used, the default method will be used unless the APR_POLLSET_NODEFAULT flag has been specified. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollset_create_ex ( apr_pollset_t * * pollset , apr_uint32_t size , apr_pool_t * p , apr_uint32_t flags , apr_pollset_method_e method )
```

Set up a pollset object If flags contains APR_POLLSET_THREADSAFE, then a pollset is created on which it is safe to make concurrent calls to apr_pollset_add(), apr_pollset_remove() and apr_pollset_poll() from separate threads. This feature is only supported on some platforms; the apr_pollset_create_ex() call will fail with APR_ENOTIMPL on platforms where it is not supported. If flags contains APR_POLLSET_WAKEABLE, then a pollset is created with additional internal pipe object used for the apr_pollset_wakeup() call. The actual size of pollset is in that case size + 1. This feature is only supported on some platforms; the apr_pollset_create_ex() call will fail with APR_ENOTIMPL on platforms where it is not supported. If flags contains APR_POLLSET_NOCOPY, then the apr_pollfd_t structures passed to apr_pollset_add() are not copied and must have a lifetime at least as long as the pollset. Some poll methods (including APR_POLLSET_KQUEUE, APR_POLLSET_PORT, and APR_POLLSET_EPOLL) do not have a fixed limit on the size of the pollset. For these methods, the size parameter controls the maximum number of descriptors that will be returned by a single call to apr_pollset_poll().

**Native result:** `apr_status_t`.

**Call shape [`apr_pollset_create_ex`](../net.lm2#L9846):**

```lm2
net\event\apr\pollset_create_ex(input_pollset input_size input_p input_flags input_method)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_poll.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L159) · [apr_poll.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L191)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2943a4e815559b68"></a>
## `apr_pollset_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pollset` | `@apr_pollset_t` | The pollset to destroy |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollset_destroy ( apr_pollset_t * pollset )
```

Destroy a pollset object

**Native result:** `apr_status_t`.

**Call shape [`apr_pollset_destroy`](../net.lm2#L9889):**

```lm2
net\event\apr\pollset_destroy(input_pollset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_poll.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L197) · [apr_poll.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L201)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_93bf8456bc63757f"></a>
## `apr_pollset_method_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pollset` | `@apr_pollset_t` | The pollset to use |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_pollset_method_name ( apr_pollset_t * pollset )
```

Return a printable representation of the pollset method.

**Native result:** `const char *`.

**Call shape [`apr_pollset_method_name`](../net.lm2#L9906):**

```lm2
net\event\apr\pollset_method_name(input_pollset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_poll.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L304) · [apr_poll.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L308)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_860d9c2027098f28"></a>
## `apr_pollset_poll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pollset` | `@apr_pollset_t` | The pollset to use |
| `timeout` | `apr_interval_time_t` | The amount of time in microseconds to wait.  This is a maximum, not a minimum.  If a descriptor is signalled, the function will return before this time.  If timeout is negative, the function will block until a descriptor is signalled or until apr_pollset_wakeup() has been called. |
| `num` | `@apr_int32_t` | Number of signalled descriptors (output parameter) |
| `descriptors` | `@@const_apr_pollfd_t` | Array of signalled descriptors (output parameter) |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollset_poll ( apr_pollset_t * pollset , apr_interval_time_t timeout , apr_int32_t * num , const apr_pollfd_t * * descriptors )
```

Block for activity on the descriptor(s) in a pollset APR_EINTR will be returned if the pollset has been created with APR_POLLSET_WAKEABLE, apr_pollset_wakeup() has been called while waiting for activity, and there were no signalled descriptors at the time of the wakeup call. Multiple signalled conditions for the same descriptor may be reported in one or more returned apr_pollfd_t structures, depending on the implementation.

**Native result:** `apr_status_t`.

**Call shape [`apr_pollset_poll`](../net.lm2#L9735):**

```lm2
net\event\apr\pollset_poll(input_pollset input_timeout input_num input_descriptors)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_poll.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L253) · [apr_poll.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L271)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_66ebe91fdc60e200"></a>
## `apr_pollset_remove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pollset` | `@apr_pollset_t` | The pollset from which to remove the descriptor |
| `descriptor` | `@const_apr_pollfd_t` | The descriptor to remove |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollset_remove ( apr_pollset_t * pollset , const apr_pollfd_t * descriptor )
```

Remove a descriptor from a pollset If the descriptor is not found, APR_NOTFOUND is returned. If the pollset has been created with APR_POLLSET_THREADSAFE and thread T1 is blocked in a call to apr_pollset_poll() for this same pollset that is being modified via apr_pollset_remove() in thread T2, the currently executing apr_pollset_poll() call in T1 will either: (1) automatically exclude the newly added descriptor in the set of descriptors it is watching or (2) return immediately with APR_EINTR. Option (1) is recommended, but option (2) is allowed for implementations where option (1) is impossible or impractical. apr_pollset_remove() cannot be used to remove a subset of requested events for a descriptor. The reqevents field in the apr_pollfd_t parameter must contain the same value when removing as when adding.

**Native result:** `apr_status_t`.

**Call shape [`apr_pollset_remove`](../net.lm2#L9761):**

```lm2
net\event\apr\pollset_remove(input_pollset input_descriptor)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_poll.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L232) · [apr_poll.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L250)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e2cd60cd48fc85d7"></a>
## `apr_pollset_wakeup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pollset` | `@apr_pollset_t` | The pollset to use |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pollset_wakeup ( apr_pollset_t * pollset )
```

Interrupt the blocked apr_pollset_poll() call. If the pollset was not created with APR_POLLSET_WAKEABLE the return value is APR_EINIT.

**Native result:** `apr_status_t`.

**Call shape [`apr_pollset_wakeup`](../net.lm2#L9896):**

```lm2
net\event\apr\pollset_wakeup(input_pollset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_poll.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L276) · [apr_poll.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_poll.h#L282)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b070189d90fa1695"></a>
## `apr_pool_abort_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool for retrieving the abort function. |

**LMX result type:** `apr_abortfunc_t`.

```c
APR_DECLARE ( apr_abortfunc_t ) apr_pool_abort_get ( apr_pool_t * pool ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Get the abort function associated with the specified pool.

**Result:** The abort function for the given pool.

**Call shape [`apr_pool_abort_get`](../os.lm2#L4142):**

```lm2
os\memory\apr\pool_abort_get(input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L502) · [apr_pools.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L507)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_db2ca0eee6fd6981"></a>
## `apr_pool_abort_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abortfunc` | `apr_abortfunc_t` | Callback invoked when allocation from the pool fails. † |
| `pool` | `@apr_pool_t` | APR memory pool that owns allocations and registered cleanup actions for this operation. † |

```c
APR_DECLARE ( void ) apr_pool_abort_set ( apr_abortfunc_t abortfunc , apr_pool_t * pool ) __attribute__ ( ( nonnull ( 2 ) ) )
```

Set the function to be called when an allocation failure occurs. If the program wants APR to exit on a memory allocation error, then this function can be called to set the callback to use (for performing cleanup and then exiting). If this function is not called, then APR will return an error and expect the calling program to deal with the error accordingly.

**Native result:** `void`.

**Call shape [`apr_pool_abort_set`](../os.lm2#L3431):**

```lm2
os\memory\apr\pool_abort_set(input_abortfunc input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L490) · [apr_pools.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L498)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_639abca20c8ad815"></a>
## `apr_pool_allocator_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool to get the allocator from. |

**LMX result type:** `@apr_allocator_t`.

```c
APR_DECLARE ( apr_allocator_t * ) apr_pool_allocator_get ( apr_pool_t * pool ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Find the pool's allocator

**Native result:** `apr_allocator_t *`.

**Call shape [`apr_pool_allocator_get`](../os.lm2#L4152):**

```lm2
os\memory\apr\pool_allocator_get(input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L350) · [apr_pools.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L354)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_580a134934c66df9"></a>
## `apr_pool_child_cleanup_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool of the registered cleanup |
| `data` | `const_void_ptr` | The data of the registered cleanup |
| `plain_cleanup` | `apr_pool_child_cleanup_set_plain_cleanup_callback` | The plain cleanup function of the registered cleanup |
| `child_cleanup` | `apr_pool_child_cleanup_set_child_cleanup_callback` | The function to register as the child cleanup |

```c
APR_DECLARE ( void ) apr_pool_child_cleanup_set ( apr_pool_t * p , const void * data , apr_status_t ( * plain_cleanup ) ( void * ) , apr_status_t ( * child_cleanup ) ( void * ) ) __attribute__ ( ( nonnull ( 3 , 4 ) ) )
```

Replace the child cleanup function of a previously registered cleanup.

The cleanup most recently registered with `p` having the same values of
data and `plain_cleanup` will have the registered child cleanup
function replaced with `child_cleanup.`

**Native result:** `void`.

**Call shape [`apr_pool_child_cleanup_set`](../os.lm2#L3654):**

```lm2
os\memory\apr\pool_child_cleanup_set(input_p input_data input_plain_cleanup input_child_cleanup)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L667) · [apr_pools.h:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L679)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c24379bca1948eb0"></a>
## `apr_pool_cleanup_for_exec`

### Arguments

No arguments.

```c
APR_DECLARE ( void ) apr_pool_cleanup_for_exec ( void )
```

Run all registered child cleanups, in preparation for an exec() call in a forked child -- close files, etc., but *don't* flush I/O buffers, *don't* wait for subprocesses, and *don't* free any memory.

**Native result:** `void`.

**Call shape [`apr_pool_cleanup_for_exec`](../os.lm2#L4017):**

```lm2
os\memory\apr\pool_cleanup_for_exec()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [apr_pools.h:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L709) · [apr_pools.h:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L715)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4116059f17dec9ea"></a>
## `apr_pool_cleanup_kill`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to remove the cleanup from |
| `data` | `const_void_ptr` | The data of the registered cleanup |
| `cleanup` | `apr_pool_cleanup_kill_cleanup_callback` | The function to remove from cleanup |

```c
APR_DECLARE ( void ) apr_pool_cleanup_kill ( apr_pool_t * p , const void * data , apr_status_t ( * cleanup ) ( void * ) ) __attribute__ ( ( nonnull ( 3 ) ) )
```

Remove a previously registered cleanup function.

The cleanup most recently registered with `p` having the same values of
data and `cleanup` will be removed.

For some strange reason only the plain_cleanup is handled by this
function

**Native result:** `void`.

**Call shape [`apr_pool_cleanup_kill`](../os.lm2#L3668):**

```lm2
os\memory\apr\pool_cleanup_kill(input_p input_data input_cleanup)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L651) · [apr_pools.h:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L663)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_386e1f35338c8740"></a>
## `apr_pool_cleanup_null`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | The data to cleanup, will not be used by this function. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE_NONSTD ( apr_status_t ) apr_pool_cleanup_null ( void * data )
```

An empty cleanup function.

Passed to apr_pool_cleanup_register() when no cleanup is required.

**Native result:** `apr_status_t`.

**Call shape [`apr_pool_cleanup_null`](../os.lm2#L4035):**

```lm2
os\memory\apr\pool_cleanup_null(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L700) · [apr_pools.h:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L707)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2f79ced5aab73f05"></a>
## `apr_pool_cleanup_register`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to register the cleanup with |
| `data` | `const_void_ptr` | The data to pass to the cleanup function. |
| `plain_cleanup` | `apr_pool_cleanup_register_plain_cleanup_callback` | The function to call when the pool is cleared or destroyed |
| `child_cleanup` | `apr_pool_cleanup_register_child_cleanup_callback` | The function to call when a child process is about to exec - this function is called in the child, obviously! |

```c
APR_DECLARE ( void ) apr_pool_cleanup_register ( apr_pool_t * p , const void * data , apr_status_t ( * plain_cleanup ) ( void * ) , apr_status_t ( * child_cleanup ) ( void * ) ) __attribute__ ( ( nonnull ( 3 , 4 ) ) )
```

Register a function to be called when a pool is cleared or destroyed

**Native result:** `void`.

**Call shape [`apr_pool_cleanup_register`](../os.lm2#L3685):**

```lm2
os\memory\apr\pool_cleanup_register(input_p input_data input_plain_cleanup input_child_cleanup)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L619) · [apr_pools.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L628)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0a859421a8778e76"></a>
## `apr_pool_cleanup_run`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to remove the cleanup from |
| `data` | `@` | The data to remove from cleanup |
| `cleanup` | `apr_pool_cleanup_run_cleanup_callback` | The function to remove from cleanup |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_cleanup_run ( apr_pool_t * p , void * data , apr_status_t ( * cleanup ) ( void * ) ) __attribute__ ( ( nonnull ( 3 ) ) )
```

Run the specified cleanup function immediately and unregister it.

The cleanup most recently registered with `p` having the same values of
data and `cleanup` will be removed and `cleanup` will be called
with `data` as the argument.

**Native result:** `apr_status_t`.

**Call shape [`apr_pool_cleanup_run`](../os.lm2#L3739):**

```lm2
os\memory\apr\pool_cleanup_run(input_p input_data input_cleanup)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L685) · [apr_pools.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L696)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_145dfedb678bf212"></a>
## `apr_pool_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to clear |

```c
APR_DECLARE ( void ) apr_pool_clear ( apr_pool_t * p ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Clear all memory in the pool and run all the cleanups. This also destroys all subpools. This does not actually free the memory, it just allows the pool to re-use this memory for the next allocation.

**Native result:** `void`.

see: apr_pool_destroy()

**Call shape [`apr_pool_clear`](../os.lm2#L4113):**

```lm2
os\memory\apr\pool_clear(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L357) · [apr_pools.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L365)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e3dd53daabcb4e6d"></a>
## `apr_pool_clear_debug`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | See: apr_pool_clear. |
| `file_line` | `const_char_ptr` | Where the function is called from. This is usually APR_POOL__FILE_LINE__. |

```c
APR_DECLARE ( void ) apr_pool_clear_debug ( apr_pool_t * p , const char * file_line ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Debug version of apr_pool_clear. Only available when APR_POOL_DEBUG is defined. Call this directly if you have your apr_pool_clear calls in a wrapper function and wish to override the file_line argument to reflect the caller of your wrapper function. If you do not have apr_pool_clear in a wrapper, trust the macro and don't call apr_pool_destroy_clear directly.

**Native result:** `void`.

**Call shape [`apr_pool_clear_debug`](../os.lm2#L3617):**

```lm2
os\memory\apr\pool_clear_debug(input_p input_file_line)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L367) · [apr_pools.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L380)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4e896e8777faf2b5"></a>
## `apr_pool_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `newpool` | `@@apr_pool_t` | The pool we have just created. |
| `parent` | `@apr_pool_t` | The parent pool.  If this is NULL, the new pool is a root pool.  If it is non-NULL, the new pool will inherit all of its parent pool's attributes, except the apr_pool_t will be a sub-pool. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_create ( apr_pool_t * * newpool , apr_pool_t * parent )
```

Create a new pool. This function is thread-safe, in the sense that multiple threads can safely create subpools of the same parent pool concurrently. Similarly, a subpool can be created by one thread at the same time that another thread accesses the parent pool.

**Native result:** `apr_status_t`.

**Call shape [`apr_pool_create`](../os.lm2#L3878):**

```lm2
os\memory\apr\pool_create(input_newpool input_parent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L301) · [apr_pools.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L314)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_033469b03fb18737"></a>
## `apr_pool_create_core`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `newpool` | `@@apr_pool_t` | The pool we have just created. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_create_core ( apr_pool_t * * newpool )
```

Create a new unmanaged pool.

**Native result:** `apr_status_t`.

**Call shape [`apr_pool_create_core`](../os.lm2#L4224):**

```lm2
os\memory\apr\pool_create_core(input_newpool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L327) · [apr_pools.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L332)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fd68067c798b54f6"></a>
## `apr_pool_create_core_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `newpool` | `@@apr_pool_t` | The pool we have just created. |
| `abort_fn` | `apr_abortfunc_t` | A function to use if the pool cannot allocate more memory. |
| `allocator` | `@apr_allocator_t` | The allocator to use with the new pool.  If NULL a new allocator will be created with the new pool as owner. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_create_core_ex ( apr_pool_t * * newpool , apr_abortfunc_t abort_fn , apr_allocator_t * allocator )
```

Create a new pool.

**Native result:** `apr_status_t`.

deprecated: @see apr_pool_create_unmanaged_ex.

**Call shape [`apr_pool_create_core_ex`](../os.lm2#L3822):**

```lm2
os\memory\apr\pool_create_core_ex(input_newpool input_abort_fn input_allocator)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L202) · [apr_pools.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L206) · [apr_pools.c:1131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/memory/unix/apr_pools.c#L1131) · [apr_pools.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L210)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d9fcf5692234bffe"></a>
## `apr_pool_create_core_ex_debug`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `newpool` | `@@apr_pool_t` | @see apr_pool_create_unmanaged. |
| `abort_fn` | `apr_abortfunc_t` | @see apr_pool_create_unmanaged. |
| `allocator` | `@apr_allocator_t` | @see apr_pool_create_unmanaged. |
| `file_line` | `const_char_ptr` | Where the function is called from. This is usually APR_POOL__FILE_LINE__. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_create_core_ex_debug ( apr_pool_t * * newpool , apr_abortfunc_t abort_fn , apr_allocator_t * allocator , const char * file_line )
```

Debug version of apr_pool_create_core_ex.

**Native result:** `apr_status_t`.

deprecated: @see apr_pool_create_unmanaged_ex_debug.

**Call shape [`apr_pool_create_core_ex_debug`](../os.lm2#L3850):**

```lm2
os\memory\apr\pool_create_core_ex_debug(input_newpool input_abort_fn input_allocator input_file_line)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L260) · [apr_pools.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L264) · [apr_pools.c:2086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/memory/unix/apr_pools.c#L2086) · [apr_pools.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L269)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4c29962c25cfc890"></a>
## `apr_pool_create_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `newpool` | `@@apr_pool_t` | The pool we have just created. |
| `parent` | `@apr_pool_t` | The parent pool.  If this is NULL, the new pool is a root pool.  If it is non-NULL, the new pool will inherit all of its parent pool's attributes, except the apr_pool_t will be a sub-pool. |
| `abort_fn` | `apr_abortfunc_t` | A function to use if the pool cannot allocate more memory. |
| `allocator` | `@apr_allocator_t` | The allocator to use with the new pool.  If NULL the allocator of the parent pool will be used. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_create_ex ( apr_pool_t * * newpool , apr_pool_t * parent , apr_abortfunc_t abort_fn , apr_allocator_t * allocator ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Create a new pool. This function is thread-safe, in the sense that multiple threads can safely create subpools of the same parent pool concurrently. Similarly, a subpool can be created by one thread at the same time that another thread accesses the parent pool.

**Native result:** `apr_status_t`.

**Call shape [`apr_pool_create_ex`](../os.lm2#L3921):**

```lm2
os\memory\apr\pool_create_ex(input_newpool input_parent input_abort_fn input_allocator)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L181) · [apr_pools.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L196)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f4c521c3410a9d05"></a>
## `apr_pool_create_ex_debug`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `newpool` | `@@apr_pool_t` | @see apr_pool_create. |
| `parent` | `@apr_pool_t` | @see apr_pool_create. |
| `abort_fn` | `apr_abortfunc_t` | @see apr_pool_create. |
| `allocator` | `@apr_allocator_t` | @see apr_pool_create. |
| `file_line` | `const_char_ptr` | Where the function is called from. This is usually APR_POOL__FILE_LINE__. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_create_ex_debug ( apr_pool_t * * newpool , apr_pool_t * parent , apr_abortfunc_t abort_fn , apr_allocator_t * allocator , const char * file_line ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Debug version of apr_pool_create_ex. Only available when APR_POOL_DEBUG is defined. Call this directly if you have your apr_pool_create_ex calls in a wrapper function and wish to override the file_line argument to reflect the caller of your wrapper function. If you do not have apr_pool_create_ex in a wrapper, trust the macro and don't call apr_pool_create_ex_debug directly.

**Native result:** `apr_status_t`.

**Call shape [`apr_pool_create_ex_debug`](../os.lm2#L3900):**

```lm2
os\memory\apr\pool_create_ex_debug(input_newpool input_parent input_abort_fn input_allocator input_file_line)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L231) · [apr_pools.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L247)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a2345c5ec91a6c1f"></a>
## `apr_pool_create_unmanaged`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `newpool` | `@@apr_pool_t` | Receives the newly created unmanaged APR pool. † |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_create_unmanaged ( apr_pool_t * * newpool )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_pool_create_unmanaged`](../os.lm2#L4229):**

```lm2
os\memory\apr\pool_create_unmanaged(input_newpool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L333)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6b48a0a89d83f65c"></a>
## `apr_pool_create_unmanaged_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `newpool` | `@@apr_pool_t` | The pool we have just created. |
| `abort_fn` | `apr_abortfunc_t` | A function to use if the pool cannot allocate more memory. |
| `allocator` | `@apr_allocator_t` | The allocator to use with the new pool.  If NULL a new allocator will be created with the new pool as owner. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_create_unmanaged_ex ( apr_pool_t * * newpool , apr_abortfunc_t abort_fn , apr_allocator_t * allocator ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Create a new unmanaged pool. An unmanaged pool is a special pool without a parent; it will NOT be destroyed upon apr_terminate. It must be explicitly destroyed by calling apr_pool_destroy, to prevent memory leaks. Use of this function is discouraged, think twice about whether you really really need it.

**Native result:** `apr_status_t`.

warning: Any child cleanups registered against the new pool, or
against sub-pools thereof, will not be executed during an
invocation of apr_proc_create(), so resources created in an
"unmanaged" pool hierarchy will leak to child processes.

**Call shape [`apr_pool_create_unmanaged_ex`](../os.lm2#L3833):**

```lm2
os\memory\apr\pool_create_unmanaged_ex(input_newpool input_abort_fn input_allocator)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L210) · [apr_pools.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L226)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ef36af741f11d7eb"></a>
## `apr_pool_create_unmanaged_ex_debug`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `newpool` | `@@apr_pool_t` | @see apr_pool_create_unmanaged. |
| `abort_fn` | `apr_abortfunc_t` | @see apr_pool_create_unmanaged. |
| `allocator` | `@apr_allocator_t` | @see apr_pool_create_unmanaged. |
| `file_line` | `const_char_ptr` | Where the function is called from. This is usually APR_POOL__FILE_LINE__. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_create_unmanaged_ex_debug ( apr_pool_t * * newpool , apr_abortfunc_t abort_fn , apr_allocator_t * allocator , const char * file_line ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Debug version of apr_pool_create_unmanaged_ex. Only available when APR_POOL_DEBUG is defined. Call this directly if you have your apr_pool_create_unmanaged_ex calls in a wrapper function and wish to override the file_line argument to reflect the caller of your wrapper function. If you do not have apr_pool_create_core_ex in a wrapper, trust the macro and don't call apr_pool_create_core_ex_debug directly.

**Native result:** `apr_status_t`.

**Call shape [`apr_pool_create_unmanaged_ex_debug`](../os.lm2#L3862):**

```lm2
os\memory\apr\pool_create_unmanaged_ex_debug(input_newpool input_abort_fn input_allocator input_file_line)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L269) · [apr_pools.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L284)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_228191a45a91b2fd"></a>
## `apr_pool_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to destroy |

```c
APR_DECLARE ( void ) apr_pool_destroy ( apr_pool_t * p ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Destroy the pool. This takes similar action as apr_pool_clear() and then frees all the memory. This will actually free the memory

**Native result:** `void`.

**Call shape [`apr_pool_destroy`](../os.lm2#L4120):**

```lm2
os\memory\apr\pool_destroy(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L389) · [apr_pools.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L395)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_bcd8bf9a73c6c582"></a>
## `apr_pool_destroy_debug`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | See: apr_pool_destroy. |
| `file_line` | `const_char_ptr` | Where the function is called from. This is usually APR_POOL__FILE_LINE__. |

```c
APR_DECLARE ( void ) apr_pool_destroy_debug ( apr_pool_t * p , const char * file_line ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Debug version of apr_pool_destroy. Only available when APR_POOL_DEBUG is defined. Call this directly if you have your apr_pool_destroy calls in a wrapper function and wish to override the file_line argument to reflect the caller of your wrapper function. If you do not have apr_pool_destroy in a wrapper, trust the macro and don't call apr_pool_destroy_debug directly.

**Native result:** `void`.

**Call shape [`apr_pool_destroy_debug`](../os.lm2#L3627):**

```lm2
os\memory\apr\pool_destroy_debug(input_p input_file_line)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L397) · [apr_pools.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L410)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_66fe0561c79c44b1"></a>
## `apr_pool_find`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `const_void_ptr` | The thing allocated in the pool |

**LMX result type:** `@apr_pool_t`.

```c
APR_DECLARE ( apr_pool_t * ) apr_pool_find ( const void * mem )
```

Find a pool from something allocated in it.

**Result:** The pool it is allocated in

**Call shape [`apr_pool_find`](../os.lm2#L3416):**

```lm2
os\memory\apr\pool_find(input_mem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L770) · [apr_pools.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L775)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c90d9119c769e4a8"></a>
## `apr_pool_initialize`

### Arguments

No arguments.

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_initialize ( void )
```

Setup all of the internal structures required to use pools Programs do NOT need to call this directly. APR will call this automatically from apr_initialize.

**Native result:** `apr_status_t`.

**Call shape [`apr_pool_initialize`](../os.lm2#L4008):**

```lm2
os\memory\apr\pool_initialize()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [apr_pools.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L158) · [apr_pools.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L164)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3dff6f432232e09d"></a>
## `apr_pool_is_ancestor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@apr_pool_t` | The pool to search |
| `b` | `@apr_pool_t` | The pool to search for |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_pool_is_ancestor ( apr_pool_t * a , apr_pool_t * b )
```

Determine if pool a is an ancestor of pool b. if compiled with APR_POOL_DEBUG, this function will also return true if A is a pool which has been guaranteed by the caller (using apr_pool_join) to have a lifetime at least as long as some ancestor of pool B.

**Result:** True if a is an ancestor of b, NULL is considered an ancestor
of all pools.

**Call shape [`apr_pool_is_ancestor`](../os.lm2#L4092):**

```lm2
os\memory\apr\pool_is_ancestor(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L518) · [apr_pools.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L529)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a48199a06c350de9"></a>
## `apr_pool_join`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The parent pool |
| `sub` | `@apr_pool_t` | The subpool |

```c
APR_DECLARE ( void ) apr_pool_join ( apr_pool_t * p , apr_pool_t * sub ) __attribute__ ( ( nonnull ( 2 ) ) )
```

Guarantee that a subpool has the same lifetime as the parent.

**Native result:** `void`.

**Call shape [`apr_pool_join`](../os.lm2#L4103):**

```lm2
os\memory\apr\pool_join(input_p input_sub)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L762) · [apr_pools.h:767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L767)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_cd866911a67e0599"></a>
## `apr_pool_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool to lock |
| `flag` | `int` | The flag |

```c
APR_DECLARE ( void ) apr_pool_lock ( apr_pool_t * pool , int flag )
```

Lock a pool

**Native result:** `void`.

**Call shape [`apr_pool_lock`](../os.lm2#L3724):**

```lm2
os\memory\apr\pool_lock(input_pool input_flag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L786) · [apr_pools.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L791)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_64768c8245805e25"></a>
## `apr_pool_note_subprocess`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@apr_pool_t` | The pool to use to define the processes lifetime |
| `proc` | `@apr_proc_t` | The process to register |
| `how` | `apr_kill_conditions_e` | How to kill the process, one of:  APR_KILL_NEVER         -- process is never sent any signals APR_KILL_ALWAYS        -- process is sent SIGKILL on apr_pool_t cleanup APR_KILL_AFTER_TIMEOUT -- SIGTERM, wait 3 seconds, SIGKILL APR_JUST_WAIT          -- wait forever for the process to complete APR_KILL_ONLY_ONCE     -- send SIGTERM and then wait |

```c
APR_DECLARE ( void ) apr_pool_note_subprocess ( apr_pool_t * a , apr_proc_t * proc , apr_kill_conditions_e how )
```

Register a process to be killed when a pool dies.

**Native result:** `void`.

**Call shape [`apr_pool_note_subprocess`](../os.lm2#L8784):**

```lm2
os\thread\apr\pool_note_subprocess(input_a input_proc input_how)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L787) · [apr_thread_proc.h:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L800)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_75531af439b99605"></a>
## `apr_pool_num_bytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to inspect |
| `recurse` | `int` | Recurse/include the subpools' sizes |

**LMX result type:** `apr_size_t`.

```c
APR_DECLARE ( apr_size_t ) apr_pool_num_bytes ( apr_pool_t * p , int recurse ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Report the number of bytes currently in the pool

**Result:** The number of bytes

**Call shape [`apr_pool_num_bytes`](../os.lm2#L3713):**

```lm2
os\memory\apr\pool_num_bytes(input_p input_recurse)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L777) · [apr_pools.h:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L783)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3ef48c53a5b202c0"></a>
## `apr_pool_parent_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool for retrieving the parent pool. |

**LMX result type:** `@apr_pool_t`.

```c
APR_DECLARE ( apr_pool_t * ) apr_pool_parent_get ( apr_pool_t * pool ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Get the parent pool of the specified pool.

**Result:** The parent of the given pool.

**Call shape [`apr_pool_parent_get`](../os.lm2#L4131):**

```lm2
os\memory\apr\pool_parent_get(input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L510) · [apr_pools.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L515)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d982e928f1b828e1"></a>
## `apr_pool_pre_cleanup_register`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to register the cleanup with |
| `data` | `const_void_ptr` | The data to pass to the cleanup function. |
| `plain_cleanup` | `apr_pool_pre_cleanup_register_plain_cleanup_callback` | The function to call when the pool is cleared or destroyed |

```c
APR_DECLARE ( void ) apr_pool_pre_cleanup_register ( apr_pool_t * p , const void * data , apr_status_t ( * plain_cleanup ) ( void * ) ) __attribute__ ( ( nonnull ( 3 ) ) )
```

Register a function to be called when a pool is cleared or destroyed.

Unlike apr_pool_cleanup_register which registers a cleanup
that is called AFTER all subpools are destroyed, this function registers
a function that will be called before any of the subpools are destroyed.

**Native result:** `void`.

**Call shape [`apr_pool_pre_cleanup_register`](../os.lm2#L3699):**

```lm2
os\memory\apr\pool_pre_cleanup_register(input_p input_data input_plain_cleanup)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L634) · [apr_pools.h:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L646)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9696868f98f7de64"></a>
## `apr_pool_tag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool to tag |
| `tag` | `const_char_ptr` | The tag |

```c
APR_DECLARE ( void ) apr_pool_tag ( apr_pool_t * pool , const char * tag ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Tag a pool (give it a name)

**Native result:** `void`.

**Call shape [`apr_pool_tag`](../os.lm2#L3638):**

```lm2
os\memory\apr\pool_tag(input_pool input_tag)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L531) · [apr_pools.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L536)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b8b357993637937f"></a>
## `apr_pool_terminate`

### Arguments

No arguments.

```c
APR_DECLARE ( void ) apr_pool_terminate ( void )
```

Tear down all of the internal structures required to use pools Programs do NOT need to call this directly. APR will call this automatically from apr_terminate.

**Native result:** `void`.

**Call shape [`apr_pool_terminate`](../os.lm2#L4024):**

```lm2
os\memory\apr\pool_terminate()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [apr_pools.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L166) · [apr_pools.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L172)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d94cf1f5aa14f77b"></a>
## `apr_pool_userdata_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@@` | The user data associated with the pool. |
| `key` | `const_char_ptr` | The key for the data to retrieve |
| `pool` | `@apr_pool_t` | The current pool. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_userdata_get ( void * * data , const char * key , apr_pool_t * pool ) __attribute__ ( ( nonnull ( 1 , 2 , 3 ) ) )
```

Return the data associated with the current pool.

**Native result:** `apr_status_t`.

**Call shape [`apr_pool_userdata_get`](../os.lm2#L3754):**

```lm2
os\memory\apr\pool_userdata_get(input_data input_key input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L594) · [apr_pools.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L600)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_37424d303ceb7aa2"></a>
## `apr_pool_userdata_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_void_ptr` | The user data associated with the pool. |
| `key` | `const_char_ptr` | The key to use for association |
| `cleanup` | `apr_pool_userdata_set_cleanup_callback` | The cleanup program to use to cleanup the data (NULL if none) |
| `pool` | `@apr_pool_t` | The current pool |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_userdata_set ( const void * data , const char * key , apr_status_t ( * cleanup ) ( void * ) , apr_pool_t * pool ) __attribute__ ( ( nonnull ( 2 , 4 ) ) )
```

Set the data associated with the current pool

**Native result:** `apr_status_t`.

warning: The data to be attached to the pool should have a life span
at least as long as the pool it is being attached to.

Users of APR must take EXTREME care when choosing a key to
use for their data.  It is possible to accidentally overwrite
data by choosing a key that another part of the program is using.
Therefore it is advised that steps are taken to ensure that unique
keys are used for all of the userdata objects in a particular pool
(the same key in two different pools or a pool and one of its
subpools is okay) at all times.  Careful namespace prefixing of
key names is a typical way to help ensure this uniqueness.

**Call shape [`apr_pool_userdata_set`](../os.lm2#L3463):**

```lm2
os\memory\apr\pool_userdata_set(input_data input_key input_cleanup input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L544) · [apr_pools.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L563)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e2d1f7c8137ac563"></a>
## `apr_pool_userdata_setn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_void_ptr` | The user data associated with the pool. |
| `key` | `const_char_ptr` | The key to use for association |
| `cleanup` | `apr_pool_userdata_setn_cleanup_callback` | The cleanup program to use to cleanup the data (NULL if none) |
| `pool` | `@apr_pool_t` | The current pool |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_pool_userdata_setn ( const void * data , const char * key , apr_status_t ( * cleanup ) ( void * ) , apr_pool_t * pool ) __attribute__ ( ( nonnull ( 2 , 4 ) ) )
```

Set the data associated with the current pool

**Native result:** `apr_status_t`.

note: same as apr_pool_userdata_set(), except that this version doesn't
make a copy of the key (this function is useful, for example, when
the key is a string literal)
warning: This should NOT be used if the key could change addresses by
any means between the apr_pool_userdata_setn() call and a
subsequent apr_pool_userdata_get() on that key, such as if a
static string is used as a userdata key in a DSO and the DSO could
be unloaded and reloaded between the _setn() and the _get().  You
MUST use apr_pool_userdata_set() in such cases.
warning: More generally, the key and the data to be attached to the
pool should have a life span at least as long as the pool itself.

**Call shape [`apr_pool_userdata_setn`](../os.lm2#L3480):**

```lm2
os\memory\apr\pool_userdata_setn(input_data input_key input_cleanup input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_pools.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L569) · [apr_pools.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L588)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8082b29d759e385d"></a>
## `apr_proc_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `new_proc` | `@apr_proc_t` | The resulting process handle. |
| `progname` | `const_char_ptr` | The program to run |
| `args` | `const_char_ptr_const_ptr` | the arguments to pass to the new program.  The first one should be the program name. |
| `env` | `const_char_ptr_const_ptr` | The new environment table for the new process.  This should be a list of NULL-terminated strings. This argument is ignored for APR_PROGRAM_ENV, APR_PROGRAM_PATH, and APR_SHELLCMD_ENV types of commands. |
| `attr` | `@apr_procattr_t` | the procattr we should use to determine how to create the new process |
| `pool` | `@apr_pool_t` | The pool to use. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_create ( apr_proc_t * new_proc , const char * progname , const char * const * args , const char * const * env , apr_procattr_t * attr , apr_pool_t * pool )
```

Create a new process and execute a new program within that process.

**Native result:** `apr_status_t`.

note: This function returns without waiting for the new process to terminate;
use apr_proc_wait for that.

**Call shape [`apr_proc_create`](../os.lm2#L8845):**

```lm2
os\thread\apr\proc_create(input_new_proc input_progname input_args input_env input_attr input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L607) · [apr_thread_proc.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L623)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6393b7e1c6aa72b4"></a>
## `apr_proc_detach`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `daemonize` | `int` | set to non-zero if the process should daemonize and become a background process, else it will stay in the foreground. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_detach ( int daemonize )
```

Detach the process from the controlling terminal.

**Native result:** `apr_status_t`.

**Call shape [`apr_proc_detach`](../os.lm2#L8641):**

```lm2
os\thread\apr\proc_detach(input_daemonize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L695) · [apr_thread_proc.h:701](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L701)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_abfc3e230f98aaba"></a>
## `apr_proc_fork`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `proc` | `@apr_proc_t` | The resulting process handle. |
| `cont` | `@apr_pool_t` | The pool to use. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_fork ( apr_proc_t * proc , apr_pool_t * cont )
```

This is currently the only non-portable call in APR. This executes a standard unix fork. returns APR_INCHILD for the child, and APR_INPARENT for the parent or an error.

**Native result:** `apr_status_t`.

**Call shape [`apr_proc_fork`](../os.lm2#L8888):**

```lm2
os\thread\apr\proc_fork(input_proc input_cont)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L596) · [apr_thread_proc.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L604)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2bdce5611f79d8a4"></a>
## `apr_proc_kill`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `proc` | `@apr_proc_t` | The process to terminate. |
| `sig` | `int` | How to kill the process. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_kill ( apr_proc_t * proc , int sig )
```

Terminate a process.

**Native result:** `apr_status_t`.

**Call shape [`apr_proc_kill`](../os.lm2#L8858):**

```lm2
os\thread\apr\proc_kill(input_proc input_sig)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L780) · [apr_thread_proc.h:785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L785)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a228df205062c310"></a>
## `apr_proc_mutex_child_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@@apr_proc_mutex_t` | The newly re-opened mutex structure. |
| `fname` | `const_char_ptr` | A file name to use if the mutex mechanism requires one.  This argument should always be provided.  The mutex code itself will determine if it should be used.  This filename should be the same one that was passed to apr_proc_mutex_create(). |
| `pool` | `@apr_pool_t` | The pool to operate on. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_mutex_child_init ( apr_proc_mutex_t * * mutex , const char * fname , apr_pool_t * pool )
```

Re-open a mutex in a child process. This function must be called to maintain portability, even if the underlying lock mechanism does not require it.

**Native result:** `apr_status_t`.

**Call shape [`apr_proc_mutex_child_init`](../os.lm2#L9350):**

```lm2
os\thread\apr\proc_mutex_child_init(input_mutex input_fname input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_proc_mutex.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L87) · [apr_proc_mutex.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L98)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4dac23351169cce9"></a>
## `apr_proc_mutex_cleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@` | the mutex to destroy. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_mutex_cleanup ( void * mutex )
```

Destroy the mutex and free the memory associated with the lock.

**Native result:** `apr_status_t`.

note: This function is generally used to kill a cleanup on an already
created mutex

**Call shape [`apr_proc_mutex_cleanup`](../os.lm2#L9707):**

```lm2
os\thread\apr\proc_mutex_cleanup(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_proc_mutex.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L141) · [apr_proc_mutex.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L147)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c08bfc73b1d4dd26"></a>
## `apr_proc_mutex_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@@apr_proc_mutex_t` | the memory address where the newly created mutex will be stored. |
| `fname` | `const_char_ptr` | A file name to use if the lock mechanism requires one.  This argument should always be provided.  The lock code itself will determine if it should be used. |
| `mech` | `apr_lockmech_e` | The mechanism to use for the interprocess lock, if any; one of  APR_LOCK_FCNTL APR_LOCK_FLOCK APR_LOCK_SYSVSEM APR_LOCK_POSIXSEM APR_LOCK_PROC_PTHREAD APR_LOCK_DEFAULT     pick the default mechanism for the platform |
| `pool` | `@apr_pool_t` | the pool from which to allocate the mutex. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_mutex_create ( apr_proc_mutex_t * * mutex , const char * fname , apr_lockmech_e mech , apr_pool_t * pool )
```

Create and initialize a mutex that can be used to synchronize processes.

**Native result:** `apr_status_t`.

see: apr_lockmech_e
warning: Check APR_HAS_foo_SERIALIZE defines to see if the platform supports
APR_LOCK_foo.  Only APR_LOCK_DEFAULT is portable.

**Call shape [`apr_proc_mutex_create`](../os.lm2#L9332):**

```lm2
os\thread\apr\proc_mutex_create(input_mutex input_fname input_mech input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_proc_mutex.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L61) · [apr_proc_mutex.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L82)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0d736cb8fc874bcc"></a>
## `apr_proc_mutex_defname`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_proc_mutex_defname ( void )
```

Display the name of the default mutex: APR_LOCK_DEFAULT

**Native result:** `const char *`.

**Call shape [`apr_proc_mutex_defname`](../os.lm2#L9679):**

```lm2
os\thread\apr\proc_mutex_defname()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [apr_proc_mutex.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L170) · [apr_proc_mutex.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L173)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5183c36b875fc808"></a>
## `apr_proc_mutex_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@apr_proc_mutex_t` | the mutex to destroy. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_mutex_destroy ( apr_proc_mutex_t * mutex )
```

Destroy the mutex and free the memory associated with the lock.

**Native result:** `apr_status_t`.

**Call shape [`apr_proc_mutex_destroy`](../os.lm2#L9809):**

```lm2
os\thread\apr\proc_mutex_destroy(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_proc_mutex.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L135) · [apr_proc_mutex.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L139)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f3b484c45f5f183c"></a>
## `apr_proc_mutex_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@apr_proc_mutex_t` | the mutex on which to acquire the lock. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_mutex_lock ( apr_proc_mutex_t * mutex )
```

Acquire the lock for the given mutex. If the mutex is already locked, the current thread will be put to sleep until the lock becomes available.

**Native result:** `apr_status_t`.

**Call shape [`apr_proc_mutex_lock`](../os.lm2#L9816):**

```lm2
os\thread\apr\proc_mutex_lock(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_proc_mutex.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L102) · [apr_proc_mutex.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L107)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e0bacd822e283019"></a>
## `apr_proc_mutex_lockfile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@apr_proc_mutex_t` | APR process/global mutex object whose native lock or lock-file association is queried. † |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_proc_mutex_lockfile ( apr_proc_mutex_t * mutex )
```

Return the name of the lockfile for the mutex, or NULL if the mutex doesn't use a lock file

**Native result:** `const char *`.

**Call shape [`apr_proc_mutex_lockfile`](../os.lm2#L9840):**

```lm2
os\thread\apr\proc_mutex_lockfile(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_proc_mutex.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L149) · [apr_proc_mutex.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L154)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c87de296cd827bea"></a>
## `apr_proc_mutex_mech`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@apr_proc_mutex_t` | the mutex to get the mechanism from. |

**LMX result type:** `apr_lockmech_e`.

```c
APR_DECLARE ( apr_lockmech_e ) apr_proc_mutex_mech ( apr_proc_mutex_t * mutex )
```

Get the mechanism of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.

**Native result:** `apr_lockmech_e`.

**Call shape [`apr_proc_mutex_mech`](../os.lm2#L9799):**

```lm2
os\thread\apr\proc_mutex_mech(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_proc_mutex.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L156) · [apr_proc_mutex.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L161)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7def6ba9a5a09d98"></a>
## `apr_proc_mutex_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@apr_proc_mutex_t` | the mutex to get the mechanism's name from. |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_proc_mutex_name ( apr_proc_mutex_t * mutex )
```

Get the mechanism's name of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.

**Native result:** `const char *`.

**Call shape [`apr_proc_mutex_name`](../os.lm2#L9847):**

```lm2
os\thread\apr\proc_mutex_name(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_proc_mutex.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L163) · [apr_proc_mutex.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L168)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5fc86599d92fc5ca"></a>
## `apr_proc_mutex_timedlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@apr_proc_mutex_t` | the mutex on which to attempt the lock acquiring. |
| `timeout` | `apr_interval_time_t` | the relative timeout (microseconds). |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_mutex_timedlock ( apr_proc_mutex_t * mutex , apr_interval_time_t timeout )
```

Attempt to acquire the lock for the given mutex until timeout expires. If the acquisition time outs, the call returns with APR_TIMEUP.

**Native result:** `apr_status_t`.

note: A negative or nul timeout means immediate attempt, returning
APR_TIMEUP without blocking if it the lock is already acquired.

**Call shape [`apr_proc_mutex_timedlock`](../os.lm2#L8798):**

```lm2
os\thread\apr\proc_mutex_timedlock(input_mutex input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_proc_mutex.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L118) · [apr_proc_mutex.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L126)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a1299c8ead96ee28"></a>
## `apr_proc_mutex_trylock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@apr_proc_mutex_t` | the mutex on which to attempt the lock acquiring. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_mutex_trylock ( apr_proc_mutex_t * mutex )
```

Attempt to acquire the lock for the given mutex. If the mutex has already been acquired, the call returns immediately with APR_EBUSY. Note: it is important that the APR_STATUS_IS_EBUSY(s) macro be used to determine if the return value was APR_EBUSY, for portability reasons.

**Native result:** `apr_status_t`.

**Call shape [`apr_proc_mutex_trylock`](../os.lm2#L9824):**

```lm2
os\thread\apr\proc_mutex_trylock(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_proc_mutex.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L109) · [apr_proc_mutex.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L116)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_96be46d91cb2f282"></a>
## `apr_proc_mutex_unlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@apr_proc_mutex_t` | the mutex from which to release the lock. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_mutex_unlock ( apr_proc_mutex_t * mutex )
```

Release the lock for the given mutex.

**Native result:** `apr_status_t`.

**Call shape [`apr_proc_mutex_unlock`](../os.lm2#L9830):**

```lm2
os\thread\apr\proc_mutex_unlock(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_proc_mutex.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L129) · [apr_proc_mutex.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L133)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a0f99c20c20ebb3f"></a>
## `apr_proc_other_child_alert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `proc` | `@apr_proc_t` | The process to check |
| `reason` | `int` | The reason code to pass to the maintenance function |
| `status` | `int` | The status to pass to the maintenance function |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_other_child_alert ( apr_proc_t * proc , int reason , int status )
```

Notify the maintenance callback of a registered other child process that application has detected an event, such as death. An example of code using this behavior;

rv = apr_proc_wait_all_procs(&proc, &exitcode, &status, APR_WAIT, p);
if (APR_STATUS_IS_CHILD_DONE(rv)) {
\#if APR_HAS_OTHER_CHILD
if (apr_proc_other_child_alert(&proc, APR_OC_REASON_DEATH, status)
== APR_SUCCESS) {
;  (already handled)
}
else
\#endif
[... handling non-otherchild processes death ...]

**Native result:** `apr_status_t`.

**Call shape [`apr_proc_other_child_alert`](../os.lm2#L8874):**

```lm2
os\thread\apr\proc_other_child_alert(input_proc input_reason input_status)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:738](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L738) · [apr_thread_proc.h:758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L758)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b8a86d42524ca2eb"></a>
## `apr_proc_other_child_refresh`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ocr` | `@apr_other_child_rec_t` | The registered other child |
| `reason` | `int` | The reason code (e.g. APR_OC_REASON_RESTART) if still running |

```c
APR_DECLARE ( void ) apr_proc_other_child_refresh ( apr_other_child_rec_t * ocr , int reason )
```

Test one specific other child processes and invoke the maintenance callback with the appropriate reason code, if still running, or the appropriate reason code if the process is no longer healthy.

**Native result:** `void`.

**Call shape [`apr_proc_other_child_refresh`](../os.lm2#L8767):**

```lm2
os\thread\apr\proc_other_child_refresh(input_ocr input_reason)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L762) · [apr_thread_proc.h:769](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L769)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2bdb404b47081028"></a>
## `apr_proc_other_child_refresh_all`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reason` | `int` | The reason code (e.g. APR_OC_REASON_RESTART) to running processes |

```c
APR_DECLARE ( void ) apr_proc_other_child_refresh_all ( int reason )
```

Test all registered other child processes and invoke the maintenance callback with the appropriate reason code, if still running, or the appropriate reason code if the process is no longer healthy.

**Native result:** `void`.

**Call shape [`apr_proc_other_child_refresh_all`](../os.lm2#L8651):**

```lm2
os\thread\apr\proc_other_child_refresh_all(input_reason)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L772) · [apr_thread_proc.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L778)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9e25d0cf0feb594e"></a>
## `apr_proc_other_child_register`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `proc` | `@apr_proc_t` | The child process to register. |
| `maintenance` | `apr_proc_other_child_register_maintenance_callback` | maintenance is a function that is invoked with a reason and the data pointer passed here. |
| `data` | `@` | Opaque context data passed to the maintenance function. |
| `write_fd` | `@apr_file_t` | An fd that is probed for writing.  If it is ever unwritable then the maintenance is invoked with reason OC_REASON_UNWRITABLE. |
| `p` | `@apr_pool_t` | The pool to use for allocating memory. |

```c
APR_DECLARE ( void ) apr_proc_other_child_register ( apr_proc_t * proc , void ( * maintenance ) ( int reason , void * , int status ) , void * data , apr_file_t * write_fd , apr_pool_t * p )
```

Register an other_child -- a child associated to its registered maintence callback. This callback is invoked when the process dies, is disconnected or disappears. write_fd duplicates the proc->out stream, it's really redundant and should be replaced in the APR 1.0 API with a bitflag of which proc->in/out/err handles should be health checked. no platform currently tests the pipes health.

**Native result:** `void`.

**Call shape [`apr_proc_other_child_register`](../os.lm2#L8821):**

```lm2
os\thread\apr\proc_other_child_register(input_proc input_maintenance input_data input_write_fd input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:703](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L703) · [apr_thread_proc.h:720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L720)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6e5a622c84fbf213"></a>
## `apr_proc_other_child_unregister`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | The data to pass to the maintenance function.  This is used to find the process to unregister. |

```c
APR_DECLARE ( void ) apr_proc_other_child_unregister ( void * data )
```

Stop watching the specified other child.

**Native result:** `void`.

warning: Since this can be called by a maintenance function while we're
scanning the other_children list, all scanners should protect
themself by loading ocr->next before calling any maintenance
function.

**Call shape [`apr_proc_other_child_unregister`](../os.lm2#L9697):**

```lm2
os\thread\apr\proc_other_child_unregister(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L727) · [apr_thread_proc.h:736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L736)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d68365ba7ac6d9cc"></a>
## `apr_proc_wait`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `proc` | `@apr_proc_t` | The process handle that corresponds to the desired child process |
| `exitcode` | `@int` | The returned exit status of the child, if a child process dies, or the signal that caused the child to die. On platforms that don't support obtaining this information, the status parameter will be returned as APR_ENOTIMPL. |
| `exitwhy` | `@apr_exit_why_e` | Why the child died, the bitwise or of:  APR_PROC_EXIT         -- process terminated normally APR_PROC_SIGNAL       -- process was killed by a signal APR_PROC_SIGNAL_CORE  -- process was killed by a signal, and generated a core dump. |
| `waithow` | `apr_wait_how_e` | How should we wait.  One of:  APR_WAIT   -- block until the child process dies. APR_NOWAIT -- return immediately regardless of if the child is dead or not. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_wait ( apr_proc_t * proc , int * exitcode , apr_exit_why_e * exitwhy , apr_wait_how_e waithow )
```

Wait for a child process to die The child's status is in the return code to this process. It is one of:

APR_CHILD_DONE     -- child is no longer running.
APR_CHILD_NOTDONE  -- child is still running.

**Native result:** `apr_status_t`.

**Call shape [`apr_proc_wait`](../os.lm2#L8910):**

```lm2
os\thread\apr\proc_wait(input_proc input_exitcode input_exitwhy input_waithow)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L630) · [apr_thread_proc.h:656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L656)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_98595f99f92a2c81"></a>
## `apr_proc_wait_all_procs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `proc` | `@apr_proc_t` | Pointer to NULL on entry, will be filled out with child's information |
| `exitcode` | `@int` | The returned exit status of the child, if a child process dies, or the signal that caused the child to die. On platforms that don't support obtaining this information, the status parameter will be returned as APR_ENOTIMPL. |
| `exitwhy` | `@apr_exit_why_e` | Why the child died, the bitwise or of:  APR_PROC_EXIT         -- process terminated normally APR_PROC_SIGNAL       -- process was killed by a signal APR_PROC_SIGNAL_CORE  -- process was killed by a signal, and generated a core dump. |
| `waithow` | `apr_wait_how_e` | How should we wait.  One of:  APR_WAIT   -- block until the child process dies. APR_NOWAIT -- return immediately regardless of if the child is dead or not. |
| `p` | `@apr_pool_t` | Pool to allocate child information out of. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_proc_wait_all_procs ( apr_proc_t * proc , int * exitcode , apr_exit_why_e * exitwhy , apr_wait_how_e waithow , apr_pool_t * p )
```

Wait for any current child process to die and return information about that child. Passing proc as a *proc rather than **proc was an odd choice for some platforms... this should be revisited in 1.0

**Native result:** `apr_status_t`.

**Call shape [`apr_proc_wait_all_procs`](../os.lm2#L8935):**

```lm2
os\thread\apr\proc_wait_all_procs(input_proc input_exitcode input_exitwhy input_waithow input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L660) · [apr_thread_proc.h:686](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L686)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c5a55bd9366b6a6a"></a>
## `apr_procattr_addrspace_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attr` | `@apr_procattr_t` | The procattr we care about. |
| `addrspace` | `apr_int32_t` | Should the child start in its own address space?  Default is no on NetWare and yes on other platforms. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_addrspace_set ( apr_procattr_t * attr , apr_int32_t addrspace )
```

Determine if the child should start in its own address space or using the current one from its parent

**Native result:** `apr_status_t`.

**Call shape [`apr_procattr_addrspace_set`](../os.lm2#L8964):**

```lm2
os\thread\apr\procattr_addrspace_set(input_attr input_addrspace)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L552) · [apr_thread_proc.h:559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L559)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_74302cb3fcc9cad2"></a>
## `apr_procattr_child_err_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attr` | `@struct_apr_procattr_t` | The procattr we care about. |
| `child_err` | `@apr_file_t` | apr_file_t value to use as child_err. Must be a valid file. |
| `parent_err` | `@apr_file_t` | apr_file_t value to use as parent_err. Must be a valid file. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_child_err_set ( struct apr_procattr_t * attr , apr_file_t * child_err , apr_file_t * parent_err )
```

Set the child_err and parent_err values to existing apr_file_t values. This is NOT a required initializer function. This is useful if you have already opened a pipe (or multiple files) that you wish to use, perhaps persistently across multiple process invocations - such as a log file. Note that calling this function with two NULL files on some platforms creates an APR_FULL_BLOCK pipe, but this behavior is neither portable nor is it supported. @see apr_procattr_io_set instead for simple pipes.

**Native result:** `apr_status_t`.

**Call shape [`apr_procattr_child_err_set`](../os.lm2#L9484):**

```lm2
os\thread\apr\procattr_child_err_set(input_attr input_child_err input_parent_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L456) · [apr_thread_proc.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L469)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_49dc93b444814606"></a>
## `apr_procattr_child_errfn_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attr` | `@apr_procattr_t` | The procattr describing the child process to be created. |
| `errfn` | `@apr_child_errfn_t` | The function to call in the child process. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_child_errfn_set ( apr_procattr_t * attr , apr_child_errfn_t * errfn )
```

Specify an error function to be called in the child process if APR encounters an error in the child prior to running the specified program. At the present time, it will only be called from apr_proc_create() on platforms where fork() is used. It will never be called on other platforms, on those platforms apr_proc_create() will return the error in the parent process rather than invoke the callback in the now-forked child process.

**Native result:** `apr_status_t`.

**Call shape [`apr_procattr_child_errfn_set`](../os.lm2#L9082):**

```lm2
os\thread\apr\procattr_child_errfn_set(input_attr input_errfn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L523) · [apr_thread_proc.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L534)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_aaa739b070aad5d0"></a>
## `apr_procattr_child_in_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attr` | `@struct_apr_procattr_t` | The procattr we care about. |
| `child_in` | `@apr_file_t` | apr_file_t value to use as child_in. Must be a valid file. |
| `parent_in` | `@apr_file_t` | apr_file_t value to use as parent_in. Must be a valid file. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_child_in_set ( struct apr_procattr_t * attr , apr_file_t * child_in , apr_file_t * parent_in )
```

Set the child_in and/or parent_in values to existing apr_file_t values. This is NOT a required initializer function. This is useful if you have already opened a pipe (or multiple files) that you wish to use, perhaps persistently across multiple process invocations - such as a log file. You can save some extra function calls by not creating your own pipe since this creates one in the process space for you. Note that calling this function with two NULL files on some platforms creates an APR_FULL_BLOCK pipe, but this behavior is neither portable nor is it supported. @see apr_procattr_io_set instead for simple pipes.

**Native result:** `apr_status_t`.

**Call shape [`apr_procattr_child_in_set`](../os.lm2#L9501):**

```lm2
os\thread\apr\procattr_child_in_set(input_attr input_child_in input_parent_in)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L420) · [apr_thread_proc.h:435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L435)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0a5385c48d26640d"></a>
## `apr_procattr_child_out_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attr` | `@struct_apr_procattr_t` | The procattr we care about. |
| `child_out` | `@apr_file_t` | apr_file_t value to use as child_out. Must be a valid file. |
| `parent_out` | `@apr_file_t` | apr_file_t value to use as parent_out. Must be a valid file. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_child_out_set ( struct apr_procattr_t * attr , apr_file_t * child_out , apr_file_t * parent_out )
```

Set the child_out and parent_out values to existing apr_file_t values. This is NOT a required initializer function. This is useful if you have already opened a pipe (or multiple files) that you wish to use, perhaps persistently across multiple process invocations - such as a log file. Note that calling this function with two NULL files on some platforms creates an APR_FULL_BLOCK pipe, but this behavior is neither portable nor is it supported. @see apr_procattr_io_set instead for simple pipes.

**Native result:** `apr_status_t`.

**Call shape [`apr_procattr_child_out_set`](../os.lm2#L9518):**

```lm2
os\thread\apr\procattr_child_out_set(input_attr input_child_out input_parent_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L439) · [apr_thread_proc.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L452)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_269e91fef18b4dbb"></a>
## `apr_procattr_cmdtype_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attr` | `@apr_procattr_t` | The procattr we care about. |
| `cmd` | `apr_cmdtype_e` | The type of command.  One of:  APR_SHELLCMD     --  Anything that the shell can handle APR_PROGRAM      --  Executable program   (default) APR_PROGRAM_ENV  --  Executable program, copy environment APR_PROGRAM_PATH --  Executable program on PATH, copy env |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_cmdtype_set ( apr_procattr_t * attr , apr_cmdtype_e cmd )
```

Set what type of command the child process will call.

**Native result:** `apr_status_t`.

**Call shape [`apr_procattr_cmdtype_set`](../os.lm2#L8950):**

```lm2
os\thread\apr\procattr_cmdtype_set(input_attr input_cmd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L483) · [apr_thread_proc.h:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L494)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_73c23d7931ea7f08"></a>
## `apr_procattr_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `new_attr` | `@@apr_procattr_t` | The newly created procattr. |
| `cont` | `@apr_pool_t` | The pool to use |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_create ( apr_procattr_t * * new_attr , apr_pool_t * cont )
```

Create and initialize a new procattr variable

**Native result:** `apr_status_t`.

**Call shape [`apr_procattr_create`](../os.lm2#L9363):**

```lm2
os\thread\apr\procattr_create(input_new_attr input_cont)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L394) · [apr_thread_proc.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L399)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_04d669c849cce5ce"></a>
## `apr_procattr_detach_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attr` | `@apr_procattr_t` | The procattr we care about. |
| `detach` | `apr_int32_t` | Should the child start in detached state?  Default is no. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_detach_set ( apr_procattr_t * attr , apr_int32_t detach )
```

Determine if the child should start in detached state.

**Native result:** `apr_status_t`.

**Call shape [`apr_procattr_detach_set`](../os.lm2#L8992):**

```lm2
os\thread\apr\procattr_detach_set(input_attr input_detach)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L497) · [apr_thread_proc.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L502)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a599a995339db2c0"></a>
## `apr_procattr_dir_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attr` | `@apr_procattr_t` | The procattr we care about. |
| `dir` | `const_char_ptr` | Which dir to start in.  By default, this is the same dir as the parent currently resides in, when the createprocess call is made. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_dir_set ( apr_procattr_t * attr , const char * dir )
```

Set which directory the child process should start executing in.

**Native result:** `apr_status_t`.

**Call shape [`apr_procattr_dir_set`](../os.lm2#L9038):**

```lm2
os\thread\apr\procattr_dir_set(input_attr input_dir)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L473) · [apr_thread_proc.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L480)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5f97ecd763560aac"></a>
## `apr_procattr_error_check_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attr` | `@apr_procattr_t` | The procattr describing the child process to be created. |
| `chk` | `apr_int32_t` | Flag to indicate whether or not extra work should be done to try to report failures to the caller. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_error_check_set ( apr_procattr_t * attr , apr_int32_t chk )
```

Specify that apr_proc_create() should do whatever it can to report failures to the caller of apr_proc_create(), rather than find out in the child. This flag only affects apr_proc_create() on platforms where fork() is used. This leads to extra overhead in the calling process, but that may help the application handle such errors more gracefully.

**Native result:** `apr_status_t`.

**Call shape [`apr_procattr_error_check_set`](../os.lm2#L8980):**

```lm2
os\thread\apr\procattr_error_check_set(input_attr input_chk)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L537) · [apr_thread_proc.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L549)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_929599908ab0d436"></a>
## `apr_procattr_group_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attr` | `@apr_procattr_t` | The procattr we care about. |
| `groupname` | `const_char_ptr` | The group name  used |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_group_set ( apr_procattr_t * attr , const char * groupname )
```

Set the group used for running process

**Native result:** `apr_status_t`.

**Call shape [`apr_procattr_group_set`](../os.lm2#L9050):**

```lm2
os\thread\apr\procattr_group_set(input_attr input_groupname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L574) · [apr_thread_proc.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L579)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2aca5ad89811b014"></a>
## `apr_procattr_io_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attr` | `@apr_procattr_t` | The procattr we care about. |
| `in` | `apr_int32_t` | Should stdin be a pipe back to the parent? |
| `out` | `apr_int32_t` | Should stdout be a pipe back to the parent? |
| `err` | `apr_int32_t` | Should stderr be a pipe back to the parent? |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_io_set ( apr_procattr_t * attr , apr_int32_t in , apr_int32_t out , apr_int32_t err )
```

Determine if any of stdin, stdout, or stderr should be linked to pipes when starting a child process.

**Native result:** `apr_status_t`.

note: If APR_NO_PIPE, there will be no special channel, the child
inherits the parent's corresponding stdio stream.  If APR_NO_FILE is
specified, that corresponding stream is closed in the child (and will
be INVALID_HANDLE_VALUE when inspected on Win32). This can have ugly
side effects, as the next file opened in the child on Unix will fall
into the stdio stream fd slot!

**Call shape [`apr_procattr_io_set`](../os.lm2#L9009):**

```lm2
os\thread\apr\procattr_io_set(input_attr input_in input_out input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L402) · [apr_thread_proc.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L416)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7dfe5d7c867548fd"></a>
## `apr_procattr_limit_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attr` | `@apr_procattr_t` | The procattr we care about. |
| `what` | `apr_int32_t` | Which limit to set, one of:  APR_LIMIT_CPU APR_LIMIT_MEM APR_LIMIT_NPROC APR_LIMIT_NOFILE |
| `limit` | `@struct_rlimit` | Value to set the limit to. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_limit_set ( apr_procattr_t * attr , apr_int32_t what , struct rlimit * limit )
```

Set the Resource Utilization limits when starting a new process.

**Native result:** `apr_status_t`.

**Call shape [`apr_procattr_limit_set`](../os.lm2#L9024):**

```lm2
os\thread\apr\procattr_limit_set(input_attr input_what input_limit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L506) · [apr_thread_proc.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L518)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fdfc8af80a29aed3"></a>
## `apr_procattr_perms_set_register`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attr` | `@apr_procattr_t` | The procattr we care about. |
| `perms_set_fn` | `@apr_perms_setfn_t` | Permission set callback |
| `data` | `@` | Data to pass to permission callback function |
| `perms` | `apr_fileperms_t` | Permissions to set |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_perms_set_register ( apr_procattr_t * attr , apr_perms_setfn_t * perms_set_fn , void * data , apr_fileperms_t perms )
```

Register permission set function

**Native result:** `apr_status_t`.

**Call shape [`apr_procattr_perms_set_register`](../os.lm2#L9099):**

```lm2
os\thread\apr\procattr_perms_set_register(input_attr input_perms_set_fn input_data input_perms)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L583) · [apr_thread_proc.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L590)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6b2dc9fc33ec48df"></a>
## `apr_procattr_user_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attr` | `@apr_procattr_t` | The procattr we care about. |
| `username` | `const_char_ptr` | The username used |
| `password` | `const_char_ptr` | User password if needed. Password is needed on WIN32 or any other platform having APR_PROCATTR_USER_SET_REQUIRES_PASSWORD set. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_procattr_user_set ( apr_procattr_t * attr , const char * username , const char * password )
```

Set the username used for running process

**Native result:** `apr_status_t`.

**Call shape [`apr_procattr_user_set`](../os.lm2#L9066):**

```lm2
os\thread\apr\procattr_user_set(input_attr input_username input_password)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L562) · [apr_thread_proc.h:570](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L570)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b95e6bb5770b2c3d"></a>
## `apr_psprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `fmt` | `const_char_ptr` | The format of the string |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@char`.

```c
APR_DECLARE_NONSTD ( char * ) apr_psprintf ( apr_pool_t * p , const char * fmt , ... ) __attribute__ ( ( format ( printf , 2 , 3 ) ) )
```

printf-style style printing routine. The data is output to a string allocated from a pool ... The arguments to use while printing the data

**Result:** The new string

**Call form `apr_psprintf`:** variadic arguments require a finite typed specialization

Source: [apr_strings.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L174) · [apr_strings.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L182)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_57214cabfddf0ade"></a>
## `apr_pstrcat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@char`.

```c
APR_DECLARE_NONSTD ( char * ) apr_pstrcat ( apr_pool_t * p , ... ) __attribute__ ( ( sentinel ) )
```

Concatenate multiple strings, allocating memory out a pool ... The strings to concatenate. The final string must be NULL

**Result:** The new string

**Call form `apr_pstrcat`:** variadic arguments require a finite typed specialization

Source: [apr_strings.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L141) · [apr_strings.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L147)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5d4ac8c23534e143"></a>
## `apr_pstrcatv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool from which to allocate |
| `vec` | `@const_struct_iovec` | The strings to concatenate |
| `nvec` | `apr_size_t` | The number of strings to concatenate |
| `nbytes` | `@apr_size_t` | (output) strlen of new string (pass in NULL to omit) |

**LMX result type:** `@char`.

```c
APR_DECLARE ( char * ) apr_pstrcatv ( apr_pool_t * p , const struct iovec * vec , apr_size_t nvec , apr_size_t * nbytes )
```

Concatenate multiple strings specified in a writev-style vector

**Result:** The new string

**Call shape [`apr_pstrcatv`](../text.lm2#L896):**

```lm2
text\apr\pstrcatv(input_p input_vec input_nvec input_nbytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_strings.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L153) · [apr_strings.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L161)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_10bbc57a0873c1a0"></a>
## `apr_pstrdup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `s` | `const_char_ptr` | The string to duplicate |

**LMX result type:** `@char`.

```c
APR_DECLARE ( char * ) apr_pstrdup ( apr_pool_t * p , const char * s )
```

duplicate a string into memory allocated out of a pool

**Result:** The new string or NULL if s == NULL

**Call shape [`apr_pstrdup`](../text.lm2#L658):**

```lm2
text\apr\pstrdup(input_p input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_strings.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L89) · [apr_strings.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L95)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_70c18b1ef91f5938"></a>
## `apr_pstrmemdup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `s` | `const_char_ptr` | The block of characters to duplicate |
| `n` | `apr_size_t` | The number of characters to duplicate |

**LMX result type:** `@char`.

```c
APR_DECLARE ( char * ) apr_pstrmemdup ( apr_pool_t * p , const char * s , apr_size_t n ) __attribute__ ( ( alloc_size ( 3 ) ) )
```

Create a null-terminated string by making a copy of a sequence of characters and appending a null byte This is a faster alternative to apr_pstrndup(), for use when you know that the string being duplicated really has 'n' or more characters. If the string might contain fewer characters, use apr_pstrndup().

**Result:** The new string or NULL if s == NULL

**Call shape [`apr_pstrmemdup`](../text.lm2#L676):**

```lm2
text\apr\pstrmemdup(input_p input_s input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_strings.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L97) · [apr_strings.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L109)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3fc2951dc009fa86"></a>
## `apr_pstrndup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `s` | `const_char_ptr` | The string to duplicate |
| `n` | `apr_size_t` | The maximum number of characters to duplicate |

**LMX result type:** `@char`.

```c
APR_DECLARE ( char * ) apr_pstrndup ( apr_pool_t * p , const char * s , apr_size_t n )
```

Duplicate at most n characters of a string into memory allocated out of a pool; the new string will be NUL-terminated The amount of memory allocated from the pool is the length of the returned string including the NUL terminator

**Result:** The new string or NULL if s == NULL

**Call shape [`apr_pstrndup`](../text.lm2#L687):**

```lm2
text\apr\pstrndup(input_p input_s input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_strings.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L115) · [apr_strings.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L125)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_dfd8f651bff7f9bf"></a>
## `apr_punescape_entity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from |
| `str` | `const_char_ptr` | The original string |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_punescape_entity ( apr_pool_t * p , const char * str ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Decodes html entities or numeric character references in a string. If the string to be unescaped is syntactically incorrect, then the following fixups will be made: unknown entities will be left undecoded; references to unused numeric characters will be deleted. In particular, � will not be decoded, but will be deleted.

**Result:** A string allocated from the pool on success, the original string
if no characters are encoded or the string is NULL.

**Call shape [`apr_punescape_entity`](../text.lm2#L645):**

```lm2
text\apr\punescape_entity(input_p input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_escape.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L288) · [apr_escape.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L300)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4b6935b0cc14a460"></a>
## `apr_punescape_hex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from |
| `str` | `const_char_ptr` | The original string |
| `colon` | `int` | If not zero, ignore colon characters between hex digits. |
| `len` | `@apr_size_t` | If present, returns the length of the final buffer |

**LMX result type:** `const_void_ptr`.

```c
APR_DECLARE ( const void * ) apr_punescape_hex ( apr_pool_t * p , const char * str , int colon , apr_size_t * len )
```

Convert hex encoding to binary data, and return the results from a pool. If the colon character appears between pairs of hex digits, it will be ignored.

**Result:** A buffer allocated from the pool on success, or NULL if src was
NULL, or a bad character was present.

**Call shape [`apr_punescape_hex`](../text.lm2#L781):**

```lm2
text\apr\punescape_hex(input_p input_str input_colon input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_escape.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L383) · [apr_escape.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L394)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8911c3512dc69be3"></a>
## `apr_punescape_url`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to allocate from |
| `url` | `const_char_ptr` | String to be unescaped in place |
| `forbid` | `const_char_ptr` | Optional list of forbidden characters, in addition to 0x00 |
| `reserved` | `const_char_ptr` | Optional list of reserved characters that will be left unescaped |
| `plus` | `int` | If non zero, '+' is converted to ' ' as per application/x-www-form-urlencoded encoding |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_punescape_url ( apr_pool_t * p , const char * url , const char * forbid , const char * reserved , int plus ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Unescapes a URL, leaving reserved characters intact, returning the result from a pool.

**Result:** A string allocated from the pool on success, the original string
if no characters are decoded, or NULL if a bad escape sequence is found
or if a character on the forbid list is found, or if the original string
was NULL.

**Call shape [`apr_punescape_url`](../text.lm2#L709):**

```lm2
text\apr\punescape_url(input_p input_url input_forbid input_reserved input_plus)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_escape.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L124) · [apr_escape.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L140)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b2950deafd0f3167"></a>
## `apr_pvsprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `fmt` | `const_char_ptr` | The format of the string |
| `ap` | `va_list` | The arguments to use while printing the data |

**LMX result type:** `@char`.

```c
APR_DECLARE ( char * ) apr_pvsprintf ( apr_pool_t * p , const char * fmt , va_list ap )
```

printf-style style printing routine. The data is output to a string allocated from a pool

**Result:** The new string

**Call shape [`apr_pvsprintf`](../text.lm2#L797):**

```lm2
text\apr\pvsprintf(input_p input_fmt input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_strings.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L164) · [apr_strings.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L172)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4a8a1d1159d364bb"></a>
## `apr_random_add_entropy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@apr_random_t` | The PRNG state |
| `entropy_` | `const_void_ptr` | Entropy buffer |
| `bytes` | `apr_size_t` | Length of entropy_ in bytes |

```c
APR_DECLARE ( void ) apr_random_add_entropy ( apr_random_t * g , const void * entropy_ , apr_size_t bytes )
```

Mix the randomness pools.

**Native result:** `void`.

**Call shape [`apr_random_add_entropy`](../random.lm2#L85):**

```lm2
random\apr\random_add_entropy(input_g input_entropy_ input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_random.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L83) · [apr_random.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L89)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2a4868e783cf5acd"></a>
## `apr_random_after_fork`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `proc` | `@apr_proc_t` | The resulting process handle from apr_proc_fork() |

```c
APR_DECLARE ( void ) apr_random_after_fork ( apr_proc_t * proc )
```

Mix the randomness pools after forking. Call this in the child after forking to mix the randomness pools. Note that its generally a bad idea to fork a process with a real PRNG in it - better to have the PRNG externally and get the randomness from there. However, if you really must do it, then you should supply all your entropy to all the PRNGs - don't worry, they won't produce the same output. Note that apr_proc_fork() calls this for you, so only weird applications need ever call it themselves.

**Native result:** `void`.

**Call shape [`apr_random_after_fork`](../random.lm2#L160):**

```lm2
random\apr\random_after_fork(input_proc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_random.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L132) · [apr_random.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L145)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8359bf13a12286fe"></a>
## `apr_random_barrier`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@apr_random_t` | The RNG state |

```c
APR_DECLARE ( void ) apr_random_barrier ( apr_random_t * g )
```

Ensures that E bits of conditional entropy are mixed into the PRNG before any further randomness is extracted.

**Native result:** `void`.

**Call shape [`apr_random_barrier`](../random.lm2#L170):**

```lm2
random\apr\random_barrier(input_g)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_random.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L111) · [apr_random.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L116)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9d1d43dd36251ef3"></a>
## `apr_random_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@apr_random_t` | The PRNG state |
| `p` | `@apr_pool_t` | The pool to allocate from |
| `pool_hash` | `@apr_crypto_hash_t` | Pool hash functions |
| `key_hash` | `@apr_crypto_hash_t` | Key hash functions |
| `prng_hash` | `@apr_crypto_hash_t` | PRNG hash functions |

```c
APR_DECLARE ( void ) apr_random_init ( apr_random_t * g , apr_pool_t * p , apr_crypto_hash_t * pool_hash , apr_crypto_hash_t * key_hash , apr_crypto_hash_t * prng_hash )
```

Initialize a PRNG state

**Native result:** `void`.

**Call shape [`apr_random_init`](../random.lm2#L126):**

```lm2
random\apr\random_init(input_g input_p input_pool_hash input_key_hash input_prng_hash)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_random.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L65) · [apr_random.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L73)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_943dbc67fa2274c0"></a>
## `apr_random_insecure_bytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@apr_random_t` | The RNG state |
| `random` | `@` | Buffer to fill with random bytes |
| `bytes` | `apr_size_t` | Length of buffer in bytes |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_random_insecure_bytes ( apr_random_t * g , void * random , apr_size_t bytes )
```

Generate cryptographically insecure random bytes.

**Native result:** `apr_status_t`.

**Call shape [`apr_random_insecure_bytes`](../random.lm2#L100):**

```lm2
random\apr\random_insecure_bytes(input_g input_random input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_random.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L92) · [apr_random.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L98)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7097c4b924104409"></a>
## `apr_random_insecure_ready`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@apr_random_t` | The PRNG state |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_random_insecure_ready ( apr_random_t * r )
```

Return APR_SUCCESS if the PRNG has been seeded with enough data, APR_ENOTENOUGHENTROPY otherwise.

**Native result:** `apr_status_t`.

**Call shape [`apr_random_insecure_ready`](../random.lm2#L180):**

```lm2
random\apr\random_insecure_ready(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_random.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L125) · [apr_random.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L130)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7326c957fecf2a12"></a>
## `apr_random_secure_bytes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `g` | `@apr_random_t` | The RNG state |
| `random` | `@` | Buffer to fill with random bytes |
| `bytes` | `apr_size_t` | Length of buffer in bytes |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_random_secure_bytes ( apr_random_t * g , void * random , apr_size_t bytes )
```

Generate cryptographically secure random bytes.

**Native result:** `apr_status_t`.

**Call shape [`apr_random_secure_bytes`](../random.lm2#L108):**

```lm2
random\apr\random_secure_bytes(input_g input_random input_bytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_random.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L102) · [apr_random.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L108)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_17be0c1ef0ac75b6"></a>
## `apr_random_secure_ready`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `r` | `@apr_random_t` | The RNG state |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_random_secure_ready ( apr_random_t * r )
```

Return APR_SUCCESS if the cryptographic PRNG has been seeded with enough data, APR_ENOTENOUGHENTROPY otherwise.

**Native result:** `apr_status_t`.

**Call shape [`apr_random_secure_ready`](../random.lm2#L186):**

```lm2
random\apr\random_secure_ready(input_r)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_random.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L118) · [apr_random.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L123)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f4ea98b6c7ecb778"></a>
## `apr_random_standard_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate from |

**LMX result type:** `@apr_random_t`.

```c
APR_DECLARE ( apr_random_t * ) apr_random_standard_new ( apr_pool_t * p )
```

Allocate and initialize (apr_crypto_sha256_new) a new PRNG state.

**Native result:** `apr_random_t *`.

**Call shape [`apr_random_standard_new`](../random.lm2#L147):**

```lm2
random\apr\random_standard_new(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_random.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L77) · [apr_random.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_random.h#L81)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3376efedcb637eec"></a>
## `apr_rfc822_date`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date_str` | `@char` | String to write to. |
| `t` | `apr_time_t` | the time to convert |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_rfc822_date ( char * date_str , apr_time_t t )
```

apr_rfc822_date formats dates in the RFC822 format in an efficient manner. It is a fixed length format which requires APR_RFC822_DATA_LEN bytes of storage, including the trailing NUL terminator.

**Native result:** `apr_status_t`.

**Call shape [`apr_rfc822_date`](../os.lm2#L13900):**

```lm2
os\time\apr\rfc822_date(input_date_str input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_time.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L187) · [apr_time.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L195)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b3b9b225b1d9f692"></a>
## `apr_setup_signal_thread`

### Arguments

No arguments.

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_setup_signal_thread ( void )
```

Setup the process for a single thread to be used for all signal handling.

**Native result:** `apr_status_t`.

warning: This must be called before any threads are created

**Call shape [`apr_setup_signal_thread`](../os.lm2#L9670):**

```lm2
os\thread\apr\setup_signal_thread()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [apr_thread_proc.h:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L807) · [apr_thread_proc.h:811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L811)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_748a7819af53c4c0"></a>
## `apr_shm_attach`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@@apr_shm_t` | The shared memory structure to create. |
| `filename` | `const_char_ptr` | The file used to create the original segment. (This MUST match the original filename.) |
| `pool` | `@apr_pool_t` | the pool from which to allocate the shared memory structure for this process. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_shm_attach ( apr_shm_t * * m , const char * filename , apr_pool_t * pool )
```

Attach to a shared memory segment that was created by another process.

**Native result:** `apr_status_t`.

**Call shape [`apr_shm_attach`](../os.lm2#L3979):**

```lm2
os\memory\apr\shm_attach(input_m input_filename input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_shm.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L160) · [apr_shm.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L169)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_08dba13bfc0dc8c0"></a>
## `apr_shm_attach_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@@apr_shm_t` | The shared memory structure to create. |
| `filename` | `const_char_ptr` | The file used to create the original segment. (This MUST match the original filename.) |
| `pool` | `@apr_pool_t` | the pool from which to allocate the shared memory structure for this process. |
| `flags` | `apr_int32_t` | mask of APR_SHM_* (defined above) |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_shm_attach_ex ( apr_shm_t * * m , const char * filename , apr_pool_t * pool , apr_int32_t flags )
```

Attach to a shared memory segment that was created by another process, with platform-specific processing.

**Native result:** `apr_status_t`.

**Call shape [`apr_shm_attach_ex`](../os.lm2#L3997):**

```lm2
os\memory\apr\shm_attach_ex(input_m input_filename input_pool input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_shm.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L173) · [apr_shm.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L183)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_10a659799c0540d3"></a>
## `apr_shm_baseaddr_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@const_apr_shm_t` | The shared memory segment from which to retrieve the base address. |

**LMX result type:** `@`.

```c
APR_DECLARE ( void * ) apr_shm_baseaddr_get ( const apr_shm_t * m )
```

Retrieve the base address of the shared memory segment. NOTE: This address is only usable within the callers address space, since this API does not guarantee that other attaching processes will maintain the same address mapping.

**Result:** address, aligned by APR_ALIGN_DEFAULT.

**Call shape [`apr_shm_baseaddr_get`](../os.lm2#L4202):**

```lm2
os\memory\apr\shm_baseaddr_get(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_shm.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L195) · [apr_shm.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L204)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b0448267e7a093da"></a>
## `apr_shm_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@@apr_shm_t` | The shared memory structure to create. |
| `reqsize` | `apr_size_t` | The desired size of the segment. |
| `filename` | `const_char_ptr` | The file to use for shared memory on platforms that require it. |
| `pool` | `@apr_pool_t` | the pool from which to allocate the shared memory structure. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_shm_create ( apr_shm_t * * m , apr_size_t reqsize , const char * filename , apr_pool_t * pool )
```

Create and make accessible a shared memory segment with default properties. A note about Anonymous vs. Named shared memory segments: Not all plaforms support anonymous shared memory segments, but in some cases it is prefered over other types of shared memory implementations. Passing a NULL 'file' parameter to this function will cause the subsystem to use anonymous shared memory segments. If such a system is not available, APR_ENOTIMPL is returned. A note about allocation sizes: On some platforms it is necessary to store some metainformation about the segment within the actual segment. In order to supply the caller with the requested size it may be necessary for the implementation to request a slightly greater segment length from the subsystem. In all cases, the apr_shm_baseaddr_get() function will return the first usable byte of memory.

**Native result:** `apr_status_t`.

**Call shape [`apr_shm_create`](../os.lm2#L3941):**

```lm2
os\memory\apr\shm_create(input_m input_reqsize input_filename input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_shm.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L46) · [apr_shm.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L70)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0d92c691e5e3bb4d"></a>
## `apr_shm_create_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@@apr_shm_t` | The shared memory structure to create. |
| `reqsize` | `apr_size_t` | The desired size of the segment. |
| `filename` | `const_char_ptr` | The file to use for shared memory on platforms that require it. |
| `pool` | `@apr_pool_t` | the pool from which to allocate the shared memory structure. |
| `flags` | `apr_int32_t` | mask of APR_SHM_* (defined above) |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_shm_create_ex ( apr_shm_t * * m , apr_size_t reqsize , const char * filename , apr_pool_t * pool , apr_int32_t flags )
```

Create and make accessible a shared memory segment with platform- specific processing. A note about Anonymous vs. Named shared memory segments: Not all plaforms support anonymous shared memory segments, but in some cases it is prefered over other types of shared memory implementations. Passing a NULL 'file' parameter to this function will cause the subsystem to use anonymous shared memory segments. If such a system is not available, APR_ENOTIMPL is returned. A note about allocation sizes: On some platforms it is necessary to store some metainformation about the segment within the actual segment. In order to supply the caller with the requested size it may be necessary for the implementation to request a slightly greater segment length from the subsystem. In all cases, the apr_shm_baseaddr_get() function will return the first usable byte of memory.

**Native result:** `apr_status_t`.

**Call shape [`apr_shm_create_ex`](../os.lm2#L3963):**

```lm2
os\memory\apr\shm_create_ex(input_m input_reqsize input_filename input_pool input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_shm.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L90) · [apr_shm.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L115)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_435f3c6374cb57ba"></a>
## `apr_shm_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@apr_shm_t` | The shared memory segment structure to delete. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_shm_delete ( apr_shm_t * m )
```

Delete named resource associated with a shared memory segment, preventing attachments to the resource. This function is only supported on platforms which support name-based shared memory segments, and will return APR_ENOTIMPL on platforms without such support. Removing the file while the shm is in use is not entirely portable, caller may use this to enhance obscurity of the resource, but be prepared for the call to fail, and for concurrent attempts to create a resource of the same name to also fail. The pool cleanup of apr_shm_create (apr_shm_destroy) also removes the named resource.

**Native result:** `apr_status_t`.

**Call shape [`apr_shm_delete`](../os.lm2#L4166):**

```lm2
os\memory\apr\shm_delete(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_shm.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L139) · [apr_shm.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L152)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_57d7292358fa4c0a"></a>
## `apr_shm_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@apr_shm_t` | The shared memory segment structure to destroy. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_shm_destroy ( apr_shm_t * m )
```

Destroy a shared memory segment and associated memory.

**Native result:** `apr_status_t`.

**Call shape [`apr_shm_destroy`](../os.lm2#L4172):**

```lm2
os\memory\apr\shm_destroy(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_shm.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L154) · [apr_shm.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L158)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b0ef60bbcc4775e6"></a>
## `apr_shm_detach`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@apr_shm_t` | The shared memory structure representing the segment to detach from. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_shm_detach ( apr_shm_t * m )
```

Detach from a shared memory segment without destroying it.

**Native result:** `apr_status_t`.

**Call shape [`apr_shm_detach`](../os.lm2#L4178):**

```lm2
os\memory\apr\shm_detach(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_shm.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L188) · [apr_shm.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L193)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_336c214381fd8f9c"></a>
## `apr_shm_remove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `filename` | `const_char_ptr` | The filename associated with shared-memory segment which needs to be removed |
| `pool` | `@apr_pool_t` | The pool used for file operations |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_shm_remove ( const char * filename , apr_pool_t * pool )
```

Remove named resource associated with a shared memory segment, preventing attachments to the resource, but not destroying it. This function is only supported on platforms which support name-based shared memory segments, and will return APR_ENOTIMPL on platforms without such support. Removing the file while the shm is in use is not entirely portable, caller may use this to enhance obscurity of the resource, but be prepared for the call to fail, and for concurrent attempts to create a resource of the same name to also fail. The pool cleanup of apr_shm_create (apr_shm_destroy) also removes the named resource.

**Native result:** `apr_status_t`.

**Call shape [`apr_shm_remove`](../os.lm2#L3446):**

```lm2
os\memory\apr\shm_remove(input_filename input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_shm.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L121) · [apr_shm.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L136)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_09b93b9ae4b68927"></a>
## `apr_shm_size_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@const_apr_shm_t` | The shared memory segment from which to retrieve the segment length. |

**LMX result type:** `apr_size_t`.

```c
APR_DECLARE ( apr_size_t ) apr_shm_size_get ( const apr_shm_t * m )
```

Retrieve the length of a shared memory segment in bytes.

**Native result:** `apr_size_t`.

**Call shape [`apr_shm_size_get`](../os.lm2#L4189):**

```lm2
os\memory\apr\shm_size_get(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_shm.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L206) · [apr_shm.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L211)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4f0e92b8d9167b02"></a>
## `apr_signal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signo` | `int` | The signal (eg... SIGWINCH) |
| `func` | `@apr_sigfunc_t` | the function to get called |

**LMX result type:** `@apr_sigfunc_t`.

```c
APR_DECLARE ( apr_sigfunc_t * ) apr_signal ( int signo , apr_sigfunc_t * func )
```

Set the signal handler function for a given signal

**Native result:** `apr_sigfunc_t *`.

**Call shape [`apr_signal`](../os.lm2#L8693):**

```lm2
os\thread\apr\signal(input_signo input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_signal.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L59) · [apr_signal.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L64)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7c2f7cddeb7efffa"></a>
## `apr_signal_block`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signum` | `int` | The signal number |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_signal_block ( int signum )
```

Block the delivery of a particular signal

**Result:** status

**Call shape [`apr_signal_block`](../os.lm2#L8662):**

```lm2
os\thread\apr\signal_block(input_signum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_signal.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L89) · [apr_signal.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L94)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d40215d10b5e8da7"></a>
## `apr_signal_description_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signum` | `int` | The signal number |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_signal_description_get ( int signum )
```

Get the description for a specific signal number

**Result:** The description of the signal

**Call shape [`apr_signal_description_get`](../os.lm2#L8680):**

```lm2
os\thread\apr\signal_description_get(input_signum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_signal.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L75) · [apr_signal.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L80)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3353b4a9098d206f"></a>
## `apr_signal_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pglobal` | `@apr_pool_t` | The internal, global pool |

```c
void apr_signal_init ( apr_pool_t * pglobal )
```

APR-private function for initializing the signal package

AC_DECL_SYS_SIGLIST defines either of these symbols depending
on the version of autoconf used.

**Native result:** `void`.

**Call shape [`apr_signal_init`](../os.lm2#L9788):**

```lm2
os\thread\apr\signal_init(input_pglobal)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [signals.c:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/threadproc/unix/signals.c#L110) · [apr_signal.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L82) · [apr_signal.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L87)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1d4abd801065e6ef"></a>
## `apr_signal_thread`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signal_handler` | `apr_signal_thread_signal_handler_callback` | The function to call when a signal is received apr_status_t apr_signal_thread((int)(*signal_handler)(int signum)) |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_signal_thread ( int ( * signal_handler ) ( int signum ) )
```

Make the current thread listen for signals. This thread will loop forever, calling a provided function whenever it receives a signal. That functions should return 1 if the signal has been handled, 0 otherwise. In APR version 1.6 and ealier, SIGUSR2 was part of these ignored signals and thus was never passed in to the signal_handler. From APR 1.7 this is no more the case so SIGUSR2 can be handled in signal_handler and acted upon like the other asynchronous signals.

**Native result:** `apr_status_t`.

note: Synchronous signals like SIGABRT/SIGSEGV/SIGBUS/... are ignored by
apr_signal_thread() and thus can't be waited by this function (they remain
handled by the operating system or its native signals interface).

**Call shape [`apr_signal_thread`](../os.lm2#L8459):**

```lm2
os\thread\apr\signal_thread(input_signal_handler)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L813) · [apr_thread_proc.h:827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L827)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_78d2cfce5229a4ab"></a>
## `apr_signal_unblock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `signum` | `int` | The signal number |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_signal_unblock ( int signum )
```

Enable the delivery of a particular signal

**Result:** status

**Call shape [`apr_signal_unblock`](../os.lm2#L8669):**

```lm2
os\thread\apr\signal_unblock(input_signum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_signal.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L96) · [apr_signal.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L101)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fc2536677cfcbb5d"></a>
## `apr_skiplist_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `data` | `@` | The element to insert |

**LMX result type:** `@apr_skiplistnode`.

```c
APR_DECLARE ( apr_skiplistnode * ) apr_skiplist_add ( apr_skiplist * sl , void * data )
```

Add an element into the skip list using the existing comparison function allowing for duplicates. If no comparison function has been set for the skip list, the element will not be inserted and NULL will be returned.

**Native result:** `apr_skiplistnode *`.

**Call shape [`apr_skiplist_add`](../os.lm2#L747):**

```lm2
os\apr\skiplist_add(input_sl input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L233) · [apr_skiplist.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L241)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_df2b4e2888d2fcb5"></a>
## `apr_skiplist_add_compare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `data` | `@` | The element to add |
| `comp` | `apr_skiplist_compare` | The comparison function to use for placement into the skip list |

**LMX result type:** `@apr_skiplistnode`.

```c
APR_DECLARE ( apr_skiplistnode * ) apr_skiplist_add_compare ( apr_skiplist * sl , void * data , apr_skiplist_compare comp )
```

Add an element into the skip list using the specified comparison function allowing for duplicates.

**Native result:** `apr_skiplistnode *`.

**Call shape [`apr_skiplist_add_compare`](../os.lm2#L784):**

```lm2
os\apr\skiplist_add_compare(input_sl input_data input_comp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L223) · [apr_skiplist.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L230)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0bac282c926a8a72"></a>
## `apr_skiplist_add_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `XXX1` | `apr_skiplist_compare` | FIXME |
| `XXX2` | `apr_skiplist_compare` | FIXME |

```c
APR_DECLARE ( void ) apr_skiplist_add_index ( apr_skiplist * sl , apr_skiplist_compare XXX1 , apr_skiplist_compare XXX2 )
```

Set the indexing functions to the specified comparison functions and rebuild the index. If an index already exists, it will not be replaced and the comparison functions will not be changed.

**Native result:** `void`.

**Call shape [`apr_skiplist_add_index`](../os.lm2#L678):**

```lm2
os\apr\skiplist_add_index(input_sl input_XXX1 input_XXX2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L112) · [apr_skiplist.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L122)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_24e99b44c16298b5"></a>
## `apr_skiplist_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `size` | `size_t` | The amount to allocate |

**LMX result type:** `@`.

```c
APR_DECLARE ( void * ) apr_skiplist_alloc ( apr_skiplist * sl , size_t size )
```

Allocate memory using the same mechanism as the skip list. If a pool was provided to apr_skiplist_init(), memory will be allocated from the pool or from a free list maintained with the skip list. Otherwise, memory will be allocated using the C standard library heap functions.

**Native result:** `void *`.

**Call shape [`apr_skiplist_alloc`](../os.lm2#L971):**

```lm2
os\apr\skiplist_alloc(input_sl input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L67) · [apr_skiplist.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L76)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a05e3436021b76ad"></a>
## `apr_skiplist_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `myfree` | `apr_skiplist_freefunc` | A function to be called for each removed element |

```c
APR_DECLARE ( void ) apr_skiplist_destroy ( apr_skiplist * sl , apr_skiplist_freefunc myfree )
```

Remove each element from the skip list.

**Native result:** `void`.

**Call shape [`apr_skiplist_destroy`](../os.lm2#L712):**

```lm2
os\apr\skiplist_destroy(input_sl input_myfree)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L312) · [apr_skiplist.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L317)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ee80e28f8c4b5c15"></a>
## `apr_skiplist_element`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iter` | `@apr_skiplistnode` | The skip list node |

**LMX result type:** `@`.

```c
APR_DECLARE ( void * ) apr_skiplist_element ( apr_skiplistnode * iter )
```

Return the element of the skip list node

**Native result:** `void *`.

**Call shape [`apr_skiplist_element`](../os.lm2#L1529):**

```lm2
os\apr\skiplist_element(input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L197) · [apr_skiplist.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L201)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f869fdb583a2d3b1"></a>
## `apr_skiplist_find`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `data` | `@` | The value to search for |
| `iter` | `@@apr_skiplistnode` | A pointer to the returned skip list node representing the element found |

**LMX result type:** `@`.

```c
APR_DECLARE ( void * ) apr_skiplist_find ( apr_skiplist * sl , void * data , apr_skiplistnode * * iter )
```

Return the next matching element in the skip list using the current comparison function.

**Native result:** `void *`.

**Call shape [`apr_skiplist_find`](../os.lm2#L878):**

```lm2
os\apr\skiplist_find(input_sl input_data input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L145) · [apr_skiplist.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L153)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_817768bcb84df6eb"></a>
## `apr_skiplist_find_compare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `data` | `@` | The value to search for |
| `iter` | `@@apr_skiplistnode` | A pointer to the returned skip list node representing the element found |
| `func` | `apr_skiplist_compare` | The comparison function to use |

**LMX result type:** `@`.

```c
APR_DECLARE ( void * ) apr_skiplist_find_compare ( apr_skiplist * sl , void * data , apr_skiplistnode * * iter , apr_skiplist_compare func )
```

Return the next matching element in the skip list using the specified comparison function.

**Native result:** `void *`.

**Call shape [`apr_skiplist_find_compare`](../os.lm2#L919):**

```lm2
os\apr\skiplist_find_compare(input_sl input_data input_iter input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L131) · [apr_skiplist.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L140)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_cb8814c0e4c1d123"></a>
## `apr_skiplist_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `mem` | `@` | The object to free |

```c
APR_DECLARE ( void ) apr_skiplist_free ( apr_skiplist * sl , void * mem )
```

Free memory using the same mechanism as the skip list. If a pool was provided to apr_skiplist_init(), memory will be added to a free list maintained with the skip list and be available to operations on the skip list or to other calls to apr_skiplist_alloc(). Otherwise, memory will be freed using the C standard library heap functions.

**Native result:** `void`.

**Call shape [`apr_skiplist_free`](../os.lm2#L769):**

```lm2
os\apr\skiplist_free(input_sl input_mem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L78) · [apr_skiplist.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L88)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5e3d2b0d4304015e"></a>
## `apr_skiplist_getlist`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |

**LMX result type:** `@apr_skiplistnode`.

```c
APR_DECLARE ( apr_skiplistnode * ) apr_skiplist_getlist ( apr_skiplist * sl )
```

Return the list maintained by the skip list abstraction.

**Native result:** `apr_skiplistnode *`.

**Call shape [`apr_skiplist_getlist`](../os.lm2#L1518):**

```lm2
os\apr\skiplist_getlist(input_sl)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L125) · [apr_skiplist.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L129)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5c8b710c41614701"></a>
## `apr_skiplist_height`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@const_apr_skiplist` | The skip list |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_skiplist_height ( const apr_skiplist * sl )
```

Return the height of the list (number of skip paths), in O(1).

**Native result:** `int`.

**Call shape [`apr_skiplist_height`](../os.lm2#L1550):**

```lm2
os\apr\skiplist_height(input_sl)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L340) · [apr_skiplist.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L344)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_21ca28a32df250ae"></a>
## `apr_skiplist_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@@apr_skiplist` | The pointer in which to return the newly created skip list |
| `p` | `@apr_pool_t` | The pool from which to allocate the skip list (optional). |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_skiplist_init ( apr_skiplist * * sl , apr_pool_t * p )
```

Allocate a new skip list Unlike most APR functions, a pool is optional. If no pool is provided, the C standard library heap functions will be used instead.

**Native result:** `apr_status_t`.

**Call shape [`apr_skiplist_init`](../os.lm2#L1268):**

```lm2
os\apr\skiplist_init(input_sl input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L90) · [apr_skiplist.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L97)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6a9b950114caf5c0"></a>
## `apr_skiplist_insert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `data` | `@` | The element to insert |

**LMX result type:** `@apr_skiplistnode`.

```c
APR_DECLARE ( apr_skiplistnode * ) apr_skiplist_insert ( apr_skiplist * sl , void * data )
```

Insert an element into the skip list using the existing comparison function if it does not already exist. If no comparison function has been set for the skip list, the element will not be inserted and NULL will be returned.

**Native result:** `apr_skiplistnode *`.

**Call shape [`apr_skiplist_insert`](../os.lm2#L755):**

```lm2
os\apr\skiplist_insert(input_sl input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L213) · [apr_skiplist.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L221)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_620e1ef06441c747"></a>
## `apr_skiplist_insert_compare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `data` | `@` | The element to insert |
| `comp` | `apr_skiplist_compare` | The comparison function to use for placement into the skip list |

**LMX result type:** `@apr_skiplistnode`.

```c
APR_DECLARE ( apr_skiplistnode * ) apr_skiplist_insert_compare ( apr_skiplist * sl , void * data , apr_skiplist_compare comp )
```

Insert an element into the skip list using the specified comparison function if it does not already exist.

**Native result:** `apr_skiplistnode *`.

**Call shape [`apr_skiplist_insert_compare`](../os.lm2#L792):**

```lm2
os\apr\skiplist_insert_compare(input_sl input_data input_comp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L203) · [apr_skiplist.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L210)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_92d72ea72b5439b8"></a>
## `apr_skiplist_last`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `data` | `@` | The value to search for |
| `iter` | `@@apr_skiplistnode` | A pointer to the returned skip list node representing the element found |

**LMX result type:** `@`.

```c
APR_DECLARE ( void * ) apr_skiplist_last ( apr_skiplist * sl , void * data , apr_skiplistnode * * iter )
```

Return the last matching element in the skip list using the current comparison function.

**Native result:** `void *`.

**Call shape [`apr_skiplist_last`](../os.lm2#L886):**

```lm2
os\apr\skiplist_last(input_sl input_data input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L168) · [apr_skiplist.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L176)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_80a7b3bf158061a3"></a>
## `apr_skiplist_last_compare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `data` | `@` | The value to search for |
| `iter` | `@@apr_skiplistnode` | A pointer to the returned skip list node representing the element found |
| `comp` | `apr_skiplist_compare` | The comparison function to use |

**LMX result type:** `@`.

```c
APR_DECLARE ( void * ) apr_skiplist_last_compare ( apr_skiplist * sl , void * data , apr_skiplistnode * * iter , apr_skiplist_compare comp )
```

Return the last matching element in the skip list using the specified comparison function.

**Native result:** `void *`.

**Call shape [`apr_skiplist_last_compare`](../os.lm2#L903):**

```lm2
os\apr\skiplist_last_compare(input_sl input_data input_iter input_comp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L155) · [apr_skiplist.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L164)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_64102e55fd811d81"></a>
## `apr_skiplist_merge`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl1` | `@apr_skiplist` | One of two skip lists to be merged |
| `sl2` | `@apr_skiplist` | The other of two skip lists to be merged |

**LMX result type:** `@apr_skiplist`.

```c
APR_DECLARE ( apr_skiplist * ) apr_skiplist_merge ( apr_skiplist * sl1 , apr_skiplist * sl2 )
```

Merge two skip lists. XXX SEMANTICS

**Native result:** `apr_skiplist *`.

**Call shape [`apr_skiplist_merge`](../os.lm2#L1497):**

```lm2
os\apr\skiplist_merge(input_sl1 input_sl2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L368) · [apr_skiplist.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L373)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f648c139ab3a4f71"></a>
## `apr_skiplist_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `iter` | `@@apr_skiplistnode` | On entry, a pointer to the skip list node to start with; on return, a pointer to the skip list node representing the element returned |

**LMX result type:** `@`.

```c
APR_DECLARE ( void * ) apr_skiplist_next ( apr_skiplist * sl , apr_skiplistnode * * iter )
```

Return the next element in the skip list. If iter points to a NULL value on entry, NULL will be returned.

**Native result:** `void *`.

**Call shape [`apr_skiplist_next`](../os.lm2#L948):**

```lm2
os\apr\skiplist_next(input_sl input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L179) · [apr_skiplist.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L186)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_51fba7ba690bfc8a"></a>
## `apr_skiplist_peek`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |

**LMX result type:** `@`.

```c
APR_DECLARE ( void * ) apr_skiplist_peek ( apr_skiplist * sl )
```

Return the first element in the skip list, leaving the element in the skip list. NULL will be returned if there are no elements

**Native result:** `void *`.

**Call shape [`apr_skiplist_peek`](../os.lm2#L1508):**

```lm2
os\apr\skiplist_peek(input_sl)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L327) · [apr_skiplist.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L332)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_043797c40684c978"></a>
## `apr_skiplist_pop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `myfree` | `apr_skiplist_freefunc` | A function to be called for the removed element |

**LMX result type:** `@`.

```c
APR_DECLARE ( void * ) apr_skiplist_pop ( apr_skiplist * sl , apr_skiplist_freefunc myfree )
```

Return the first element in the skip list, removing the element from the skip list. NULL will be returned if there are no elements

**Native result:** `void *`.

**Call shape [`apr_skiplist_pop`](../os.lm2#L701):**

```lm2
os\apr\skiplist_pop(input_sl input_myfree)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L319) · [apr_skiplist.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L325)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2c93d4ebb5b045b7"></a>
## `apr_skiplist_preheight`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@const_apr_skiplist` | The skip list |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_skiplist_preheight ( const apr_skiplist * sl )
```

Return the predefined maximum height of the skip list.

**Native result:** `int`.

**Call shape [`apr_skiplist_preheight`](../os.lm2#L1556):**

```lm2
os\apr\skiplist_preheight(input_sl)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L346) · [apr_skiplist.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L350)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fe42934ba09fcd6c"></a>
## `apr_skiplist_previous`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `iter` | `@@apr_skiplistnode` | On entry, a pointer to the skip list node to start with; on return, a pointer to the skip list node representing the element returned |

**LMX result type:** `@`.

```c
APR_DECLARE ( void * ) apr_skiplist_previous ( apr_skiplist * sl , apr_skiplistnode * * iter )
```

Return the previous element in the skip list. If iter points to a NULL value on entry, NULL will be returned.

**Native result:** `void *`.

**Call shape [`apr_skiplist_previous`](../os.lm2#L956):**

```lm2
os\apr\skiplist_previous(input_sl input_iter)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L188) · [apr_skiplist.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L195)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2c834201de754cbc"></a>
## `apr_skiplist_remove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `data` | `@` | The element to remove |
| `myfree` | `apr_skiplist_freefunc` | A function to be called for each removed element |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_skiplist_remove ( apr_skiplist * sl , void * data , apr_skiplist_freefunc myfree )
```

Remove an element from the skip list using the existing comparison function for locating the element. In the case of duplicates, the 1st entry will be removed. If the element is not found, 0 will be returned. Otherwise, the heightXXX will be returned. If no comparison function has been set for the skip list, the element will not be removed and 0 will be returned.

**Native result:** `int`.

**Call shape [`apr_skiplist_remove`](../os.lm2#L810):**

```lm2
os\apr\skiplist_remove(input_sl input_data input_myfree)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L292) · [apr_skiplist.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L303)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c00c04170f05d87a"></a>
## `apr_skiplist_remove_all`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `myfree` | `apr_skiplist_freefunc` | A function to be called for each removed element |

```c
APR_DECLARE ( void ) apr_skiplist_remove_all ( apr_skiplist * sl , apr_skiplist_freefunc myfree )
```

Remove all elements from the skip list.

**Native result:** `void`.

**Call shape [`apr_skiplist_remove_all`](../os.lm2#L719):**

```lm2
os\apr\skiplist_remove_all(input_sl input_myfree)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L305) · [apr_skiplist.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L310)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_50c47cb3e95e2f9a"></a>
## `apr_skiplist_remove_compare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `data` | `@` | The element to remove |
| `myfree` | `apr_skiplist_freefunc` | A function to be called for each removed element |
| `comp` | `apr_skiplist_compare` | The comparison function to use for placement into the skip list |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_skiplist_remove_compare ( apr_skiplist * sl , void * data , apr_skiplist_freefunc myfree , apr_skiplist_compare comp )
```

Remove an element from the skip list using the specified comparison function for locating the element. In the case of duplicates, the 1st entry will be removed. If the element is not found, 0 will be returned. Otherwise, the heightXXX will be returned.

**Native result:** `int`.

**Call shape [`apr_skiplist_remove_compare`](../os.lm2#L845):**

```lm2
os\apr\skiplist_remove_compare(input_sl input_data input_myfree input_comp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L279) · [apr_skiplist.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L289)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_801e2b4b717d26fa"></a>
## `apr_skiplist_remove_node`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `iter` | `@apr_skiplistnode` | The skip list node to remove |
| `myfree` | `apr_skiplist_freefunc` | A function to be called for the removed element |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_skiplist_remove_node ( apr_skiplist * sl , apr_skiplistnode * iter , apr_skiplist_freefunc myfree )
```

Remove a node from the skip list.

**Native result:** `int`.

**Call shape [`apr_skiplist_remove_node`](../os.lm2#L934):**

```lm2
os\apr\skiplist_remove_node(input_sl input_iter input_myfree)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L269) · [apr_skiplist.h:275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L275)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7ffec6ccde8ab614"></a>
## `apr_skiplist_replace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `data` | `@` | The element to insert |
| `myfree` | `apr_skiplist_freefunc` | A function to be called for each removed duplicate |

**LMX result type:** `@apr_skiplistnode`.

```c
APR_DECLARE ( apr_skiplistnode * ) apr_skiplist_replace ( apr_skiplist * sl , void * data , apr_skiplist_freefunc myfree )
```

Add an element into the skip list using the existing comparison function removing the existing duplicates. If no comparison function has been set for the skip list, the element will not be inserted, none will be replaced, and NULL will be returned.

**Native result:** `apr_skiplistnode *`.

**Call shape [`apr_skiplist_replace`](../os.lm2#L826):**

```lm2
os\apr\skiplist_replace(input_sl input_data input_myfree)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L257) · [apr_skiplist.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L266)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b18dff08a1e78bca"></a>
## `apr_skiplist_replace_compare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `data` | `@` | The element to insert |
| `myfree` | `apr_skiplist_freefunc` | A function to be called for each removed duplicate |
| `comp` | `apr_skiplist_compare` | The comparison function to use for placement into the skip list |

**LMX result type:** `@apr_skiplistnode`.

```c
APR_DECLARE ( apr_skiplistnode * ) apr_skiplist_replace_compare ( apr_skiplist * sl , void * data , apr_skiplist_freefunc myfree , apr_skiplist_compare comp )
```

Add an element into the skip list using the specified comparison function removing the existing duplicates. If no comparison function has been set for the skip list, the element will not be inserted, none will be replaced, and NULL will be returned.

**Native result:** `apr_skiplistnode *`.

**Call shape [`apr_skiplist_replace_compare`](../os.lm2#L863):**

```lm2
os\apr\skiplist_replace_compare(input_sl input_data input_myfree input_comp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L243) · [apr_skiplist.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L253)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d4d62e9ce62635d9"></a>
## `apr_skiplist_set_compare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `XXX1` | `apr_skiplist_compare` | FIXME |
| `XXX2` | `apr_skiplist_compare` | FIXME |

```c
APR_DECLARE ( void ) apr_skiplist_set_compare ( apr_skiplist * sl , apr_skiplist_compare XXX1 , apr_skiplist_compare XXX2 )
```

Set the comparison functions to be used for searching the skip list. If existing comparison functions are being replaced, the index will be replaced during this call. That is a potentially expensive operation.

**Native result:** `void`.

**Call shape [`apr_skiplist_set_compare`](../os.lm2#L687):**

```lm2
os\apr\skiplist_set_compare(input_sl input_XXX1 input_XXX2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L99) · [apr_skiplist.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L109)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b22f932a198d4d51"></a>
## `apr_skiplist_set_preheight`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@apr_skiplist` | The skip list |
| `to` | `int` | The preheight to set, or a nul/negative value to disable. |

```c
APR_DECLARE ( void ) apr_skiplist_set_preheight ( apr_skiplist * sl , int to )
```

Set a predefined maximum height for the skip list. When a preheight is used, the height of each inserted element is computed randomly up to this preheight instead of the current skip list's height plus one used by the default implementation. Using a preheight can probably ensure more fairness with long living elements (since with an adaptative height, former elements may have been created with a low height, hence a longest path to reach them while the skip list grows). On the other hand, the default behaviour (preheight <= 0) with a growing and decreasing maximum height is more adaptative/suitable for short living values.

**Native result:** `void`.

note: Should be called before any insertion/add.

**Call shape [`apr_skiplist_set_preheight`](../os.lm2#L733):**

```lm2
os\apr\skiplist_set_preheight(input_sl input_to)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L352) · [apr_skiplist.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L366)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_22aaadfb0d4800eb"></a>
## `apr_skiplist_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sl` | `@const_apr_skiplist` | The skip list |

**LMX result type:** `size_t`.

```c
APR_DECLARE ( size_t ) apr_skiplist_size ( const apr_skiplist * sl )
```

Return the size of the list (number of elements), in O(1).

**Native result:** `size_t`.

**Call shape [`apr_skiplist_size`](../os.lm2#L1566):**

```lm2
os\apr\skiplist_size(input_sl)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_skiplist.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L334) · [apr_skiplist.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_skiplist.h#L338)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_157454e1a40ae3f8"></a>
## `apr_sleep`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `apr_interval_time_t` | desired amount of time to sleep. |

```c
APR_DECLARE ( void ) apr_sleep ( apr_interval_time_t t )
```

Sleep for the specified number of micro-seconds.

**Native result:** `void`.

warning: May sleep for longer than the specified time.

**Call shape [`apr_sleep`](../os.lm2#L13759):**

```lm2
os\time\apr\sleep(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_time.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L178) · [apr_time.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L183)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_991f4101bce15119"></a>
## `apr_snprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@char` | The buffer to write to |
| `len` | `apr_size_t` | The size of the buffer |
| `format` | `const_char_ptr` | The format string |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
APR_DECLARE_NONSTD ( int ) apr_snprintf ( char * buf , apr_size_t len , const char * format , ... ) __attribute__ ( ( format ( printf , 3 , 4 ) ) )
```

snprintf routine based on apr_vformatter. This means it understands the same extensions. ... The arguments to use to fill out the format string.

**Native result:** `int`.

**Call form `apr_snprintf`:** variadic arguments require a finite typed specialization

Source: [apr_strings.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L271) · [apr_strings.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L279)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_58e672ff480f8f50"></a>
## `apr_sockaddr_equal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `addr1` | `@const_apr_sockaddr_t` | One of the APR socket addresses. |
| `addr2` | `@const_apr_sockaddr_t` | The other APR socket address. |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_sockaddr_equal ( const apr_sockaddr_t * addr1 , const apr_sockaddr_t * addr2 )
```

See if the IP addresses in two APR socket addresses are equivalent. Appropriate logic is present for comparing IPv4-mapped IPv6 addresses with IPv4 addresses.

The return value will be non-zero if the addresses
are equivalent.

**Native result:** `int`.

**Call shape [`apr_sockaddr_equal`](../net.lm2#L891):**

```lm2
net\apr\sockaddr_equal(input_addr1 input_addr2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L781) · [apr_network_io.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L791)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d80d960e9f0a04e5"></a>
## `apr_sockaddr_info_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@@apr_sockaddr_t` | The destination apr_sockaddr_t. |
| `src` | `@const_apr_sockaddr_t` | The source apr_sockaddr_t. |
| `p` | `@apr_pool_t` | The pool for the apr_sockaddr_t and associated storage. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_sockaddr_info_copy ( apr_sockaddr_t * * dst , const apr_sockaddr_t * src , apr_pool_t * p )
```

Copy apr_sockaddr_t src to dst on pool p.

**Native result:** `apr_status_t`.

**Call shape [`apr_sockaddr_info_copy`](../net.lm2#L779):**

```lm2
net\apr\sockaddr_info_copy(input_dst input_src input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L434) · [apr_network_io.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L440)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_96ed36c6d182b4f9"></a>
## `apr_sockaddr_info_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sa` | `@@apr_sockaddr_t` | The new apr_sockaddr_t. |
| `hostname` | `const_char_ptr` | The hostname or numeric address string to resolve/parse, or NULL to build an address that corresponds to 0.0.0.0 or :: or in case of APR_UNIX family it is absolute socket filename. |
| `family` | `apr_int32_t` | The address family to use, or APR_UNSPEC if the system should decide. |
| `port` | `apr_port_t` | The port number. |
| `flags` | `apr_int32_t` | Special processing flags:  APR_IPV4_ADDR_OK          first query for IPv4 addresses; only look for IPv6 addresses if the first query failed; only valid if family is APR_UNSPEC and hostname isn't NULL; mutually exclusive with APR_IPV6_ADDR_OK APR_IPV6_ADDR_OK          first query for IPv6 addresses; only look for IPv4 addresses if the first query failed; only valid if family is APR_UNSPEC and hostname isn't NULL and APR_HAVE_IPV6; mutually exclusive with APR_IPV4_ADDR_OK |
| `p` | `@apr_pool_t` | The pool for the apr_sockaddr_t and associated storage. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_sockaddr_info_get ( apr_sockaddr_t * * sa , const char * hostname , apr_int32_t family , apr_port_t port , apr_int32_t flags , apr_pool_t * p )
```

Create apr_sockaddr_t from hostname, address family, and port.

**Native result:** `apr_status_t`.

**Call shape [`apr_sockaddr_info_get`](../net.lm2#L764):**

```lm2
net\apr\sockaddr_info_get(input_sa input_hostname input_family input_port input_flags input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L403) · [apr_network_io.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L427)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3f1678c992562b53"></a>
## `apr_sockaddr_ip_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `addr` | `@@char` | The IP address. |
| `sockaddr` | `@apr_sockaddr_t` | The socket address to reference. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_sockaddr_ip_get ( char * * addr , apr_sockaddr_t * sockaddr )
```

Return the IP address (in numeric address string format) in an APR socket address. APR will allocate storage for the IP address string from the pool of the apr_sockaddr_t.

**Native result:** `apr_status_t`.

**Call shape [`apr_sockaddr_ip_get`](../net.lm2#L828):**

```lm2
net\apr\sockaddr_ip_get(input_addr input_sockaddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:763](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L763) · [apr_network_io.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L770)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6e3e8e77c218b581"></a>
## `apr_sockaddr_ip_getbuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@char` | Destination for the printable IP address of the socket address. † |
| `buflen` | `apr_size_t` | Length or extent of the data referenced by `buf`. † |
| `sockaddr` | `@apr_sockaddr_t` | The socket address to reference. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_sockaddr_ip_getbuf ( char * buf , apr_size_t buflen , apr_sockaddr_t * sockaddr )
```

Write the IP address (in numeric address string format) of the APR socket address `sockaddr` into the buffer `buf` (of size `buflen`).

**Native result:** `apr_status_t`.

**Call shape [`apr_sockaddr_ip_getbuf`](../net.lm2#L654):**

```lm2
net\apr\sockaddr_ip_getbuf(input_buf input_buflen input_sockaddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L773) · [apr_network_io.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L778)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_97abe7954c805e0b"></a>
## `apr_sockaddr_is_wildcard`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `addr` | `@const_apr_sockaddr_t` | The APR socket address to examine. |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_sockaddr_is_wildcard ( const apr_sockaddr_t * addr )
```

See if the IP address in an APR socket address refers to the wildcard address for the protocol family (e.g., INADDR_ANY for IPv4).

The return value will be non-zero if the address is
initialized and is the wildcard address.

**Native result:** `int`.

**Call shape [`apr_sockaddr_is_wildcard`](../net.lm2#L902):**

```lm2
net\apr\sockaddr_is_wildcard(input_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:794](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L794) · [apr_network_io.h:802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L802)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ec8295c4ee12c188"></a>
## `apr_sockaddr_zone_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sa` | `@const_apr_sockaddr_t` | Socket address object |
| `name` | `const_char_ptr_ptr` | If non-NULL, set to the textual representation of the zone id |
| `id` | `@apr_uint32_t` | If non-NULL, set to the integer zone id |
| `p` | `@apr_pool_t` | Pool from which *name is allocated if used. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_sockaddr_zone_get ( const apr_sockaddr_t * sa , const char * * name , apr_uint32_t * id , apr_pool_t * p )
```

Retrieve the zone of an IPv6 link-local address object. Both name and id may be NULL, neither are modified if non-NULL in error cases.

**Result:** Returns APR_EBADIP for non-IPv6 socket or socket without any zone id
set, or other error if the interface could not be mapped to a name.

**Call shape [`apr_sockaddr_zone_get`](../net.lm2#L690):**

```lm2
net\apr\sockaddr_zone_get(input_sa input_name input_id input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L455) · [apr_network_io.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L466)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_472d2d2a84f1dbdf"></a>
## `apr_sockaddr_zone_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sa` | `@apr_sockaddr_t` | Socket address object |
| `zone_id` | `const_char_ptr` | Zone ID (textual "eth0" or numeric "3"). |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_sockaddr_zone_set ( apr_sockaddr_t * sa , const char * zone_id )
```

Set the zone of an IPv6 link-local address object.

**Result:** Returns APR_EBADIP for non-IPv6 socket or an IPv6 address
which isn't link-local.

**Call shape [`apr_sockaddr_zone_set`](../net.lm2#L235):**

```lm2
net\apr\sockaddr_zone_set(input_sa input_zone_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L444) · [apr_network_io.h:451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L451)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_89aaa2a776f6b29d"></a>
## `apr_socket_accept`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `new_sock` | `@@apr_socket_t` | A copy of the socket that is connected to the socket that made the connection request.  This is the socket which should be used for all future communication. |
| `sock` | `@apr_socket_t` | The socket we are listening on. |
| `connection_pool` | `@apr_pool_t` | The pool for the new socket. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_accept ( apr_socket_t * * new_sock , apr_socket_t * sock , apr_pool_t * connection_pool )
```

Accept a new connection request

**Native result:** `apr_status_t`.

note: The pool will be used by various functions that operate on the
socket. The caller must ensure that it is not used by other threads
at the same time.

**Call shape [`apr_socket_accept`](../net.lm2#L814):**

```lm2
net\apr\socket_accept(input_new_sock input_sock input_connection_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L364) · [apr_network_io.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L375)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5c836d88c621b287"></a>
## `apr_socket_accept_filter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The socket to put the accept filter on. |
| `name` | `@char` | The accept filter |
| `args` | `@char` | Any extra args to the accept filter.  Passing NULL here removes the accept filter. |

**LMX result type:** `apr_status_t`.

```c
apr_status_t apr_socket_accept_filter ( apr_socket_t * sock , char * name , char * args )
```

Set an OS level accept filter. name and args should have been declared as const char *, as they are in APR 2.0

**Native result:** `apr_status_t`.

**Call shape [`apr_socket_accept_filter`](../net.lm2#L567):**

```lm2
net\apr\socket_accept_filter(input_sock input_name input_args)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L842) · [apr_network_io.h:851](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L851)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3953c4beeffce1a6"></a>
## `apr_socket_addr_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sa` | `@@apr_sockaddr_t` | The returned apr_sockaddr_t. |
| `which` | `apr_interface_e` | Whether to retrieve the local or remote address |
| `sock` | `@apr_socket_t` | The socket to use |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_addr_get ( apr_sockaddr_t * * sa , apr_interface_e which , apr_socket_t * sock )
```

Return an address associated with a socket; either the address to which the socket is bound locally or the address of the peer to which the socket is connected.

**Native result:** `apr_status_t`.

**Call shape [`apr_socket_addr_get`](../net.lm2#L738):**

```lm2
net\apr\socket_addr_get(input_sa input_which input_sock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L751) · [apr_network_io.h:759](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L759)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_eeff56ba0531e5a2"></a>
## `apr_socket_atmark`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The socket to query |
| `atmark` | `@int` | Is set to true if socket is at the OOB/urgent mark, otherwise is set to false. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_atmark ( apr_socket_t * sock , int * atmark )
```

Query the specified socket if at the OOB/Urgent data mark

**Native result:** `apr_status_t`.

**Call shape [`apr_socket_atmark`](../net.lm2#L597):**

```lm2
net\apr\socket_atmark(input_sock input_atmark)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L742) · [apr_network_io.h:748](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L748)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8690cde3668e6083"></a>
## `apr_socket_atreadeof`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The socket to check |
| `atreadeof` | `@int` | If APR_SUCCESS is returned, *atreadeof is set to non-zero if a subsequent read would return APR_EOF |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_atreadeof ( apr_socket_t * sock , int * atreadeof )
```

Determine whether the receive part of the socket has been closed by the peer (such that a subsequent call to apr_socket_read would return APR_EOF), if the socket's receive buffer is empty. This function does not block waiting for I/O.

**Result:** an error is returned if it was not possible to determine the
status, in which case *atreadeof is not changed.

**Call shape [`apr_socket_atreadeof`](../net.lm2#L614):**

```lm2
net\apr\socket_atreadeof(input_sock input_atreadeof)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L388) · [apr_network_io.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L400)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_edbb6a3b227375ae"></a>
## `apr_socket_bind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The socket to bind |
| `sa` | `@apr_sockaddr_t` | The socket address to bind to |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_bind ( apr_socket_t * sock , apr_sockaddr_t * sa )
```

Bind the socket to its associated port This may be where we will find out if there is any other process using the selected port.

**Native result:** `apr_status_t`.

**Call shape [`apr_socket_bind`](../net.lm2#L475):**

```lm2
net\apr\socket_bind(input_sock input_sa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L344) · [apr_network_io.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L351)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_05d69f9e4ef6480b"></a>
## `apr_socket_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thesocket` | `@apr_socket_t` | The socket to close |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_close ( apr_socket_t * thesocket )
```

Close a socket.

**Native result:** `apr_status_t`.

**Call shape [`apr_socket_close`](../net.lm2#L877):**

```lm2
net\apr\socket_close(input_thesocket)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L338) · [apr_network_io.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L342)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_92aeb9216719bc30"></a>
## `apr_socket_connect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The socket we wish to use for our side of the connection |
| `sa` | `@apr_sockaddr_t` | The address of the machine we wish to connect to. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_connect ( apr_socket_t * sock , apr_sockaddr_t * sa )
```

Issue a connection request to a socket either on the same machine or a different one.

**Native result:** `apr_status_t`.

**Call shape [`apr_socket_connect`](../net.lm2#L482):**

```lm2
net\apr\socket_connect(input_sock input_sa)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L379) · [apr_network_io.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L385)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_080db3e2d5a1a304"></a>
## `apr_socket_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `new_sock` | `@@apr_socket_t` | The new socket that has been set up. |
| `family` | `int` | The address family of the socket (e.g., APR_INET). |
| `type` | `int` | The type of the socket (e.g., SOCK_STREAM). |
| `protocol` | `int` | The protocol of the socket (e.g., APR_PROTO_TCP). |
| `cont` | `@apr_pool_t` | The pool for the apr_socket_t and associated storage. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_create ( apr_socket_t * * new_sock , int family , int type , int protocol , apr_pool_t * cont )
```

Create a socket.

**Native result:** `apr_status_t`.

note: The pool will be used by various functions that operate on the
socket. The caller must ensure that it is not used by other threads
at the same time.

**Call shape [`apr_socket_create`](../net.lm2#L798):**

```lm2
net\apr\socket_create(input_new_sock input_family input_type input_protocol input_cont)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L306) · [apr_network_io.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L317)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b8cd4ab9f246e0d7"></a>
## `apr_socket_data_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@@` | The user data associated with the socket. |
| `key` | `const_char_ptr` | The key to associate with the user data. |
| `sock` | `@apr_socket_t` | The currently open socket. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_data_get ( void * * data , const char * key , apr_socket_t * sock )
```

Return the data associated with the current socket

**Native result:** `apr_status_t`.

**Call shape [`apr_socket_data_get`](../net.lm2#L705):**

```lm2
net\apr\socket_data_get(input_data input_key input_sock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L529) · [apr_network_io.h:535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L535)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fddebd00063e1216"></a>
## `apr_socket_data_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The currently open socket. |
| `data` | `@` | The user data to associate with the socket. |
| `key` | `const_char_ptr` | The key to associate with the data. |
| `cleanup` | `apr_socket_data_set_cleanup_callback` | The cleanup to call when the socket is destroyed. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_data_set ( apr_socket_t * sock , void * data , const char * key , apr_status_t ( * cleanup ) ( void * ) )
```

Set the data associated with the current socket.

**Native result:** `apr_status_t`.

**Call shape [`apr_socket_data_set`](../net.lm2#L411):**

```lm2
net\apr\socket_data_set(input_sock input_data input_key input_cleanup)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L538) · [apr_network_io.h:545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L545)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_daa49d1e37e35939"></a>
## `apr_socket_listen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The socket to listen on |
| `backlog` | `apr_int32_t` | The number of outstanding connections allowed in the sockets listen queue.  If this value is less than zero, the listen queue size is set to zero. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_listen ( apr_socket_t * sock , apr_int32_t backlog )
```

Listen to a bound socket for connections.

**Native result:** `apr_status_t`.

**Call shape [`apr_socket_listen`](../net.lm2#L307):**

```lm2
net\apr\socket_listen(input_sock input_backlog)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L354) · [apr_network_io.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L361)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_402b34f7a18965fc"></a>
## `apr_socket_opt_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The socket to query |
| `opt` | `apr_int32_t` | The option we would like to query.  One of:  APR_SO_DEBUG      --  turn on debugging information APR_SO_KEEPALIVE  --  keep connections active APR_SO_LINGER     --  lingers on close if data is present APR_SO_NONBLOCK   --  Turns blocking on/off for socket APR_SO_REUSEADDR  --  The rules used in validating addresses supplied to bind should allow reuse of local addresses. APR_SO_SNDBUF     --  Set the SendBufferSize APR_SO_RCVBUF     --  Set the ReceiveBufferSize APR_SO_DISCONNECTED -- Query the disconnected state of the socket. (Currently only used on Windows) |
| `on` | `@apr_int32_t` | Socket option returned on the call. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_opt_get ( apr_socket_t * sock , apr_int32_t opt , apr_int32_t * on )
```

Query socket options for the specified socket

**Native result:** `apr_status_t`.

**Call shape [`apr_socket_opt_get`](../net.lm2#L348):**

```lm2
net\apr\socket_opt_get(input_sock input_opt input_on)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L712) · [apr_network_io.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L731)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1eaae524a8b2b8ce"></a>
## `apr_socket_opt_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The socket to set up. |
| `opt` | `apr_int32_t` | The option we would like to configure.  One of:  APR_SO_DEBUG      --  turn on debugging information APR_SO_KEEPALIVE  --  keep connections active APR_SO_LINGER     --  lingers on close if data is present APR_SO_NONBLOCK   --  Turns blocking on/off for socket When this option is enabled, use the APR_STATUS_IS_EAGAIN() macro to see if a send or receive function could not transfer data without blocking. APR_SO_REUSEADDR  --  The rules used in validating addresses supplied to bind should allow reuse of local addresses. APR_SO_SNDBUF     --  Set the SendBufferSize APR_SO_RCVBUF     --  Set the ReceiveBufferSize APR_SO_FREEBIND   --  Allow binding to non-local IP address. |
| `on` | `apr_int32_t` | Value for the option. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_opt_set ( apr_socket_t * sock , apr_int32_t opt , apr_int32_t on )
```

Setup socket options for the specified socket

**Native result:** `apr_status_t`.

**Call shape [`apr_socket_opt_set`](../net.lm2#L328):**

```lm2
net\apr\socket_opt_set(input_sock input_opt input_on)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L672) · [apr_network_io.h:695](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L695)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e244bd1ee2991a06"></a>
## `apr_socket_protocol_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The socket to query. |
| `protocol` | `@int` | The returned protocol (e.g., APR_PROTO_TCP). |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_protocol_get ( apr_socket_t * sock , int * protocol )
```

Return the protocol of the socket.

**Native result:** `apr_status_t`.

**Call shape [`apr_socket_protocol_get`](../net.lm2#L626):**

```lm2
net\apr\socket_protocol_get(input_sock input_protocol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L855) · [apr_network_io.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L860)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d350334eedb35b07"></a>
## `apr_socket_recv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The socket to read the data from. |
| `buf` | `@char` | The buffer to store the data in. |
| `len` | `@apr_size_t` | On entry, the number of bytes to receive; on exit, the number of bytes received. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_recv ( apr_socket_t * sock , char * buf , apr_size_t * len )
```

Read data from a network.

This functions acts like a blocking read by default.  To change
this behavior, use apr_socket_timeout_set() or the APR_SO_NONBLOCK
socket option.
The number of bytes actually received is stored in argument 3.

It is possible for both bytes to be received and an APR_EOF or
other error to be returned.

APR_EINTR is never returned.

**Native result:** `apr_status_t`.

**Call shape [`apr_socket_recv`](../net.lm2#L552):**

```lm2
net\apr\socket_recv(input_sock input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:650](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L650) · [apr_network_io.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L669)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b4a1b33dbe04722b"></a>
## `apr_socket_recvfrom`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `from` | `@apr_sockaddr_t` | Updated with the address from which the data was received |
| `sock` | `@apr_socket_t` | The socket to use |
| `flags` | `apr_int32_t` | The flags to use |
| `buf` | `@char` | The buffer to use |
| `len` | `@apr_size_t` | The length of the available buffer |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_recvfrom ( apr_sockaddr_t * from , apr_socket_t * sock , apr_int32_t flags , char * buf , apr_size_t * len )
```

Read data from a socket. On success, the address of the peer from which the data was sent is copied into the `from` parameter, and the len parameter is updated to give the number of bytes written to buf.

**Native result:** `apr_status_t`.

**Call shape [`apr_socket_recvfrom`](../net.lm2#L267):**

```lm2
net\apr\socket_recvfrom(input_from input_sock input_flags input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L603) · [apr_network_io.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L616)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c6e0327c06e5dfa3"></a>
## `apr_socket_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The socket to send the data over. |
| `buf` | `const_char_ptr` | The buffer which contains the data to be sent. |
| `len` | `@apr_size_t` | On entry, the number of bytes to send; on exit, the number of bytes sent. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_send ( apr_socket_t * sock , const char * buf , apr_size_t * len )
```

Send data over a network.

This functions acts like a blocking write by default.  To change
this behavior, use apr_socket_timeout_set() or the APR_SO_NONBLOCK
socket option.

It is possible for both bytes to be sent and an error to be returned.

APR_EINTR is never returned.

osreldate.h is only needed on FreeBSD for sendfile detection

**Native result:** `apr_status_t`.

**Call shape [`apr_socket_send`](../net.lm2#L394):**

```lm2
net\apr\socket_send(input_sock input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sendrecv.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/network_io/unix/sendrecv.c#L25) · [apr_network_io.h:549](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L549) · [apr_network_io.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L566)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6cb21d3b75285246"></a>
## `apr_socket_sendfile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The socket to which we're writing |
| `file` | `@apr_file_t` | The open file from which to read |
| `hdtr` | `@apr_hdtr_t` | A structure containing the headers and trailers to send |
| `offset` | `@apr_off_t` | Offset into the file where we should begin writing |
| `len` | `@apr_size_t` | (input)  - Number of bytes to send from the file (output) - Number of bytes actually sent, including headers, file, and trailers |
| `flags` | `apr_int32_t` | APR flags that are mapped to OS specific flags |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_sendfile ( apr_socket_t * sock , apr_file_t * file , apr_hdtr_t * hdtr , apr_off_t * offset , apr_size_t * len , apr_int32_t flags )
```

Send a file from an open file descriptor to a socket, along with optional headers and trailers This functions acts like a blocking write by default. To change this behavior, use apr_socket_timeout_set() or the APR_SO_NONBLOCK socket option. The number of bytes actually sent is stored in the len parameter. The offset parameter is passed by reference for no reason; its value will never be modified by the apr_socket_sendfile() function.

**Native result:** `apr_status_t`.

**Call shape [`apr_socket_sendfile`](../net.lm2#L436):**

```lm2
net\apr\socket_sendfile(input_sock input_file input_hdtr input_offset input_len input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L623) · [apr_network_io.h:641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L641)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_56a72a2ba0239006"></a>
## `apr_socket_sendto`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The socket to send from |
| `where` | `@apr_sockaddr_t` | The apr_sockaddr_t describing where to send the data |
| `flags` | `apr_int32_t` | The flags to use |
| `buf` | `const_char_ptr` | The data to send |
| `len` | `@apr_size_t` | The length of the data to send |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_sendto ( apr_socket_t * sock , apr_sockaddr_t * where , apr_int32_t flags , const char * buf , apr_size_t * len )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_socket_sendto`](../net.lm2#L500):**

```lm2
net\apr\socket_sendto(input_sock input_where input_flags input_buf input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L591) · [apr_network_io.h:598](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L598)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_dfb1277ddd06ef11"></a>
## `apr_socket_sendv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The socket to send the data over. |
| `vec` | `@const_struct_iovec` | The array of iovec structs containing the data to send |
| `nvec` | `apr_int32_t` | The number of iovec structs in the array |
| `len` | `@apr_size_t` | Receives the number of bytes actually written |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_sendv ( apr_socket_t * sock , const struct iovec * vec , apr_int32_t nvec , apr_size_t * len )
```

Send multiple buffers over a network.

This functions acts like a blocking write by default.  To change
this behavior, use apr_socket_timeout_set() or the APR_SO_NONBLOCK
socket option.
The number of bytes actually sent is stored in argument 4.

It is possible for both bytes to be sent and an error to be returned.

APR_EINTR is never returned.

**Native result:** `apr_status_t`.

**Call shape [`apr_socket_sendv`](../net.lm2#L584):**

```lm2
net\apr\socket_sendv(input_sock input_vec input_nvec input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L569) · [apr_network_io.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L587)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a6d37b218a2e3cce"></a>
## `apr_socket_shutdown`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thesocket` | `@apr_socket_t` | The socket to close |
| `how` | `apr_shutdown_how_e` | How to shutdown the socket.  One of:  APR_SHUTDOWN_READ         no longer allow read requests APR_SHUTDOWN_WRITE        no longer allow write requests APR_SHUTDOWN_READWRITE    no longer allow read or write requests |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_shutdown ( apr_socket_t * thesocket , apr_shutdown_how_e how )
```

Shutdown either reading, writing, or both sides of a socket. This does not actually close the socket descriptor, it just controls which calls are still valid on the socket.

**Native result:** `apr_status_t`.

see: apr_shutdown_how_e

**Call shape [`apr_socket_shutdown`](../net.lm2#L379):**

```lm2
net\apr\socket_shutdown(input_thesocket input_how)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L322) · [apr_network_io.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L335)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_054734347793cbed"></a>
## `apr_socket_timeout_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The socket to query |
| `t` | `@apr_interval_time_t` | Socket timeout returned from the query. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_timeout_get ( apr_socket_t * sock , apr_interval_time_t * t )
```

Query socket timeout for the specified socket

**Native result:** `apr_status_t`.

**Call shape [`apr_socket_timeout_get`](../net.lm2#L449):**

```lm2
net\apr\socket_timeout_get(input_sock input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L734) · [apr_network_io.h:739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L739)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d2af1d4035e3ba20"></a>
## `apr_socket_timeout_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The socket to set up. |
| `t` | `apr_interval_time_t` | Value for the timeout.  t > 0  -- read and write calls return APR_TIMEUP if specified time elapsess with no data read or written t == 0 -- read and write calls never block t < 0  -- read and write calls block |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_timeout_set ( apr_socket_t * sock , apr_interval_time_t t )
```

Setup socket timeout for the specified socket

**Native result:** `apr_status_t`.

**Call shape [`apr_socket_timeout_set`](../net.lm2#L363):**

```lm2
net\apr\socket_timeout_set(input_sock input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L698) · [apr_network_io.h:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L709)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_198a73cb1e943d44"></a>
## `apr_socket_type_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `@apr_socket_t` | The socket to query. |
| `type` | `@int` | The returned type (e.g., SOCK_STREAM). |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_socket_type_get ( apr_socket_t * sock , int * type )
```

Return the type of the socket.

**Native result:** `apr_status_t`.

**Call shape [`apr_socket_type_get`](../net.lm2#L638):**

```lm2
net\apr\socket_type_get(input_sock input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_network_io.h:804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L804) · [apr_network_io.h:809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_network_io.h#L809)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_87070d34a5343c60"></a>
## `apr_stat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `finfo` | `@apr_finfo_t` | Where to store the information about the file, which is never touched if the call fails. |
| `fname` | `const_char_ptr` | The name of the file to stat. |
| `wanted` | `apr_int32_t` | The desired apr_finfo_t fields, as a bit flag of APR_FINFO_ values |
| `pool` | `@apr_pool_t` | the pool to use to allocate the new file. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_stat ( apr_finfo_t * finfo , const char * fname , apr_int32_t wanted , apr_pool_t * pool )
```

get the specified file's stats. The file is specified by filename, instead of using a pre-opened file.

**Native result:** `apr_status_t`.

note: If `APR_INCOMPLETE` is returned all the fields in `finfo` may
not be filled in, and you need to check the `finfo`->valid bitmask
to verify that what you're looking for is there.

**Call shape [`apr_stat`](../fs.lm2#L701):**

```lm2
fs\apr\stat(input_finfo input_fname input_wanted input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_info.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L215) · [apr_file_info.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L229)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fcd46e3fceb303d0"></a>
## `apr_strerror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statcode` | `apr_status_t` | The error code to get a string for. |
| `buf` | `@char` | A buffer to hold the error string. |
| `bufsize` | `apr_size_t` | Size of the buffer to hold the string. |

**LMX result type:** `@char`.

```c
APR_DECLARE ( char * ) apr_strerror ( apr_status_t statcode , char * buf , apr_size_t bufsize )
```

Return a human readable string describing the specified error.

**Native result:** `char *`.

**Call shape [`apr_strerror`](../os.lm2#L454):**

```lm2
os\apr\strerror(input_statcode input_buf input_bufsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_errno.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_errno.h#L46) · [apr_errno.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_errno.h#L52)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_179fb7f14ebef23d"></a>
## `apr_strfsize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `apr_off_t` | The size to format |
| `buf` | `@char` | The 5 byte text buffer (counting the trailing null) |

**LMX result type:** `@char`.

```c
APR_DECLARE ( char * ) apr_strfsize ( apr_off_t size , char * buf )
```

Format a binary size (magnitiudes are 2^10 rather than 10^3) from an apr_off_t, as bytes, K, M, T, etc, to a four character compacted human readable string. All negative sizes report ' - ', apr_strfsize only formats positive values.

**Result:** The buf passed to apr_strfsize()

**Call shape [`apr_strfsize`](../text.lm2#L266):**

```lm2
text\apr\strfsize(input_size input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_strings.h:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L364) · [apr_strings.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L372)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6e56d70812d582f8"></a>
## `apr_strftime`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `@char` | string to write to |
| `retsize` | `@apr_size_t` | The length of the returned string |
| `max` | `apr_size_t` | The maximum length of the string |
| `format` | `const_char_ptr` | The format for the time string |
| `tm` | `@apr_time_exp_t` | The time to convert |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_strftime ( char * s , apr_size_t * retsize , apr_size_t max , const char * format , apr_time_exp_t * tm )
```

Formats the exploded time according to the format specified

**Native result:** `apr_status_t`.

**Call shape [`apr_strftime`](../os.lm2#L13919):**

```lm2
os\time\apr\strftime(input_s input_retsize input_max input_format input_tm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_time.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L211) · [apr_time.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L219)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_632ed7047bb42203"></a>
## `apr_strnatcasecmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const_char_ptr` | The first string to compare |
| `b` | `const_char_ptr` | The second string to compare |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_strnatcasecmp ( char const * a , char const * b )
```

Do a natural order comparison of two strings ignoring the case of the strings.

**Result:** Either <0, 0, or >0.  If the first string is less than the second
this returns <0, if they are equivalent it returns 0, and if the
first string is greater than second string it retuns >0.

**Call shape [`apr_strnatcasecmp`](../text.lm2#L160):**

```lm2
text\apr\strnatcasecmp(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_strings.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L78) · [apr_strings.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L87)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f4e856cdebc56894"></a>
## `apr_strnatcmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const_char_ptr` | The first string to compare |
| `b` | `const_char_ptr` | The second string to compare |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_strnatcmp ( char const * a , char const * b )
```

Do a natural order comparison of two strings.

**Result:** Either <0, 0, or >0.  If the first string is less than the second
this returns <0, if they are equivalent it returns 0, and if the
first string is greater than second string it retuns >0.

**Call shape [`apr_strnatcmp`](../text.lm2#L169):**

```lm2
text\apr\strnatcmp(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_strings.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L68) · [apr_strings.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L76)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3dd159736f622e34"></a>
## `apr_strtoff`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `offset` | `@apr_off_t` | The value of the parsed string. |
| `buf` | `const_char_ptr` | The string to parse. It may contain optional whitespace, followed by an optional '+' (positive, default) or '-' (negative) character, followed by an optional '0x' prefix if base is 0 or 16, followed by numeric digits appropriate for base. |
| `end` | `@@char` | A pointer to the end of the valid character in buf. If not NULL, it is set to the first invalid character in buf. |
| `base` | `int` | A numeric base in the range between 2 and 36 inclusive, or 0.  If base is zero, buf will be treated as base ten unless its digits are prefixed with '0x', in which case it will be treated as base 16. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_strtoff ( apr_off_t * offset , const char * buf , char * * end , int base )
```

Convert a numeric string into an apr_off_t numeric value. *end breaks type safety; where *buf is const, *end needs to be declared as const in APR 2.0

**Native result:** `apr_status_t`.

**Call shape [`apr_strtoff`](../text.lm2#L585):**

```lm2
text\apr\strtoff(input_offset input_buf input_end input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_strings.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L319) · [apr_strings.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L335)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_512a8872340ea112"></a>
## `apr_strtoi64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const_char_ptr` | The string to parse. It may contain optional whitespace, followed by an optional '+' (positive, default) or '-' (negative) character, followed by an optional '0x' prefix if base is 0 or 16, followed by numeric digits appropriate for base. |
| `end` | `@@char` | A pointer to the end of the valid character in buf. If not NULL, it is set to the first invalid character in buf. |
| `base` | `int` | A numeric base in the range between 2 and 36 inclusive, or 0.  If base is zero, buf will be treated as base ten unless its digits are prefixed with '0x', in which case it will be treated as base 16. |

**LMX result type:** `apr_int64_t`.

```c
APR_DECLARE ( apr_int64_t ) apr_strtoi64 ( const char * buf , char * * end , int base )
```

parse a numeric string into a 64-bit numeric value

**Result:** The numeric value of the string.  On overflow, errno is set
to ERANGE.  On success, errno is set to 0.

**Call shape [`apr_strtoi64`](../text.lm2#L426):**

```lm2
text\apr\strtoi64(input_buf input_end input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_strings.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L338) · [apr_strings.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L353)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d47d5b4be968b85e"></a>
## `apr_strtok`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@char` | The string to separate; this should be specified on the first call to apr_strtok() for a given string, and NULL on subsequent calls. |
| `sep` | `const_char_ptr` | The set of delimiters |
| `last` | `@@char` | State saved by apr_strtok() between calls. |

**LMX result type:** `@char`.

```c
APR_DECLARE ( char * ) apr_strtok ( char * str , const char * sep , char * * last )
```

Split a string into separate null-terminated tokens. The tokens are delimited in the string by one or more characters from the sep argument.

**Result:** The next token from the string

note: the 'last' state points to the trailing NUL char of the final
token, otherwise it points to the character following the current
token (all successive or empty occurances of sep are skiped on the
subsequent call to apr_strtok).  Therefore it is possible to avoid
a strlen() determination, with the following logic;
toklen = last - retval; if (*last) --toklen;

**Call shape [`apr_strtok`](../text.lm2#L1145):**

```lm2
text\apr\strtok(input_str input_sep input_last)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_strings.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L230) · [apr_strings.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L247)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0b186a7aa0028107"></a>
## `apr_table_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@apr_table_t` | The table to add to |
| `key` | `const_char_ptr` | The key to use |
| `val` | `const_char_ptr` | The value to add. |

```c
APR_DECLARE ( void ) apr_table_add ( apr_table_t * t , const char * key , const char * val )
```

Add data to a table, regardless of whether there is another element with the same key. When adding data, this function makes a copy of both the key and the value.

**Native result:** `void`.

**Call shape [`apr_table_add`](../seq.lm2#L510):**

```lm2
seq\apr\table_add(input_t input_key input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L338) · [apr_tables.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L347)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1d86e2408ff87add"></a>
## `apr_table_addn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@apr_table_t` | The table to add to |
| `key` | `const_char_ptr` | The key to use |
| `val` | `const_char_ptr` | The value to add. |

```c
APR_DECLARE ( void ) apr_table_addn ( apr_table_t * t , const char * key , const char * val )
```

Add data to a table, regardless of whether there is another element with the same key. When adding data, this function does not make a copy of the key or the value, so care should be taken to ensure that the values will not change after they have been added.

**Native result:** `void`.

**Call shape [`apr_table_addn`](../seq.lm2#L520):**

```lm2
seq\apr\table_addn(input_t input_key input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L350) · [apr_tables.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L360)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_dc7a9d5abbebe46a"></a>
## `apr_table_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@apr_table_t` | The table to clear |

```c
APR_DECLARE ( void ) apr_table_clear ( apr_table_t * t )
```

Delete all of the elements from a table.

**Native result:** `void`.

**Call shape [`apr_table_clear`](../seq.lm2#L719):**

```lm2
seq\apr\table_clear(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L255) · [apr_tables.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L259)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_baf2ce631863eb23"></a>
## `apr_table_clone`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate the new table out of |
| `t` | `@const_apr_table_t` | The table to clone |

**LMX result type:** `@apr_table_t`.

```c
APR_DECLARE ( apr_table_t * ) apr_table_clone ( apr_pool_t * p , const apr_table_t * t )
```

Create a new table whose contents are deep copied from the given table. A deep copy operation copies all fields, and makes copies of dynamically allocated memory pointed to by the fields.

**Result:** A deep copy of the table passed in

**Call shape [`apr_table_clone`](../seq.lm2#L421):**

```lm2
seq\apr\table_clone(input_p input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L244) · [apr_tables.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L252)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c9b8fa503766bb28"></a>
## `apr_table_compress`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@apr_table_t` | Table. |
| `flags` | `uint` | APR_OVERLAP_TABLES_MERGE to merge, or APR_OVERLAP_TABLES_SET to overwrite, or APR_OVERLAP_TABLES_ADD to add |

```c
APR_DECLARE ( void ) apr_table_compress ( apr_table_t * t , unsigned flags )
```

Eliminate redundant entries in a table by either overwriting or merging duplicates.

When merging duplicates, the two values are concatenated,
separated by the string ", ".

**Native result:** `void`.

**Call shape [`apr_table_compress`](../seq.lm2#L586):**

```lm2
seq\apr\table_compress(input_t input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L488) · [apr_tables.h:499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L499)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ff482533b6a62fc5"></a>
## `apr_table_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate the new table out of |
| `t` | `@const_apr_table_t` | The table to copy |

**LMX result type:** `@apr_table_t`.

```c
APR_DECLARE ( apr_table_t * ) apr_table_copy ( apr_pool_t * p , const apr_table_t * t )
```

Create a new table and copy another table into it.

**Result:** A copy of the table passed in

warning: The table keys and respective values are not copied

**Call shape [`apr_table_copy`](../seq.lm2#L429):**

```lm2
seq\apr\table_copy(input_p input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L234) · [apr_tables.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L241)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_bd5e5f28cadf9be7"></a>
## `apr_table_do`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `comp` | `@apr_table_do_callback_fn_t` | The function to run |
| `rec` | `@` | The data to pass as the first argument to the function |
| `t` | `@const_apr_table_t` | The table to iterate over |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
APR_DECLARE_NONSTD ( int ) apr_table_do ( apr_table_do_callback_fn_t * comp , void * rec , const apr_table_t * t , ... ) __attribute__ ( ( sentinel ) )
```

Iterate over a table running the provided function once for every element in the table. The varargs array must be a list of zero or more (char *) keys followed by a NULL pointer. If zero keys are given, the `comp` function will be invoked for every element in the table. Otherwise, the function is invoked only for those elements matching the keys specified.

If an invocation of the `comp` function returns zero,
iteration will continue using the next specified key, if any.

... A varargs array of zero or more (char *) keys followed by NULL

**Result:** FALSE if one of the comp() iterations returned zero; TRUE if all
iterations returned non-zero

see: apr_table_do_callback_fn_t @see apr_table_vdo

**Call form `apr_table_do`:** variadic arguments require a finite typed specialization

Source: [apr_tables.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L388) · [apr_tables.h:407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L407)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_23f6e39c03c5bfdf"></a>
## `apr_table_elts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@const_apr_table_t` | The table |

**LMX result type:** `@const_apr_array_header_t`.

```c
APR_DECLARE ( const apr_array_header_t * ) apr_table_elts ( const apr_table_t * t )
```

Get the elements from a table.

**Result:** An array containing the contents of the table

**Call shape [`apr_table_elts`](../seq.lm2#L754):**

```lm2
seq\apr\table_elts(input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L93) · [apr_tables.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L98)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a57c5c75fb227616"></a>
## `apr_table_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@const_apr_table_t` | The table to search for the key |
| `key` | `const_char_ptr` | The key to search for (case does not matter) |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_table_get ( const apr_table_t * t , const char * key )
```

Get the value associated with a given key from the table. After this call, the data is still in the table.

**Result:** The value associated with the key, or NULL if the key does not exist.

**Call shape [`apr_table_get`](../seq.lm2#L600):**

```lm2
seq\apr\table_get(input_t input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L261) · [apr_tables.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L268)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_156197f95e4362cc"></a>
## `apr_table_getm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate the combined value from, if necessary |
| `t` | `@const_apr_table_t` | The table to search for the key |
| `key` | `const_char_ptr` | The key to search for (case does not matter) |

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_table_getm ( apr_pool_t * p , const apr_table_t * t , const char * key )
```

Get values associated with a given key from the table. If more than one value exists, return a comma separated list of values. After this call, the data is still in the table.

**Result:** The value associated with the key, or NULL if the key does not exist.

**Call shape [`apr_table_getm`](../seq.lm2#L446):**

```lm2
seq\apr\table_getm(input_p input_t input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L270) · [apr_tables.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L279)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_87a7fbc53448997b"></a>
## `apr_table_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate the pool out of |
| `nelts` | `int` | The number of elements in the initial table. |

**LMX result type:** `@apr_table_t`.

```c
APR_DECLARE ( apr_table_t * ) apr_table_make ( apr_pool_t * p , int nelts )
```

Make a new table.

**Result:** The new table.

warning: This table can only store text data

**Call shape [`apr_table_make`](../seq.lm2#L260):**

```lm2
seq\apr\table_make(input_p input_nelts)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L225) · [apr_tables.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L232)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_01847e0abbc1806d"></a>
## `apr_table_merge`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@apr_table_t` | The table to search for the data |
| `key` | `const_char_ptr` | The key to merge data for (case does not matter) |
| `val` | `const_char_ptr` | The data to add |

```c
APR_DECLARE ( void ) apr_table_merge ( apr_table_t * t , const char * key , const char * val )
```

Add data to a table by merging the value with data that has already been stored. The merging is done by concatenating the two values, separated by the string ", ". If the key is not found, then this function acts like apr_table_add()

**Native result:** `void`.

**Call shape [`apr_table_merge`](../seq.lm2#L530):**

```lm2
seq\apr\table_merge(input_t input_key input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L314) · [apr_tables.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L323)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_97036fed819452a9"></a>
## `apr_table_mergen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@apr_table_t` | The table to search for the data |
| `key` | `const_char_ptr` | The key to merge data for (case does not matter) |
| `val` | `const_char_ptr` | The data to add |

```c
APR_DECLARE ( void ) apr_table_mergen ( apr_table_t * t , const char * key , const char * val )
```

Add data to a table by merging the value with data that has already been stored. The merging is done by concatenating the two values, separated by the string ", ". If the key is not found, then this function acts like apr_table_addn()

**Native result:** `void`.

**Call shape [`apr_table_mergen`](../seq.lm2#L540):**

```lm2
seq\apr\table_mergen(input_t input_key input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L326) · [apr_tables.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L335)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b6d9e668c8bd83cb"></a>
## `apr_table_overlap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@apr_table_t` | The table to add the data to. |
| `b` | `@const_apr_table_t` | The table to iterate over, adding its data to table a |
| `flags` | `uint` | How to add the table to table a. One of: APR_OVERLAP_TABLES_SET Use apr_table_setn APR_OVERLAP_TABLES_MERGE Use apr_table_mergen APR_OVERLAP_TABLES_ADD Use apr_table_addn |

```c
APR_DECLARE ( void ) apr_table_overlap ( apr_table_t * a , const apr_table_t * b , unsigned flags )
```

Conceptually, apr_table_overlap does this:

apr_array_header_t *barr = apr_table_elts(b);
apr_table_entry_t *belt = (apr_table_entry_t *)barr->elts;
int i;

for (i = 0; i < barr->nelts; ++i) {
if (flags & APR_OVERLAP_TABLES_MERGE) {
apr_table_mergen(a, belt[i].key, belt[i].val);
}
else if (flags & APR_OVERLAP_TABLES_ADD) {
apr_table_addn(a, belt[i].key, belt[i].val);
}
else {
apr_table_setn(a, belt[i].key, belt[i].val);
}
}

Except that it is more efficient (less space and cpu-time) especially
when b has many elements.

Notice the assumptions on the keys and values in b -- they must be
in an ancestor of a's pool.  In practice b and a are usually from
the same pool.

**Native result:** `void`.

**Call shape [`apr_table_overlap`](../seq.lm2#L573):**

```lm2
seq\apr\table_overlap(input_a input_b input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L456) · [apr_tables.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L485) · [apr_tables.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L445) · [apr_tables.h:446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L446) · [apr_tables.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L447)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3d45fa020f8cf79a"></a>
## `apr_table_overlay`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to use for the new table |
| `overlay` | `@const_apr_table_t` | The first table to put in the new table |
| `base` | `@const_apr_table_t` | The table to add at the end of the new table |

**LMX result type:** `@apr_table_t`.

```c
APR_DECLARE ( apr_table_t * ) apr_table_overlay ( apr_pool_t * p , const apr_table_t * overlay , const apr_table_t * base )
```

Merge two tables into one new table.

**Result:** A new table containing all of the data from the two passed in

**Call shape [`apr_table_overlay`](../seq.lm2#L462):**

```lm2
seq\apr\table_overlay(input_p input_overlay input_base)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L363) · [apr_tables.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L370)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_456a6b06fd8aa13f"></a>
## `apr_table_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@apr_table_t` | The table to add the data to. |
| `key` | `const_char_ptr` | The key to use (case does not matter) |
| `val` | `const_char_ptr` | The value to add |

```c
APR_DECLARE ( void ) apr_table_set ( apr_table_t * t , const char * key , const char * val )
```

Add a key/value pair to a table. If another element already exists with the same key, this will overwrite the old data. When adding data, this function makes a copy of both the key and the value.

**Native result:** `void`.

**Call shape [`apr_table_set`](../seq.lm2#L549):**

```lm2
seq\apr\table_set(input_t input_key input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L282) · [apr_tables.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L291)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9ab1abdeab615ef7"></a>
## `apr_table_setn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@apr_table_t` | The table to add the data to. |
| `key` | `const_char_ptr` | The key to use (case does not matter) |
| `val` | `const_char_ptr` | The value to add |

```c
APR_DECLARE ( void ) apr_table_setn ( apr_table_t * t , const char * key , const char * val )
```

Add a key/value pair to a table. If another element already exists with the same key, this will overwrite the old data.

**Native result:** `void`.

warning: When adding data, this function does not make a copy of the key or
the value, so care should be taken to ensure that the values will
not change after they have been added..

**Call shape [`apr_table_setn`](../seq.lm2#L558):**

```lm2
seq\apr\table_setn(input_t input_key input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L294) · [apr_tables.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L304)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6464c2e6aeb95325"></a>
## `apr_table_unset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `@apr_table_t` | The table to remove data from |
| `key` | `const_char_ptr` | The key of the data being removed (case does not matter) |

```c
APR_DECLARE ( void ) apr_table_unset ( apr_table_t * t , const char * key )
```

Remove data from the table.

**Native result:** `void`.

**Call shape [`apr_table_unset`](../seq.lm2#L495):**

```lm2
seq\apr\table_unset(input_t input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L307) · [apr_tables.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L312)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_743bf60dc1c16323"></a>
## `apr_table_vdo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `comp` | `@apr_table_do_callback_fn_t` | The function to run |
| `rec` | `@` | The data to pass as the first argument to the function |
| `t` | `@const_apr_table_t` | The table to iterate over |
| `vp` | `va_list` | List of zero or more (char *) keys followed by NULL |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_table_vdo ( apr_table_do_callback_fn_t * comp , void * rec , const apr_table_t * t , va_list vp )
```

Iterate over a table running the provided function once for every element in the table. The `vp` varargs parameter must be a list of zero or more (char *) keys followed by a NULL pointer. If zero keys are given, the `comp` function will be invoked for every element in the table. Otherwise, the function is invoked only for those elements matching the keys specified.

If an invocation of the `comp` function returns zero,
iteration will continue using the next specified key, if any.

**Result:** FALSE if one of the comp() iterations returned zero; TRUE if all
iterations returned non-zero

see: apr_table_do_callback_fn_t @see apr_table_do

**Call shape [`apr_table_vdo`](../seq.lm2#L483):**

```lm2
seq\apr\table_vdo(input_comp input_rec input_t input_vp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_tables.h:414](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L414) · [apr_tables.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_tables.h#L433)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2fc657f8e04622e5"></a>
## `apr_temp_dir_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `temp_dir` | `const_char_ptr_ptr` | The temp directory. |
| `p` | `@apr_pool_t` | The pool to use for any necessary allocations. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_temp_dir_get ( const char * * temp_dir , apr_pool_t * p )
```

Find an existing directory suitable as a temporary storage location.

This function uses an algorithm to search for a directory that an
an application can use for temporary storage.

**Native result:** `apr_status_t`.

**Call shape [`apr_temp_dir_get`](../fs.lm2#L380):**

```lm2
fs\apr\temp_dir_get(input_temp_dir input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_file_io.h:987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L987) · [apr_file_io.h:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L996)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_e088ee009e819d70"></a>
## `apr_terminate`

### Arguments

No arguments.

```c
APR_DECLARE_NONSTD ( void ) apr_terminate ( void )
```

Tear down any APR internal data structures which aren't torn down automatically. apr_terminate must be called once for every call to apr_initialize() or apr_app_initialize(). An APR program must call this function at termination once it has stopped using APR services. The APR developers suggest using atexit(apr_terminate) to ensure this is called. When using APR from a language other than C that has problems with the calling convention, use apr_terminate2() instead.

**Native result:** `void`.

see: apr_terminate2

**Call shape [`apr_terminate`](../os.lm2#L1446):**

```lm2
os\apr\terminate()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [apr_general.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L202) · [apr_general.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L213)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0e010497c34f7c33"></a>
## `apr_terminate2`

### Arguments

No arguments.

```c
APR_DECLARE ( void ) apr_terminate2 ( void )
```

Tear down any APR internal data structures which aren't torn down automatically, same as apr_terminate() An APR program must call either the apr_terminate() or apr_terminate2 function once it it has finished using APR services. The APR developers suggest using `atexit`(apr_terminate) to ensure this is done. apr_terminate2 exists to allow non-c language apps to tear down apr, while apr_terminate() is recommended from c language applications.

**Native result:** `void`.

**Call shape [`apr_terminate2`](../os.lm2#L1455):**

```lm2
os\apr\terminate2()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [apr_general.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L215) · [apr_general.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L224)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4a4f0d687a25bb69"></a>
## `apr_thread_cond_broadcast`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cond` | `@apr_thread_cond_t` | the condition variable on which to produce the broadcast. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_cond_broadcast ( apr_thread_cond_t * cond )
```

Signals all threads blocking on the given condition variable. Each thread that was signaled is then scheduled to wake up and acquire the associated mutex. This will happen in a serialized manner. If no threads are waiting on the condition variable, nothing happens.

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_cond_broadcast`](../os.lm2#L9860):**

```lm2
os\thread\apr\thread_cond_broadcast(input_cond)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_cond.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L110) · [apr_thread_cond.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L117)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_658f656c34840ce4"></a>
## `apr_thread_cond_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cond` | `@@apr_thread_cond_t` | the memory address where the newly created condition variable will be stored. |
| `pool` | `@apr_pool_t` | the pool from which to allocate the condition. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_cond_create ( apr_thread_cond_t * * cond , apr_pool_t * pool )
```

Create and initialize a condition variable that can be used to signal and schedule threads in a single process.

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_cond_create`](../os.lm2#L9376):**

```lm2
os\thread\apr\thread_cond_create(input_cond input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_cond.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L52) · [apr_thread_cond.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L59)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9ad0c362b679e0a7"></a>
## `apr_thread_cond_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cond` | `@apr_thread_cond_t` | the condition variable to destroy. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_cond_destroy ( apr_thread_cond_t * cond )
```

Destroy the condition variable and free the associated memory.

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_cond_destroy`](../os.lm2#L9866):**

```lm2
os\thread\apr\thread_cond_destroy(input_cond)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_cond.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L119) · [apr_thread_cond.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L123)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5a0176a86e5dc358"></a>
## `apr_thread_cond_signal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cond` | `@apr_thread_cond_t` | the condition variable on which to produce the signal. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_cond_signal ( apr_thread_cond_t * cond )
```

Signals a single thread, if one exists, that is blocking on the given condition variable. That thread is then scheduled to wake up and acquire the associated mutex. Although it is not required, if predictable scheduling is desired, that mutex must be locked while calling this function. If no threads are waiting on the condition variable, nothing happens.

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_cond_signal`](../os.lm2#L9874):**

```lm2
os\thread\apr\thread_cond_signal(input_cond)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_cond.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L100) · [apr_thread_cond.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L108)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_8dee70d327cfd42e"></a>
## `apr_thread_cond_timedwait`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cond` | `@apr_thread_cond_t` | the condition variable on which to block. |
| `mutex` | `@apr_thread_mutex_t` | the mutex that must be locked upon entering this function, is released while the thread is asleep, and is again acquired before returning from this function. |
| `timeout` | `apr_interval_time_t` | The amount of time in microseconds to wait. This is a maximum, not a minimum. If the condition is signaled, we will wake up before this time, otherwise the error APR_TIMEUP is returned. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_cond_timedwait ( apr_thread_cond_t * cond , apr_thread_mutex_t * mutex , apr_interval_time_t timeout )
```

Put the active calling thread to sleep until signaled to wake up or the timeout is reached. Each condition variable must be associated with a mutex, and that mutex must be locked before calling this function, or the behavior will be undefined. As the calling thread is put to sleep, the given mutex will be simultaneously released; and as this thread wakes up the lock is again simultaneously acquired.

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_cond_timedwait`](../os.lm2#L9149):**

```lm2
os\thread\apr\thread_cond_timedwait(input_cond input_mutex input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_cond.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L80) · [apr_thread_cond.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L96)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_bf894035f4d34ff3"></a>
## `apr_thread_cond_wait`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cond` | `@apr_thread_cond_t` | the condition variable on which to block. |
| `mutex` | `@apr_thread_mutex_t` | the mutex that must be locked upon entering this function, is released while the thread is asleep, and is again acquired before returning from this function. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_cond_wait ( apr_thread_cond_t * cond , apr_thread_mutex_t * mutex )
```

Put the active calling thread to sleep until signaled to wake up. Each condition variable must be associated with a mutex, and that mutex must be locked before calling this function, or the behavior will be undefined. As the calling thread is put to sleep, the given mutex will be simultaneously released; and as this thread wakes up the lock is again simultaneously acquired. Spurious wakeups may occur. Before and after every call to wait on a condition variable, the caller should test whether the condition is already met.

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_cond_wait`](../os.lm2#L9129):**

```lm2
os\thread\apr\thread_cond_wait(input_cond input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_cond.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L62) · [apr_thread_cond.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L77)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Monitor (synchronization)](https://en.wikipedia.org/wiki/Monitor_%28synchronization%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6b17f758e8e883ed"></a>
## `apr_thread_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `new_thread` | `@@apr_thread_t` | The newly created thread handle. |
| `attr` | `@apr_threadattr_t` | The threadattr to use to determine how to create the thread |
| `func` | `apr_thread_start_t` | The function to start the new thread in |
| `data` | `@` | Any data to be passed to the starting function |
| `cont` | `@apr_pool_t` | The pool to use |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_create ( apr_thread_t * * new_thread , apr_threadattr_t * attr , apr_thread_start_t func , void * data , apr_pool_t * cont )
```

Create a new thread of execution

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_create`](../os.lm2#L9438):**

```lm2
os\thread\apr\thread_create(input_new_thread input_attr input_func input_data input_cont)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L259) · [apr_thread_proc.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L267)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5a67951d8b140ad3"></a>
## `apr_thread_data_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@@` | The user data associated with the thread. |
| `key` | `const_char_ptr` | The key to associate with the data |
| `thread` | `@apr_thread_t` | The currently open thread. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_data_get ( void * * data , const char * key , apr_thread_t * thread )
```

Return user data associated with the current thread.

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_data_get`](../os.lm2#L9244):**

```lm2
os\thread\apr\thread_data_get(input_data input_key input_thread)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L320) · [apr_thread_proc.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L326)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_5c70efbbafb566f7"></a>
## `apr_thread_data_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | The user data to associate with the thread. |
| `key` | `const_char_ptr` | The key to use for associating the data with the thread |
| `cleanup` | `apr_thread_data_set_cleanup_callback` | The cleanup routine to use when the thread is destroyed. |
| `thread` | `@apr_thread_t` | The currently open thread. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_data_set ( void * data , const char * key , apr_status_t ( * cleanup ) ( void * ) , apr_thread_t * thread )
```

Set user data associated with the current thread.

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_data_set`](../os.lm2#L8710):**

```lm2
os\thread\apr\thread_data_set(input_data input_key input_cleanup input_thread)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L329) · [apr_thread_proc.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L336)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_203b7ce3ab50e361"></a>
## `apr_thread_detach`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thd` | `@apr_thread_t` | The thread to detach |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_detach ( apr_thread_t * thd )
```

detach a thread

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_detach`](../os.lm2#L9968):**

```lm2
os\thread\apr\thread_detach(input_thd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L314) · [apr_thread_proc.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L318)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_24d080d7da64b67d"></a>
## `apr_thread_exit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thd` | `@apr_thread_t` | The thread to stop |
| `retval` | `apr_status_t` | The return value to pass back to any thread that cares |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_exit ( apr_thread_t * thd , apr_status_t retval )
```

stop the current thread

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_exit`](../os.lm2#L9191):**

```lm2
os\thread\apr\thread_exit(input_thd input_retval)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L272) · [apr_thread_proc.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L277)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_d7b205692d049219"></a>
## `apr_thread_join`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `retval` | `@apr_status_t` | The return value from the dead thread. |
| `thd` | `@apr_thread_t` | The thread to join |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_join ( apr_status_t * retval , apr_thread_t * thd )
```

block until the desired thread stops executing.

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_join`](../os.lm2#L9112):**

```lm2
os\thread\apr\thread_join(input_retval input_thd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L280) · [apr_thread_proc.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L285)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_dfc91ed87e6c0e90"></a>
## `apr_thread_mutex_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@@apr_thread_mutex_t` | the memory address where the newly created mutex will be stored. |
| `flags` | `uint` | Or'ed value of:  APR_THREAD_MUTEX_DEFAULT   platform-optimal lock behavior. APR_THREAD_MUTEX_NESTED    enable nested (recursive) locks. APR_THREAD_MUTEX_UNNESTED  disable nested locks (non-recursive). |
| `pool` | `@apr_pool_t` | the pool from which to allocate the mutex. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_mutex_create ( apr_thread_mutex_t * * mutex , unsigned int flags , apr_pool_t * pool )
```

Create and initialize a mutex that can be used to synchronize threads.

**Native result:** `apr_status_t`.

warning: Be cautious in using APR_THREAD_MUTEX_DEFAULT.  While this is the
most optimal mutex based on a given platform's performance characteristics,
it will behave as either a nested or an unnested lock.

**Call shape [`apr_thread_mutex_create`](../os.lm2#L9393):**

```lm2
os\thread\apr\thread_mutex_create(input_mutex input_flags input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_mutex.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L52) · [apr_thread_mutex.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L67)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_b1f44a2b523467e6"></a>
## `apr_thread_mutex_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@apr_thread_mutex_t` | the mutex to destroy. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_mutex_destroy ( apr_thread_mutex_t * mutex )
```

Destroy the mutex and free the memory associated with the lock.

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_mutex_destroy`](../os.lm2#L9885):**

```lm2
os\thread\apr\thread_mutex_destroy(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_mutex.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L103) · [apr_thread_mutex.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L107)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_00d9f6a1d3377d42"></a>
## `apr_thread_mutex_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@apr_thread_mutex_t` | the mutex on which to acquire the lock. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_mutex_lock ( apr_thread_mutex_t * mutex )
```

Acquire the lock for the given mutex. If the mutex is already locked, the current thread will be put to sleep until the lock becomes available.

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_mutex_lock`](../os.lm2#L9892):**

```lm2
os\thread\apr\thread_mutex_lock(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_mutex.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L70) · [apr_thread_mutex.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L75)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c26720ecf799ffc5"></a>
## `apr_thread_mutex_timedlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@apr_thread_mutex_t` | the mutex on which to attempt the lock acquiring. |
| `timeout` | `apr_interval_time_t` | the relative timeout (microseconds). |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_mutex_timedlock ( apr_thread_mutex_t * mutex , apr_interval_time_t timeout )
```

Attempt to acquire the lock for the given mutex until timeout expires. If the acquisition time outs, the call returns with APR_TIMEUP.

**Native result:** `apr_status_t`.

note: A timeout negative or nul means immediate attempt, returning
APR_TIMEUP without blocking if it the lock is already acquired.

**Call shape [`apr_thread_mutex_timedlock`](../os.lm2#L9163):**

```lm2
os\thread\apr\thread_mutex_timedlock(input_mutex input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_mutex.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L86) · [apr_thread_mutex.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L94)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0afb38cf3b106506"></a>
## `apr_thread_mutex_trylock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@apr_thread_mutex_t` | the mutex on which to attempt the lock acquiring. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_mutex_trylock ( apr_thread_mutex_t * mutex )
```

Attempt to acquire the lock for the given mutex. If the mutex has already been acquired, the call returns immediately with APR_EBUSY. Note: it is important that the APR_STATUS_IS_EBUSY(s) macro be used to determine if the return value was APR_EBUSY, for portability reasons.

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_mutex_trylock`](../os.lm2#L9900):**

```lm2
os\thread\apr\thread_mutex_trylock(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_mutex.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L77) · [apr_thread_mutex.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L84)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0116a22d236ed4c5"></a>
## `apr_thread_mutex_unlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@apr_thread_mutex_t` | the mutex from which to release the lock. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_mutex_unlock ( apr_thread_mutex_t * mutex )
```

Release the lock for the given mutex.

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_mutex_unlock`](../os.lm2#L9906):**

```lm2
os\thread\apr\thread_mutex_unlock(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_mutex.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L97) · [apr_thread_mutex.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L101)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_553093cfd65cd4d7"></a>
## `apr_thread_once`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `control` | `@apr_thread_once_t` | The control variable.  The same variable should be passed in each time the function is tried to be called.  This is how the underlying functions determine if the function has ever been called before. |
| `func` | `apr_thread_once_func_callback` | The function to call. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_once ( apr_thread_once_t * control , void ( * func ) ( void ) )
```

Run the specified function one time, regardless of how many threads call it.

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_once`](../os.lm2#L9178):**

```lm2
os\thread\apr\thread_once(input_control input_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L302) · [apr_thread_proc.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L311)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3c7cbb51d4bdf87a"></a>
## `apr_thread_once_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `control` | `@@apr_thread_once_t` | The control variable to initialize |
| `p` | `@apr_pool_t` | The pool to allocate data from. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_once_init ( apr_thread_once_t * * control , apr_pool_t * p )
```

Initialize the control variable for apr_thread_once. If this isn't called, apr_initialize won't work.

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_once_init`](../os.lm2#L9406):**

```lm2
os\thread\apr\thread_once_init(input_control input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L293) · [apr_thread_proc.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L299)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_437ba53d5061ce11"></a>
## `apr_thread_rwlock_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rwlock` | `@@apr_thread_rwlock_t` | the memory address where the newly created readwrite lock will be stored. |
| `pool` | `@apr_pool_t` | the pool from which to allocate the mutex. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_rwlock_create ( apr_thread_rwlock_t * * rwlock , apr_pool_t * pool )
```

Create and initialize a read-write lock that can be used to synchronize threads.

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_rwlock_create`](../os.lm2#L9419):**

```lm2
os\thread\apr\thread_rwlock_create(input_rwlock input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_rwlock.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L53) · [apr_thread_rwlock.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L60)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3169cadf575645d8"></a>
## `apr_thread_rwlock_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rwlock` | `@apr_thread_rwlock_t` | the rwlock to destroy. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_rwlock_destroy ( apr_thread_rwlock_t * rwlock )
```

Destroy the read-write lock and free the associated memory.

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_rwlock_destroy`](../os.lm2#L9917):**

```lm2
os\thread\apr\thread_rwlock_destroy(input_rwlock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_rwlock.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L109) · [apr_thread_rwlock.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L113)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ee94d01ba0b043c7"></a>
## `apr_thread_rwlock_rdlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rwlock` | `@apr_thread_rwlock_t` | the read-write lock on which to acquire the shared read. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_rwlock_rdlock ( apr_thread_rwlock_t * rwlock )
```

Acquire a shared-read lock on the given read-write lock. This will allow multiple threads to enter the same critical section while they have acquired the read lock.

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_rwlock_rdlock`](../os.lm2#L9924):**

```lm2
os\thread\apr\thread_rwlock_rdlock(input_rwlock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_rwlock.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L62) · [apr_thread_rwlock.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L68)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2f8f2e4250b44774"></a>
## `apr_thread_rwlock_tryrdlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rwlock` | `@apr_thread_rwlock_t` | the rwlock on which to attempt the shared read. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_rwlock_tryrdlock ( apr_thread_rwlock_t * rwlock )
```

Attempt to acquire the shared-read lock on the given read-write lock. This is the same as apr_thread_rwlock_rdlock(), only that the function fails if there is another thread holding the write lock, or if there are any write threads blocking on the lock. If the function fails for this case, APR_EBUSY will be returned. Note: it is important that the APR_STATUS_IS_EBUSY(s) macro be used to determine if the return value was APR_EBUSY, for portability reasons.

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_rwlock_tryrdlock`](../os.lm2#L9933):**

```lm2
os\thread\apr\thread_rwlock_tryrdlock(input_rwlock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_rwlock.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L70) · [apr_thread_rwlock.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L80)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9215c67bb1aa4bc7"></a>
## `apr_thread_rwlock_trywrlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rwlock` | `@apr_thread_rwlock_t` | the rwlock on which to attempt the exclusive write. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_rwlock_trywrlock ( apr_thread_rwlock_t * rwlock )
```

Attempt to acquire the exclusive-write lock on the given read-write lock. This is the same as apr_thread_rwlock_wrlock(), only that the function fails if there is any other thread holding the lock (for reading or writing), in which case the function will return APR_EBUSY. Note: it is important that the APR_STATUS_IS_EBUSY(s) macro be used to determine if the return value was APR_EBUSY, for portability reasons.

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_rwlock_trywrlock`](../os.lm2#L9942):**

```lm2
os\thread\apr\thread_rwlock_trywrlock(input_rwlock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_rwlock.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L91) · [apr_thread_rwlock.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L100)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1f3200c267743e08"></a>
## `apr_thread_rwlock_unlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rwlock` | `@apr_thread_rwlock_t` | the read-write lock to be released (unlocked). |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_rwlock_unlock ( apr_thread_rwlock_t * rwlock )
```

Release either the read or write lock currently held by the calling thread associated with the given read-write lock.

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_rwlock_unlock`](../os.lm2#L9949):**

```lm2
os\thread\apr\thread_rwlock_unlock(input_rwlock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_rwlock.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L102) · [apr_thread_rwlock.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L107)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c92499534570acd4"></a>
## `apr_thread_rwlock_wrlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rwlock` | `@apr_thread_rwlock_t` | the read-write lock on which to acquire the exclusive write. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_thread_rwlock_wrlock ( apr_thread_rwlock_t * rwlock )
```

Acquire an exclusive-write lock on the given read-write lock. This will allow only one single thread to enter the critical sections. If there are any threads currently holding the read-lock, this thread is put to sleep until it can have exclusive access to the lock.

**Native result:** `apr_status_t`.

**Call shape [`apr_thread_rwlock_wrlock`](../os.lm2#L9957):**

```lm2
os\thread\apr\thread_rwlock_wrlock(input_rwlock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_rwlock.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L82) · [apr_thread_rwlock.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L89)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_762411f74a110ec3"></a>
## `apr_thread_yield`

### Arguments

No arguments.

```c
APR_DECLARE ( void ) apr_thread_yield ( void )
```

force the current thread to yield the processor

**Native result:** `void`.

**Call shape [`apr_thread_yield`](../os.lm2#L9687):**

```lm2
os\thread\apr\thread_yield()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [apr_thread_proc.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L288) · [apr_thread_proc.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L291)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0360965bfc86e0de"></a>
## `apr_threadattr_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `new_attr` | `@@apr_threadattr_t` | The newly created threadattr. |
| `cont` | `@apr_pool_t` | The pool to use |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_threadattr_create ( apr_threadattr_t * * new_attr , apr_pool_t * cont )
```

Create and initialize a new threadattr variable

**Native result:** `apr_status_t`.

**Call shape [`apr_threadattr_create`](../os.lm2#L9451):**

```lm2
os\thread\apr\threadattr_create(input_new_attr input_cont)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L214) · [apr_thread_proc.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L219)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4f581a6bcc874e5f"></a>
## `apr_threadattr_detach_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attr` | `@apr_threadattr_t` | The threadattr to reference |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_threadattr_detach_get ( apr_threadattr_t * attr )
```

Get the detach state for this threadattr.

**Result:** APR_DETACH if threads are to be detached, or APR_NOTDETACH
if threads are to be joinable.

**Call shape [`apr_threadattr_detach_get`](../os.lm2#L9980):**

```lm2
os\thread\apr\threadattr_detach_get(input_attr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L230) · [apr_thread_proc.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L236)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_920e659408179403"></a>
## `apr_threadattr_detach_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attr` | `@apr_threadattr_t` | The threadattr to affect |
| `on` | `apr_int32_t` | Non-zero if detached threads should be created. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_threadattr_detach_set ( apr_threadattr_t * attr , apr_int32_t on )
```

Set if newly created threads should be created in detached state.

**Native result:** `apr_status_t`.

**Call shape [`apr_threadattr_detach_set`](../os.lm2#L9204):**

```lm2
os\thread\apr\threadattr_detach_set(input_attr input_on)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L222) · [apr_thread_proc.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L227)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7abd52b8140a5e6c"></a>
## `apr_threadattr_guardsize_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attr` | `@apr_threadattr_t` | The threadattr to affect |
| `guardsize` | `apr_size_t` | The stack guard area size in bytes |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_threadattr_guardsize_set ( apr_threadattr_t * attr , apr_size_t guardsize )
```

Set the stack guard area size of newly created threads.

**Native result:** `apr_status_t`.

note: Thread library implementations commonly use a "guard area"
after each thread's stack which is not readable or writable such that
stack overflows cause a segfault; this consumes e.g. 4K of memory
and increases memory management overhead.  Setting the guard area
size to zero hence trades off reliable behaviour on stack overflow
for performance.

**Call shape [`apr_threadattr_guardsize_set`](../os.lm2#L9217):**

```lm2
os\thread\apr\threadattr_guardsize_set(input_attr input_guardsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L246) · [apr_thread_proc.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L256)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_6a03d3c14887632a"></a>
## `apr_threadattr_stacksize_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `attr` | `@apr_threadattr_t` | The threadattr to affect |
| `stacksize` | `apr_size_t` | The stack size in bytes |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_threadattr_stacksize_set ( apr_threadattr_t * attr , apr_size_t stacksize )
```

Set the stack size of newly created threads.

**Native result:** `apr_status_t`.

**Call shape [`apr_threadattr_stacksize_set`](../os.lm2#L9229):**

```lm2
os\thread\apr\threadattr_stacksize_set(input_attr input_stacksize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L238) · [apr_thread_proc.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L243)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_59f79af9b9425f6b"></a>
## `apr_threadkey_data_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@@` | The user data associated with the threadkey. |
| `key` | `const_char_ptr` | The key associated with the data |
| `threadkey` | `@apr_threadkey_t` | The currently open threadkey. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_threadkey_data_get ( void * * data , const char * key , apr_threadkey_t * threadkey )
```

Return the pool associated with the current threadkey.

**Native result:** `apr_status_t`.

**Call shape [`apr_threadkey_data_get`](../os.lm2#L9259):**

```lm2
os\thread\apr\threadkey_data_get(input_data input_key input_threadkey)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L372) · [apr_thread_proc.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L378)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f85de2d81b2fafaf"></a>
## `apr_threadkey_data_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | The data to set. |
| `key` | `const_char_ptr` | The key to associate with the data. |
| `cleanup` | `apr_threadkey_data_set_cleanup_callback` | The cleanup routine to use when the file is destroyed. |
| `threadkey` | `@apr_threadkey_t` | The currently open threadkey. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_threadkey_data_set ( void * data , const char * key , apr_status_t ( * cleanup ) ( void * ) , apr_threadkey_t * threadkey )
```

Return the pool associated with the current threadkey.

**Native result:** `apr_status_t`.

**Call shape [`apr_threadkey_data_set`](../os.lm2#L8727):**

```lm2
os\thread\apr\threadkey_data_set(input_data input_key input_cleanup input_threadkey)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L381) · [apr_thread_proc.h:388](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L388)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7b179646dba6cb5d"></a>
## `apr_threadkey_private_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `@@apr_threadkey_t` | The thread private handle. |
| `dest` | `apr_threadkey_private_create_dest_callback` | The destructor to use when freeing the private memory. |
| `cont` | `@apr_pool_t` | The pool to use |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_threadkey_private_create ( apr_threadkey_t * * key , void ( * dest ) ( void * ) , apr_pool_t * cont )
```

Create and initialize a new thread private address space

**Native result:** `apr_status_t`.

**Call shape [`apr_threadkey_private_create`](../os.lm2#L9466):**

```lm2
os\thread\apr\threadkey_private_create(input_key input_dest input_cont)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L340) · [apr_thread_proc.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L346)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7d1f8af118e375d1"></a>
## `apr_threadkey_private_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `@apr_threadkey_t` | The handle for the desired thread private memory |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_threadkey_private_delete ( apr_threadkey_t * key )
```

Free the thread private memory

**Native result:** `apr_status_t`.

**Call shape [`apr_threadkey_private_delete`](../os.lm2#L9991):**

```lm2
os\thread\apr\threadkey_private_delete(input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L366) · [apr_thread_proc.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L370)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_970c41216e7f1c24"></a>
## `apr_threadkey_private_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `new_mem` | `@@` | The data stored in private memory |
| `key` | `@apr_threadkey_t` | The handle for the desired thread private memory |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_threadkey_private_get ( void * * new_mem , apr_threadkey_t * key )
```

Get a pointer to the thread private memory

**Native result:** `apr_status_t`.

**Call shape [`apr_threadkey_private_get`](../os.lm2#L9272):**

```lm2
os\thread\apr\threadkey_private_get(input_new_mem input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L350) · [apr_thread_proc.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L355)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_1c58d2c71405ed84"></a>
## `apr_threadkey_private_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `priv` | `@` | The data to be stored in private memory |
| `key` | `@apr_threadkey_t` | The handle for the desired thread private memory |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_threadkey_private_set ( void * priv , apr_threadkey_t * key )
```

Set the data to be stored in thread private memory

**Native result:** `apr_status_t`.

**Call shape [`apr_threadkey_private_set`](../os.lm2#L8740):**

```lm2
os\thread\apr\threadkey_private_set(input_priv input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_thread_proc.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L358) · [apr_thread_proc.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L363)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4e36f93219853dcb"></a>
## `apr_time_ansi_put`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@apr_time_t` | the resulting apr_time_t |
| `input` | `time_t` | the time_t to convert |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_time_ansi_put ( apr_time_t * result , time_t input )
```

Convert an ansi time_t to an apr_time_t

**Native result:** `apr_status_t`.

**Call shape [`apr_time_ansi_put`](../os.lm2#L13877):**

```lm2
os\time\apr\time_ansi_put(input_result input_input)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_time.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L125) · [apr_time.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L130)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ed2162fe7a0e0f9e"></a>
## `apr_time_clock_hires`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to associate the finer clock resolution |

```c
APR_DECLARE ( void ) apr_time_clock_hires ( apr_pool_t * p )
```

Improve the clock resolution for the lifetime of the given pool. Generally this is only desirable on benchmarking and other very time-sensitive applications, and has no impact on most platforms.

**Native result:** `void`.

**Call shape [`apr_time_clock_hires`](../os.lm2#L13940):**

```lm2
os\time\apr\time_clock_hires(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_time.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L223) · [apr_time.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L229)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_fc31fd26b23c19cf"></a>
## `apr_time_exp_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@apr_time_t` | the resulting imploded time |
| `input` | `@apr_time_exp_t` | the input exploded time |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_time_exp_get ( apr_time_t * result , apr_time_exp_t * input )
```

Convert time value from human readable format to a numeric apr_time_t (elapsed microseconds since the epoch).

**Native result:** `apr_status_t`.

**Call shape [`apr_time_exp_get`](../os.lm2#L13857):**

```lm2
os\time\apr\time_exp_get(input_result input_input)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_time.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L160) · [apr_time.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L166)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_adc89d8f25415d8c"></a>
## `apr_time_exp_gmt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@apr_time_exp_t` | the exploded time |
| `input` | `apr_time_t` | the time to explode |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_time_exp_gmt ( apr_time_exp_t * result , apr_time_t input )
```

Convert a time to its human readable components (GMT).

**Native result:** `apr_status_t`.

**Call shape [`apr_time_exp_gmt`](../os.lm2#L13822):**

```lm2
os\time\apr\time_exp_gmt(input_result input_input)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_time.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L144) · [apr_time.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L149)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_0f84c73a934ea3e9"></a>
## `apr_time_exp_gmt_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@apr_time_t` | the resulting imploded time |
| `input` | `@apr_time_exp_t` | the input exploded time |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_time_exp_gmt_get ( apr_time_t * result , apr_time_exp_t * input )
```

Convert time value from human readable format to a numeric apr_time_t that always represents GMT.

**Native result:** `apr_status_t`.

**Call shape [`apr_time_exp_gmt_get`](../os.lm2#L13864):**

```lm2
os\time\apr\time_exp_gmt_get(input_result input_input)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_time.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L169) · [apr_time.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L175)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_f0d846bd4809ec2f"></a>
## `apr_time_exp_lt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@apr_time_exp_t` | the exploded time |
| `input` | `apr_time_t` | the time to explode |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_time_exp_lt ( apr_time_exp_t * result , apr_time_t input )
```

Convert a time to its human readable components in the local timezone.

**Native result:** `apr_status_t`.

**Call shape [`apr_time_exp_lt`](../os.lm2#L13829):**

```lm2
os\time\apr\time_exp_lt(input_result input_input)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_time.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L152) · [apr_time.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L157)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_84a38d165422abb1"></a>
## `apr_time_exp_tz`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@apr_time_exp_t` | the exploded time |
| `input` | `apr_time_t` | the time to explode |
| `offs` | `apr_int32_t` | the number of seconds offset to apply |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_time_exp_tz ( apr_time_exp_t * result , apr_time_t input , apr_int32_t offs )
```

Convert a time to its human readable components using an offset from GMT.

**Native result:** `apr_status_t`.

**Call shape [`apr_time_exp_tz`](../os.lm2#L13844):**

```lm2
os\time\apr\time_exp_tz(input_result input_input input_offs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_time.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L133) · [apr_time.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L140)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_ec5bf39100b0e76b"></a>
## `apr_time_now`

### Arguments

No arguments.

**LMX result type:** `apr_time_t`.

```c
APR_DECLARE ( apr_time_t ) apr_time_now ( void )
```

**Result:** the current time

**Call shape [`apr_time_now`](../os.lm2#L13929):**

```lm2
os\time\apr\time_now()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [apr_time.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L84) · [apr_time.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_time.h#L87)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3ee8a3f6ef50feaa"></a>
## `apr_tokenize_to_argv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg_str` | `const_char_ptr` | The arguments to convert |
| `argv_out` | `@@@char` | Output location.  This is a pointer to an array of strings. |
| `token_context` | `@apr_pool_t` | Pool to use. |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_tokenize_to_argv ( const char * arg_str , char * * * argv_out , apr_pool_t * token_context )
```

Convert the arguments to a program from one string to an array of strings terminated by a NULL pointer

**Native result:** `apr_status_t`.

**Call shape [`apr_tokenize_to_argv`](../text.lm2#L441):**

```lm2
text\apr\tokenize_to_argv(input_arg_str input_argv_out input_token_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_strings.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L219) · [apr_strings.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L226)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_54bf12fa39f833ac"></a>
## `apr_uid_compare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `left` | `apr_uid_t` | One uid to test |
| `right` | `apr_uid_t` | Another uid to test |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_uid_compare ( apr_uid_t left , apr_uid_t right )
```

Compare two user identifiers for equality. This function is available only if APR_HAS_USER is defined.

**Result:** APR_SUCCESS if the apr_uid_t structures identify the same user,
APR_EMISMATCH if not, APR_BADARG if an apr_uid_t is invalid.

**Call shape [`apr_uid_compare`](../os.lm2#L406):**

```lm2
os\apr\uid_compare(input_left input_right)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_user.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L102) · [apr_user.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L111)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9c32122c6786e730"></a>
## `apr_uid_current`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `userid` | `@apr_uid_t` | Returns the user id |
| `groupid` | `@apr_gid_t` | Returns the user's group id |
| `p` | `@apr_pool_t` | The pool from which to allocate working space |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_uid_current ( apr_uid_t * userid , apr_gid_t * groupid , apr_pool_t * p )
```

Get the userid (and groupid) of the calling process This function is available only if APR_HAS_USER is defined.

**Native result:** `apr_status_t`.

**Call shape [`apr_uid_current`](../os.lm2#L1034):**

```lm2
os\apr\uid_current(input_userid input_groupid input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_user.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L59) · [apr_user.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L66)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_16bfe2587ea0333e"></a>
## `apr_uid_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `userid` | `@apr_uid_t` | Returns the user id |
| `groupid` | `@apr_gid_t` | Returns the user's group id |
| `username` | `const_char_ptr` | The username to look up |
| `p` | `@apr_pool_t` | The pool from which to allocate working space |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_uid_get ( apr_uid_t * userid , apr_gid_t * groupid , const char * username , apr_pool_t * p )
```

Get the userid (and groupid) for the specified username This function is available only if APR_HAS_USER is defined.

**Native result:** `apr_status_t`.

**Call shape [`apr_uid_get`](../os.lm2#L1019):**

```lm2
os\apr\uid_get(input_userid input_groupid input_username input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_user.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L80) · [apr_user.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L88)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_66f78dd68d01cb06"></a>
## `apr_uid_homepath_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dirname` | `@@char` | Pointer to new string containing directory name (on output) |
| `username` | `const_char_ptr` | The named user |
| `p` | `@apr_pool_t` | The pool from which to allocate the string |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_uid_homepath_get ( char * * dirname , const char * username , apr_pool_t * p )
```

Get the home directory for the named user This function is available only if APR_HAS_USER is defined.

**Native result:** `apr_status_t`.

**Call shape [`apr_uid_homepath_get`](../os.lm2#L1378):**

```lm2
os\apr\uid_homepath_get(input_dirname input_username input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_user.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L91) · [apr_user.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L98)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_3dca7d36c50bc847"></a>
## `apr_uid_name_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `username` | `@@char` | Pointer to new string containing user name (on output) |
| `userid` | `apr_uid_t` | The userid |
| `p` | `@apr_pool_t` | The pool from which to allocate the string |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_uid_name_get ( char * * username , apr_uid_t userid , apr_pool_t * p )
```

Get the user name for a specified userid This function is available only if APR_HAS_USER is defined.

**Native result:** `apr_status_t`.

**Call shape [`apr_uid_name_get`](../os.lm2#L1363):**

```lm2
os\apr\uid_name_get(input_username input_userid input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_user.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L70) · [apr_user.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_user.h#L77)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_a15ab67580cd2856"></a>
## `apr_unescape_entity`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `unescaped` | `@char` | Optional buffer to write the encoded string, can be NULL |
| `str` | `const_char_ptr` | The original string |
| `slen` | `apr_ssize_t` | The length of the original string, or APR_ESCAPE_STRING |
| `len` | `@apr_size_t` | If present, returns the length of the string |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_unescape_entity ( char * unescaped , const char * str , apr_ssize_t slen , apr_size_t * len )
```

Decodes html entities or numeric character references in a string. If the string to be unescaped is syntactically incorrect, then the following fixups will be made: unknown entities will be left undecoded; references to unused numeric characters will be deleted. In particular, � will not be decoded, but will be deleted.

**Result:** APR_SUCCESS, or APR_NOTFOUND if no changes to the string were
detected or the string was NULL

**Call shape [`apr_unescape_entity`](../text.lm2#L1127):**

```lm2
text\apr\unescape_entity(input_unescaped input_str input_slen input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_escape.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L270) · [apr_escape.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L285)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_322dab08ab10f540"></a>
## `apr_unescape_hex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@` | The destination buffer, can be NULL |
| `str` | `const_char_ptr` | The original buffer |
| `slen` | `apr_ssize_t` | The length of the original buffer |
| `colon` | `int` | If not zero, ignore colon characters between hex digits. |
| `len` | `@apr_size_t` | If present, returns the length of the string |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_unescape_hex ( void * dest , const char * str , apr_ssize_t slen , int colon , apr_size_t * len )
```

Convert hex encoded string to binary data.

**Result:** APR_SUCCESS, or APR_NOTFOUND if the string was NULL, or APR_BADCH
if a non hex character is present.

**Call shape [`apr_unescape_hex`](../text.lm2#L461):**

```lm2
text\apr\unescape_hex(input_dest input_str input_slen input_colon input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_escape.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L370) · [apr_escape.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L380)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_9a334432cc364e84"></a>
## `apr_unescape_url`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `escaped` | `@char` | Optional buffer to write the encoded string, can be NULL |
| `url` | `const_char_ptr` | String to be unescaped |
| `slen` | `apr_ssize_t` | The length of the original url, or APR_ESCAPE_STRING |
| `forbid` | `const_char_ptr` | Optional list of forbidden characters, in addition to 0x00 |
| `reserved` | `const_char_ptr` | Optional list of reserved characters that will be left unescaped |
| `plus` | `int` | If non zero, '+' is converted to ' ' as per application/x-www-form-urlencoded encoding |
| `len` | `@apr_size_t` | If set, the length of the escaped string will be returned |

**LMX result type:** `apr_status_t`.

```c
APR_DECLARE ( apr_status_t ) apr_unescape_url ( char * escaped , const char * url , apr_ssize_t slen , const char * forbid , const char * reserved , int plus , apr_size_t * len )
```

Unescapes a URL, leaving reserved characters intact.

**Result:** APR_SUCCESS on success, APR_NOTFOUND if no characters are
decoded or the string is NULL, APR_EINVAL if a bad escape sequence is
found, APR_BADCH if a character on the forbid list is found.

**Call shape [`apr_unescape_url`](../text.lm2#L1005):**

```lm2
text\apr\unescape_url(input_escaped input_url input_slen input_forbid input_reserved input_plus input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_escape.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L103) · [apr_escape.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_escape.h#L120)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_4bfc5ebc665dab20"></a>
## `apr_version`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pvsn` | `@apr_version_t` | Pointer to a version structure for returning the version information. |

```c
APR_DECLARE ( void ) apr_version ( apr_version_t * pvsn )
```

Return APR's version information information in a numeric form.

**Native result:** `void`.

**Call shape [`apr_version`](../os.lm2#L1539):**

```lm2
os\apr\version(input_pvsn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_version.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_version.h#L146) · [apr_version.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_version.h#L152)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_593dc0c95709b738"></a>
## `apr_version_string`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
APR_DECLARE ( const char * ) apr_version_string ( void )
```

Return APR's version information as a string.

**Native result:** `const char *`.

**Call shape [`apr_version_string`](../os.lm2#L1435):**

```lm2
os\apr\version_string()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [apr_version.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_version.h#L154) · [apr_version.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_version.h#L155)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_c4088f2b6183da14"></a>
## `apr_vformatter`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `flush_func` | `apr_vformatter_flush_func_callback` | The function to call when the buffer is full |
| `c` | `@apr_vformatter_buff_t` | The buffer to write to |
| `fmt` | `const_char_ptr` | The format string |
| `ap` | `va_list` | The arguments to use to fill out the format string. |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_vformatter ( int ( * flush_func ) ( apr_vformatter_buff_t * b ) , apr_vformatter_buff_t * c , const char * fmt , va_list ap )
```

apr_vformatter() is a generic printf-style formatting routine with some extensions.

The extensions are:

- %%pA takes a struct in_addr *, and prints it as a.b.c.d
- %%pI takes an apr_sockaddr_t * and prints it as a.b.c.d:port or
\[ipv6-address\]:port
- %%pT takes an apr_os_thread_t * and prints it in decimal
('0' is printed if !APR_HAS_THREADS)
- %%pt takes an apr_os_thread_t * and prints it in hexadecimal
('0' is printed if !APR_HAS_THREADS)
- %%pm takes an apr_status_t * and prints the appropriate error
string (from apr_strerror) corresponding to that error code.
- %%pp takes a void * and outputs it in hex
- %%pB takes a apr_uint32_t * as bytes and outputs it's apr_strfsize
- %%pF same as above, but takes a apr_off_t *
- %%pS same as above, but takes a apr_size_t *

%%pA, %%pI, %%pT, %%pp are available from APR 1.0.0 onwards (and in 0.9.x).
%%pt is only available from APR 1.2.0 onwards.
%%pm, %%pB, %%pF and %%pS are only available from APR 1.3.0 onwards.

The %%p hacks are to force gcc's printf warning code to skip
over a pointer argument without complaining.  This does
mean that the ANSI-style %%p (output a void * in hex format) won't
work as expected at all, but that seems to be a fair trade-off
for the increased robustness of having printf-warnings work.

Additionally, apr_vformatter allows for arbitrary output methods
using the apr_vformatter_buff and flush_func.

The apr_vformatter_buff has two elements curpos and endpos.
curpos is where apr_vformatter will write the next byte of output.
It proceeds writing output to curpos, and updating curpos, until
either the end of output is reached, or curpos == endpos (i.e. the
buffer is full).

If the end of output is reached, apr_vformatter returns the
number of bytes written.

When the buffer is full, the flush_func is called.  The flush_func
can return -1 to indicate that no further output should be attempted,
and apr_vformatter will return immediately with -1.  Otherwise
the flush_func should flush the buffer in whatever manner is
appropriate, re apr_pool_t nitialize curpos and endpos, and return 0.

Note that flush_func is only invoked as a result of attempting to
write another byte at curpos when curpos >= endpos.  So for
example, it's possible when the output exactly matches the buffer
space available that curpos == endpos will be true when
apr_vformatter returns.

apr_vformatter does not call out to any other code, it is entirely
self-contained.  This allows the callers to do things which are
otherwise "unsafe".  For example, apr_psprintf uses the "scratch"
space at the unallocated end of a block, and doesn't actually
complete the allocation until apr_vformatter returns.  apr_psprintf
would be completely broken if apr_vformatter were to call anything
that used this same pool.  Similarly http_bprintf() uses the "scratch"
space at the end of its output buffer, and doesn't actually note
that the space is in use until it either has to flush the buffer
or until apr_vformatter returns.

**Native result:** `int`.

**Call shape [`apr_vformatter`](../text.lm2#L283):**

```lm2
text\apr\vformatter(input_flush_func input_c input_fmt input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_lib.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L102) · [apr_lib.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_lib.h#L174)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_85f9c69ce458b4d0"></a>
## `apr_vsnprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `@char` | The buffer to write to |
| `len` | `apr_size_t` | The size of the buffer |
| `format` | `const_char_ptr` | The format string |
| `ap` | `va_list` | The arguments to use to fill out the format string. |

**LMX result type:** `int`.

```c
APR_DECLARE ( int ) apr_vsnprintf ( char * buf , apr_size_t len , const char * format , va_list ap )
```

vsnprintf routine based on apr_vformatter. This means it understands the same extensions.

**Native result:** `int`.

**Call shape [`apr_vsnprintf`](../text.lm2#L948):**

```lm2
text\apr\vsnprintf(input_buf input_len input_format input_ap)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_strings.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L283) · [apr_strings.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_strings.h#L291)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_7394fa4c6174db2f"></a>
## `apr_wait_for_io_or_timeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@apr_file_t` | The file to wait on. |
| `s` | `@apr_socket_t` | The socket to wait on if `f` is `NULL.` |
| `for_read` | `int` | If non-zero wait for data to be available to read, otherwise wait for data to be able to be written. |

**LMX result type:** `apr_status_t`.

```c
apr_status_t apr_wait_for_io_or_timeout ( apr_file_t * f , apr_socket_t * s , int for_read )
```

Wait for IO to occur or timeout.

The only case where we don't use wait_for_io_or_timeout is on
pre-BONE BeOS, so this check should be sufficient and simpler

**Result:** APR_TIMEUP if we run out of time.

**Call shape [`apr_wait_for_io_or_timeout`](../net.lm2#L9644):**

```lm2
net\event\apr\wait_for_io_or_timeout(input_f input_s input_for_read)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [waitio.c:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/support/unix/waitio.c#L23) · [apr_support.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_support.h#L39) · [apr_support.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_support.h#L48)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2d197b9d1cdc1d36"></a>
## `memchr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `const_void_ptr` | Memory region to search for the requested byte. † |
| `c` | `int` | Byte value to search for after conversion to unsigned char. † |
| `n` | `size_t` | Number of bytes in the memory region to search. † |

**LMX result type:** `@`.

```c
void * memchr ( const void * s , int c , size_t n )
```

Helper macro for APR_STRINGIFY

**Native result:** `void *`.

**Call shape [`memchr`](../os.lm2#L511):**

```lm2
os\apr\memchr(input_s input_c input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_general.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L158) · [apr_general.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L167)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_bb9748c98bd1db26"></a>
## `strcasecmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const_char_ptr` | One of the two strings compared without regard to letter case. † |
| `b` | `const_char_ptr` | One of the two strings compared without regard to letter case. † |

**LMX result type:** `int`.

```c
int strcasecmp ( const char * a , const char * b )
```

A couple of prototypes for functions in case some platform doesn't have it

The following two routines were donated for SVR4 by Andreas Vogel

**Native result:** `int`.

**Call shape [`strcasecmp`](../os.lm2#L439):**

```lm2
os\apr\strcasecmp(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_cpystrn.c:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/strings/apr_cpystrn.c#L246) · [apr_general.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L121) · [apr_general.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L127)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)


<a id="method-capi_2fdef6af28758033"></a>
## `strncasecmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `const_char_ptr` | One of the two strings compared without regard to letter case. † |
| `b` | `const_char_ptr` | One of the two strings compared without regard to letter case. † |
| `n` | `size_t` | Maximum number of string bytes to compare. † |

**LMX result type:** `int`.

```c
int strncasecmp ( const char * a , const char * b , size_t n )
```

**Native result:** `int`.

**Call shape [`strncasecmp`](../os.lm2#L483):**

```lm2
os\apr\strncasecmp(input_a input_b input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_general.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_general.h#L133)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)
