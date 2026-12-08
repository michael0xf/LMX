# Memory

Memory — the Apache APR, Apache APR-util, Embedded Artistry libc, gb, SDL 3 and TLSF libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `os\memory`.

Specify the size and alignment before allocating memory. Use the returned block within its allocated bounds and release it with the mechanism that created it. Pools and mappings add their own lifetime rules.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L4568) | Strings, memory and portable standard-library operations. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L4681) | Memory, strings, containers, files and system services. |
| TLSF | [Help](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lm2) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L5576) | Fast memory allocation and release within supplied pools. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L3186) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L4348) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L5369) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

## Contents

- [Memory allocation and release](#purpose-allocation)
- [Memory mapping and protection](#purpose-mapping)
- [Byte copying and comparison](#purpose-bytes)
- [Memory sizes and diagnostics](#purpose-status)

<a id="purpose-allocation"></a>
## Memory allocation and release

Size and alignment belong to an allocated block; release must match how it was created.

### Memory operations

Operations use an explicitly supplied memory range and size.

| Arguments | Purpose and use |
| --- | --- |
| `mm` | The APR file mapping to unmap with apr_mmap_delete. |
| `m` | The APR shared-memory segment: apr_shm_delete removes its named resource to prevent new attachments; it is not a general memory-block free. |

SDL_GetNumAllocations takes no arguments and returns the number of outstanding SDL allocations.

- [`os\memory\GetNumAllocations`](../../docs/core_catalog/bindings/os.lm2#L5514)

  Get the number of outstanding (unfreed) allocations.

  **Result:** the number of allocations or -1 if allocation counting is
  disabled.

  **Call shape [`SDL_GetNumAllocations`](../../docs/core_catalog/bindings/os.lm2#L5514):**

  ```lm2
  os\memory\sdl\GetNumAllocations()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_malloc.c:6442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=en#line-6442)

  Source: [SDL_stdinc.h:1625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1625) · [SDL_stdinc.h:1635](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1635)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_900cb5182f3b5292).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetNumAllocations](https://wiki.libsdl.org/SDL3/SDL_GetNumAllocations) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\mmap_delete`](../../docs/core_catalog/bindings/os.lm2#L4076)

  Remove a mmap'ed.

  **Call shape [`apr_mmap_delete`](../../docs/core_catalog/bindings/os.lm2#L4076):**

  ```lm2
  os\memory\apr\mmap_delete(input_mm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [unix/mmap.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Funix%2Fmmap.c&lang=en#line-167) · [win32/mmap.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Fwin32%2Fmmap.c&lang=en#line-156)

  Source: [apr_mmap.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L148) · [apr_mmap.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e551359168b3cee5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_delete`](../../docs/core_catalog/bindings/os.lm2#L4166)

  Delete named resource associated with a shared memory segment, preventing attachments to the resource. This function is only supported on platforms which support name-based shared memory segments, and will return APR_ENOTIMPL on platforms without such support. Removing the file while the shm is in use is not entirely portable, caller may use this to enhance obscurity of the resource, but be prepared for the call to fail, and for concurrent attempts to create a resource of the same name to also fail. The pool cleanup of apr_shm_create (apr_shm_destroy) also removes the named resource.

  **Call shape [`apr_shm_delete`](../../docs/core_catalog/bindings/os.lm2#L4166):**

  ```lm2
  os\memory\apr\shm_delete(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/shm.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=en#line-103) · [os2/shm.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=en#line-80) · [unix/shm.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=en#line-492) · [win32/shm.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=en#line-264)

  Source: [apr_shm.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L139) · [apr_shm.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_435f3c6374cb57ba).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

### Alignment and sizes

Size and alignment boundaries determine valid block placement.

| Arguments | Purpose and use |
| --- | --- |
| `alignment`, `size` | SDL_aligned_alloc takes byte size and alignment; release the returned block with SDL_aligned_free. |
| `mem` | A block previously returned by SDL_aligned_alloc. |
| `allocator`, `size` | Apr_allocator_align only computes the actual size including this allocator’s header and alignment; 0 indicates size overflow. |
| `a`, `size`, `alignment`, `src` | Gb_alloc_align allocates size bytes through a with the requested alignment. Gb_alloc_copy_align also copies size input bytes from src. |
| `pool`, `backing`, `num_blocks`, `block_size`, `block_align` | Pool is the gb pool state to initialize. Backing supplies storage for num_blocks blocks of block_size bytes, aligned to block_align. |

Tlsf_alloc_overhead and tlsf_pool_overhead take no arguments and return per-block and per-pool overhead in bytes.

- [`os\memory\aligned_alloc`](../../docs/core_catalog/bindings/os.lm2#L5544)

  Allocate memory aligned to a specific alignment.

  **Result:** a pointer to the aligned memory, or NULL if allocation failed.

  **Call shape [`SDL_aligned_alloc`](../../docs/core_catalog/bindings/os.lm2#L5544):**

  ```lm2
  os\memory\sdl\aligned_alloc(input_alignment input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_stdlib.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-526)

  Source: [SDL_stdinc.h:1583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1583) · [SDL_stdinc.h:1605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1605)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e7412534ed4ce2e3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_aligned_alloc](https://wiki.libsdl.org/SDL3/SDL_aligned_alloc) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\aligned_free`](../../docs/core_catalog/bindings/os.lm2#L5524)

  Free memory allocated by SDL_aligned_alloc().

  **Call shape [`SDL_aligned_free`](../../docs/core_catalog/bindings/os.lm2#L5524):**

  ```lm2
  os\memory\sdl\aligned_free(input_mem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_stdlib.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-560)

  Source: [SDL_stdinc.h:1607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1607) · [SDL_stdinc.h:1623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1623)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f1fa6e8c39feaf99).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_aligned_free](https://wiki.libsdl.org/SDL3/SDL_aligned_free) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\allocator_align`](../../docs/core_catalog/bindings/os.lm2#L3494)

  Get the true size that would be allocated for the given size (including the header and alignment).

  **Result:** The aligned size (or zero on apr_size_t overflow)

  **Call shape [`apr_allocator_align`](../../docs/core_catalog/bindings/os.lm2#L3494):**

  ```lm2
  os\memory\apr\allocator_align(input_allocator input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-281)

  Source: [apr_allocator.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L107) · [apr_allocator.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_82781adb4160f8d7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\alloc_align`](../../docs/core_catalog/bindings/os.lm2#L4897)

  Is this a decent default alignment?

  **Call shape [`gb_alloc_align`](../../docs/core_catalog/bindings/os.lm2#L4897):**

  ```lm2
  os\memory\gb\alloc_align(input_a input_size input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4031)

  Source: [gb.h:1108](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1108) · [gb.h:1117](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1117)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_84885a0d3159e4fc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_alloc_align](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1117)

- [`os\memory\alloc_copy_align`](../../docs/core_catalog/bindings/os.lm2#L4870)

  **Call shape [`gb_alloc_copy_align`](../../docs/core_catalog/bindings/os.lm2#L4870):**

  ```lm2
  os\memory\gb\alloc_copy_align(input_a input_src input_size input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4041)

  Source: [gb.h:1126](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1126)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8f86347cb8ce3ca7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_alloc_copy_align](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1126)

- [`os\memory\pool_init_align`](../../docs/core_catalog/bindings/os.lm2#L5186)

  **Call shape [`gb_pool_init_align`](../../docs/core_catalog/bindings/os.lm2#L5186):**

  ```lm2
  os\memory\gb\pool_init_align(input_pool input_backing input_num_blocks input_block_size input_block_align)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:5438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5438)

  Source: [gb.h:1211](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1211)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_1a07ee3ae2b9eafa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_pool_init_align](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1211)

- [`os\memory\tlsf_alloc_overhead`](../../docs/core_catalog/bindings/os.lm2#L5694)

  **Call shape [`tlsf_alloc_overhead`](../../docs/core_catalog/bindings/os.lm2#L5694):**

  ```lm2
  os\memory\tlsf\tlsf_alloc_overhead()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [tlsf.c:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-975)

  Source: [tlsf.h:77](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_77116bb8edac684c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_pool_overhead`](../../docs/core_catalog/bindings/os.lm2#L5711)

  * Overhead of the TLSF structures in a given memory block passed to * tlsf_add_pool, equal to the overhead of a free block and the * sentinel block.

  **Call shape [`tlsf_pool_overhead`](../../docs/core_catalog/bindings/os.lm2#L5711):**

  ```lm2
  os\memory\tlsf\tlsf_pool_overhead()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [tlsf.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-970)

  Source: [tlsf.c:965](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.c#L965) · [tlsf.h:76](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_2bbccca5cf0ba6e6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

### Allocation and resizing

Allocation specifies block size; resizing follows the supported content-preservation rules.

| Arguments | Purpose and use |
| --- | --- |
| `nmemb`, `size`, `count` | Malloc takes a byte count; calloc takes an element count nmemb/count and per-element byte size, and zeroes the allocation. |
| `mem`, `size` | SDL_realloc takes the old block mem and new byte size; its returned pointer may differ from mem. |
| `p`, `size`, `file_line` | P is the APR pool owning the new size-byte allocation. Pcalloc zeroes it; debug variants also take file_line to identify the call site. |
| `rmm`, `reqsize`, `entity` | Rmm is the relocatable-memory manager and reqsize the requested bytes. Realloc takes the old address entity; malloc/calloc/realloc returns an apr_rmm_off_t offset, converted to an address with apr_rmm_addr_get. |
| `a`, `size`, `src` | A is the gb allocator. Alloc requests size bytes; alloc_copy also reads size bytes from src and copies them into the new block. |
| `a`, `str`, `len` | Str is the input string. Alloc_str copies through NUL; alloc_str_len takes a byte length and writes NUL at result[len]. The bundled implementation reads len + 1 bytes from str, so that range must be accessible. |
| `data`, `header`, `size` | The gb allocation header belongs to data. Allocation_header locates it before data; fill stores size in header and marks the padding up to data. These operations require gb’s matching allocation layout. |

- [`os\memory\calloc`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c0457dbc035b5e93)

  Allocate a zero-initialized array.

  **Result:** a pointer to the allocated array, or NULL if allocation failed.

  **Call form `SDL_calloc`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [SDL_malloc.c:6469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=en#line-6469)

  Source: [SDL_stdinc.h:1344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1344) · [SDL_stdinc.h:1367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1367)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c0457dbc035b5e93).

  **Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_calloc](https://wiki.libsdl.org/SDL3/SDL_calloc) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\malloc`](../../docs/core_catalog/bindings/os.lm2#L5555)

  Allocate uninitialized memory.

  **Result:** a pointer to the allocated memory, or NULL if allocation failed.

  **Call shape [`SDL_malloc`](../../docs/core_catalog/bindings/os.lm2#L5555):**

  ```lm2
  os\memory\sdl\malloc(input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_malloc.c:6451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=en#line-6451)

  Source: [SDL_stdinc.h:1316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1316) · [SDL_stdinc.h:1342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1342)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b7924152eee87ab).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_malloc](https://wiki.libsdl.org/SDL3/SDL_malloc) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\realloc`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_08b6082efee87b15)

  Change the size of allocated memory.

  **Result:** a pointer to the newly allocated memory, or NULL if allocation
  failed.

  **Call form `SDL_realloc`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  **C implementation:** [SDL_malloc.c:6488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=en#line-6488)

  Source: [SDL_stdinc.h:1369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1369) · [SDL_stdinc.h:1407](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1407)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_08b6082efee87b15).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_realloc](https://wiki.libsdl.org/SDL3/SDL_realloc) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\palloc`](../../docs/core_catalog/bindings/os.lm2#L3569)

  Allocate a block of memory from a pool

  **Result:** The allocated memory

  **Call shape [`apr_palloc`](../../docs/core_catalog/bindings/os.lm2#L3569):**

  ```lm2
  os\memory\apr\palloc(input_p input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [apr_pools.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-810) · [apr_pools.c:2898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2898)

  Source: [apr_pools.h:424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L424) · [apr_pools.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L430)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4da0de8c89ad291c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\palloc_debug`](../../docs/core_catalog/bindings/os.lm2#L3593)

  Debug version of apr_palloc

  **Result:** See: apr_palloc

  **Call shape [`apr_palloc_debug`](../../docs/core_catalog/bindings/os.lm2#L3593):**

  ```lm2
  os\memory\apr\palloc_debug(input_p input_size input_file_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [apr_pools.c:1793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-1793) · [apr_pools.c:2844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2844)

  Source: [apr_pools.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L436) · [apr_pools.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L444)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e919df55963b99fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pcalloc`](../../docs/core_catalog/bindings/os.lm2#L3577)

  Allocate a block of memory from a pool and set all of the memory to 0

  **Result:** The allocated memory

  **Call shape [`apr_pcalloc`](../../docs/core_catalog/bindings/os.lm2#L3577):**

  ```lm2
  os\memory\apr\pcalloc(input_p input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [apr_pools.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-904) · [apr_pools.c:2906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2906)

  Source: [apr_pools.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L456) · [apr_pools.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L463)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ef2fd7c12939a8ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pcalloc_debug`](../../docs/core_catalog/bindings/os.lm2#L3602)

  Debug version of apr_pcalloc

  **Result:** See: apr_pcalloc

  **Call shape [`apr_pcalloc_debug`](../../docs/core_catalog/bindings/os.lm2#L3602):**

  ```lm2
  os\memory\apr\pcalloc_debug(input_p input_size input_file_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [apr_pools.c:1809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-1809) · [apr_pools.c:2850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2850)

  Source: [apr_pools.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L468) · [apr_pools.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L476)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_721b6d3df265bbf9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\rmm_calloc`](../../docs/core_catalog/bindings/os.lm2#L4456)

  Allocate memory from the block of relocatable memory and initialize it to zero.

  **Call shape [`apr_rmm_calloc`](../../docs/core_catalog/bindings/os.lm2#L4456):**

  ```lm2
  os\memory\apr_util\rmm_calloc(input_rmm input_reqsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_rmm.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-330)

  Source: [apr_rmm.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L97) · [apr_rmm.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L102)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_550e422b805d0719).

  **Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\rmm_malloc`](../../docs/core_catalog/bindings/os.lm2#L4463)

  Allocate memory from the block of relocatable memory.

  **Call shape [`apr_rmm_malloc`](../../docs/core_catalog/bindings/os.lm2#L4463):**

  ```lm2
  os\memory\apr_util\rmm_malloc(input_rmm input_reqsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_rmm.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-307)

  Source: [apr_rmm.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L82) · [apr_rmm.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_79be1dcd7b38e37c).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\rmm_realloc`](../../docs/core_catalog/bindings/os.lm2#L4491)

  Realloc memory from the block of relocatable memory.

  **Call shape [`apr_rmm_realloc`](../../docs/core_catalog/bindings/os.lm2#L4491):**

  ```lm2
  os\memory\apr_util\rmm_realloc(input_rmm input_entity input_reqsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_rmm.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-354)

  Source: [apr_rmm.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L89) · [apr_rmm.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L95)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d0a88c3024ebeec0).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\alloc`](../../docs/core_catalog/bindings/os.lm2#L4882)

  **Call shape [`gb_alloc`](../../docs/core_catalog/bindings/os.lm2#L4882):**

  ```lm2
  os\memory\gb\alloc(input_a input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4032)

  Source: [gb.h:1118](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1118)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_640823b8a8b3840e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_alloc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1118)

- [`os\memory\alloc_copy`](../../docs/core_catalog/bindings/os.lm2#L4854)

  For gb_resize, should the use need to pass the old_size or only the new_size?

  **Call shape [`gb_alloc_copy`](../../docs/core_catalog/bindings/os.lm2#L4854):**

  ```lm2
  os\memory\gb\alloc_copy(input_a input_src input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4038)

  Source: [gb.h:1123](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1123) · [gb.h:1125](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1125)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e7517c7da0606cd9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_alloc_copy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1125)

- [`os\memory\alloc_str`](../../docs/core_catalog/bindings/os.lm2#L4825)

  **Call shape [`gb_alloc_str`](../../docs/core_catalog/bindings/os.lm2#L4825):**

  ```lm2
  os\memory\gb\alloc_str(input_a input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4045)

  Source: [gb.h:1127](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1127)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9d4908fbcd11540b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_alloc_str](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1127)

- [`os\memory\alloc_str_len`](../../docs/core_catalog/bindings/os.lm2#L4839)

  **Call shape [`gb_alloc_str_len`](../../docs/core_catalog/bindings/os.lm2#L4839):**

  ```lm2
  os\memory\gb\alloc_str_len(input_a input_str input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4049)

  Source: [gb.h:1128](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1128)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7b1f3afbd10e3cd9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_alloc_str_len](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1128)

- [`os\memory\allocation_header`](../../docs/core_catalog/bindings/os.lm2#L5207)

  **Call shape [`gb_allocation_header`](../../docs/core_catalog/bindings/os.lm2#L5207):**

  ```lm2
  os\memory\gb\allocation_header(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:5530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5530)

  Source: [gb.h:1225](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1225)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_547bf89fb8748a84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_allocation_header](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1225)

- [`os\memory\allocation_header_fill`](../../docs/core_catalog/bindings/os.lm2#L5071)

  **Call shape [`gb_allocation_header_fill`](../../docs/core_catalog/bindings/os.lm2#L5071):**

  ```lm2
  os\memory\gb\allocation_header_fill(input_header input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:5538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5538)

  Source: [gb.h:1226](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1226)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_3cf8fa56d67fb8fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_allocation_header_fill](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1226)

- [`os\memory\lmx_ea_calloc`](../../docs/core_catalog/bindings/os.lm2#L4664)

  **Call shape [`lmx_ea_calloc`](../../docs/core_catalog/bindings/os.lm2#L4664):**

  ```lm2
  os\memory\ea_libc\lmx_ea_calloc(input_count input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [calloc.c:11 (calloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fcalloc.c&lang=en#line-11)

  Source: [lmx_ea_libc.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_1d19b0ee2943cd26).

  **Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

| Arguments | Purpose and use |
| --- | --- |
| `mem` | An SDL allocation to release through SDL_free. |
| `rmm`, `entity` | Rmm owns the allocation; entity is the apr_rmm_off_t offset returned by an RMM allocation, not an address. |
| `a`, `ptr` | Gb_free passes ptr to the allocator a that created it. Gb_free_all requests release of all its allocations; support depends on that allocator. |
| `arena` | Gb_arena_free releases arena storage through its backing allocator when present; externally supplied arena memory does not acquire that owner automatically. |
| `fl`, `start`, `size` | Gb_free_list_init initializes free list fl over size bytes of external memory at start. |

- [`os\memory\sdl\free`](../../docs/core_catalog/bindings/os.lm2#L5530)

  Free allocated memory.

  **Call shape [`SDL_free`](../../docs/core_catalog/bindings/os.lm2#L5530):**

  ```lm2
  os\memory\sdl\free(input_mem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_malloc.c:6506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=en#line-6506)

  Source: [SDL_stdinc.h:1409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1409) · [SDL_stdinc.h:1427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1427)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55a93018638c32ca).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_free](https://wiki.libsdl.org/SDL3/SDL_free) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\rmm_free`](../../docs/core_catalog/bindings/os.lm2#L4430)

  Free allocation returned by apr_rmm_malloc or apr_rmm_calloc.

  **Call shape [`apr_rmm_free`](../../docs/core_catalog/bindings/os.lm2#L4430):**

  ```lm2
  os\memory\apr_util\rmm_free(input_rmm input_entity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_rmm.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-386)

  Source: [apr_rmm.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L104) · [apr_rmm.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_36ebf50e001f6120).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\arena_free`](../../docs/core_catalog/bindings/os.lm2#L5231)

  **Call shape [`gb_arena_free`](../../docs/core_catalog/bindings/os.lm2#L5231):**

  ```lm2
  os\memory\gb\arena_free(input_arena)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:5328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5328)

  Source: [gb.h:1169](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1169)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_47c0340f15a3bed5).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_arena_free](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1169)

- [`os\memory\free`](../../docs/core_catalog/bindings/os.lm2#L4908)

  **Call shape [`gb_free`](../../docs/core_catalog/bindings/os.lm2#L4908):**

  ```lm2
  os\memory\gb\free(input_a input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4033)

  Source: [gb.h:1119](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1119)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_964286874dec6ba1).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_free](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1119)

- [`os\memory\free_all`](../../docs/core_catalog/bindings/os.lm2#L4718)

  **Call shape [`gb_free_all`](../../docs/core_catalog/bindings/os.lm2#L4718):**

  ```lm2
  os\memory\gb\free_all(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4034)

  Source: [gb.h:1120](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1120)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_47cf9a5382d7c9db).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_free_all](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1120)

- [`os\memory\free_list_init`](../../docs/core_catalog/bindings/os.lm2#L5154)

  **Call shape [`gb_free_list_init`](../../docs/core_catalog/bindings/os.lm2#L5154):**

  ```lm2
  os\memory\gb\free_list_init(input_fl input_start input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5553)

  Source: [gb.h:1263](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1263)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ba7cb8f4fdd48743).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_free_list_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1263)

### Pools and block allocation

A pool gives memory a shared lifetime or allocates blocks from a supplied region.

| Arguments | Purpose and use |
| --- | --- |
| `allocator` | For apr_allocator_create this is the output address receiving a new apr_allocator_t*. Other APR methods take an existing allocator to allocate, configure or destroy. |
| `size`, `memnode` | Alloc requests size bytes and returns a memory node. Free takes memnode, the head of a node chain ending in next = NULL. Max_free_set sets the retained-free-memory threshold; size = 0 removes the limit. |
| `mutex`, `pool` | Mutex supplies the APR allocator lock; owner_set’s pool assigns its owning pool. Corresponding get methods return the current objects. |
| `newpool`, `parent`, `abort_fn`, `allocator`, `file_line` | Create writes the new pool through newpool. Parent supplies its parent, allocator its memory source, and abort_fn its allocation-failure handler. Core/unmanaged creates an unmanaged pool; debug forms take file_line. |
| `data`, `key`, `pool`, `cleanup` | Userdata_set associates data with key and optional cleanup; get writes the retrieved pointer through data. Set copies the key; setn retains the original key string, which must stay alive with the data for the pool’s lifetime. |
| `p`, `data`, `plain_cleanup`, `child_cleanup`, `cleanup` | P selects the registration pool. Handlers receive data: plain_cleanup runs on normal cleanup and child_cleanup before child-process exec. Register/pre_cleanup_register adds a handler, kill removes it, and run removes and invokes it. |
| `pool`, `abortfunc` | Abort_set assigns pool’s allocation-failure handler abortfunc; abort_get returns the installed handler. |
| `pool`, `p`, `file_line`, `mem`, `a`, `b`, `sub`, `flag`, `recurse`, `tag` | P/pool is an existing pool. Clear releases its allocations and subpools; destroy also destroys the pool. Is_ancestor tests a against b; join ties sub’s lifetime to p; find locates mem’s pool. Recurse includes subpools in byte counts, tag supplies a label, file_line a diagnostic call site, and flag controls the pool’s debug locking. |
| `arena`, `fl`, `pool` | The gb arena, free-list or pool state. An *_allocator form returns its gbAllocator interface; pool_free releases pool storage. |
| `backing`, `size`, `num_blocks`, `block_size` | Backing supplies gb state storage. Size gives arena/free-list bytes; num_blocks and block_size give a pool’s block count and byte size. |
| `allocator_data`, `type`, `size`, `alignment`, `old_memory`, `old_size`, `flags` | A direct *_allocator_proc call takes allocator_data state and operation type. Size/alignment gives new byte parameters, old_memory/old_size the old block, and flags the allocation flags. The gbAllocator interface normally supplies them. |
| `tlsf`, `mem`, `bytes` | Tlsf is an existing TLSF manager. Add_pool adds external mem of bytes bytes; create_with_pool places both manager and first pool there. Malloc takes a requested byte count. Keep pool memory alive while in use. |
| `ptr`, `size` | Free returns ptr to TLSF; realloc takes the old ptr and new byte size and returns the new address. |
| `pool`, `walker`, `user` | Pool selects a TLSF pool. Remove_pool requires all its blocks to be free. Walk_pool calls walker(ptr, size, used, user) for each block; check_pool returns 0 when consistent. |

APR initialize/terminate/cleanup_for_exec and gb_heap_allocator take no arguments. Clearing a pool may invoke its registered handlers.

- [`os\memory\allocator_alloc`](../../docs/core_catalog/bindings/os.lm2#L3506)

  Allocate a block of mem from the allocator

  **Call shape [`apr_allocator_alloc`](../../docs/core_catalog/bindings/os.lm2#L3506):**

  ```lm2
  os\memory\apr\allocator_alloc(input_allocator input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-497)

  Source: [apr_allocator.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L86) · [apr_allocator.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_318d11e9d0f69b86).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_create`](../../docs/core_catalog/bindings/os.lm2#L4213)

  Create a new allocator

  **Call shape [`apr_allocator_create`](../../docs/core_catalog/bindings/os.lm2#L4213):**

  ```lm2
  os\memory\apr\allocator_create(input_allocator)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-181)

  Source: [apr_allocator.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L69) · [apr_allocator.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_875643dd310abb71).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_destroy`](../../docs/core_catalog/bindings/os.lm2#L4065)

  Destroy an allocator Any memnodes not given back to the allocator prior to destroying will _not_ be free()d.

  **Call shape [`apr_allocator_destroy`](../../docs/core_catalog/bindings/os.lm2#L4065):**

  ```lm2
  os\memory\apr\allocator_destroy(input_allocator)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-198)

  Source: [apr_allocator.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L77) · [apr_allocator.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f3aaa74a489016b3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_free`](../../docs/core_catalog/bindings/os.lm2#L3530)

  Free a list of blocks of mem, giving them back to the allocator. The list is typically terminated by a memnode with its next field set to NULL.

  **Call shape [`apr_allocator_free`](../../docs/core_catalog/bindings/os.lm2#L3530):**

  ```lm2
  os\memory\apr\allocator_free(input_allocator input_memnode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-503)

  Source: [apr_allocator.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L96) · [apr_allocator.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_270d86c1591665e0).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_max_free_set`](../../docs/core_catalog/bindings/os.lm2#L3517)

  Set the current threshold at which the allocator should start giving blocks back to the system.

  **Call shape [`apr_allocator_max_free_set`](../../docs/core_catalog/bindings/os.lm2#L3517):**

  ```lm2
  os\memory\apr\allocator_max_free_set(input_allocator input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-244)

  Source: [apr_allocator.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L141) · [apr_allocator.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_833d8e9dc148ec00).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L4056)

  Get the mutex currently set for the allocator

  **Call shape [`apr_allocator_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L4056):**

  ```lm2
  os\memory\apr\allocator_mutex_get(input_allocator)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-226)

  Source: [apr_allocator.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L163) · [apr_allocator.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L167)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e44fc3456354c4f3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_mutex_set`](../../docs/core_catalog/bindings/os.lm2#L3555)

  Set a mutex for the allocator to use

  **Call shape [`apr_allocator_mutex_set`](../../docs/core_catalog/bindings/os.lm2#L3555):**

  ```lm2
  os\memory\apr\allocator_mutex_set(input_allocator input_mutex)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-220)

  Source: [apr_allocator.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L154) · [apr_allocator.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0b8c6b15c455b603).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_owner_get`](../../docs/core_catalog/bindings/os.lm2#L4046)

  Get the current owner of the allocator

  **Call shape [`apr_allocator_owner_get`](../../docs/core_catalog/bindings/os.lm2#L4046):**

  ```lm2
  os\memory\apr\allocator_owner_get(input_allocator)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-239)

  Source: [apr_allocator.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L134) · [apr_allocator.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L138)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8a0710ee47396f9b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_owner_set`](../../docs/core_catalog/bindings/os.lm2#L3543)

  XXX: see if we can come up with something a bit better. Currently you can make a pool an owner, but if the pool doesn't use the allocator the allocator will never be destroyed.

  **Call shape [`apr_allocator_owner_set`](../../docs/core_catalog/bindings/os.lm2#L3543):**

  ```lm2
  os\memory\apr\allocator_owner_set(input_allocator input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-233)

  Source: [apr_allocator.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L125) · [apr_allocator.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_74411d37e3b45a0f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_abort_get`](../../docs/core_catalog/bindings/os.lm2#L4142)

  Get the abort function associated with the specified pool.

  **Result:** The abort function for the given pool.

  **Call shape [`apr_pool_abort_get`](../../docs/core_catalog/bindings/os.lm2#L4142):**

  ```lm2
  os\memory\apr\pool_abort_get(input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:2372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2372)

  Source: [apr_pools.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L502) · [apr_pools.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L507)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b070189d90fa1695).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_abort_set`](../../docs/core_catalog/bindings/os.lm2#L3431)

  Set the function to be called when an allocation failure occurs. If the program wants APR to exit on a memory allocation error, then this function can be called to set the callback to use (for performing cleanup and then exiting). If this function is not called, then APR will return an error and expect the calling program to deal with the error accordingly.

  **Call shape [`apr_pool_abort_set`](../../docs/core_catalog/bindings/os.lm2#L3431):**

  ```lm2
  os\memory\apr\pool_abort_set(input_abortfunc input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:2366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2366)

  Source: [apr_pools.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L490) · [apr_pools.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L498)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_db2ca0eee6fd6981).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_allocator_get`](../../docs/core_catalog/bindings/os.lm2#L4152)

  Find the pool's allocator

  **Call shape [`apr_pool_allocator_get`](../../docs/core_catalog/bindings/os.lm2#L4152):**

  ```lm2
  os\memory\apr\pool_allocator_get(input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2389)

  Source: [apr_pools.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L350) · [apr_pools.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L354)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_639abca20c8ad815).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_child_cleanup_set`](../../docs/core_catalog/bindings/os.lm2#L3654)

  Replace the child cleanup function of a previously registered cleanup.

  **Call shape [`apr_pool_child_cleanup_set`](../../docs/core_catalog/bindings/os.lm2#L3654):**

  ```lm2
  os\memory\apr\pool_child_cleanup_set(input_p input_data input_plain_cleanup input_child_cleanup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:2629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2629)

  Source: [apr_pools.h:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L667) · [apr_pools.h:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L679)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_580a134934c66df9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_cleanup_for_exec`](../../docs/core_catalog/bindings/os.lm2#L4017)

  Run all registered child cleanups, in preparation for an exec() call in a forked child -- close files, etc., but *don't* flush I/O buffers, *don't* wait for subprocesses, and *don't* free any memory.

  **Call shape [`apr_pool_cleanup_for_exec`](../../docs/core_catalog/bindings/os.lm2#L4017):**

  ```lm2
  os\memory\apr\pool_cleanup_for_exec()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [apr_pools.c:2692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2692) · [apr_pools.c:2699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2699)

  Source: [apr_pools.h:709](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L709) · [apr_pools.h:715](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L715)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c24379bca1948eb0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_cleanup_kill`](../../docs/core_catalog/bindings/os.lm2#L3668)

  Remove a previously registered cleanup function.

  **Call shape [`apr_pool_cleanup_kill`](../../docs/core_catalog/bindings/os.lm2#L3668):**

  ```lm2
  os\memory\apr\pool_cleanup_kill(input_p input_data input_cleanup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:2566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2566)

  Source: [apr_pools.h:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L651) · [apr_pools.h:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L663)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4116059f17dec9ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_cleanup_null`](../../docs/core_catalog/bindings/os.lm2#L4035)

  An empty cleanup function.

  **Call shape [`apr_pool_cleanup_null`](../../docs/core_catalog/bindings/os.lm2#L4035):**

  ```lm2
  os\memory\apr\pool_cleanup_null(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:2716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2716)

  Source: [apr_pools.h:700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L700) · [apr_pools.h:707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L707)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_386e1f35338c8740).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L3685)

  Register a function to be called when a pool is cleared or destroyed

  **Call shape [`apr_pool_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L3685):**

  ```lm2
  os\memory\apr\pool_cleanup_register(input_p input_data input_plain_cleanup input_child_cleanup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2504)

  Source: [apr_pools.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L619) · [apr_pools.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L628)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2f79ced5aab73f05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_cleanup_run`](../../docs/core_catalog/bindings/os.lm2#L3739)

  Run the specified cleanup function immediately and unregister it.

  **Call shape [`apr_pool_cleanup_run`](../../docs/core_catalog/bindings/os.lm2#L3739):**

  ```lm2
  os\memory\apr\pool_cleanup_run(input_p input_data input_cleanup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:2653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2653)

  Source: [apr_pools.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L685) · [apr_pools.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L696)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0a859421a8778e76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_clear`](../../docs/core_catalog/bindings/os.lm2#L4113)

  Clear all memory in the pool and run all the cleanups. This also destroys all subpools. This does not actually free the memory, it just allows the pool to re-use this memory for the next allocation.

  **Call shape [`apr_pool_clear`](../../docs/core_catalog/bindings/os.lm2#L4113):**

  ```lm2
  os\memory\apr\pool_clear(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [apr_pools.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-920) · [apr_pools.c:2914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2914)

  Source: [apr_pools.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L357) · [apr_pools.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L365)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_145dfedb678bf212).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_clear_debug`](../../docs/core_catalog/bindings/os.lm2#L3617)

  Debug version of apr_pool_clear. Only available when APR_POOL_DEBUG is defined. Call this directly if you have your apr_pool_clear calls in a wrapper function and wish to override the file_line argument to reflect the caller of your wrapper function. If you do not have apr_pool_clear in a wrapper, trust the macro and don't call apr_pool_destroy_clear directly.

  **Call shape [`apr_pool_clear_debug`](../../docs/core_catalog/bindings/os.lm2#L3617):**

  ```lm2
  os\memory\apr\pool_clear_debug(input_p input_file_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [apr_pools.c:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-1893) · [apr_pools.c:2856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2856)

  Source: [apr_pools.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L367) · [apr_pools.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L380)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e3dd53daabcb4e6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create`](../../docs/core_catalog/bindings/os.lm2#L3878)

  Create a new pool. This function is thread-safe, in the sense that multiple threads can safely create subpools of the same parent pool concurrently. Similarly, a subpool can be created by one thread at the same time that another thread accesses the parent pool.

  **Call shape [`apr_pool_create`](../../docs/core_catalog/bindings/os.lm2#L3878):**

  ```lm2
  os\memory\apr\pool_create(input_newpool input_parent)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_pools.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L301) · [apr_pools.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4e896e8777faf2b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_core`](../../docs/core_catalog/bindings/os.lm2#L4224)

  Create a new unmanaged pool.

  **Call shape [`apr_pool_create_core`](../../docs/core_catalog/bindings/os.lm2#L4224):**

  ```lm2
  os\memory\apr\pool_create_core(input_newpool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_pools.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L327) · [apr_pools.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L332)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_033469b03fb18737).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_core_ex`](../../docs/core_catalog/bindings/os.lm2#L3822)

  Create a new pool.

  **Call shape [`apr_pool_create_core_ex`](../../docs/core_catalog/bindings/os.lm2#L3822):**

  ```lm2
  os\memory\apr\pool_create_core_ex(input_newpool input_abort_fn input_allocator)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [apr_pools.c:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-1131) · [apr_pools.c:2948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2948)

  Source: [apr_pools.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L202) · [apr_pools.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fd68067c798b54f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_core_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3850)

  Debug version of apr_pool_create_core_ex.

  **Call shape [`apr_pool_create_core_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3850):**

  ```lm2
  os\memory\apr\pool_create_core_ex_debug(input_newpool input_abort_fn input_allocator input_file_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [apr_pools.c:2086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2086) · [apr_pools.c:2877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2877)

  Source: [apr_pools.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L260) · [apr_pools.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L264)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d9fcf5692234bffe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_ex`](../../docs/core_catalog/bindings/os.lm2#L3921)

  Create a new pool. This function is thread-safe, in the sense that multiple threads can safely create subpools of the same parent pool concurrently. Similarly, a subpool can be created by one thread at the same time that another thread accesses the parent pool.

  **Call shape [`apr_pool_create_ex`](../../docs/core_catalog/bindings/os.lm2#L3921):**

  ```lm2
  os\memory\apr\pool_create_ex(input_newpool input_parent input_abort_fn input_allocator)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [apr_pools.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-1039) · [apr_pools.c:2933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2933)

  Source: [apr_pools.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L181) · [apr_pools.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4c29962c25cfc890).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3900)

  Debug version of apr_pool_create_ex. Only available when APR_POOL_DEBUG is defined. Call this directly if you have your apr_pool_create_ex calls in a wrapper function and wish to override the file_line argument to reflect the caller of your wrapper function. If you do not have apr_pool_create_ex in a wrapper, trust the macro and don't call apr_pool_create_ex_debug directly.

  **Call shape [`apr_pool_create_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3900):**

  ```lm2
  os\memory\apr\pool_create_ex_debug(input_newpool input_parent input_abort_fn input_allocator input_file_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [apr_pools.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-1994) · [apr_pools.c:2868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2868)

  Source: [apr_pools.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L231) · [apr_pools.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L247)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f4c521c3410a9d05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_unmanaged`](../../docs/core_catalog/bindings/os.lm2#L4229)

  **Call shape [`apr_pool_create_unmanaged`](../../docs/core_catalog/bindings/os.lm2#L4229):**

  ```lm2
  os\memory\apr\pool_create_unmanaged(input_newpool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [apr_pools.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L333)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a2345c5ec91a6c1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_unmanaged_ex`](../../docs/core_catalog/bindings/os.lm2#L3833)

  Create a new unmanaged pool. An unmanaged pool is a special pool without a parent; it will NOT be destroyed upon apr_terminate. It must be explicitly destroyed by calling apr_pool_destroy, to prevent memory leaks. Use of this function is discouraged, think twice about whether you really really need it.

  **Call shape [`apr_pool_create_unmanaged_ex`](../../docs/core_catalog/bindings/os.lm2#L3833):**

  ```lm2
  os\memory\apr\pool_create_unmanaged_ex(input_newpool input_abort_fn input_allocator)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [apr_pools.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-1138) · [apr_pools.c:2961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2961)

  Source: [apr_pools.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L210) · [apr_pools.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L226)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6b48a0a89d83f65c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_unmanaged_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3862)

  Debug version of apr_pool_create_unmanaged_ex. Only available when APR_POOL_DEBUG is defined. Call this directly if you have your apr_pool_create_unmanaged_ex calls in a wrapper function and wish to override the file_line argument to reflect the caller of your wrapper function. If you do not have apr_pool_create_core_ex in a wrapper, trust the macro and don't call apr_pool_create_core_ex_debug directly.

  **Call shape [`apr_pool_create_unmanaged_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3862):**

  ```lm2
  os\memory\apr\pool_create_unmanaged_ex_debug(input_newpool input_abort_fn input_allocator input_file_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [apr_pools.c:2095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2095) · [apr_pools.c:2885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2885)

  Source: [apr_pools.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L269) · [apr_pools.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L284)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ef36af741f11d7eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L4120)

  Destroy the pool. This takes similar action as apr_pool_clear() and then frees all the memory. This will actually free the memory

  **Call shape [`apr_pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L4120):**

  ```lm2
  os\memory\apr\pool_destroy(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [apr_pools.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-972) · [apr_pools.c:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2922)

  Source: [apr_pools.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L389) · [apr_pools.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L395)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_228191a45a91b2fd).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_destroy_debug`](../../docs/core_catalog/bindings/os.lm2#L3627)

  Debug version of apr_pool_destroy. Only available when APR_POOL_DEBUG is defined. Call this directly if you have your apr_pool_destroy calls in a wrapper function and wish to override the file_line argument to reflect the caller of your wrapper function. If you do not have apr_pool_destroy in a wrapper, trust the macro and don't call apr_pool_destroy_debug directly.

  **Call shape [`apr_pool_destroy_debug`](../../docs/core_catalog/bindings/os.lm2#L3627):**

  ```lm2
  os\memory\apr\pool_destroy_debug(input_p input_file_line)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [apr_pools.c:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-1955) · [apr_pools.c:2862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2862)

  Source: [apr_pools.h:397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L397) · [apr_pools.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L410)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bcd8bf9a73c6c582).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_find`](../../docs/core_catalog/bindings/os.lm2#L3416)

  Find a pool from something allocated in it.

  **Result:** The pool it is allocated in

  **Call shape [`apr_pool_find`](../../docs/core_catalog/bindings/os.lm2#L3416):**

  ```lm2
  os\memory\apr\pool_find(input_mem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2277)

  Source: [apr_pools.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L770) · [apr_pools.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L775)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_66fe0561c79c44b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_initialize`](../../docs/core_catalog/bindings/os.lm2#L4008)

  Setup all of the internal structures required to use pools Programs do NOT need to call this directly. APR will call this automatically from apr_initialize.

  **Call shape [`apr_pool_initialize`](../../docs/core_catalog/bindings/os.lm2#L4008):**

  ```lm2
  os\memory\apr\pool_initialize()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [apr_pools.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-648) · [apr_pools.c:1652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-1652)

  Source: [apr_pools.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L158) · [apr_pools.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L164)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c90d9119c769e4a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_is_ancestor`](../../docs/core_catalog/bindings/os.lm2#L4092)

  Determine if pool a is an ancestor of pool b. if compiled with APR_POOL_DEBUG, this function will also return true if A is a pool which has been guaranteed by the caller (using apr_pool_join) to have a lifetime at least as long as some ancestor of pool B.

  **Result:** True if a is an ancestor of b, NULL is considered an ancestor
  of all pools.

  **Call shape [`apr_pool_is_ancestor`](../../docs/core_catalog/bindings/os.lm2#L4092):**

  ```lm2
  os\memory\apr\pool_is_ancestor(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:2397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2397)

  Source: [apr_pools.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L518) · [apr_pools.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L529)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3dff6f432232e09d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_join`](../../docs/core_catalog/bindings/os.lm2#L4103)

  Guarantee that a subpool has the same lifetime as the parent.

  **Call shape [`apr_pool_join`](../../docs/core_catalog/bindings/os.lm2#L4103):**

  ```lm2
  os\memory\apr\pool_join(input_p input_sub)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2244)

  Source: [apr_pools.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L762) · [apr_pools.h:767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L767)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a48199a06c350de9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_lock`](../../docs/core_catalog/bindings/os.lm2#L3724)

  Lock a pool

  **Call shape [`apr_pool_lock`](../../docs/core_catalog/bindings/os.lm2#L3724):**

  ```lm2
  os\memory\apr\pool_lock(input_pool input_flag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:2321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2321)

  Source: [apr_pools.h:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L786) · [apr_pools.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L791)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_cd866911a67e0599).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_num_bytes`](../../docs/core_catalog/bindings/os.lm2#L3713)

  Report the number of bytes currently in the pool

  **Result:** The number of bytes

  **Call shape [`apr_pool_num_bytes`](../../docs/core_catalog/bindings/os.lm2#L3713):**

  ```lm2
  os\memory\apr\pool_num_bytes(input_p input_recurse)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:2306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2306)

  Source: [apr_pools.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L777) · [apr_pools.h:783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L783)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_75531af439b99605).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_parent_get`](../../docs/core_catalog/bindings/os.lm2#L4131)

  Get the parent pool of the specified pool.

  **Result:** The parent of the given pool.

  **Call shape [`apr_pool_parent_get`](../../docs/core_catalog/bindings/os.lm2#L4131):**

  ```lm2
  os\memory\apr\pool_parent_get(input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2377)

  Source: [apr_pools.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L510) · [apr_pools.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L515)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3ef48c53a5b202c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_pre_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L3699)

  Register a function to be called when a pool is cleared or destroyed.

  **Call shape [`apr_pool_pre_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L3699):**

  ```lm2
  os\memory\apr\pool_pre_cleanup_register(input_p input_data input_plain_cleanup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:2536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2536)

  Source: [apr_pools.h:634](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L634) · [apr_pools.h:646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L646)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d982e928f1b828e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_tag`](../../docs/core_catalog/bindings/os.lm2#L3638)

  Tag a pool (give it a name)

  **Call shape [`apr_pool_tag`](../../docs/core_catalog/bindings/os.lm2#L3638):**

  ```lm2
  os\memory\apr\pool_tag(input_pool input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:2420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2420)

  Source: [apr_pools.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L531) · [apr_pools.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L536)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9696868f98f7de64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_terminate`](../../docs/core_catalog/bindings/os.lm2#L4024)

  Tear down all of the internal structures required to use pools Programs do NOT need to call this directly. APR will call this automatically from apr_terminate.

  **Call shape [`apr_pool_terminate`](../../docs/core_catalog/bindings/os.lm2#L4024):**

  ```lm2
  os\memory\apr\pool_terminate()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [apr_pools.c:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-711) · [apr_pools.c:1733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-1733)

  Source: [apr_pools.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L166) · [apr_pools.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L172)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b8b357993637937f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_userdata_get`](../../docs/core_catalog/bindings/os.lm2#L3754)

  Return the data associated with the current pool.

  **Call shape [`apr_pool_userdata_get`](../../docs/core_catalog/bindings/os.lm2#L3754):**

  ```lm2
  os\memory\apr\pool_userdata_get(input_data input_key input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:2475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2475)

  Source: [apr_pools.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L594) · [apr_pools.h:600](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L600)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d94cf1f5aa14f77b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_userdata_set`](../../docs/core_catalog/bindings/os.lm2#L3463)

  Set the data associated with the current pool

  **Call shape [`apr_pool_userdata_set`](../../docs/core_catalog/bindings/os.lm2#L3463):**

  ```lm2
  os\memory\apr\pool_userdata_set(input_data input_key input_cleanup input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:2430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2430)

  Source: [apr_pools.h:544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L544) · [apr_pools.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L563)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_37424d303ceb7aa2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_userdata_setn`](../../docs/core_catalog/bindings/os.lm2#L3480)

  Set the data associated with the current pool

  **Call shape [`apr_pool_userdata_setn`](../../docs/core_catalog/bindings/os.lm2#L3480):**

  ```lm2
  os\memory\apr\pool_userdata_setn(input_data input_key input_cleanup input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_pools.c:2455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2455)

  Source: [apr_pools.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L569) · [apr_pools.h:588](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L588)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e2d1f7c8137ac563).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\arena_allocator`](../../docs/core_catalog/bindings/os.lm2#L5218)

  Allocation Types: alloc, free_all, resize

  **Call shape [`gb_arena_allocator`](../../docs/core_catalog/bindings/os.lm2#L5218):**

  ```lm2
  os\memory\gb\arena_allocator(input_arena)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:5361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5361)

  Source: [gb.h:1176](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1176) · [gb.h:1177](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1177)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9cdd0166cb081bb6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_arena_allocator](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1177)

- [`os\memory\arena_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L4985)

  **Call shape [`gb_arena_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L4985):**

  ```lm2
  os\memory\gb\arena_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1178](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1178)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_75d91ff128c093e5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_arena_allocator_proc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1178)

- [`os\memory\arena_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L5084)

  **Call shape [`gb_arena_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L5084):**

  ```lm2
  os\memory\gb\arena_init_from_allocator(input_arena input_backing input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:5317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5317)

  Source: [gb.h:1167](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1167)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_61a4f0cf7bb3aeeb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_arena_init_from_allocator](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1167)

- [`os\memory\free_list_allocator`](../../docs/core_catalog/bindings/os.lm2#L5242)

  Allocation Types: alloc, free, free_all, resize

  **Call shape [`gb_free_list_allocator`](../../docs/core_catalog/bindings/os.lm2#L5242):**

  ```lm2
  os\memory\gb\free_list_allocator(input_fl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:5571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5571)

  Source: [gb.h:1266](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1266) · [gb.h:1267](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1267)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_aef628cdfdcea739).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_free_list_allocator](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1267)

- [`os\memory\free_list_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L4996)

  **Call shape [`gb_free_list_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L4996):**

  ```lm2
  os\memory\gb\free_list_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1268](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1268)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ec3ad3398e47f62e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_free_list_allocator_proc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1268)

- [`os\memory\free_list_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L5141)

  **Call shape [`gb_free_list_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L5141):**

  ```lm2
  os\memory\gb\free_list_init_from_allocator(input_fl input_backing input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:5564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5564)

  Source: [gb.h:1264](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1264)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_31e1d7e0b369b0af).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_free_list_init_from_allocator](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1264)

- [`os\memory\heap_allocator`](../../docs/core_catalog/bindings/os.lm2#L5197)

  Probably use a custom heap allocator system that doesn't depend on malloc/free Base it off TCMalloc or something else? Or something entirely custom?

  **Call shape [`gb_heap_allocator`](../../docs/core_catalog/bindings/os.lm2#L5197):**

  ```lm2
  os\memory\gb\heap_allocator()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [gb.h:4878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4878)

  Source: [gb.h:1142](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1142) · [gb.h:1144](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1144)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_37586b9166e0c1d4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_heap_allocator](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1144)

- [`os\memory\heap_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5007)

  **Call shape [`gb_heap_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5007):**

  ```lm2
  os\memory\gb\heap_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1145](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1145)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a0db980c7b2d80e6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_heap_allocator_proc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1145)

- [`os\memory\pool_allocator`](../../docs/core_catalog/bindings/os.lm2#L5253)

  Allocation Types: alloc, free

  **Call shape [`gb_pool_allocator`](../../docs/core_catalog/bindings/os.lm2#L5253):**

  ```lm2
  os\memory\gb\pool_allocator(input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:5476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5476)

  Source: [gb.h:1214](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1214) · [gb.h:1215](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1215)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_2e7399b32ed5df54).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_pool_allocator](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1215)

- [`os\memory\pool_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5018)

  **Call shape [`gb_pool_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5018):**

  ```lm2
  os\memory\gb\pool_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:1216](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1216)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d4c14a922abdba5b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_pool_allocator_proc](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1216)

- [`os\memory\pool_free`](../../docs/core_catalog/bindings/os.lm2#L5261)

  **Call shape [`gb_pool_free`](../../docs/core_catalog/bindings/os.lm2#L5261):**

  ```lm2
  os\memory\gb\pool_free(input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:5469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5469)

  Source: [gb.h:1212](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1212)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_f411834760b53829).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_pool_free](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1212)

- [`os\memory\pool_init`](../../docs/core_catalog/bindings/os.lm2#L5169)

  **Call shape [`gb_pool_init`](../../docs/core_catalog/bindings/os.lm2#L5169):**

  ```lm2
  os\memory\gb\pool_init(input_pool input_backing input_num_blocks input_block_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:5434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5434)

  Source: [gb.h:1210](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1210)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_34a2f3cb2f451f2c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_pool_init](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1210)

- [`os\memory\tlsf_add_pool`](../../docs/core_catalog/bindings/os.lm2#L5636)

  Add/remove memory pools.

  **Call shape [`tlsf_add_pool`](../../docs/core_catalog/bindings/os.lm2#L5636):**

  ```lm2
  os\memory\tlsf\tlsf_add_pool(input_tlsf input_mem input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tlsf.c:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-980)

  Source: [tlsf.h:58](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L58) · [tlsf.h:59](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_a4a44249e1e80267).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_check_pool`](../../docs/core_catalog/bindings/os.lm2#L5737)

  **Call shape [`tlsf_check_pool`](../../docs/core_catalog/bindings/os.lm2#L5737):**

  ```lm2
  os\memory\tlsf\tlsf_check_pool(input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tlsf.c:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-932)

  Source: [tlsf.h:84](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_dbe1c9de6b052ea6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_create_with_pool`](../../docs/core_catalog/bindings/os.lm2#L5599)

  **Call shape [`tlsf_create_with_pool`](../../docs/core_catalog/bindings/os.lm2#L5599):**

  ```lm2
  os\memory\tlsf\tlsf_create_with_pool(input_mem input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tlsf.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1097)

  Source: [tlsf.h:54](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_2240c27fdeb3c84b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_free`](../../docs/core_catalog/bindings/os.lm2#L5621)

  **Call shape [`tlsf_free`](../../docs/core_catalog/bindings/os.lm2#L5621):**

  ```lm2
  os\memory\tlsf\tlsf_free(input_tlsf input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tlsf.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1180)

  Source: [tlsf.h:66](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_31a02f439095fba3).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_get_pool`](../../docs/core_catalog/bindings/os.lm2#L5788)

  **Call shape [`tlsf_get_pool`](../../docs/core_catalog/bindings/os.lm2#L5788):**

  ```lm2
  os\memory\tlsf\tlsf_get_pool(input_tlsf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tlsf.c:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1110)

  Source: [tlsf.h:56](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_1444dfad5bbe19a9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_malloc`](../../docs/core_catalog/bindings/os.lm2#L5666)

  malloc/memalign/realloc/free replacements.

  **Call shape [`tlsf_malloc`](../../docs/core_catalog/bindings/os.lm2#L5666):**

  ```lm2
  os\memory\tlsf\tlsf_malloc(input_tlsf input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tlsf.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1115)

  Source: [tlsf.h:62](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L62) · [tlsf.h:63](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L63)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_461df9bc6b916efa).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_realloc`](../../docs/core_catalog/bindings/os.lm2#L5653)

  * The TLSF block information provides us with enough information to * provide a reasonably intelligent implementation of realloc, growing or * shrinking the currently allocated block as required. * * This routine handles the somewhat esoteric edge cases of realloc: * - a non-zero size with a null pointer will behave like malloc * - a zero size with a non-null pointer will behave like free * - a request that cannot be satisfied will leave the original buffer * untouched * - an extended buffer size will leave the newly-allocated area with * contents undefined

  **Call shape [`tlsf_realloc`](../../docs/core_catalog/bindings/os.lm2#L5653):**

  ```lm2
  os\memory\tlsf\tlsf_realloc(input_tlsf input_ptr input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tlsf.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1208)

  Source: [tlsf.c:1195](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.c#L1195) · [tlsf.h:65](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_c81c88dc3c771f71).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_remove_pool`](../../docs/core_catalog/bindings/os.lm2#L5610)

  **Call shape [`tlsf_remove_pool`](../../docs/core_catalog/bindings/os.lm2#L5610):**

  ```lm2
  os\memory\tlsf\tlsf_remove_pool(input_tlsf input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tlsf.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1029)

  Source: [tlsf.h:60](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_d7ec2c6ba1a89a6f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_walk_pool`](../../docs/core_catalog/bindings/os.lm2#L5587)

  **Call shape [`tlsf_walk_pool`](../../docs/core_catalog/bindings/os.lm2#L5587):**

  ```lm2
  os\memory\tlsf\tlsf_walk_pool(input_pool input_walker input_user)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tlsf.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-904)

  Source: [tlsf.h:81](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_d07765b0f992f17d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

<a id="purpose-mapping"></a>
## Memory mapping and protection

Mapping associates a memory region with a resource; protection defines permitted accesses.

| Arguments | Purpose and use |
| --- | --- |
| `newmmap`, `file`, `offset`, `size`, `flag`, `cntxt`, `new_mmap`, `old_mmap`, `p`, `addr`, `mm` | Mmap_create writes a mapping through newmmap: file is open, offset/size are byte offset/length, flag sets access, and cntxt owns its record. Dup creates new_mmap from old_mmap in pool p. Mmap_offset writes the address offset bytes from mm’s start through addr. |
| `m`, `filename`, `pool`, `flags`, `reqsize` | Create/attach writes the segment record through m; other methods take an existing m. Reqsize is the new segment’s bytes, filename names it (NULL in create requests anonymous memory), pool owns the record, and flags is an APR_SHM_* mask. Detach detaches an attachment, destroy destroys a created segment, and remove removes a named resource. |
| `ptr` | A TLSF-allocated block: block_size returns its internal byte size, which may exceed the original request. |

Tlsf_block_size_min/max takes no arguments and returns internal block-size limits.

- [`os\memory\mmap_create`](../../docs/core_catalog/bindings/os.lm2#L3791)

  Create a new mmap'ed file out of an existing APR file.

  **Call shape [`apr_mmap_create`](../../docs/core_catalog/bindings/os.lm2#L3791):**

  ```lm2
  os\memory\apr\mmap_create(input_newmmap input_file input_offset input_size input_flag input_cntxt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [unix/mmap.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Funix%2Fmmap.c&lang=en#line-74) · [win32/mmap.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Fwin32%2Fmmap.c&lang=en#line-68)

  Source: [apr_mmap.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L120) · [apr_mmap.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L133)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bcbf43e70d2837b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\mmap_dup`](../../docs/core_catalog/bindings/os.lm2#L3806)

  Duplicate the specified MMAP.

  **Call shape [`apr_mmap_dup`](../../docs/core_catalog/bindings/os.lm2#L3806):**

  ```lm2
  os\memory\apr\mmap_dup(input_new_mmap input_old_mmap input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [unix/mmap.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Funix%2Fmmap.c&lang=en#line-153) · [win32/mmap.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Fwin32%2Fmmap.c&lang=en#line-142)

  Source: [apr_mmap.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L138) · [apr_mmap.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c72ae732ffed8e59).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\mmap_offset`](../../docs/core_catalog/bindings/os.lm2#L3769)

  Move the pointer into the mmap'ed file to the specified offset.

  **Call shape [`apr_mmap_offset`](../../docs/core_catalog/bindings/os.lm2#L3769):**

  ```lm2
  os\memory\apr\mmap_offset(input_addr input_mm input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [common.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Funix%2Fcommon.c&lang=en#line-33)

  Source: [apr_mmap.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L154) · [apr_mmap.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L160)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_62eede0a35b0dac0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_attach`](../../docs/core_catalog/bindings/os.lm2#L3979)

  Attach to a shared memory segment that was created by another process.

  **Call shape [`apr_shm_attach`](../../docs/core_catalog/bindings/os.lm2#L3979):**

  ```lm2
  os\memory\apr\shm_attach(input_m input_filename input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/shm.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=en#line-113) · [os2/shm.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=en#line-85) · [unix/shm.c:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=en#line-532) · [win32/shm.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=en#line-393)

  Source: [apr_shm.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L160) · [apr_shm.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_748a7819af53c4c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_attach_ex`](../../docs/core_catalog/bindings/os.lm2#L3997)

  Attach to a shared memory segment that was created by another process, with platform-specific processing.

  **Call shape [`apr_shm_attach_ex`](../../docs/core_catalog/bindings/os.lm2#L3997):**

  ```lm2
  os\memory\apr\shm_attach_ex(input_m input_filename input_pool input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/shm.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=en#line-155) · [os2/shm.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=en#line-107) · [unix/shm.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=en#line-666) · [win32/shm.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=en#line-351)

  Source: [apr_shm.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L173) · [apr_shm.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L183)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_08dba13bfc0dc8c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_baseaddr_get`](../../docs/core_catalog/bindings/os.lm2#L4202)

  Retrieve the base address of the shared memory segment. NOTE: This address is only usable within the callers address space, since this API does not guarantee that other attaching processes will maintain the same address mapping.

  **Result:** address, aligned by APR_ALIGN_DEFAULT.

  **Call shape [`apr_shm_baseaddr_get`](../../docs/core_catalog/bindings/os.lm2#L4202):**

  ```lm2
  os\memory\apr\shm_baseaddr_get(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/shm.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=en#line-169) · [os2/shm.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=en#line-126) · [unix/shm.c:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=en#line-681) · [win32/shm.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=en#line-407)

  Source: [apr_shm.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L195) · [apr_shm.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L204)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_10a659799c0540d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_create`](../../docs/core_catalog/bindings/os.lm2#L3941)

  Create and make accessible a shared memory segment with default properties. A note about Anonymous vs. Named shared memory segments: Not all plaforms support anonymous shared memory segments, but in some cases it is prefered over other types of shared memory implementations. Passing a NULL 'file' parameter to this function will cause the subsystem to use anonymous shared memory segments. If such a system is not available, APR_ENOTIMPL is returned. A note about allocation sizes: On some platforms it is necessary to store some metainformation about the segment within the actual segment. In order to supply the caller with the requested size it may be necessary for the implementation to request a slightly greater segment length from the subsystem. In all cases, the apr_shm_baseaddr_get() function will return the first usable byte of memory.

  **Call shape [`apr_shm_create`](../../docs/core_catalog/bindings/os.lm2#L3941):**

  ```lm2
  os\memory\apr\shm_create(input_m input_reqsize input_filename input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/shm.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=en#line-36) · [os2/shm.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=en#line-29) · [unix/shm.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=en#line-144) · [win32/shm.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=en#line-243)

  Source: [apr_shm.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L46) · [apr_shm.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b0448267e7a093da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_create_ex`](../../docs/core_catalog/bindings/os.lm2#L3963)

  Create and make accessible a shared memory segment with platform- specific processing. A note about Anonymous vs. Named shared memory segments: Not all plaforms support anonymous shared memory segments, but in some cases it is prefered over other types of shared memory implementations. Passing a NULL 'file' parameter to this function will cause the subsystem to use anonymous shared memory segments. If such a system is not available, APR_ENOTIMPL is returned. A note about allocation sizes: On some platforms it is necessary to store some metainformation about the segment within the actual segment. In order to supply the caller with the requested size it may be necessary for the implementation to request a slightly greater segment length from the subsystem. In all cases, the apr_shm_baseaddr_get() function will return the first usable byte of memory.

  **Call shape [`apr_shm_create_ex`](../../docs/core_catalog/bindings/os.lm2#L3963):**

  ```lm2
  os\memory\apr\shm_create_ex(input_m input_reqsize input_filename input_pool input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/shm.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=en#line-74) · [os2/shm.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=en#line-59) · [unix/shm.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=en#line-424) · [win32/shm.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=en#line-117)

  Source: [apr_shm.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L90) · [apr_shm.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L115)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0d92c691e5e3bb4d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_destroy`](../../docs/core_catalog/bindings/os.lm2#L4172)

  Destroy a shared memory segment and associated memory.

  **Call shape [`apr_shm_destroy`](../../docs/core_catalog/bindings/os.lm2#L4172):**

  ```lm2
  os\memory\apr\shm_destroy(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/shm.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=en#line-83) · [os2/shm.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=en#line-68) · [unix/shm.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=en#line-502) · [win32/shm.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=en#line-251)

  Source: [apr_shm.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L154) · [apr_shm.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_57d7292358fa4c0a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_detach`](../../docs/core_catalog/bindings/os.lm2#L4178)

  Detach from a shared memory segment without destroying it.

  **Call shape [`apr_shm_detach`](../../docs/core_catalog/bindings/os.lm2#L4178):**

  ```lm2
  os\memory\apr\shm_detach(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/shm.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=en#line-163) · [os2/shm.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=en#line-115) · [unix/shm.c:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=en#line-674) · [win32/shm.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=en#line-400)

  Source: [apr_shm.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L188) · [apr_shm.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L193)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b0ef60bbcc4775e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_remove`](../../docs/core_catalog/bindings/os.lm2#L3446)

  Remove named resource associated with a shared memory segment, preventing attachments to the resource, but not destroying it. This function is only supported on platforms which support name-based shared memory segments, and will return APR_ENOTIMPL on platforms without such support. Removing the file while the shm is in use is not entirely portable, caller may use this to enhance obscurity of the resource, but be prepared for the call to fail, and for concurrent attempts to create a resource of the same name to also fail. The pool cleanup of apr_shm_create (apr_shm_destroy) also removes the named resource.

  **Call shape [`apr_shm_remove`](../../docs/core_catalog/bindings/os.lm2#L3446):**

  ```lm2
  os\memory\apr\shm_remove(input_filename input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/shm.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=en#line-91) · [os2/shm.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=en#line-74) · [unix/shm.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=en#line-433) · [win32/shm.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=en#line-258)

  Source: [apr_shm.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L121) · [apr_shm.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_336c214381fd8f9c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_size_get`](../../docs/core_catalog/bindings/os.lm2#L4189)

  Retrieve the length of a shared memory segment in bytes.

  **Call shape [`apr_shm_size_get`](../../docs/core_catalog/bindings/os.lm2#L4189):**

  ```lm2
  os\memory\apr\shm_size_get(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [beos/shm.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=en#line-174) · [os2/shm.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=en#line-131) · [unix/shm.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=en#line-686) · [win32/shm.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=en#line-412)

  Source: [apr_shm.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L206) · [apr_shm.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_09b93b9ae4b68927).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\tlsf_block_size`](../../docs/core_catalog/bindings/os.lm2#L5758)

  Returns internal block size, not original request size

  **Call shape [`tlsf_block_size`](../../docs/core_catalog/bindings/os.lm2#L5758):**

  ```lm2
  os\memory\tlsf\tlsf_block_size(input_ptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tlsf.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-921)

  Source: [tlsf.h:68](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L68) · [tlsf.h:69](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_f0d9f2e58c0cf353).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_block_size_max`](../../docs/core_catalog/bindings/os.lm2#L5699)

  **Call shape [`tlsf_block_size_max`](../../docs/core_catalog/bindings/os.lm2#L5699):**

  ```lm2
  os\memory\tlsf\tlsf_block_size_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [tlsf.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-960)

  Source: [tlsf.h:75](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_f0d9dcc7295e2083).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_block_size_min`](../../docs/core_catalog/bindings/os.lm2#L5704)

  **Call shape [`tlsf_block_size_min`](../../docs/core_catalog/bindings/os.lm2#L5704):**

  ```lm2
  os\memory\tlsf\tlsf_block_size_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [tlsf.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-955)

  Source: [tlsf.h:74](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_7cae2946c705ca8a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

<a id="purpose-bytes"></a>
## Byte copying and comparison

Operations use specified regions with explicitly supplied lengths.

| Arguments | Purpose and use |
| --- | --- |
| `malloc_func`, `calloc_func`, `realloc_func`, `free_func` | Input SDL memory-management functions. Install them before the first SDL allocations so allocation and release use a compatible set. |
| `dst`, `src`, `len`, `dest`, `source`, `size`, `n` | Source and destination ranges to copy; len/size/n is the byte count. Memcpy/memcopy requires non-overlapping ranges; memmove permits overlap. |
| `s1`, `s2`, `len`, `size`, `a`, `b`, `n` | Two input ranges and their byte length for comparison. The result’s sign gives ordering; 0 means equality. |
| `dst`, `c`, `len`, `val`, `dwords`, `data`, `byte_value`, `size`, `value`, `n` | Memset fills dst/data with the low byte of c/value/byte_value; len/size/n counts bytes. SDL_memset4 writes dwords 32-bit val elements, so dwords counts elements rather than bytes. |
| `i`, `j`, `size` | Two writable size-byte ranges whose contents gb_memswap exchanges. |
| `rmm`, `entity` | The RMM manager and address entity of one of its allocations; offset_get converts the address to an apr_rmm_off_t offset. |

- [`os\memory\SetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5445)

  Replace SDL's memory allocation functions with a custom set.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5445):**

  ```lm2
  os\memory\sdl\SetMemoryFunctions(input_malloc_func input_calloc_func input_realloc_func input_free_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_malloc.c:6417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=en#line-6417)

  Source: [SDL_stdinc.h:1552](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1552) · [SDL_stdinc.h:1578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1578)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d641caaf7fb113a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetMemoryFunctions](https://wiki.libsdl.org/SDL3/SDL_SetMemoryFunctions) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\memcmp`](../../docs/core_catalog/bindings/os.lm2#L5462)

  Compare two buffers of memory.

  **Result:** less than zero if s1 is "less than" s2, greater than zero if s1 is
  "greater than" s2, and zero if the buffers match exactly for `len`
  bytes.

  **Call shape [`SDL_memcmp`](../../docs/core_catalog/bindings/os.lm2#L5462):**

  ```lm2
  os\memory\sdl\memcmp(input_s1 input_s2 input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_string.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-695)

  Source: [SDL_stdinc.h:2677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2677) · [SDL_stdinc.h:2691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2691)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed7d854fd97afc58).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_memcmp](https://wiki.libsdl.org/SDL3/SDL_memcmp) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\memcpy`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_284709e45d20b3d9)

  Copy non-overlapping memory.

  **Result:** `dst`.

  **Call form `SDL_memcpy`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  **C implementation:** [SDL_memcpy.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_memcpy.c&lang=en#line-30)

  Source: [SDL_stdinc.h:2487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2487) · [SDL_stdinc.h:2505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2505)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_284709e45d20b3d9).

  **Further reading:** [DevDocs: memcpy (related C operation)](https://devdocs.io/c/string/byte/memcpy) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_memcpy](https://wiki.libsdl.org/SDL3/SDL_memcpy) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\sdl\memmove`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1babe0bd421fc5cb)

  Copy memory ranges that might overlap.

  **Result:** `dst`.

  **Call form `SDL_memmove`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  **C implementation:** [SDL_memmove.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_memmove.c&lang=en#line-30)

  Source: [SDL_stdinc.h:2544](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2544) · [SDL_stdinc.h:2561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2561)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1babe0bd421fc5cb).

  **Further reading:** [DevDocs: memmove (related C operation)](https://devdocs.io/c/string/byte/memmove) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_memmove](https://wiki.libsdl.org/SDL3/SDL_memmove) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\sdl\memset`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b0c24590daabf4da)

  Initialize all bytes of buffer of memory to a specific value.

  **Result:** `dst`.

  **Call form `SDL_memset`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  **C implementation:** [SDL_memset.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_memset.c&lang=en#line-30)

  Source: [SDL_stdinc.h:2571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2571) · [SDL_stdinc.h:2589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2589)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b0c24590daabf4da).

  **Further reading:** [DevDocs: memset (related C operation)](https://devdocs.io/c/string/byte/memset) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_memset](https://wiki.libsdl.org/SDL3/SDL_memset) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\memset4`](../../docs/core_catalog/bindings/os.lm2#L5503)

  Initialize all 32-bit words of buffer of memory to a specific value.

  **Result:** `dst`.

  **Call shape [`SDL_memset4`](../../docs/core_catalog/bindings/os.lm2#L5503):**

  ```lm2
  os\memory\sdl\memset4(input_dst input_val input_dwords)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_memset.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_memset.c&lang=en#line-83)

  Source: [SDL_memset.c:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/stdlib/SDL_memset.c#L82) · [SDL_stdinc.h:2591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2591)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_12d4447e44a29330).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_memset4](https://wiki.libsdl.org/SDL3/SDL_memset4) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\rmm_offset_get`](../../docs/core_catalog/bindings/os.lm2#L4476)

  Compute the offset of a relocatable allocation of memory

  **Call shape [`apr_rmm_offset_get`](../../docs/core_catalog/bindings/os.lm2#L4476):**

  ```lm2
  os\memory\apr_util\rmm_offset_get(input_rmm input_entity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_rmm.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-441)

  Source: [apr_rmm.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L119) · [apr_rmm.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c25aa7678e28dd85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\memcompare`](../../docs/core_catalog/bindings/os.lm2#L4792)

  **Call shape [`gb_memcompare`](../../docs/core_catalog/bindings/os.lm2#L4792):**

  ```lm2
  os\memory\gb\memcompare(input_s1 input_s2 input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:3938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3938)

  Source: [gb.h:819](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L819)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_513c04371e168498).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_memcompare](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L819)

- [`os\memory\memcopy`](../../docs/core_catalog/bindings/os.lm2#L4956)

  **Call shape [`gb_memcopy`](../../docs/core_catalog/bindings/os.lm2#L4956):**

  ```lm2
  os\memory\gb\memcopy(input_dest input_source input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:3662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3662)

  Source: [gb.h:816](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L816)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7b4269e649637d2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_memcopy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L816)

- [`os\memory\memmove`](../../docs/core_catalog/bindings/os.lm2#L4963)

  **Call shape [`gb_memmove`](../../docs/core_catalog/bindings/os.lm2#L4963):**

  ```lm2
  os\memory\gb\memmove(input_dest input_source input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3822)

  Source: [gb.h:817](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L817)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_0be80850377bfa5d).

  **Further reading:** [DevDocs: memmove (related C operation)](https://devdocs.io/c/string/byte/memmove) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_memmove](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L817)

- [`os\memory\memset`](../../docs/core_catalog/bindings/os.lm2#L5058)

  **Call shape [`gb_memset`](../../docs/core_catalog/bindings/os.lm2#L5058):**

  ```lm2
  os\memory\gb\memset(input_data input_byte_value input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:3869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3869)

  Source: [gb.h:818](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L818)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e2f57d4c3a035723).

  **Further reading:** [DevDocs: memset (related C operation)](https://devdocs.io/c/string/byte/memset) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_memset](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L818)

- [`os\memory\memswap`](../../docs/core_catalog/bindings/os.lm2#L5044)

  **Call shape [`gb_memswap`](../../docs/core_catalog/bindings/os.lm2#L5044):**

  ```lm2
  os\memory\gb\memswap(input_i input_j input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:3956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3956)

  Source: [gb.h:820](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L820)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e7b5a79f907259b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_memswap](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L820)

- [`os\memory\lmx_ea_memcmp`](../../docs/core_catalog/bindings/os.lm2#L4580)

  **Call shape [`lmx_ea_memcmp`](../../docs/core_catalog/bindings/os.lm2#L4580):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memcmp(input_a input_b input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [memcmp.c:3 (memcmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemcmp.c&lang=en#line-3)

  Source: [lmx_ea_libc.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_e3d3c92578b9a147).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`os\memory\lmx_ea_memcpy`](../../docs/core_catalog/bindings/os.lm2#L4631)

  **Call shape [`lmx_ea_memcpy`](../../docs/core_catalog/bindings/os.lm2#L4631):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memcpy(input_dst input_src input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [memcpy.c:49 (memcpy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemcpy.c&lang=en#line-49)

  Source: [lmx_ea_libc.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L34)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_195a6386dbe920a8).

  **Further reading:** [DevDocs: memcpy (related C operation)](https://devdocs.io/c/string/byte/memcpy) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`os\memory\lmx_ea_memmove`](../../docs/core_catalog/bindings/os.lm2#L4638)

  **Call shape [`lmx_ea_memmove`](../../docs/core_catalog/bindings/os.lm2#L4638):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memmove(input_dst input_src input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [memmove.c:3 (memmove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemmove.c&lang=en#line-3)

  Source: [lmx_ea_libc.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L35)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_a801a34c83a6bb99).

  **Further reading:** [DevDocs: memmove (related C operation)](https://devdocs.io/c/string/byte/memmove) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`os\memory\lmx_ea_memset`](../../docs/core_catalog/bindings/os.lm2#L4652)

  **Call shape [`lmx_ea_memset`](../../docs/core_catalog/bindings/os.lm2#L4652):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memset(input_dst input_value input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [memset.c:7 (memset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemset.c&lang=en#line-7)

  Source: [lmx_ea_libc.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_186cf5fad08173b8).

  **Further reading:** [DevDocs: memset (related C operation)](https://devdocs.io/c/string/byte/memset) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

<a id="purpose-status"></a>
## Memory sizes and diagnostics

Queries report sizes, alignment and the state of the selected memory mechanism.

### Memory operations

Operations use an explicitly supplied memory range and size.

| Arguments | Purpose and use |
| --- | --- |
| `malloc_func`, `calloc_func`, `realloc_func`, `free_func` | Output pointers for SDL memory functions: GetMemoryFunctions retrieves the active set, and GetOriginalMemoryFunctions the original set. |
| `rmm`, `lock`, `membuf`, `cont`, `memsize` | Init/attach writes the manager through rmm over external membuf; init takes its memsize byte length. Lock supplies shared locking, cont owns the manager record, and detach releases the local attachment record. |
| `rmm`, `entity` | Addr_get takes offset entity in rmm and returns its corresponding address. |
| `arena`, `start`, `size`, `parent_arena` | Arena is the gb state to initialize or check. Init_from_memory uses size external bytes at start; init_sub obtains that size from parent_arena. Arena_check verifies that no temporary arenas remain active. |
| `data`, `byte_value`, `size`, `src`, `value`, `n` | The input range and target byte; size/n is the byte length. Memchr searches forward, memrchr backward; the result points to the matching byte or is NULL. |
| `hay`, `hay_n`, `needle`, `needle_n` | Search for needle_n bytes from needle within hay of hay_n bytes; both ranges may contain NUL. |
| `data`, `size` | Gb_virtual_memory constructs a descriptor for an existing data/size range. It does not itself allocate or map memory. |

- [`os\memory\GetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5478)

  Get the current set of SDL memory functions.

  **Call shape [`SDL_GetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5478):**

  ```lm2
  os\memory\sdl\GetMemoryFunctions(input_malloc_func input_calloc_func input_realloc_func input_free_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_malloc.c:6398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=en#line-6398)

  Source: [SDL_stdinc.h:1530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1530) · [SDL_stdinc.h:1547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1547)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_26abf8a240362665).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetMemoryFunctions](https://wiki.libsdl.org/SDL3/SDL_GetMemoryFunctions) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\GetOriginalMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5487)

  Get the original set of SDL memory functions.

  **Call shape [`SDL_GetOriginalMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5487):**

  ```lm2
  os\memory\sdl\GetOriginalMemoryFunctions(input_malloc_func input_calloc_func input_realloc_func input_free_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_malloc.c:6379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=en#line-6379)

  Source: [SDL_malloc.c:6368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/src/stdlib/SDL_malloc.c#L6368) · [SDL_stdinc.h:1508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1508)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea6512ccfcdfcb2e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetOriginalMemoryFunctions](https://wiki.libsdl.org/SDL3/SDL_GetOriginalMemoryFunctions) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\rmm_addr_get`](../../docs/core_catalog/bindings/os.lm2#L4443)

  Retrieve the physical address of a relocatable allocation of memory

  **Result:** address The address, aligned with APR_ALIGN_DEFAULT.

  **Call shape [`apr_rmm_addr_get`](../../docs/core_catalog/bindings/os.lm2#L4443):**

  ```lm2
  os\memory\apr_util\rmm_addr_get(input_rmm input_entity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_rmm.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-434)

  Source: [apr_rmm.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L111) · [apr_rmm.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1c80865e12352976).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\rmm_attach`](../../docs/core_catalog/bindings/os.lm2#L4528)

  Attach to a relocatable memory block already managed by the apr_rmm API.

  **Call shape [`apr_rmm_attach`](../../docs/core_catalog/bindings/os.lm2#L4528):**

  ```lm2
  os\memory\apr_util\rmm_attach(input_rmm input_lock input_membuf input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_rmm.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-281)

  Source: [apr_rmm.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L66) · [apr_rmm.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e3e9a267d77b5f92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\rmm_detach`](../../docs/core_catalog/bindings/os.lm2#L4545)

  Detach from the managed block of memory.

  **Call shape [`apr_rmm_detach`](../../docs/core_catalog/bindings/os.lm2#L4545):**

  ```lm2
  os\memory\apr_util\rmm_detach(input_rmm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_rmm.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-301)

  Source: [apr_rmm.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L76) · [apr_rmm.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_648e56c36331dad3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\rmm_init`](../../docs/core_catalog/bindings/os.lm2#L4511)

  Initialize a relocatable memory block to be managed by the apr_rmm API. Both @param membuf and @param memsize must be aligned (for instance using APR_ALIGN_DEFAULT).

  **Call shape [`apr_rmm_init`](../../docs/core_catalog/bindings/os.lm2#L4511):**

  ```lm2
  os\memory\apr_util\rmm_init(input_rmm input_lock input_membuf input_memsize input_cont)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_rmm.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-213)

  Source: [apr_rmm.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L45) · [apr_rmm.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b15de209146a276e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\arena_check`](../../docs/core_catalog/bindings/os.lm2#L5226)

  **Call shape [`gb_arena_check`](../../docs/core_catalog/bindings/os.lm2#L5226):**

  ```lm2
  os\memory\gb\arena_check(input_arena)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:5354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5354)

  Source: [gb.h:1173](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1173)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e3651ac62f58b712).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_arena_check](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1173)

- [`os\memory\arena_init_from_memory`](../../docs/core_catalog/bindings/os.lm2#L5115)

  **Call shape [`gb_arena_init_from_memory`](../../docs/core_catalog/bindings/os.lm2#L5115):**

  ```lm2
  os\memory\gb\arena_init_from_memory(input_arena input_start input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:5308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5308)

  Source: [gb.h:1166](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1166)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b72b7620e31681e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_arena_init_from_memory](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1166)

- [`os\memory\arena_init_sub`](../../docs/core_catalog/bindings/os.lm2#L5128)

  **Call shape [`gb_arena_init_sub`](../../docs/core_catalog/bindings/os.lm2#L5128):**

  ```lm2
  os\memory\gb\arena_init_sub(input_arena input_parent_arena input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:5325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5325)

  Source: [gb.h:1168](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1168)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e0f877d3ef0b5d67).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_arena_init_sub](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1168)

- [`os\memory\memchr`](../../docs/core_catalog/bindings/os.lm2#L4806)

  **Call shape [`gb_memchr`](../../docs/core_catalog/bindings/os.lm2#L4806):**

  ```lm2
  os\memory\gb\memchr(input_data input_byte_value input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:3994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3994)

  Source: [gb.h:821](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L821)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_4a1aef0335fe53ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_memchr](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L821)

- [`os\memory\memrchr`](../../docs/core_catalog/bindings/os.lm2#L4813)

  **Call shape [`gb_memrchr`](../../docs/core_catalog/bindings/os.lm2#L4813):**

  ```lm2
  os\memory\gb\memrchr(input_data input_byte_value input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4020)

  Source: [gb.h:822](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L822)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_420b6e009dcbd52d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_memrchr](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L822)

- [`os\memory\virtual_memory`](../../docs/core_catalog/bindings/os.lm2#L5031)

  /////////////////////////////////////////////////////////////

  **Call shape [`gb_virtual_memory`](../../docs/core_catalog/bindings/os.lm2#L5031):**

  ```lm2
  os\memory\gb\virtual_memory(input_data input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:5181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5181)

  Source: [gb.h:5175](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L5175) · [gb.h:1068](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1068)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_513f092ec8b81038).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_virtual_memory](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1068)

- [`os\memory\lmx_ea_memchr`](../../docs/core_catalog/bindings/os.lm2#L4594)

  **Call shape [`lmx_ea_memchr`](../../docs/core_catalog/bindings/os.lm2#L4594):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memchr(input_src input_value input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [memchr.c:13 (memchr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemchr.c&lang=en#line-13)

  Source: [lmx_ea_libc.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L38)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_3b3ba37911e6f72b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`os\memory\lmx_ea_memmem`](../../docs/core_catalog/bindings/os.lm2#L4617)

  **Call shape [`lmx_ea_memmem`](../../docs/core_catalog/bindings/os.lm2#L4617):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memmem(input_hay input_hay_n input_needle input_needle_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [memmem.c:34 (memmem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemmem.c&lang=en#line-34)

  Source: [lmx_ea_libc.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_7d3aad6999a6938d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`os\memory\lmx_ea_memrchr`](../../docs/core_catalog/bindings/os.lm2#L4601)

  **Call shape [`lmx_ea_memrchr`](../../docs/core_catalog/bindings/os.lm2#L4601):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memrchr(input_src input_value input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [memrchr.c:7 (__memrchr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemrchr.c&lang=en#line-7)

  Source: [lmx_ea_libc.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_9aec3123261ce331).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

| Arguments | Purpose and use |
| --- | --- |
| `rmm` | The APR RMM manager whose relocatable-region management structures are destroyed; the external buffer remains its owner’s responsibility. |

- [`os\memory\rmm_destroy`](../../docs/core_catalog/bindings/os.lm2#L4539)

  Destroy a managed memory block.

  **Call shape [`apr_rmm_destroy`](../../docs/core_catalog/bindings/os.lm2#L4539):**

  ```lm2
  os\memory\apr_util\rmm_destroy(input_rmm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_rmm.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-248)

  Source: [apr_rmm.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L60) · [apr_rmm.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4eee75ff7cdc2c0b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### Alignment and sizes

Size and alignment boundaries determine valid block placement.

| Arguments | Purpose and use |
| --- | --- |
| `n` | The planned number of alloc/calloc allocations used to calculate RMM overhead. |
| `arena`, `alignment` | Alignment is the required power-of-two byte alignment. Alignment_of returns padding to the arena’s next aligned address; size_remaining returns bytes remaining after that padding. |
| `a`, `ptr`, `old_size`, `new_size`, `alignment` | A is the allocator that created ptr. Old_size and new_size are previous and requested byte sizes; resize_align also supplies alignment. Use the returned address because the block may move. |
| `alignment_out` | An optional output for virtual-memory alignment granularity. The return value is the page size in bytes; Windows allocation granularity may differ from page size. |
| `tlsf`, `align`, `bytes` | Tlsf_memalign allocates bytes bytes from the given manager with alignment align. |

Tlsf_align_size and tlsf_size take no arguments and return TLSF’s base alignment and control-structure byte size.

- [`os\memory\rmm_overhead_get`](../../docs/core_catalog/bindings/os.lm2#L4417)

  Compute the required overallocation of memory needed to fit n allocs

  **Call shape [`apr_rmm_overhead_get`](../../docs/core_catalog/bindings/os.lm2#L4417):**

  ```lm2
  os\memory\apr_util\rmm_overhead_get(input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_rmm.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-451)

  Source: [apr_rmm.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L126) · [apr_rmm.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_eba4e2407d9643f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\arena_alignment_of`](../../docs/core_catalog/bindings/os.lm2#L5096)

  **Call shape [`gb_arena_alignment_of`](../../docs/core_catalog/bindings/os.lm2#L5096):**

  ```lm2
  os\memory\gb\arena_alignment_of(input_arena input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:5336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5336)

  Source: [gb.h:1171](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1171)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7a5618cf5c23ab0d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_arena_alignment_of](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1171)

- [`os\memory\arena_size_remaining`](../../docs/core_catalog/bindings/os.lm2#L5102)

  **Call shape [`gb_arena_size_remaining`](../../docs/core_catalog/bindings/os.lm2#L5102):**

  ```lm2
  os\memory\gb\arena_size_remaining(input_arena input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:5349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5349)

  Source: [gb.h:1172](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1172)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7c620084fbf34473).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_arena_size_remaining](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1172)

- [`os\memory\resize`](../../docs/core_catalog/bindings/os.lm2#L4924)

  **Call shape [`gb_resize`](../../docs/core_catalog/bindings/os.lm2#L4924):**

  ```lm2
  os\memory\gb\resize(input_a input_ptr input_old_size input_new_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4035)

  Source: [gb.h:1121](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1121)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_3883ebcaccc40bf7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_resize](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1121)

- [`os\memory\resize_align`](../../docs/core_catalog/bindings/os.lm2#L4942)

  **Call shape [`gb_resize_align`](../../docs/core_catalog/bindings/os.lm2#L4942):**

  ```lm2
  os\memory\gb\resize_align(input_a input_ptr input_old_size input_new_size input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:4036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4036)

  Source: [gb.h:1122](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1122)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_388e80a633a374b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_resize_align](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1122)

- [`os\memory\virtual_memory_page_size`](../../docs/core_catalog/bindings/os.lm2#L5271)

  **Call shape [`gb_virtual_memory_page_size`](../../docs/core_catalog/bindings/os.lm2#L5271):**

  ```lm2
  os\memory\gb\virtual_memory_page_size(input_alignment_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:5238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5238) · [gb.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5285)

  Source: [gb.h:1073](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1073)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_61547321e61465d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_virtual_memory_page_size](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L1073)

- [`os\memory\tlsf_align_size`](../../docs/core_catalog/bindings/os.lm2#L5689)

  **LMX example:**

  ```lm2
  os\memory\tlsf\tlsf_align_size()
  ```

  Source-grounded example from the component help. Expected result: 8. Execution: NOT_RUN.

  **Call shape [`tlsf_align_size`](../../docs/core_catalog/bindings/os.lm2#L5689):**

  ```lm2
  os\memory\tlsf\tlsf_align_size()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [tlsf.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-950)

  Source: [tlsf.h:73](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L73)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_3fc7eeb5bb58776d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_memalign`](../../docs/core_catalog/bindings/os.lm2#L5680)

  **Call shape [`tlsf_memalign`](../../docs/core_catalog/bindings/os.lm2#L5680):**

  ```lm2
  os\memory\tlsf\tlsf_memalign(input_tlsf input_align input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tlsf.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1123)

  Source: [tlsf.h:64](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_95e289a10228409f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_size`](../../docs/core_catalog/bindings/os.lm2#L5717)

  Overheads/limits of internal structures.

  **Call shape [`tlsf_size`](../../docs/core_catalog/bindings/os.lm2#L5717):**

  ```lm2
  os\memory\tlsf\tlsf_size()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [tlsf.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-945)

  Source: [tlsf.c:941](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.c#L941) · [tlsf.h:71](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_3d226a183b34852d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

<a id="example-capi_3fc7eeb5bb58776d"></a>
#### Example: `os\memory\tlsf_align_size`

Query the pool alignment selected by the target word size.

```lm2
Examples:
    usage:
        return: size_t
        run:
            return: os\memory\tlsf_align_size()
```

With these initialized values, the call in CODE is:

```lm2
C99Help_core_helpers_tlsf\Examples\usage\run()
```

Conditions of this example:

- The retained implementation uses alignment 4 for its 32-bit profile and 8 for its 64-bit profile. This portable check accepts exactly those two values; an ABI-specific harness may additionally require the one selected by its target.

The check expects the native result: `4` / `8`.

[LMX example](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lm2#L42) · [LMX test](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lm2#L54)

Test execution status: `NOT_RUN`.

### Pools and block allocation

A pool gives memory a shared lifetime or allocates blocks from a supplied region.

| Arguments | Purpose and use |
| --- | --- |
| `mem` | External memory for the TLSF control structure: at least tlsf_size() bytes aligned to tlsf_align_size(). Tlsf_create initializes it in place; add allocation pools separately. |
| `tlsf` | An initialized TLSF manager. Check returns 0 when consistent. The bundled destroy implementation does not free external memory; its owner must finish using the pools and release that storage. |

- [`os\memory\tlsf_check`](../../docs/core_catalog/bindings/os.lm2#L5779)

  Returns nonzero if any internal consistency check fails.

  **Call shape [`tlsf_check`](../../docs/core_catalog/bindings/os.lm2#L5779):**

  ```lm2
  os\memory\tlsf\tlsf_check(input_tlsf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tlsf.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-844)

  Source: [tlsf.h:82](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L82) · [tlsf.h:83](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L83)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_6cd6e0531a558856).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_create`](../../docs/core_catalog/bindings/os.lm2#L5748)

  Create/destroy a memory pool.

  **Call shape [`tlsf_create`](../../docs/core_catalog/bindings/os.lm2#L5748):**

  ```lm2
  os\memory\tlsf\tlsf_create(input_mem)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tlsf.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1076)

  Source: [tlsf.h:52](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L52) · [tlsf.h:53](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_1ee0a5cb384c014b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_destroy`](../../docs/core_catalog/bindings/os.lm2#L5796)

  **Call shape [`tlsf_destroy`](../../docs/core_catalog/bindings/os.lm2#L5796):**

  ```lm2
  os\memory\tlsf\tlsf_destroy(input_tlsf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tlsf.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1104)

  Source: [tlsf.h:55](https://github.com/mattconte/tlsf/blob/deff9ab509341f264addbd3c8ada533678591905/tlsf.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_7f5bb61fc008155c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

[All operator groups](../operators.en.md)
