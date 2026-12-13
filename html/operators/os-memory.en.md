# Memory

Memory — the Apache APR, Apache APR-util, Embedded Artistry libc, gb, SDL 3 and TLSF libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `os\memory`.

Specify the size and alignment before allocating memory. Use the returned block within its allocated bounds and release it with the mechanism that created it. Pools and mappings add their own lifetime rules.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L4713) | Strings, memory and portable standard-library operations. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L4824) | Memory, strings, containers, files and system services. |
| TLSF | [Help](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lm2) · [Example](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L5742) | Fast memory allocation and release within supplied pools. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L3287) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L4480) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L5524) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`os\memory\GetNumAllocations`](../../docs/core_catalog/bindings/os.lm2#L5680)

  Get the number of outstanding (unfreed) allocations.

  **Result:** the number of allocations or -1 if allocation counting is
  disabled.

  **Call shape [`SDL_GetNumAllocations`](../../docs/core_catalog/bindings/os.lm2#L5680):**

  ```lm2
  os\memory\sdl\GetNumAllocations()
  ```

  <a id="worked-capi_900cb5182f3b5292"></a>
  **LMX example · `SDL_GetNumAllocations`**

  Compare the result of `GetNumAllocations` with a threshold of 16, including the boundary.

  ```lm2
  int: measured := os\memory\sdl\GetNumAllocations(), atLeast16 := measured >= 16
  ```

  The test is false for 15 and true for 16. The measured value remains available.

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_malloc.c:6442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=en#line-6442)

  Source: [SDL_stdinc.h:1625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1625) · [LMX adapter: os.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5673) · [SDL_stdinc.h:1635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1635) · [LMX adapter: os.lm2:5673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5673)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_900cb5182f3b5292).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetNumAllocations](https://wiki.libsdl.org/SDL3/SDL_GetNumAllocations) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\mmap_delete`](../../docs/core_catalog/bindings/os.lm2#L4209)

  Remove a mmap'ed.

  **Call shape [`apr_mmap_delete`](../../docs/core_catalog/bindings/os.lm2#L4209):**

  ```lm2
  os\memory\apr\mmap_delete(input_mm)
  ```

  **C implementation — source variants:** [unix/mmap.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Funix%2Fmmap.c&lang=en#line-167) · [win32/mmap.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Fwin32%2Fmmap.c&lang=en#line-156)

  Source: [apr_mmap.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=en#line-148) · [LMX adapter: os.lm2:4203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4203) · [apr_mmap.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=en#line-152) · [LMX adapter: os.lm2:4203](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4203)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e551359168b3cee5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_delete`](../../docs/core_catalog/bindings/os.lm2#L4297)

  Delete named resource associated with a shared memory segment, preventing attachments to the resource. This function is only supported on platforms which support name-based shared memory segments, and will return APR_ENOTIMPL on platforms without such support. Removing the file while the shm is in use is not entirely portable, caller may use this to enhance obscurity of the resource, but be prepared for the call to fail, and for concurrent attempts to create a resource of the same name to also fail. The pool cleanup of apr_shm_create (apr_shm_destroy) also removes the named resource.

  **Call shape [`apr_shm_delete`](../../docs/core_catalog/bindings/os.lm2#L4297):**

  ```lm2
  os\memory\apr\shm_delete(input_m)
  ```

  **C implementation — source variants:** [beos/shm.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=en#line-103) · [os2/shm.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=en#line-80) · [unix/shm.c:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=en#line-492) · [win32/shm.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=en#line-264)

  Source: [apr_shm.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=en#line-139) · [LMX adapter: os.lm2:4288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4288) · [apr_shm.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=en#line-152) · [LMX adapter: os.lm2:4288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4288)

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

- [`os\memory\aligned_alloc`](../../docs/core_catalog/bindings/os.lm2#L5709)

  Allocate memory aligned to a specific alignment.

  **Result:** a pointer to the aligned memory, or NULL if allocation failed.

  **Call shape [`SDL_aligned_alloc`](../../docs/core_catalog/bindings/os.lm2#L5709):**

  ```lm2
  os\memory\sdl\aligned_alloc(input_alignment input_size)
  ```

  <a id="worked-capi_e7412534ed4ce2e3"></a>
  **LMX example · `SDL_aligned_alloc`**

  Save the address returned by `aligned_alloc` and check it before accessing the data.

  ```lm2
  @os\memory\sdl\SDL_MALLOC_void: address := os\memory\sdl\aligned_alloc(alignment size)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  The memory returned by this function must be freed with SDL_aligned_free(),
  _not_ SDL_free().

  If `alignment` is less than the size of `void *`, it will be increased to
  match that.

  The returned memory address will be a multiple of the alignment value, and
  the size of the memory allocated will be a multiple of the alignment value.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_aligned_free

  </details>

  **C implementation:** [SDL_stdlib.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-526)

  Source: [SDL_stdinc.h:1583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1583) · [LMX adapter: os.lm2:5701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5701) · [SDL_stdinc.h:1605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1605) · [LMX adapter: os.lm2:5701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5701)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e7412534ed4ce2e3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_aligned_alloc](https://wiki.libsdl.org/SDL3/SDL_aligned_alloc) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\aligned_free`](../../docs/core_catalog/bindings/os.lm2#L5690)

  Free memory allocated by SDL_aligned_alloc().

  **Call shape [`SDL_aligned_free`](../../docs/core_catalog/bindings/os.lm2#L5690):**

  ```lm2
  os\memory\sdl\aligned_free(input_mem)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The pointer is no longer valid after this call and cannot be dereferenced
  anymore.

  If `mem` is NULL, this function does nothing.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_aligned_alloc

  </details>

  **C implementation:** [SDL_stdlib.c:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_stdlib.c&lang=en#line-560)

  Source: [SDL_stdinc.h:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1607) · [LMX adapter: os.lm2:5685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5685) · [SDL_stdinc.h:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1623) · [LMX adapter: os.lm2:5685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5685)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f1fa6e8c39feaf99).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_aligned_free](https://wiki.libsdl.org/SDL3/SDL_aligned_free) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\allocator_align`](../../docs/core_catalog/bindings/os.lm2#L3627)

  Get the true size that would be allocated for the given size (including the header and alignment).

  **Result:** The aligned size (or zero on apr_size_t overflow)

  **Call shape [`apr_allocator_align`](../../docs/core_catalog/bindings/os.lm2#L3627):**

  ```lm2
  os\memory\apr\allocator_align(input_allocator input_size)
  ```

  **C implementation:** [apr_pools.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-281)

  Source: [apr_allocator.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=en#line-107) · [LMX adapter: os.lm2:3618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3618) · [apr_allocator.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=en#line-114) · [LMX adapter: os.lm2:3618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3618)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_82781adb4160f8d7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\alloc_align`](../../docs/core_catalog/bindings/os.lm2#L5055)

  Is this a decent default alignment?

  **Call shape [`gb_alloc_align`](../../docs/core_catalog/bindings/os.lm2#L5055):**

  ```lm2
  os\memory\gb\alloc_align(input_a input_size input_alignment)
  ```

  **Implementation in header:** [gb.h:4031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4031) · [LMX adapter: os.lm2:5046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5046)

  Source: [gb.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1108) · [LMX adapter: os.lm2:5046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5046) · [gb.h:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1117) · [LMX adapter: os.lm2:5046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5046)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_84885a0d3159e4fc).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1117 (gb: gb_alloc_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1117) · [LMX adapter: os.lm2:5046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5046)

- [`os\memory\alloc_copy_align`](../../docs/core_catalog/bindings/os.lm2#L5029)

  **Call shape [`gb_alloc_copy_align`](../../docs/core_catalog/bindings/os.lm2#L5029):**

  ```lm2
  os\memory\gb\alloc_copy_align(input_a input_src input_size input_alignment)
  ```

  **Implementation in header:** [gb.h:4041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4041) · [LMX adapter: os.lm2:5019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5019)

  Source: [gb.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1126) · [LMX adapter: os.lm2:5019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5019)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_8f86347cb8ce3ca7).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1126 (gb: gb_alloc_copy_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1126) · [LMX adapter: os.lm2:5019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5019)

- [`os\memory\pool_init_align`](../../docs/core_catalog/bindings/os.lm2#L5335)

  **Call shape [`gb_pool_init_align`](../../docs/core_catalog/bindings/os.lm2#L5335):**

  ```lm2
  os\memory\gb\pool_init_align(input_pool input_backing input_num_blocks input_block_size input_block_align)
  ```

  **Implementation in header:** [gb.h:5438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5438) · [LMX adapter: os.lm2:5325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5325)

  Source: [gb.h:1211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1211) · [LMX adapter: os.lm2:5325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5325)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_1a07ee3ae2b9eafa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1211 (gb: gb_pool_init_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1211) · [LMX adapter: os.lm2:5325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5325)

- [`os\memory\tlsf_alloc_overhead`](../../docs/core_catalog/bindings/os.lm2#L5859)

  **Call shape [`tlsf_alloc_overhead`](../../docs/core_catalog/bindings/os.lm2#L5859):**

  ```lm2
  os\memory\tlsf\tlsf_alloc_overhead()
  ```

  **C implementation:** [tlsf.c:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-975)

  Source: [tlsf.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-77) · [LMX adapter: os.lm2:5849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5849)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_77116bb8edac684c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_pool_overhead`](../../docs/core_catalog/bindings/os.lm2#L5876)

  * Overhead of the TLSF structures in a given memory block passed to * tlsf_add_pool, equal to the overhead of a free block and the * sentinel block.

  **Call shape [`tlsf_pool_overhead`](../../docs/core_catalog/bindings/os.lm2#L5876):**

  ```lm2
  os\memory\tlsf\tlsf_pool_overhead()
  ```

  **C implementation:** [tlsf.c:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-970)

  Source: [tlsf.c:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-965) · [tlsf.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-76) · [LMX adapter: os.lm2:5849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5849)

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

  <details>
  <summary>Details from the library documentation</summary>

  The memory returned by this function must be freed with SDL_free().

  If either of `nmemb` or `size` is 0, they will both be set to 1.

  If the allocation is successful, the returned pointer is guaranteed to be
  aligned to either the *fundamental alignment* (`alignof(max_align_t)` in
  C11 and later) or `2 * sizeof(void *)`, whichever is smaller.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_free
  sa: SDL_malloc
  sa: SDL_realloc

  </details>

  **C implementation:** [SDL_malloc.c:6469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=en#line-6469)

  Source: [SDL_stdinc.h:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1344) · [LMX description: platform_extra_sdl3.lmx:6209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-6209) · [SDL_stdinc.h:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1367) · [LMX description: platform_extra_sdl3.lmx:6209](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-6209)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c0457dbc035b5e93).

  **Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_calloc](https://wiki.libsdl.org/SDL3/SDL_calloc) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\malloc`](../../docs/core_catalog/bindings/os.lm2#L5720)

  Allocate uninitialized memory.

  **Result:** a pointer to the allocated memory, or NULL if allocation failed.

  **Call shape [`SDL_malloc`](../../docs/core_catalog/bindings/os.lm2#L5720):**

  ```lm2
  os\memory\sdl\malloc(input_size)
  ```

  <a id="worked-capi_6b7924152eee87ab"></a>
  **LMX example · `SDL_malloc`**

  Save the address returned by `malloc` and check it before accessing the data.

  ```lm2
  @os\memory\sdl\SDL_MALLOC_void: address := os\memory\sdl\malloc(size)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  <details>
  <summary>Details from the library documentation</summary>

  The allocated memory returned by this function must be freed with
  SDL_free().

  If `size` is 0, it will be set to 1.

  If the allocation is successful, the returned pointer is guaranteed to be
  aligned to either the *fundamental alignment* (`alignof(max_align_t)` in
  C11 and later) or `2 * sizeof(void *)`, whichever is smaller. Use
  SDL_aligned_alloc() if you need to allocate memory aligned to an alignment
  greater than this guarantee.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_free
  sa: SDL_calloc
  sa: SDL_realloc
  sa: SDL_aligned_alloc

  </details>

  **C implementation:** [SDL_malloc.c:6451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=en#line-6451)

  Source: [SDL_stdinc.h:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1316) · [LMX adapter: os.lm2:5713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5713) · [SDL_stdinc.h:1342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1342) · [LMX adapter: os.lm2:5713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5713)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6b7924152eee87ab).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_malloc](https://wiki.libsdl.org/SDL3/SDL_malloc) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\realloc`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_08b6082efee87b15)

  Change the size of allocated memory.

  **Result:** a pointer to the newly allocated memory, or NULL if allocation
  failed.

  **Call form `SDL_realloc`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

  <details>
  <summary>Details from the library documentation</summary>

  The memory returned by this function must be freed with SDL_free().

  If `size` is 0, it will be set to 1. Note that this is unlike some other C
  runtime `realloc` implementations, which may treat `realloc(mem, 0)` the
  same way as `free(mem)`.

  If `mem` is NULL, the behavior of this function is equivalent to
  SDL_malloc(). Otherwise, the function can have one of three possible
  outcomes:

  - If it returns the same pointer as `mem`, it means that `mem` was resized
  in place without freeing.
  - If it returns a different non-NULL pointer, it means that `mem` was freed
  and cannot be dereferenced anymore.
  - If it returns NULL (indicating failure), then `mem` will remain valid and
  must still be freed with SDL_free().

  If the allocation is successfully resized, the returned pointer is
  guaranteed to be aligned to either the *fundamental alignment*
  (`alignof(max_align_t)` in C11 and later) or `2 * sizeof(void *)`,
  whichever is smaller.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_free
  sa: SDL_malloc
  sa: SDL_calloc

  </details>

  **C implementation:** [SDL_malloc.c:6488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=en#line-6488)

  Source: [SDL_stdinc.h:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1369) · [LMX description: platform_extra_sdl3.lmx:6321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-6321) · [SDL_stdinc.h:1407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1407) · [LMX description: platform_extra_sdl3.lmx:6321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-6321)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_08b6082efee87b15).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_realloc](https://wiki.libsdl.org/SDL3/SDL_realloc) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\palloc`](../../docs/core_catalog/bindings/os.lm2#L3702)

  Allocate a block of memory from a pool

  **Result:** The allocated memory

  **Call shape [`apr_palloc`](../../docs/core_catalog/bindings/os.lm2#L3702):**

  ```lm2
  os\memory\apr\palloc(input_p input_size)
  ```

  **C implementation — source variants:** [apr_pools.c:810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-810) · [apr_pools.c:2898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2898)

  Source: [apr_pools.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-424) · [LMX adapter: os.lm2:3693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3693) · [apr_pools.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-430) · [LMX adapter: os.lm2:3693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3693)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4da0de8c89ad291c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\palloc_debug`](../../docs/core_catalog/bindings/os.lm2#L3726)

  Debug version of apr_palloc

  **Result:** See: apr_palloc

  **Call shape [`apr_palloc_debug`](../../docs/core_catalog/bindings/os.lm2#L3726):**

  ```lm2
  os\memory\apr\palloc_debug(input_p input_size input_file_line)
  ```

  **C implementation — source variants:** [apr_pools.c:1793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-1793) · [apr_pools.c:2844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2844)

  Source: [apr_pools.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-436) · [LMX adapter: os.lm2:3715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3715) · [apr_pools.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-444) · [LMX adapter: os.lm2:3715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3715)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e919df55963b99fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pcalloc`](../../docs/core_catalog/bindings/os.lm2#L3710)

  Allocate a block of memory from a pool and set all of the memory to 0

  **Result:** The allocated memory

  **Call shape [`apr_pcalloc`](../../docs/core_catalog/bindings/os.lm2#L3710):**

  ```lm2
  os\memory\apr\pcalloc(input_p input_size)
  ```

  **C implementation — source variants:** [apr_pools.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-904) · [apr_pools.c:2906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2906)

  Source: [apr_pools.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-456) · [LMX adapter: os.lm2:3693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3693) · [apr_pools.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-463) · [LMX adapter: os.lm2:3693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3693)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ef2fd7c12939a8ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pcalloc_debug`](../../docs/core_catalog/bindings/os.lm2#L3735)

  Debug version of apr_pcalloc

  **Result:** See: apr_pcalloc

  **Call shape [`apr_pcalloc_debug`](../../docs/core_catalog/bindings/os.lm2#L3735):**

  ```lm2
  os\memory\apr\pcalloc_debug(input_p input_size input_file_line)
  ```

  **C implementation — source variants:** [apr_pools.c:1809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-1809) · [apr_pools.c:2850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2850)

  Source: [apr_pools.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-468) · [LMX adapter: os.lm2:3715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3715) · [apr_pools.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-476) · [LMX adapter: os.lm2:3715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3715)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_721b6d3df265bbf9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\rmm_calloc`](../../docs/core_catalog/bindings/os.lm2#L4600)

  Allocate memory from the block of relocatable memory and initialize it to zero.

  **Call shape [`apr_rmm_calloc`](../../docs/core_catalog/bindings/os.lm2#L4600):**

  ```lm2
  os\memory\apr_util\rmm_calloc(input_rmm input_reqsize)
  ```

  **C implementation:** [apr_rmm.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-330)

  Source: [apr_rmm.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-97) · [LMX adapter: os.lm2:4592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4592) · [apr_rmm.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-102) · [LMX adapter: os.lm2:4592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4592)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_550e422b805d0719).

  **Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\rmm_malloc`](../../docs/core_catalog/bindings/os.lm2#L4607)

  Allocate memory from the block of relocatable memory.

  **Call shape [`apr_rmm_malloc`](../../docs/core_catalog/bindings/os.lm2#L4607):**

  ```lm2
  os\memory\apr_util\rmm_malloc(input_rmm input_reqsize)
  ```

  **C implementation:** [apr_rmm.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-307)

  Source: [apr_rmm.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-82) · [LMX adapter: os.lm2:4592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4592) · [apr_rmm.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-87) · [LMX adapter: os.lm2:4592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4592)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_79be1dcd7b38e37c).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\rmm_realloc`](../../docs/core_catalog/bindings/os.lm2#L4635)

  Realloc memory from the block of relocatable memory.

  **Call shape [`apr_rmm_realloc`](../../docs/core_catalog/bindings/os.lm2#L4635):**

  ```lm2
  os\memory\apr_util\rmm_realloc(input_rmm input_entity input_reqsize)
  ```

  **C implementation:** [apr_rmm.c:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-354)

  Source: [apr_rmm.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-89) · [LMX adapter: os.lm2:4625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4625) · [apr_rmm.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-95) · [LMX adapter: os.lm2:4625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4625)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d0a88c3024ebeec0).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\alloc`](../../docs/core_catalog/bindings/os.lm2#L5041)

  **Call shape [`gb_alloc`](../../docs/core_catalog/bindings/os.lm2#L5041):**

  ```lm2
  os\memory\gb\alloc(input_a input_size)
  ```

  **Implementation in header:** [gb.h:4032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4032) · [LMX adapter: os.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5034)

  Source: [gb.h:1118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1118) · [LMX adapter: os.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5034)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_640823b8a8b3840e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1118 (gb: gb_alloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1118) · [LMX adapter: os.lm2:5034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5034)

- [`os\memory\alloc_copy`](../../docs/core_catalog/bindings/os.lm2#L5014)

  For gb_resize, should the use need to pass the old_size or only the new_size?

  **Call shape [`gb_alloc_copy`](../../docs/core_catalog/bindings/os.lm2#L5014):**

  ```lm2
  os\memory\gb\alloc_copy(input_a input_src input_size)
  ```

  **Implementation in header:** [gb.h:4038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4038) · [LMX adapter: os.lm2:5004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5004)

  Source: [gb.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1123) · [LMX adapter: os.lm2:5004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5004) · [gb.h:1125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1125) · [LMX adapter: os.lm2:5004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5004)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e7517c7da0606cd9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1125 (gb: gb_alloc_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1125) · [LMX adapter: os.lm2:5004](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5004)

- [`os\memory\alloc_str`](../../docs/core_catalog/bindings/os.lm2#L4985)

  **Call shape [`gb_alloc_str`](../../docs/core_catalog/bindings/os.lm2#L4985):**

  ```lm2
  os\memory\gb\alloc_str(input_a input_str)
  ```

  **Implementation in header:** [gb.h:4045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4045) · [LMX adapter: os.lm2:4978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4978)

  Source: [gb.h:1127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1127) · [LMX adapter: os.lm2:4978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4978)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9d4908fbcd11540b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1127 (gb: gb_alloc_str)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1127) · [LMX adapter: os.lm2:4978](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4978)

- [`os\memory\alloc_str_len`](../../docs/core_catalog/bindings/os.lm2#L4999)

  **Call shape [`gb_alloc_str_len`](../../docs/core_catalog/bindings/os.lm2#L4999):**

  ```lm2
  os\memory\gb\alloc_str_len(input_a input_str input_len)
  ```

  **Implementation in header:** [gb.h:4049](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4049) · [LMX adapter: os.lm2:4990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4990)

  Source: [gb.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1128) · [LMX adapter: os.lm2:4990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4990)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7b1f3afbd10e3cd9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1128 (gb: gb_alloc_str_len)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1128) · [LMX adapter: os.lm2:4990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4990)

- [`os\memory\allocation_header`](../../docs/core_catalog/bindings/os.lm2#L5356)

  **Call shape [`gb_allocation_header`](../../docs/core_catalog/bindings/os.lm2#L5356):**

  ```lm2
  os\memory\gb\allocation_header(input_data)
  ```

  **Implementation in header:** [gb.h:5530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5530) · [LMX adapter: os.lm2:5351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5351)

  Source: [gb.h:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1225) · [LMX adapter: os.lm2:5351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5351)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_547bf89fb8748a84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1225 (gb: gb_allocation_header)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1225) · [LMX adapter: os.lm2:5351](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5351)

- [`os\memory\allocation_header_fill`](../../docs/core_catalog/bindings/os.lm2#L5224)

  **Call shape [`gb_allocation_header_fill`](../../docs/core_catalog/bindings/os.lm2#L5224):**

  ```lm2
  os\memory\gb\allocation_header_fill(input_header input_data input_size)
  ```

  **Implementation in header:** [gb.h:5538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5538) · [LMX adapter: os.lm2:5216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5216)

  Source: [gb.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1226) · [LMX adapter: os.lm2:5216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5216)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_3cf8fa56d67fb8fe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1226 (gb: gb_allocation_header_fill)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1226) · [LMX adapter: os.lm2:5216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5216)

- [`os\memory\lmx_ea_calloc`](../../docs/core_catalog/bindings/os.lm2#L4807)

  **Call shape [`lmx_ea_calloc`](../../docs/core_catalog/bindings/os.lm2#L4807):**

  ```lm2
  os\memory\ea_libc\lmx_ea_calloc(input_count input_size)
  ```

  **C implementation:** [calloc.c:11 (calloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstdlib%2Fcalloc.c&lang=en#line-11)

  Source: [lmx_ea_libc.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-58) · [LMX adapter: os.lm2:4801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4801)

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

- [`os\memory\sdl\free`](../../docs/core_catalog/bindings/os.lm2#L5696)

  Free allocated memory.

  **Call shape [`SDL_free`](../../docs/core_catalog/bindings/os.lm2#L5696):**

  ```lm2
  os\memory\sdl\free(input_mem)
  ```

  <a id="worked-capi_55a93018638c32ca"></a>
  **LMX example · `SDL_free`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      os\memory\sdl\free(mem)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `free`.

  <details>
  <summary>Details from the library documentation</summary>

  The pointer is no longer valid after this call and cannot be dereferenced
  anymore.

  If `mem` is NULL, this function does nothing.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_malloc
  sa: SDL_calloc
  sa: SDL_realloc

  </details>

  **C implementation:** [SDL_malloc.c:6506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=en#line-6506)

  Source: [SDL_stdinc.h:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1409) · [LMX adapter: os.lm2:5685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5685) · [SDL_stdinc.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1427) · [LMX adapter: os.lm2:5685](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5685)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_55a93018638c32ca).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_free](https://wiki.libsdl.org/SDL3/SDL_free) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\rmm_free`](../../docs/core_catalog/bindings/os.lm2#L4574)

  Free allocation returned by apr_rmm_malloc or apr_rmm_calloc.

  **Call shape [`apr_rmm_free`](../../docs/core_catalog/bindings/os.lm2#L4574):**

  ```lm2
  os\memory\apr_util\rmm_free(input_rmm input_entity)
  ```

  **C implementation:** [apr_rmm.c:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-386)

  Source: [apr_rmm.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-104) · [LMX adapter: os.lm2:4566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4566) · [apr_rmm.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-109) · [LMX adapter: os.lm2:4566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4566)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_36ebf50e001f6120).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\arena_free`](../../docs/core_catalog/bindings/os.lm2#L5380)

  **Call shape [`gb_arena_free`](../../docs/core_catalog/bindings/os.lm2#L5380):**

  ```lm2
  os\memory\gb\arena_free(input_arena)
  ```

  **Implementation in header:** [gb.h:5328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5328) · [LMX adapter: os.lm2:5371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5371)

  Source: [gb.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1169) · [LMX adapter: os.lm2:5371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5371)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_47c0340f15a3bed5).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1169 (gb: gb_arena_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1169) · [LMX adapter: os.lm2:5371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5371)

- [`os\memory\free`](../../docs/core_catalog/bindings/os.lm2#L5066)

  **Call shape [`gb_free`](../../docs/core_catalog/bindings/os.lm2#L5066):**

  ```lm2
  os\memory\gb\free(input_a input_ptr)
  ```

  **Implementation in header:** [gb.h:4033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4033) · [LMX adapter: os.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5060)

  Source: [gb.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1119) · [LMX adapter: os.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5060)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_964286874dec6ba1).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1119 (gb: gb_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1119) · [LMX adapter: os.lm2:5060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5060)

- [`os\memory\free_all`](../../docs/core_catalog/bindings/os.lm2#L4867)

  **Call shape [`gb_free_all`](../../docs/core_catalog/bindings/os.lm2#L4867):**

  ```lm2
  os\memory\gb\free_all(input_a)
  ```

  **Implementation in header:** [gb.h:4034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4034) · [LMX adapter: os.lm2:4863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4863)

  Source: [gb.h:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1120) · [LMX adapter: os.lm2:4863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4863)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_47cf9a5382d7c9db).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1120 (gb: gb_free_all)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1120) · [LMX adapter: os.lm2:4863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4863)

- [`os\memory\free_list_init`](../../docs/core_catalog/bindings/os.lm2#L5306)

  **Call shape [`gb_free_list_init`](../../docs/core_catalog/bindings/os.lm2#L5306):**

  ```lm2
  os\memory\gb\free_list_init(input_fl input_start input_size)
  ```

  **Implementation in header:** [gb.h:5553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5553) · [LMX adapter: os.lm2:5298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5298)

  Source: [gb.h:1263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1263) · [LMX adapter: os.lm2:5298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5298)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ba7cb8f4fdd48743).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1263 (gb: gb_free_list_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1263) · [LMX adapter: os.lm2:5298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5298)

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

- [`os\memory\allocator_alloc`](../../docs/core_catalog/bindings/os.lm2#L3639)

  Allocate a block of mem from the allocator

  **Call shape [`apr_allocator_alloc`](../../docs/core_catalog/bindings/os.lm2#L3639):**

  ```lm2
  os\memory\apr\allocator_alloc(input_allocator input_size)
  ```

  **C implementation:** [apr_pools.c:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-497)

  Source: [apr_allocator.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=en#line-86) · [LMX adapter: os.lm2:3631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3631) · [apr_allocator.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=en#line-92) · [LMX adapter: os.lm2:3631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3631)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_318d11e9d0f69b86).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_create`](../../docs/core_catalog/bindings/os.lm2#L4344)

  Create a new allocator

  **Call shape [`apr_allocator_create`](../../docs/core_catalog/bindings/os.lm2#L4344):**

  ```lm2
  os\memory\apr\allocator_create(input_allocator)
  ```

  **C implementation:** [apr_pools.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-181)

  Source: [apr_allocator.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=en#line-69) · [LMX adapter: os.lm2:4338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4338) · [apr_allocator.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=en#line-74) · [LMX adapter: os.lm2:4338](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4338)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_875643dd310abb71).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_destroy`](../../docs/core_catalog/bindings/os.lm2#L4198)

  Destroy an allocator Any memnodes not given back to the allocator prior to destroying will _not_ be free()d.

  **Call shape [`apr_allocator_destroy`](../../docs/core_catalog/bindings/os.lm2#L4198):**

  ```lm2
  os\memory\apr\allocator_destroy(input_allocator)
  ```

  **C implementation:** [apr_pools.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-198)

  Source: [apr_allocator.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=en#line-77) · [LMX adapter: os.lm2:4193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4193) · [apr_allocator.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=en#line-83) · [LMX adapter: os.lm2:4193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4193)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f3aaa74a489016b3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_free`](../../docs/core_catalog/bindings/os.lm2#L3663)

  Free a list of blocks of mem, giving them back to the allocator. The list is typically terminated by a memnode with its next field set to NULL.

  **Call shape [`apr_allocator_free`](../../docs/core_catalog/bindings/os.lm2#L3663):**

  ```lm2
  os\memory\apr\allocator_free(input_allocator input_memnode)
  ```

  **C implementation:** [apr_pools.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-503)

  Source: [apr_allocator.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=en#line-96) · [LMX adapter: os.lm2:3655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3655) · [apr_allocator.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=en#line-103) · [LMX adapter: os.lm2:3655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3655)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_270d86c1591665e0).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_max_free_set`](../../docs/core_catalog/bindings/os.lm2#L3650)

  Set the current threshold at which the allocator should start giving blocks back to the system.

  **Call shape [`apr_allocator_max_free_set`](../../docs/core_catalog/bindings/os.lm2#L3650):**

  ```lm2
  os\memory\apr\allocator_max_free_set(input_allocator input_size)
  ```

  **C implementation:** [apr_pools.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-244)

  Source: [apr_allocator.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=en#line-141) · [LMX adapter: os.lm2:3643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3643) · [apr_allocator.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=en#line-147) · [LMX adapter: os.lm2:3643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3643)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_833d8e9dc148ec00).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L4189)

  Get the mutex currently set for the allocator

  **Call shape [`apr_allocator_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L4189):**

  ```lm2
  os\memory\apr\allocator_mutex_get(input_allocator)
  ```

  **C implementation:** [apr_pools.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-226)

  Source: [apr_allocator.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=en#line-163) · [LMX adapter: os.lm2:4183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4183) · [apr_allocator.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=en#line-167) · [LMX adapter: os.lm2:4183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4183)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e44fc3456354c4f3).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_mutex_set`](../../docs/core_catalog/bindings/os.lm2#L3688)

  Set a mutex for the allocator to use

  **Call shape [`apr_allocator_mutex_set`](../../docs/core_catalog/bindings/os.lm2#L3688):**

  ```lm2
  os\memory\apr\allocator_mutex_set(input_allocator input_mutex)
  ```

  **C implementation:** [apr_pools.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-220)

  Source: [apr_allocator.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=en#line-154) · [LMX adapter: os.lm2:3681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3681) · [apr_allocator.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=en#line-159) · [LMX adapter: os.lm2:3681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3681)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0b8c6b15c455b603).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mutual exclusion](https://en.wikipedia.org/wiki/Mutual_exclusion) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_owner_get`](../../docs/core_catalog/bindings/os.lm2#L4179)

  Get the current owner of the allocator

  **Call shape [`apr_allocator_owner_get`](../../docs/core_catalog/bindings/os.lm2#L4179):**

  ```lm2
  os\memory\apr\allocator_owner_get(input_allocator)
  ```

  **C implementation:** [apr_pools.c:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-239)

  Source: [apr_allocator.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=en#line-134) · [LMX adapter: os.lm2:4173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4173) · [apr_allocator.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=en#line-138) · [LMX adapter: os.lm2:4173](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4173)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8a0710ee47396f9b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\allocator_owner_set`](../../docs/core_catalog/bindings/os.lm2#L3676)

  XXX: see if we can come up with something a bit better. Currently you can make a pool an owner, but if the pool doesn't use the allocator the allocator will never be destroyed.

  **Call shape [`apr_allocator_owner_set`](../../docs/core_catalog/bindings/os.lm2#L3676):**

  ```lm2
  os\memory\apr\allocator_owner_set(input_allocator input_pool)
  ```

  **C implementation:** [apr_pools.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-233)

  Source: [apr_allocator.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=en#line-125) · [LMX adapter: os.lm2:3668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3668) · [apr_allocator.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_allocator.h&lang=en#line-130) · [LMX adapter: os.lm2:3668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3668)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_74411d37e3b45a0f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_abort_get`](../../docs/core_catalog/bindings/os.lm2#L4273)

  Get the abort function associated with the specified pool.

  **Result:** The abort function for the given pool.

  **Call shape [`apr_pool_abort_get`](../../docs/core_catalog/bindings/os.lm2#L4273):**

  ```lm2
  os\memory\apr\pool_abort_get(input_pool)
  ```

  **C implementation:** [apr_pools.c:2372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2372)

  Source: [apr_pools.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-502) · [LMX adapter: os.lm2:4266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4266) · [apr_pools.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-507) · [LMX adapter: os.lm2:4266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4266)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b070189d90fa1695).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_abort_set`](../../docs/core_catalog/bindings/os.lm2#L3564)

  Set the function to be called when an allocation failure occurs. If the program wants APR to exit on a memory allocation error, then this function can be called to set the callback to use (for performing cleanup and then exiting). If this function is not called, then APR will return an error and expect the calling program to deal with the error accordingly.

  **Call shape [`apr_pool_abort_set`](../../docs/core_catalog/bindings/os.lm2#L3564):**

  ```lm2
  os\memory\apr\pool_abort_set(input_abortfunc input_pool)
  ```

  **C implementation:** [apr_pools.c:2366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2366)

  Source: [apr_pools.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-490) · [LMX adapter: os.lm2:3554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3554) · [apr_pools.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-498) · [LMX adapter: os.lm2:3554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3554)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_db2ca0eee6fd6981).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_allocator_get`](../../docs/core_catalog/bindings/os.lm2#L4283)

  Find the pool's allocator

  **Call shape [`apr_pool_allocator_get`](../../docs/core_catalog/bindings/os.lm2#L4283):**

  ```lm2
  os\memory\apr\pool_allocator_get(input_pool)
  ```

  **C implementation:** [apr_pools.c:2389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2389)

  Source: [apr_pools.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-350) · [LMX adapter: os.lm2:4277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4277) · [apr_pools.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-354) · [LMX adapter: os.lm2:4277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4277)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_639abca20c8ad815).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_child_cleanup_set`](../../docs/core_catalog/bindings/os.lm2#L3787)

  Replace the child cleanup function of a previously registered cleanup.

  **Call shape [`apr_pool_child_cleanup_set`](../../docs/core_catalog/bindings/os.lm2#L3787):**

  ```lm2
  os\memory\apr\pool_child_cleanup_set(input_p input_data input_plain_cleanup input_child_cleanup)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The cleanup most recently registered with `p` having the same values of
  data and `plain_cleanup` will have the registered child cleanup
  function replaced with `child_cleanup.`

  </details>

  **C implementation:** [apr_pools.c:2629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2629)

  Source: [apr_pools.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-667) · [LMX adapter: os.lm2:3776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3776) · [apr_pools.h:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-679) · [LMX adapter: os.lm2:3776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3776)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_580a134934c66df9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_cleanup_for_exec`](../../docs/core_catalog/bindings/os.lm2#L4150)

  Run all registered child cleanups, in preparation for an exec() call in a forked child -- close files, etc., but *don't* flush I/O buffers, *don't* wait for subprocesses, and *don't* free any memory.

  **Call shape [`apr_pool_cleanup_for_exec`](../../docs/core_catalog/bindings/os.lm2#L4150):**

  ```lm2
  os\memory\apr\pool_cleanup_for_exec()
  ```

  **C implementation — source variants:** [apr_pools.c:2692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2692) · [apr_pools.c:2699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2699)

  Source: [apr_pools.h:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-709) · [LMX adapter: os.lm2:4144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4144) · [apr_pools.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-715) · [LMX adapter: os.lm2:4144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4144)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c24379bca1948eb0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_cleanup_kill`](../../docs/core_catalog/bindings/os.lm2#L3801)

  Remove a previously registered cleanup function.

  **Call shape [`apr_pool_cleanup_kill`](../../docs/core_catalog/bindings/os.lm2#L3801):**

  ```lm2
  os\memory\apr\pool_cleanup_kill(input_p input_data input_cleanup)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The cleanup most recently registered with `p` having the same values of
  data and `cleanup` will be removed.

  For some strange reason only the plain_cleanup is handled by this
  function

  </details>

  **C implementation:** [apr_pools.c:2566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2566)

  Source: [apr_pools.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-651) · [LMX adapter: os.lm2:3792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3792) · [apr_pools.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-663) · [LMX adapter: os.lm2:3792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3792)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4116059f17dec9ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_cleanup_null`](../../docs/core_catalog/bindings/os.lm2#L4168)

  An empty cleanup function.

  **Call shape [`apr_pool_cleanup_null`](../../docs/core_catalog/bindings/os.lm2#L4168):**

  ```lm2
  os\memory\apr\pool_cleanup_null(input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Passed to apr_pool_cleanup_register() when no cleanup is required.

  </details>

  **C implementation:** [apr_pools.c:2716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2716)

  Source: [apr_pools.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-700) · [LMX adapter: os.lm2:4162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4162) · [apr_pools.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-707) · [LMX adapter: os.lm2:4162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4162)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_386e1f35338c8740).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L3818)

  Register a function to be called when a pool is cleared or destroyed

  **Call shape [`apr_pool_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L3818):**

  ```lm2
  os\memory\apr\pool_cleanup_register(input_p input_data input_plain_cleanup input_child_cleanup)
  ```

  **C implementation:** [apr_pools.c:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2504)

  Source: [apr_pools.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-619) · [LMX adapter: os.lm2:3806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3806) · [apr_pools.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-628) · [LMX adapter: os.lm2:3806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3806)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2f79ced5aab73f05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_cleanup_run`](../../docs/core_catalog/bindings/os.lm2#L3872)

  Run the specified cleanup function immediately and unregister it.

  **Call shape [`apr_pool_cleanup_run`](../../docs/core_catalog/bindings/os.lm2#L3872):**

  ```lm2
  os\memory\apr\pool_cleanup_run(input_p input_data input_cleanup)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The cleanup most recently registered with `p` having the same values of
  data and `cleanup` will be removed and `cleanup` will be called
  with `data` as the argument.

  </details>

  **C implementation:** [apr_pools.c:2653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2653)

  Source: [apr_pools.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-685) · [LMX adapter: os.lm2:3862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3862) · [apr_pools.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-696) · [LMX adapter: os.lm2:3862](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3862)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0a859421a8778e76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_clear`](../../docs/core_catalog/bindings/os.lm2#L4244)

  Clear all memory in the pool and run all the cleanups. This also destroys all subpools. This does not actually free the memory, it just allows the pool to re-use this memory for the next allocation.

  **Call shape [`apr_pool_clear`](../../docs/core_catalog/bindings/os.lm2#L4244):**

  ```lm2
  os\memory\apr\pool_clear(input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  see: apr_pool_destroy()

  </details>

  **C implementation — source variants:** [apr_pools.c:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-920) · [apr_pools.c:2914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2914)

  Source: [apr_pools.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-357) · [LMX adapter: os.lm2:4238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4238) · [apr_pools.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-365) · [LMX adapter: os.lm2:4238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4238)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_145dfedb678bf212).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_clear_debug`](../../docs/core_catalog/bindings/os.lm2#L3750)

  Debug version of apr_pool_clear. Only available when APR_POOL_DEBUG is defined. Call this directly if you have your apr_pool_clear calls in a wrapper function and wish to override the file_line argument to reflect the caller of your wrapper function. If you do not have apr_pool_clear in a wrapper, trust the macro and don't call apr_pool_destroy_clear directly.

  **Call shape [`apr_pool_clear_debug`](../../docs/core_catalog/bindings/os.lm2#L3750):**

  ```lm2
  os\memory\apr\pool_clear_debug(input_p input_file_line)
  ```

  **C implementation — source variants:** [apr_pools.c:1893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-1893) · [apr_pools.c:2856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2856)

  Source: [apr_pools.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-367) · [LMX adapter: os.lm2:3740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3740) · [apr_pools.h:380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-380) · [LMX adapter: os.lm2:3740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3740)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e3dd53daabcb4e6d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create`](../../docs/core_catalog/bindings/os.lm2#L4011)

  Create a new pool. This function is thread-safe, in the sense that multiple threads can safely create subpools of the same parent pool concurrently. Similarly, a subpool can be created by one thread at the same time that another thread accesses the parent pool.

  **Call shape [`apr_pool_create`](../../docs/core_catalog/bindings/os.lm2#L4011):**

  ```lm2
  os\memory\apr\pool_create(input_newpool input_parent)
  ```

  Source: [apr_pools.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-301) · [LMX adapter: os.lm2:4000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4000) · [apr_pools.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-314) · [LMX adapter: os.lm2:4000](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4000)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4e896e8777faf2b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_core`](../../docs/core_catalog/bindings/os.lm2#L4355)

  Create a new unmanaged pool.

  **Call shape [`apr_pool_create_core`](../../docs/core_catalog/bindings/os.lm2#L4355):**

  ```lm2
  os\memory\apr\pool_create_core(input_newpool)
  ```

  Source: [apr_pools.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-327) · [LMX adapter: os.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4349) · [apr_pools.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-332) · [LMX adapter: os.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4349)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_033469b03fb18737).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_core_ex`](../../docs/core_catalog/bindings/os.lm2#L3955)

  Create a new pool.

  **Call shape [`apr_pool_create_core_ex`](../../docs/core_catalog/bindings/os.lm2#L3955):**

  ```lm2
  os\memory\apr\pool_create_core_ex(input_newpool input_abort_fn input_allocator)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: @see apr_pool_create_unmanaged_ex.

  </details>

  **C implementation — source variants:** [apr_pools.c:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-1131) · [apr_pools.c:2948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2948)

  Source: [apr_pools.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-202) · [LMX adapter: os.lm2:3944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3944) · [apr_pools.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-206) · [LMX adapter: os.lm2:3944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3944)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fd68067c798b54f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_core_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3983)

  Debug version of apr_pool_create_core_ex.

  **Call shape [`apr_pool_create_core_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3983):**

  ```lm2
  os\memory\apr\pool_create_core_ex_debug(input_newpool input_abort_fn input_allocator input_file_line)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: @see apr_pool_create_unmanaged_ex_debug.

  </details>

  **C implementation — source variants:** [apr_pools.c:2086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2086) · [apr_pools.c:2877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2877)

  Source: [apr_pools.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-260) · [LMX adapter: os.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3971) · [apr_pools.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-264) · [LMX adapter: os.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3971)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d9fcf5692234bffe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_ex`](../../docs/core_catalog/bindings/os.lm2#L4054)

  Create a new pool. This function is thread-safe, in the sense that multiple threads can safely create subpools of the same parent pool concurrently. Similarly, a subpool can be created by one thread at the same time that another thread accesses the parent pool.

  **Call shape [`apr_pool_create_ex`](../../docs/core_catalog/bindings/os.lm2#L4054):**

  ```lm2
  os\memory\apr\pool_create_ex(input_newpool input_parent input_abort_fn input_allocator)
  ```

  **C implementation — source variants:** [apr_pools.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-1039) · [apr_pools.c:2933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2933)

  Source: [apr_pools.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-181) · [LMX adapter: os.lm2:4038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4038) · [apr_pools.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-196) · [LMX adapter: os.lm2:4038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4038)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4c29962c25cfc890).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L4033)

  Debug version of apr_pool_create_ex. Only available when APR_POOL_DEBUG is defined. Call this directly if you have your apr_pool_create_ex calls in a wrapper function and wish to override the file_line argument to reflect the caller of your wrapper function. If you do not have apr_pool_create_ex in a wrapper, trust the macro and don't call apr_pool_create_ex_debug directly.

  **Call shape [`apr_pool_create_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L4033):**

  ```lm2
  os\memory\apr\pool_create_ex_debug(input_newpool input_parent input_abort_fn input_allocator input_file_line)
  ```

  **C implementation — source variants:** [apr_pools.c:1994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-1994) · [apr_pools.c:2868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2868)

  Source: [apr_pools.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-231) · [LMX adapter: os.lm2:4016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4016) · [apr_pools.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-247) · [LMX adapter: os.lm2:4016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4016)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f4c521c3410a9d05).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_unmanaged`](../../docs/core_catalog/bindings/os.lm2#L4360)

  **Call shape [`apr_pool_create_unmanaged`](../../docs/core_catalog/bindings/os.lm2#L4360):**

  ```lm2
  os\memory\apr\pool_create_unmanaged(input_newpool)
  ```

  Source: [apr_pools.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-333) · [LMX adapter: os.lm2:4349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4349)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a2345c5ec91a6c1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_unmanaged_ex`](../../docs/core_catalog/bindings/os.lm2#L3966)

  Create a new unmanaged pool. An unmanaged pool is a special pool without a parent; it will NOT be destroyed upon apr_terminate. It must be explicitly destroyed by calling apr_pool_destroy, to prevent memory leaks. Use of this function is discouraged, think twice about whether you really really need it.

  **Call shape [`apr_pool_create_unmanaged_ex`](../../docs/core_catalog/bindings/os.lm2#L3966):**

  ```lm2
  os\memory\apr\pool_create_unmanaged_ex(input_newpool input_abort_fn input_allocator)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Any child cleanups registered against the new pool, or
  against sub-pools thereof, will not be executed during an
  invocation of apr_proc_create(), so resources created in an
  "unmanaged" pool hierarchy will leak to child processes.

  </details>

  **C implementation — source variants:** [apr_pools.c:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-1138) · [apr_pools.c:2961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2961)

  Source: [apr_pools.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-210) · [LMX adapter: os.lm2:3944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3944) · [apr_pools.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-226) · [LMX adapter: os.lm2:3944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3944)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6b48a0a89d83f65c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_create_unmanaged_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3995)

  Debug version of apr_pool_create_unmanaged_ex. Only available when APR_POOL_DEBUG is defined. Call this directly if you have your apr_pool_create_unmanaged_ex calls in a wrapper function and wish to override the file_line argument to reflect the caller of your wrapper function. If you do not have apr_pool_create_core_ex in a wrapper, trust the macro and don't call apr_pool_create_core_ex_debug directly.

  **Call shape [`apr_pool_create_unmanaged_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3995):**

  ```lm2
  os\memory\apr\pool_create_unmanaged_ex_debug(input_newpool input_abort_fn input_allocator input_file_line)
  ```

  **C implementation — source variants:** [apr_pools.c:2095](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2095) · [apr_pools.c:2885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2885)

  Source: [apr_pools.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-269) · [LMX adapter: os.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3971) · [apr_pools.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-284) · [LMX adapter: os.lm2:3971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3971)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ef36af741f11d7eb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L4251)

  Destroy the pool. This takes similar action as apr_pool_clear() and then frees all the memory. This will actually free the memory

  **Call shape [`apr_pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L4251):**

  ```lm2
  os\memory\apr\pool_destroy(input_p)
  ```

  **C implementation — source variants:** [apr_pools.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-972) · [apr_pools.c:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2922)

  Source: [apr_pools.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-389) · [LMX adapter: os.lm2:4238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4238) · [apr_pools.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-395) · [LMX adapter: os.lm2:4238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4238)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_228191a45a91b2fd).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_destroy_debug`](../../docs/core_catalog/bindings/os.lm2#L3760)

  Debug version of apr_pool_destroy. Only available when APR_POOL_DEBUG is defined. Call this directly if you have your apr_pool_destroy calls in a wrapper function and wish to override the file_line argument to reflect the caller of your wrapper function. If you do not have apr_pool_destroy in a wrapper, trust the macro and don't call apr_pool_destroy_debug directly.

  **Call shape [`apr_pool_destroy_debug`](../../docs/core_catalog/bindings/os.lm2#L3760):**

  ```lm2
  os\memory\apr\pool_destroy_debug(input_p input_file_line)
  ```

  **C implementation — source variants:** [apr_pools.c:1955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-1955) · [apr_pools.c:2862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2862)

  Source: [apr_pools.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-397) · [LMX adapter: os.lm2:3740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3740) · [apr_pools.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-410) · [LMX adapter: os.lm2:3740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3740)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bcd8bf9a73c6c582).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_find`](../../docs/core_catalog/bindings/os.lm2#L3549)

  Find a pool from something allocated in it.

  **Result:** The pool it is allocated in

  **Call shape [`apr_pool_find`](../../docs/core_catalog/bindings/os.lm2#L3549):**

  ```lm2
  os\memory\apr\pool_find(input_mem)
  ```

  **C implementation:** [apr_pools.c:2277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2277)

  Source: [apr_pools.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-770) · [LMX adapter: os.lm2:3542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3542) · [apr_pools.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-775) · [LMX adapter: os.lm2:3542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3542)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_66fe0561c79c44b1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_initialize`](../../docs/core_catalog/bindings/os.lm2#L4141)

  Setup all of the internal structures required to use pools Programs do NOT need to call this directly. APR will call this automatically from apr_initialize.

  **Call shape [`apr_pool_initialize`](../../docs/core_catalog/bindings/os.lm2#L4141):**

  ```lm2
  os\memory\apr\pool_initialize()
  ```

  **C implementation — source variants:** [apr_pools.c:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-648) · [apr_pools.c:1652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-1652)

  Source: [apr_pools.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-158) · [LMX adapter: os.lm2:4134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4134) · [apr_pools.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-164) · [LMX adapter: os.lm2:4134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4134)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c90d9119c769e4a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_is_ancestor`](../../docs/core_catalog/bindings/os.lm2#L4224)

  Determine if pool a is an ancestor of pool b. if compiled with APR_POOL_DEBUG, this function will also return true if A is a pool which has been guaranteed by the caller (using apr_pool_join) to have a lifetime at least as long as some ancestor of pool B.

  **Result:** True if a is an ancestor of b, NULL is considered an ancestor
  of all pools.

  **Call shape [`apr_pool_is_ancestor`](../../docs/core_catalog/bindings/os.lm2#L4224):**

  ```lm2
  os\memory\apr\pool_is_ancestor(input_a input_b)
  ```

  **C implementation:** [apr_pools.c:2397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2397)

  Source: [apr_pools.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-518) · [LMX adapter: os.lm2:4214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4214) · [apr_pools.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-529) · [LMX adapter: os.lm2:4214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4214)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3dff6f432232e09d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_join`](../../docs/core_catalog/bindings/os.lm2#L4234)

  Guarantee that a subpool has the same lifetime as the parent.

  **Call shape [`apr_pool_join`](../../docs/core_catalog/bindings/os.lm2#L4234):**

  ```lm2
  os\memory\apr\pool_join(input_p input_sub)
  ```

  **C implementation:** [apr_pools.c:2244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2244)

  Source: [apr_pools.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-762) · [LMX adapter: os.lm2:4228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4228) · [apr_pools.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-767) · [LMX adapter: os.lm2:4228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4228)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a48199a06c350de9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_lock`](../../docs/core_catalog/bindings/os.lm2#L3857)

  Lock a pool

  **Call shape [`apr_pool_lock`](../../docs/core_catalog/bindings/os.lm2#L3857):**

  ```lm2
  os\memory\apr\pool_lock(input_pool input_flag)
  ```

  **C implementation:** [apr_pools.c:2321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2321)

  Source: [apr_pools.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-786) · [LMX adapter: os.lm2:3850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3850) · [apr_pools.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-791) · [LMX adapter: os.lm2:3850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3850)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_cd866911a67e0599).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_num_bytes`](../../docs/core_catalog/bindings/os.lm2#L3846)

  Report the number of bytes currently in the pool

  **Result:** The number of bytes

  **Call shape [`apr_pool_num_bytes`](../../docs/core_catalog/bindings/os.lm2#L3846):**

  ```lm2
  os\memory\apr\pool_num_bytes(input_p input_recurse)
  ```

  <a id="worked-capi_75531af439b99605"></a>
  **LMX example · `apr_pool_num_bytes`**

  Collect the inputs of `pool_num_bytes` in one method description.

  ```lm2
  ReadPoolNumBytes:
      @os\memory\apr\apr_pool_t: p
      int: recurse
      return: os\memory\apr\apr_size_t
      run:
          return: os\memory\apr\pool_num_bytes(p recurse)
  ```

  Calling `run` yields a `apr_size_t` value that another method of the same input type can receive.

  **C implementation:** [apr_pools.c:2306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2306)

  Source: [apr_pools.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-777) · [LMX adapter: os.lm2:3837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3837) · [apr_pools.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-783) · [LMX adapter: os.lm2:3837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3837)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_75531af439b99605).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_parent_get`](../../docs/core_catalog/bindings/os.lm2#L4262)

  Get the parent pool of the specified pool.

  **Result:** The parent of the given pool.

  **Call shape [`apr_pool_parent_get`](../../docs/core_catalog/bindings/os.lm2#L4262):**

  ```lm2
  os\memory\apr\pool_parent_get(input_pool)
  ```

  **C implementation:** [apr_pools.c:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2377)

  Source: [apr_pools.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-510) · [LMX adapter: os.lm2:4255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4255) · [apr_pools.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-515) · [LMX adapter: os.lm2:4255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4255)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3ef48c53a5b202c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_pre_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L3832)

  Register a function to be called when a pool is cleared or destroyed.

  **Call shape [`apr_pool_pre_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L3832):**

  ```lm2
  os\memory\apr\pool_pre_cleanup_register(input_p input_data input_plain_cleanup)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Unlike apr_pool_cleanup_register which registers a cleanup
  that is called AFTER all subpools are destroyed, this function registers
  a function that will be called before any of the subpools are destroyed.

  </details>

  **C implementation:** [apr_pools.c:2536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2536)

  Source: [apr_pools.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-634) · [LMX adapter: os.lm2:3823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3823) · [apr_pools.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-646) · [LMX adapter: os.lm2:3823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3823)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d982e928f1b828e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_tag`](../../docs/core_catalog/bindings/os.lm2#L3771)

  Tag a pool (give it a name)

  **Call shape [`apr_pool_tag`](../../docs/core_catalog/bindings/os.lm2#L3771):**

  ```lm2
  os\memory\apr\pool_tag(input_pool input_tag)
  ```

  **C implementation:** [apr_pools.c:2420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2420)

  Source: [apr_pools.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-531) · [LMX adapter: os.lm2:3764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3764) · [apr_pools.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-536) · [LMX adapter: os.lm2:3764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3764)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9696868f98f7de64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_terminate`](../../docs/core_catalog/bindings/os.lm2#L4157)

  Tear down all of the internal structures required to use pools Programs do NOT need to call this directly. APR will call this automatically from apr_terminate.

  **Call shape [`apr_pool_terminate`](../../docs/core_catalog/bindings/os.lm2#L4157):**

  ```lm2
  os\memory\apr\pool_terminate()
  ```

  **C implementation — source variants:** [apr_pools.c:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-711) · [apr_pools.c:1733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-1733)

  Source: [apr_pools.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-166) · [LMX adapter: os.lm2:4144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4144) · [apr_pools.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-172) · [LMX adapter: os.lm2:4144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4144)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b8b357993637937f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_userdata_get`](../../docs/core_catalog/bindings/os.lm2#L3887)

  Return the data associated with the current pool.

  **Call shape [`apr_pool_userdata_get`](../../docs/core_catalog/bindings/os.lm2#L3887):**

  ```lm2
  os\memory\apr\pool_userdata_get(input_data input_key input_pool)
  ```

  **C implementation:** [apr_pools.c:2475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2475)

  Source: [apr_pools.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-594) · [LMX adapter: os.lm2:3877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3877) · [apr_pools.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-600) · [LMX adapter: os.lm2:3877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3877)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d94cf1f5aa14f77b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_userdata_set`](../../docs/core_catalog/bindings/os.lm2#L3596)

  Set the data associated with the current pool

  **Call shape [`apr_pool_userdata_set`](../../docs/core_catalog/bindings/os.lm2#L3596):**

  ```lm2
  os\memory\apr\pool_userdata_set(input_data input_key input_cleanup input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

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

  </details>

  **C implementation:** [apr_pools.c:2430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2430)

  Source: [apr_pools.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-544) · [LMX adapter: os.lm2:3584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3584) · [apr_pools.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-563) · [LMX adapter: os.lm2:3584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3584)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_37424d303ceb7aa2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\pool_userdata_setn`](../../docs/core_catalog/bindings/os.lm2#L3613)

  Set the data associated with the current pool

  **Call shape [`apr_pool_userdata_setn`](../../docs/core_catalog/bindings/os.lm2#L3613):**

  ```lm2
  os\memory\apr\pool_userdata_setn(input_data input_key input_cleanup input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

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

  </details>

  **C implementation:** [apr_pools.c:2455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmemory%2Funix%2Fapr_pools.c&lang=en#line-2455)

  Source: [apr_pools.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-569) · [LMX adapter: os.lm2:3601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3601) · [apr_pools.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_pools.h&lang=en#line-588) · [LMX adapter: os.lm2:3601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3601)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_e2d1f7c8137ac563).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\arena_allocator`](../../docs/core_catalog/bindings/os.lm2#L5367)

  Allocation Types: alloc, free_all, resize

  **Call shape [`gb_arena_allocator`](../../docs/core_catalog/bindings/os.lm2#L5367):**

  ```lm2
  os\memory\gb\arena_allocator(input_arena)
  ```

  **Implementation in header:** [gb.h:5361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5361) · [LMX adapter: os.lm2:5361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5361)

  Source: [gb.h:1176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1176) · [LMX adapter: os.lm2:5361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5361) · [gb.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1177) · [LMX adapter: os.lm2:5361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5361)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_9cdd0166cb081bb6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1177 (gb: gb_arena_allocator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1177) · [LMX adapter: os.lm2:5361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5361)

- [`os\memory\arena_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5139)

  **Call shape [`gb_arena_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5139):**

  ```lm2
  os\memory\gb\arena_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
  ```

  Source: [gb.h:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1178) · [LMX adapter: os.lm2:5123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5123)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_75d91ff128c093e5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1178 (gb: gb_arena_allocator_proc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1178) · [LMX adapter: os.lm2:5123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5123)

- [`os\memory\arena_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L5237)

  **Call shape [`gb_arena_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L5237):**

  ```lm2
  os\memory\gb\arena_init_from_allocator(input_arena input_backing input_size)
  ```

  **Implementation in header:** [gb.h:5317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5317) · [LMX adapter: os.lm2:5229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5229)

  Source: [gb.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1167) · [LMX adapter: os.lm2:5229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5229)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_61a4f0cf7bb3aeeb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1167 (gb: gb_arena_init_from_allocator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1167) · [LMX adapter: os.lm2:5229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5229)

- [`os\memory\free_list_allocator`](../../docs/core_catalog/bindings/os.lm2#L5391)

  Allocation Types: alloc, free, free_all, resize

  **Call shape [`gb_free_list_allocator`](../../docs/core_catalog/bindings/os.lm2#L5391):**

  ```lm2
  os\memory\gb\free_list_allocator(input_fl)
  ```

  **Implementation in header:** [gb.h:5571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5571) · [LMX adapter: os.lm2:5385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5385)

  Source: [gb.h:1266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1266) · [LMX adapter: os.lm2:5385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5385) · [gb.h:1267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1267) · [LMX adapter: os.lm2:5385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5385)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_aef628cdfdcea739).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1267 (gb: gb_free_list_allocator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1267) · [LMX adapter: os.lm2:5385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5385)

- [`os\memory\free_list_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5150)

  **Call shape [`gb_free_list_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5150):**

  ```lm2
  os\memory\gb\free_list_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
  ```

  Source: [gb.h:1268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1268) · [LMX adapter: os.lm2:5123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5123)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ec3ad3398e47f62e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1268 (gb: gb_free_list_allocator_proc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1268) · [LMX adapter: os.lm2:5123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5123)

- [`os\memory\free_list_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L5293)

  **Call shape [`gb_free_list_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L5293):**

  ```lm2
  os\memory\gb\free_list_init_from_allocator(input_fl input_backing input_size)
  ```

  **Implementation in header:** [gb.h:5564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5564) · [LMX adapter: os.lm2:5285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5285)

  Source: [gb.h:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1264) · [LMX adapter: os.lm2:5285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5285)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_31e1d7e0b369b0af).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1264 (gb: gb_free_list_init_from_allocator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1264) · [LMX adapter: os.lm2:5285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5285)

- [`os\memory\heap_allocator`](../../docs/core_catalog/bindings/os.lm2#L5346)

  Probably use a custom heap allocator system that doesn't depend on malloc/free Base it off TCMalloc or something else? Or something entirely custom?

  **Call shape [`gb_heap_allocator`](../../docs/core_catalog/bindings/os.lm2#L5346):**

  ```lm2
  os\memory\gb\heap_allocator()
  ```

  **Implementation in header:** [gb.h:4878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4878) · [LMX adapter: os.lm2:5339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5339)

  Source: [gb.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1142) · [LMX adapter: os.lm2:5339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5339) · [gb.h:1144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1144) · [LMX adapter: os.lm2:5339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5339)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_37586b9166e0c1d4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1144 (gb: gb_heap_allocator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1144) · [LMX adapter: os.lm2:5339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5339)

- [`os\memory\heap_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5161)

  **Call shape [`gb_heap_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5161):**

  ```lm2
  os\memory\gb\heap_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
  ```

  Source: [gb.h:1145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1145) · [LMX adapter: os.lm2:5123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5123)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a0db980c7b2d80e6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1145 (gb: gb_heap_allocator_proc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1145) · [LMX adapter: os.lm2:5123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5123)

- [`os\memory\pool_allocator`](../../docs/core_catalog/bindings/os.lm2#L5402)

  Allocation Types: alloc, free

  **Call shape [`gb_pool_allocator`](../../docs/core_catalog/bindings/os.lm2#L5402):**

  ```lm2
  os\memory\gb\pool_allocator(input_pool)
  ```

  **Implementation in header:** [gb.h:5476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5476) · [LMX adapter: os.lm2:5396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5396)

  Source: [gb.h:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1214) · [LMX adapter: os.lm2:5396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5396) · [gb.h:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1215) · [LMX adapter: os.lm2:5396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5396)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_2e7399b32ed5df54).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1215 (gb: gb_pool_allocator)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1215) · [LMX adapter: os.lm2:5396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5396)

- [`os\memory\pool_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5172)

  **Call shape [`gb_pool_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5172):**

  ```lm2
  os\memory\gb\pool_allocator_proc(input_allocator_data input_type input_size input_alignment input_old_memory input_old_size input_flags)
  ```

  Source: [gb.h:1216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1216) · [LMX adapter: os.lm2:5123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5123)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_d4c14a922abdba5b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1216 (gb: gb_pool_allocator_proc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1216) · [LMX adapter: os.lm2:5123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5123)

- [`os\memory\pool_free`](../../docs/core_catalog/bindings/os.lm2#L5410)

  **Call shape [`gb_pool_free`](../../docs/core_catalog/bindings/os.lm2#L5410):**

  ```lm2
  os\memory\gb\pool_free(input_pool)
  ```

  **Implementation in header:** [gb.h:5469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5469) · [LMX adapter: os.lm2:5406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5406)

  Source: [gb.h:1212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1212) · [LMX adapter: os.lm2:5406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5406)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_f411834760b53829).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1212 (gb: gb_pool_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1212) · [LMX adapter: os.lm2:5406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5406)

- [`os\memory\pool_init`](../../docs/core_catalog/bindings/os.lm2#L5320)

  **Call shape [`gb_pool_init`](../../docs/core_catalog/bindings/os.lm2#L5320):**

  ```lm2
  os\memory\gb\pool_init(input_pool input_backing input_num_blocks input_block_size)
  ```

  **Implementation in header:** [gb.h:5434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5434) · [LMX adapter: os.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5311)

  Source: [gb.h:1210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1210) · [LMX adapter: os.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5311)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_34a2f3cb2f451f2c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1210 (gb: gb_pool_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1210) · [LMX adapter: os.lm2:5311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5311)

- [`os\memory\tlsf_add_pool`](../../docs/core_catalog/bindings/os.lm2#L5802)

  Add/remove memory pools.

  **Call shape [`tlsf_add_pool`](../../docs/core_catalog/bindings/os.lm2#L5802):**

  ```lm2
  os\memory\tlsf\tlsf_add_pool(input_tlsf input_mem input_bytes)
  ```

  **C implementation:** [tlsf.c:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-980)

  Source: [tlsf.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-58) · [LMX adapter: os.lm2:5792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5792) · [tlsf.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-59) · [LMX adapter: os.lm2:5792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5792)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_a4a44249e1e80267).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_check_pool`](../../docs/core_catalog/bindings/os.lm2#L5904)

  **Call shape [`tlsf_check_pool`](../../docs/core_catalog/bindings/os.lm2#L5904):**

  ```lm2
  os\memory\tlsf\tlsf_check_pool(input_pool)
  ```

  **C implementation:** [tlsf.c:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-932)

  Source: [tlsf.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-84) · [LMX adapter: os.lm2:5899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5899)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_dbe1c9de6b052ea6).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_create_with_pool`](../../docs/core_catalog/bindings/os.lm2#L5765)

  **Call shape [`tlsf_create_with_pool`](../../docs/core_catalog/bindings/os.lm2#L5765):**

  ```lm2
  os\memory\tlsf\tlsf_create_with_pool(input_mem input_bytes)
  ```

  **C implementation:** [tlsf.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1097)

  Source: [tlsf.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-54) · [LMX adapter: os.lm2:5758](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5758)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_2240c27fdeb3c84b).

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

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tlsf_resize.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tlsf_resize.lm3&lang=en&ref=main#line-1)

- [`os\memory\tlsf_free`](../../docs/core_catalog/bindings/os.lm2#L5787)

  **Call shape [`tlsf_free`](../../docs/core_catalog/bindings/os.lm2#L5787):**

  ```lm2
  os\memory\tlsf\tlsf_free(input_tlsf input_ptr)
  ```

  **C implementation:** [tlsf.c:1180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1180)

  Source: [tlsf.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-66) · [LMX adapter: os.lm2:5781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5781)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_31a02f439095fba3).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_get_pool`](../../docs/core_catalog/bindings/os.lm2#L5957)

  **Call shape [`tlsf_get_pool`](../../docs/core_catalog/bindings/os.lm2#L5957):**

  ```lm2
  os\memory\tlsf\tlsf_get_pool(input_tlsf)
  ```

  **C implementation:** [tlsf.c:1110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1110)

  Source: [tlsf.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-56) · [LMX adapter: os.lm2:5952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5952)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_1444dfad5bbe19a9).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_malloc`](../../docs/core_catalog/bindings/os.lm2#L5832)

  malloc/memalign/realloc/free replacements.

  **Call shape [`tlsf_malloc`](../../docs/core_catalog/bindings/os.lm2#L5832):**

  ```lm2
  os\memory\tlsf\tlsf_malloc(input_tlsf input_bytes)
  ```

  **C implementation:** [tlsf.c:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1115)

  Source: [tlsf.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-62) · [LMX adapter: os.lm2:5824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5824) · [tlsf.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-63) · [LMX adapter: os.lm2:5824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5824)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_461df9bc6b916efa).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_realloc`](../../docs/core_catalog/bindings/os.lm2#L5819)

  * The TLSF block information provides us with enough information to * provide a reasonably intelligent implementation of realloc, growing or * shrinking the currently allocated block as required. * * This routine handles the somewhat esoteric edge cases of realloc: * - a non-zero size with a null pointer will behave like malloc * - a zero size with a non-null pointer will behave like free * - a request that cannot be satisfied will leave the original buffer * untouched * - an extended buffer size will leave the newly-allocated area with * contents undefined

  **Call shape [`tlsf_realloc`](../../docs/core_catalog/bindings/os.lm2#L5819):**

  ```lm2
  os\memory\tlsf\tlsf_realloc(input_tlsf input_ptr input_size)
  ```

  **C implementation:** [tlsf.c:1208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1208)

  Source: [tlsf.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1195) · [tlsf.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-65) · [LMX adapter: os.lm2:5806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5806)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_c81c88dc3c771f71).

  **Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_remove_pool`](../../docs/core_catalog/bindings/os.lm2#L5776)

  **Call shape [`tlsf_remove_pool`](../../docs/core_catalog/bindings/os.lm2#L5776):**

  ```lm2
  os\memory\tlsf\tlsf_remove_pool(input_tlsf input_pool)
  ```

  **C implementation:** [tlsf.c:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1029)

  Source: [tlsf.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-60) · [LMX adapter: os.lm2:5770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5770)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_d7ec2c6ba1a89a6f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_walk_pool`](../../docs/core_catalog/bindings/os.lm2#L5753)

  **Call shape [`tlsf_walk_pool`](../../docs/core_catalog/bindings/os.lm2#L5753):**

  ```lm2
  os\memory\tlsf\tlsf_walk_pool(input_pool input_walker input_user)
  ```

  **C implementation:** [tlsf.c:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-904)

  Source: [tlsf.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-81) · [LMX adapter: os.lm2:5745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5745)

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

- [`os\memory\mmap_create`](../../docs/core_catalog/bindings/os.lm2#L3924)

  Create a new mmap'ed file out of an existing APR file.

  **Call shape [`apr_mmap_create`](../../docs/core_catalog/bindings/os.lm2#L3924):**

  ```lm2
  os\memory\apr\mmap_create(input_newmmap input_file input_offset input_size input_flag input_cntxt)
  ```

  **C implementation — source variants:** [unix/mmap.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Funix%2Fmmap.c&lang=en#line-74) · [win32/mmap.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Fwin32%2Fmmap.c&lang=en#line-68)

  Source: [apr_mmap.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=en#line-120) · [LMX adapter: os.lm2:3907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3907) · [apr_mmap.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=en#line-133) · [LMX adapter: os.lm2:3907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3907)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bcbf43e70d2837b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\mmap_dup`](../../docs/core_catalog/bindings/os.lm2#L3939)

  Duplicate the specified MMAP.

  **Call shape [`apr_mmap_dup`](../../docs/core_catalog/bindings/os.lm2#L3939):**

  ```lm2
  os\memory\apr\mmap_dup(input_new_mmap input_old_mmap input_p)
  ```

  **C implementation — source variants:** [unix/mmap.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Funix%2Fmmap.c&lang=en#line-153) · [win32/mmap.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Fwin32%2Fmmap.c&lang=en#line-142)

  Source: [apr_mmap.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=en#line-138) · [LMX adapter: os.lm2:3929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3929) · [apr_mmap.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=en#line-144) · [LMX adapter: os.lm2:3929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3929)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c72ae732ffed8e59).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\mmap_offset`](../../docs/core_catalog/bindings/os.lm2#L3902)

  Move the pointer into the mmap'ed file to the specified offset.

  **Call shape [`apr_mmap_offset`](../../docs/core_catalog/bindings/os.lm2#L3902):**

  ```lm2
  os\memory\apr\mmap_offset(input_addr input_mm input_offset)
  ```

  **C implementation:** [common.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fmmap%2Funix%2Fcommon.c&lang=en#line-33)

  Source: [apr_mmap.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=en#line-154) · [LMX adapter: os.lm2:3892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3892) · [apr_mmap.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_mmap.h&lang=en#line-160) · [LMX adapter: os.lm2:3892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3892)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_62eede0a35b0dac0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_attach`](../../docs/core_catalog/bindings/os.lm2#L4112)

  Attach to a shared memory segment that was created by another process.

  **Call shape [`apr_shm_attach`](../../docs/core_catalog/bindings/os.lm2#L4112):**

  ```lm2
  os\memory\apr\shm_attach(input_m input_filename input_pool)
  ```

  **C implementation — source variants:** [beos/shm.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=en#line-113) · [os2/shm.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=en#line-85) · [unix/shm.c:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=en#line-532) · [win32/shm.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=en#line-393)

  Source: [apr_shm.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=en#line-160) · [LMX adapter: os.lm2:4101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4101) · [apr_shm.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=en#line-169) · [LMX adapter: os.lm2:4101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4101)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_748a7819af53c4c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_attach_ex`](../../docs/core_catalog/bindings/os.lm2#L4130)

  Attach to a shared memory segment that was created by another process, with platform-specific processing.

  **Call shape [`apr_shm_attach_ex`](../../docs/core_catalog/bindings/os.lm2#L4130):**

  ```lm2
  os\memory\apr\shm_attach_ex(input_m input_filename input_pool input_flags)
  ```

  **C implementation — source variants:** [beos/shm.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=en#line-155) · [os2/shm.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=en#line-107) · [unix/shm.c:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=en#line-666) · [win32/shm.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=en#line-351)

  Source: [apr_shm.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=en#line-173) · [LMX adapter: os.lm2:4117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4117) · [apr_shm.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=en#line-183) · [LMX adapter: os.lm2:4117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4117)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_08dba13bfc0dc8c0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_baseaddr_get`](../../docs/core_catalog/bindings/os.lm2#L4333)

  Retrieve the base address of the shared memory segment. NOTE: This address is only usable within the callers address space, since this API does not guarantee that other attaching processes will maintain the same address mapping.

  **Result:** address, aligned by APR_ALIGN_DEFAULT.

  **Call shape [`apr_shm_baseaddr_get`](../../docs/core_catalog/bindings/os.lm2#L4333):**

  ```lm2
  os\memory\apr\shm_baseaddr_get(input_m)
  ```

  **C implementation — source variants:** [beos/shm.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=en#line-169) · [os2/shm.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=en#line-126) · [unix/shm.c:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=en#line-681) · [win32/shm.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=en#line-407)

  Source: [apr_shm.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=en#line-195) · [LMX adapter: os.lm2:4324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4324) · [apr_shm.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=en#line-204) · [LMX adapter: os.lm2:4324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4324)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_10a659799c0540d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_create`](../../docs/core_catalog/bindings/os.lm2#L4074)

  Create and make accessible a shared memory segment with default properties. A note about Anonymous vs. Named shared memory segments: Not all plaforms support anonymous shared memory segments, but in some cases it is prefered over other types of shared memory implementations.

  **Call shape [`apr_shm_create`](../../docs/core_catalog/bindings/os.lm2#L4074):**

  ```lm2
  os\memory\apr\shm_create(input_m input_reqsize input_filename input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create and make accessible a shared memory segment with default properties. A note about Anonymous vs. Named shared memory segments: Not all plaforms support anonymous shared memory segments, but in some cases it is prefered over other types of shared memory implementations.

  Passing a NULL 'file' parameter to this function will cause the subsystem to use anonymous shared memory segments. If such a system is not available, APR_ENOTIMPL is returned. A note about allocation sizes: On some platforms it is necessary to store some metainformation about the segment within the actual segment.

  In order to supply the caller with the requested size it may be necessary for the implementation to request a slightly greater segment length from the subsystem. In all cases, the apr_shm_baseaddr_get() function will return the first usable byte of memory.

  </details>

  **C implementation — source variants:** [beos/shm.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=en#line-36) · [os2/shm.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=en#line-29) · [unix/shm.c:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=en#line-144) · [win32/shm.c:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=en#line-243)

  Source: [apr_shm.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=en#line-46) · [LMX adapter: os.lm2:4059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4059) · [apr_shm.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=en#line-70) · [LMX adapter: os.lm2:4059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4059)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b0448267e7a093da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_create_ex`](../../docs/core_catalog/bindings/os.lm2#L4096)

  Create and make accessible a shared memory segment with platform- specific processing. A note about Anonymous vs. Named shared memory segments: Not all plaforms support anonymous shared memory segments, but in some cases it is prefered over other types of shared memory implementations.

  **Call shape [`apr_shm_create_ex`](../../docs/core_catalog/bindings/os.lm2#L4096):**

  ```lm2
  os\memory\apr\shm_create_ex(input_m input_reqsize input_filename input_pool input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create and make accessible a shared memory segment with platform- specific processing. A note about Anonymous vs. Named shared memory segments: Not all plaforms support anonymous shared memory segments, but in some cases it is prefered over other types of shared memory implementations.

  Passing a NULL 'file' parameter to this function will cause the subsystem to use anonymous shared memory segments. If such a system is not available, APR_ENOTIMPL is returned. A note about allocation sizes: On some platforms it is necessary to store some metainformation about the segment within the actual segment.

  In order to supply the caller with the requested size it may be necessary for the implementation to request a slightly greater segment length from the subsystem. In all cases, the apr_shm_baseaddr_get() function will return the first usable byte of memory.

  </details>

  **C implementation — source variants:** [beos/shm.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=en#line-74) · [os2/shm.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=en#line-59) · [unix/shm.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=en#line-424) · [win32/shm.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=en#line-117)

  Source: [apr_shm.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=en#line-90) · [LMX adapter: os.lm2:4079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4079) · [apr_shm.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=en#line-115) · [LMX adapter: os.lm2:4079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4079)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0d92c691e5e3bb4d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_destroy`](../../docs/core_catalog/bindings/os.lm2#L4303)

  Destroy a shared memory segment and associated memory.

  **Call shape [`apr_shm_destroy`](../../docs/core_catalog/bindings/os.lm2#L4303):**

  ```lm2
  os\memory\apr\shm_destroy(input_m)
  ```

  **C implementation — source variants:** [beos/shm.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=en#line-83) · [os2/shm.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=en#line-68) · [unix/shm.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=en#line-502) · [win32/shm.c:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=en#line-251)

  Source: [apr_shm.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=en#line-154) · [LMX adapter: os.lm2:4288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4288) · [apr_shm.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=en#line-158) · [LMX adapter: os.lm2:4288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4288)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_57d7292358fa4c0a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_detach`](../../docs/core_catalog/bindings/os.lm2#L4309)

  Detach from a shared memory segment without destroying it.

  **Call shape [`apr_shm_detach`](../../docs/core_catalog/bindings/os.lm2#L4309):**

  ```lm2
  os\memory\apr\shm_detach(input_m)
  ```

  **C implementation — source variants:** [beos/shm.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=en#line-163) · [os2/shm.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=en#line-115) · [unix/shm.c:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=en#line-674) · [win32/shm.c:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=en#line-400)

  Source: [apr_shm.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=en#line-188) · [LMX adapter: os.lm2:4288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4288) · [apr_shm.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=en#line-193) · [LMX adapter: os.lm2:4288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4288)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b0ef60bbcc4775e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_remove`](../../docs/core_catalog/bindings/os.lm2#L3579)

  Remove named resource associated with a shared memory segment, preventing attachments to the resource, but not destroying it.

  **Call shape [`apr_shm_remove`](../../docs/core_catalog/bindings/os.lm2#L3579):**

  ```lm2
  os\memory\apr\shm_remove(input_filename input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Remove named resource associated with a shared memory segment, preventing attachments to the resource, but not destroying it. This function is only supported on platforms which support name-based shared memory segments, and will return APR_ENOTIMPL on platforms without such support. Removing the file while the shm is in use is not entirely portable, caller may use this to enhance obscurity of the resource, but be prepared for the call to fail, and for concurrent attempts to create a resource of the same name to also fail. The pool cleanup of apr_shm_create (apr_shm_destroy) also removes the named resource.

  </details>

  **C implementation — source variants:** [beos/shm.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=en#line-91) · [os2/shm.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=en#line-74) · [unix/shm.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=en#line-433) · [win32/shm.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=en#line-258)

  Source: [apr_shm.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=en#line-121) · [LMX adapter: os.lm2:3569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3569) · [apr_shm.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=en#line-136) · [LMX adapter: os.lm2:3569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-3569)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_336c214381fd8f9c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\shm_size_get`](../../docs/core_catalog/bindings/os.lm2#L4320)

  Retrieve the length of a shared memory segment in bytes.

  **Call shape [`apr_shm_size_get`](../../docs/core_catalog/bindings/os.lm2#L4320):**

  ```lm2
  os\memory\apr\shm_size_get(input_m)
  ```

  <a id="worked-capi_09b93b9ae4b68927"></a>
  **LMX example · `apr_shm_size_get`**

  Collect the inputs of `shm_size_get` in one method description.

  ```lm2
  ReadShmSizeGet:
      const: @os\memory\apr\apr_shm_t: m
      return: os\memory\apr\apr_size_t
      run:
          return: os\memory\apr\shm_size_get(m)
  ```

  Calling `run` yields a `apr_size_t` value that another method of the same input type can receive.

  **C implementation — source variants:** [beos/shm.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fbeos%2Fshm.c&lang=en#line-174) · [os2/shm.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fos2%2Fshm.c&lang=en#line-131) · [unix/shm.c:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Funix%2Fshm.c&lang=en#line-686) · [win32/shm.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Fshmem%2Fwin32%2Fshm.c&lang=en#line-412)

  Source: [apr_shm.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=en#line-206) · [LMX adapter: os.lm2:4314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4314) · [apr_shm.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_shm.h&lang=en#line-211) · [LMX adapter: os.lm2:4314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4314)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_09b93b9ae4b68927).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`os\memory\tlsf_block_size`](../../docs/core_catalog/bindings/os.lm2#L5925)

  Returns internal block size, not original request size

  **Call shape [`tlsf_block_size`](../../docs/core_catalog/bindings/os.lm2#L5925):**

  ```lm2
  os\memory\tlsf\tlsf_block_size(input_ptr)
  ```

  **C implementation:** [tlsf.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-921)

  Source: [tlsf.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-68) · [LMX adapter: os.lm2:5919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5919) · [tlsf.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-69) · [LMX adapter: os.lm2:5919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5919)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_f0d9f2e58c0cf353).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_block_size_max`](../../docs/core_catalog/bindings/os.lm2#L5864)

  **Call shape [`tlsf_block_size_max`](../../docs/core_catalog/bindings/os.lm2#L5864):**

  ```lm2
  os\memory\tlsf\tlsf_block_size_max()
  ```

  **C implementation:** [tlsf.c:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-960)

  Source: [tlsf.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-75) · [LMX adapter: os.lm2:5849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5849)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_f0d9dcc7295e2083).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_block_size_min`](../../docs/core_catalog/bindings/os.lm2#L5869)

  **Call shape [`tlsf_block_size_min`](../../docs/core_catalog/bindings/os.lm2#L5869):**

  ```lm2
  os\memory\tlsf\tlsf_block_size_min()
  ```

  **C implementation:** [tlsf.c:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-955)

  Source: [tlsf.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-74) · [LMX adapter: os.lm2:5849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5849)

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

- [`os\memory\SetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5612)

  Replace SDL's memory allocation functions with a custom set.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5612):**

  ```lm2
  os\memory\sdl\SetMemoryFunctions(input_malloc_func input_calloc_func input_realloc_func input_free_func)
  ```

  <a id="worked-capi_d641caaf7fb113a8"></a>
  **LMX example · `SDL_SetMemoryFunctions`**

  Record the answer from `SetMemoryFunctions` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := os\memory\sdl\SetMemoryFunctions(malloc_func calloc_func realloc_func free_func)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  It is not safe to call this function once any allocations have been made,
  as future calls to SDL_free will use the new allocator, even if they came
  from an SDL_malloc made with the old one!

  If used, usually this needs to be the first call made into the SDL library,
  if not the very first thing done at program startup time.

  threadsafety: It is safe to call this function from any thread, but one
  should not replace the memory functions once any allocations
  are made!

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetMemoryFunctions
  sa: SDL_GetOriginalMemoryFunctions

  </details>

  **C implementation:** [SDL_malloc.c:6417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=en#line-6417)

  Source: [SDL_stdinc.h:1552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1552) · [LMX adapter: os.lm2:5599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5599) · [SDL_stdinc.h:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1578) · [LMX adapter: os.lm2:5599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5599)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d641caaf7fb113a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_SetMemoryFunctions](https://wiki.libsdl.org/SDL3/SDL_SetMemoryFunctions) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\memcmp`](../../docs/core_catalog/bindings/os.lm2#L5628)

  Compare two buffers of memory.

  **Result:** less than zero if s1 is "less than" s2, greater than zero if s1 is
  "greater than" s2, and zero if the buffers match exactly for `len`
  bytes.

  **Call shape [`SDL_memcmp`](../../docs/core_catalog/bindings/os.lm2#L5628):**

  ```lm2
  os\memory\sdl\memcmp(input_s1 input_s2 input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_string.c:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_string.c&lang=en#line-695)

  Source: [SDL_stdinc.h:2677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-2677) · [LMX adapter: os.lm2:5617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5617) · [SDL_stdinc.h:2691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-2691) · [LMX adapter: os.lm2:5617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5617)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ed7d854fd97afc58).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_memcmp](https://wiki.libsdl.org/SDL3/SDL_memcmp) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\memcpy`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_284709e45d20b3d9)

  Copy non-overlapping memory.

  **Result:** `dst`.

  **Call form `SDL_memcpy`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  <details>
  <summary>Details from the library documentation</summary>

  The memory regions must not overlap. If they do, use SDL_memmove() instead.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_memmove

  </details>

  **C implementation:** [SDL_memcpy.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_memcpy.c&lang=en#line-30)

  Source: [SDL_stdinc.h:2487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-2487) · [LMX description: platform_extra_sdl3.lmx:6303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-6303) · [SDL_stdinc.h:2505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-2505) · [LMX description: platform_extra_sdl3.lmx:6303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-6303)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_284709e45d20b3d9).

  **Further reading:** [DevDocs: memcpy (related C operation)](https://devdocs.io/c/string/byte/memcpy) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_memcpy](https://wiki.libsdl.org/SDL3/SDL_memcpy) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\sdl\memmove`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1babe0bd421fc5cb)

  Copy memory ranges that might overlap.

  **Result:** `dst`.

  **Call form `SDL_memmove`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  <details>
  <summary>Details from the library documentation</summary>

  It is okay for the memory regions to overlap. If you are confident that the
  regions never overlap, using SDL_memcpy() may improve performance.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_memcpy

  </details>

  **C implementation:** [SDL_memmove.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_memmove.c&lang=en#line-30)

  Source: [SDL_stdinc.h:2544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-2544) · [LMX description: platform_extra_sdl3.lmx:6304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-6304) · [SDL_stdinc.h:2561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-2561) · [LMX description: platform_extra_sdl3.lmx:6304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-6304)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1babe0bd421fc5cb).

  **Further reading:** [DevDocs: memmove (related C operation)](https://devdocs.io/c/string/byte/memmove) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_memmove](https://wiki.libsdl.org/SDL3/SDL_memmove) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\sdl\memset`](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b0c24590daabf4da)

  Initialize all bytes of buffer of memory to a specific value.

  **Result:** `dst`.

  **Call form `SDL_memset`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  <details>
  <summary>Details from the library documentation</summary>

  This function will set `len` bytes, pointed to by `dst`, to the value
  specified in `c`.

  Despite `c` being an `int` instead of a `char`, this only operates on
  bytes; `c` must be a value between 0 and 255, inclusive.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_memset.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_memset.c&lang=en#line-30)

  Source: [SDL_stdinc.h:2571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-2571) · [LMX description: platform_extra_sdl3.lmx:6305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-6305) · [SDL_stdinc.h:2589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-2589) · [LMX description: platform_extra_sdl3.lmx:6305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_sdl3.lmx&lang=en#line-6305)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b0c24590daabf4da).

  **Further reading:** [DevDocs: memset (related C operation)](https://devdocs.io/c/string/byte/memset) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_memset](https://wiki.libsdl.org/SDL3/SDL_memset) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\memset4`](../../docs/core_catalog/bindings/os.lm2#L5669)

  Initialize all 32-bit words of buffer of memory to a specific value.

  **Result:** `dst`.

  **Call shape [`SDL_memset4`](../../docs/core_catalog/bindings/os.lm2#L5669):**

  ```lm2
  os\memory\sdl\memset4(input_dst input_val input_dwords)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function will set a buffer of `dwords` Uint32 values, pointed to by
  `dst`, to the value specified in `val`.

  Unlike SDL_memset, this sets 32-bit values, not bytes, so it's not limited
  to a range of 0-255.

  Note that memset() is a byte assignment and this is a 32-bit assignment, so they're not directly equivalent.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_memset.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_memset.c&lang=en#line-83)

  Source: [SDL_memset.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_memset.c&lang=en#line-82) · [SDL_stdinc.h:2591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-2591) · [LMX adapter: os.lm2:5658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5658)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_12d4447e44a29330).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_memset4](https://wiki.libsdl.org/SDL3/SDL_memset4) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\rmm_offset_get`](../../docs/core_catalog/bindings/os.lm2#L4620)

  Compute the offset of a relocatable allocation of memory

  **Call shape [`apr_rmm_offset_get`](../../docs/core_catalog/bindings/os.lm2#L4620):**

  ```lm2
  os\memory\apr_util\rmm_offset_get(input_rmm input_entity)
  ```

  **C implementation:** [apr_rmm.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-441)

  Source: [apr_rmm.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-119) · [LMX adapter: os.lm2:4612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4612) · [apr_rmm.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-124) · [LMX adapter: os.lm2:4612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4612)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c25aa7678e28dd85).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\memcompare`](../../docs/core_catalog/bindings/os.lm2#L4952)

  **Call shape [`gb_memcompare`](../../docs/core_catalog/bindings/os.lm2#L4952):**

  ```lm2
  os\memory\gb\memcompare(input_s1 input_s2 input_size)
  ```

  **Implementation in header:** [gb.h:3938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3938) · [LMX adapter: os.lm2:4944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4944)

  Source: [gb.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-819) · [LMX adapter: os.lm2:4944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4944)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_513c04371e168498).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:819 (gb: gb_memcompare)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-819) · [LMX adapter: os.lm2:4944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4944)

- [`os\memory\memcopy`](../../docs/core_catalog/bindings/os.lm2#L5111)

  **Call shape [`gb_memcopy`](../../docs/core_catalog/bindings/os.lm2#L5111):**

  ```lm2
  os\memory\gb\memcopy(input_dest input_source input_size)
  ```

  **Implementation in header:** [gb.h:3662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3662) · [LMX adapter: os.lm2:5102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5102)

  Source: [gb.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-816) · [LMX adapter: os.lm2:5102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5102)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7b4269e649637d2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:816 (gb: gb_memcopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-816) · [LMX adapter: os.lm2:5102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5102)

- [`os\memory\memmove`](../../docs/core_catalog/bindings/os.lm2#L5118)

  **Call shape [`gb_memmove`](../../docs/core_catalog/bindings/os.lm2#L5118):**

  ```lm2
  os\memory\gb\memmove(input_dest input_source input_size)
  ```

  **Implementation in header:** [gb.h:3822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3822) · [LMX adapter: os.lm2:5102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5102)

  Source: [gb.h:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-817) · [LMX adapter: os.lm2:5102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5102)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_0be80850377bfa5d).

  **Further reading:** [DevDocs: memmove (related C operation)](https://devdocs.io/c/string/byte/memmove) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:817 (gb: gb_memmove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-817) · [LMX adapter: os.lm2:5102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5102)

- [`os\memory\memset`](../../docs/core_catalog/bindings/os.lm2#L5211)

  **Call shape [`gb_memset`](../../docs/core_catalog/bindings/os.lm2#L5211):**

  ```lm2
  os\memory\gb\memset(input_data input_byte_value input_size)
  ```

  **Implementation in header:** [gb.h:3869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3869) · [LMX adapter: os.lm2:5202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5202)

  Source: [gb.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-818) · [LMX adapter: os.lm2:5202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5202)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e2f57d4c3a035723).

  **Further reading:** [DevDocs: memset (related C operation)](https://devdocs.io/c/string/byte/memset) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:818 (gb: gb_memset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-818) · [LMX adapter: os.lm2:5202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5202)

- [`os\memory\memswap`](../../docs/core_catalog/bindings/os.lm2#L5197)

  **Call shape [`gb_memswap`](../../docs/core_catalog/bindings/os.lm2#L5197):**

  ```lm2
  os\memory\gb\memswap(input_i input_j input_size)
  ```

  **Implementation in header:** [gb.h:3956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3956) · [LMX adapter: os.lm2:5190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5190)

  Source: [gb.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-820) · [LMX adapter: os.lm2:5190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5190)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e7b5a79f907259b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:820 (gb: gb_memswap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-820) · [LMX adapter: os.lm2:5190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5190)

- [`os\memory\lmx_ea_memcmp`](../../docs/core_catalog/bindings/os.lm2#L4724)

  **Call shape [`lmx_ea_memcmp`](../../docs/core_catalog/bindings/os.lm2#L4724):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memcmp(input_a input_b input_n)
  ```

  **C implementation:** [memcmp.c:3 (memcmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemcmp.c&lang=en#line-3)

  Source: [lmx_ea_libc.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-37) · [LMX adapter: os.lm2:4716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4716)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_e3d3c92578b9a147).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`os\memory\lmx_ea_memcpy`](../../docs/core_catalog/bindings/os.lm2#L4775)

  **Call shape [`lmx_ea_memcpy`](../../docs/core_catalog/bindings/os.lm2#L4775):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memcpy(input_dst input_src input_n)
  ```

  **C implementation:** [memcpy.c:49 (memcpy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemcpy.c&lang=en#line-49)

  Source: [lmx_ea_libc.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-34) · [LMX adapter: os.lm2:4766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4766)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_195a6386dbe920a8).

  **Further reading:** [DevDocs: memcpy (related C operation)](https://devdocs.io/c/string/byte/memcpy) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`os\memory\lmx_ea_memmove`](../../docs/core_catalog/bindings/os.lm2#L4782)

  **Call shape [`lmx_ea_memmove`](../../docs/core_catalog/bindings/os.lm2#L4782):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memmove(input_dst input_src input_n)
  ```

  **C implementation:** [memmove.c:3 (memmove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemmove.c&lang=en#line-3)

  Source: [lmx_ea_libc.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-35) · [LMX adapter: os.lm2:4766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4766)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_a801a34c83a6bb99).

  **Further reading:** [DevDocs: memmove (related C operation)](https://devdocs.io/c/string/byte/memmove) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`os\memory\lmx_ea_memset`](../../docs/core_catalog/bindings/os.lm2#L4796)

  **Call shape [`lmx_ea_memset`](../../docs/core_catalog/bindings/os.lm2#L4796):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memset(input_dst input_value input_n)
  ```

  **C implementation:** [memset.c:7 (memset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemset.c&lang=en#line-7)

  Source: [lmx_ea_libc.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-36) · [LMX adapter: os.lm2:4787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4787)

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

- [`os\memory\GetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5644)

  Get the current set of SDL memory functions.

  **Call shape [`SDL_GetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5644):**

  ```lm2
  os\memory\sdl\GetMemoryFunctions(input_malloc_func input_calloc_func input_realloc_func input_free_func)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: This does not hold a lock, so do not call this in the
  unlikely event of a background thread calling
  SDL_SetMemoryFunctions simultaneously.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetMemoryFunctions
  sa: SDL_GetOriginalMemoryFunctions

  </details>

  **C implementation:** [SDL_malloc.c:6398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=en#line-6398)

  Source: [SDL_stdinc.h:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1530) · [LMX adapter: os.lm2:5633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5633) · [SDL_stdinc.h:1547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1547) · [LMX adapter: os.lm2:5633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5633)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_26abf8a240362665).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetMemoryFunctions](https://wiki.libsdl.org/SDL3/SDL_GetMemoryFunctions) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\GetOriginalMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5653)

  Get the original set of SDL memory functions.

  **Call shape [`SDL_GetOriginalMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5653):**

  ```lm2
  os\memory\sdl\GetOriginalMemoryFunctions(input_malloc_func input_calloc_func input_realloc_func input_free_func)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is what SDL_malloc and friends will use by default, if there has been
  no call to SDL_SetMemoryFunctions. This is not necessarily using the C
  runtime's `malloc` functions behind the scenes! Different platforms and
  build configurations might do any number of unexpected things.

  Define this if you want to track the number of allocations active
  #define SDL_TRACK_ALLOCATION_COUNT

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_malloc.c:6379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=en#line-6379)

  Source: [SDL_malloc.c:6368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstdlib%2FSDL_malloc.c&lang=en#line-6368) · [SDL_stdinc.h:1508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_stdinc.h&lang=en#line-1508) · [LMX adapter: os.lm2:5633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5633)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ea6512ccfcdfcb2e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetOriginalMemoryFunctions](https://wiki.libsdl.org/SDL3/SDL_GetOriginalMemoryFunctions) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`os\memory\rmm_addr_get`](../../docs/core_catalog/bindings/os.lm2#L4587)

  Retrieve the physical address of a relocatable allocation of memory

  **Result:** address The address, aligned with APR_ALIGN_DEFAULT.

  **Call shape [`apr_rmm_addr_get`](../../docs/core_catalog/bindings/os.lm2#L4587):**

  ```lm2
  os\memory\apr_util\rmm_addr_get(input_rmm input_entity)
  ```

  <a id="worked-capi_1c80865e12352976"></a>
  **LMX example · `apr_rmm_addr_get`**

  Save the address returned by `rmm_addr_get` and check it before accessing the data.

  ```lm2
  @: address := os\memory\apr_util\rmm_addr_get(rmm entity)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [apr_rmm.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-434)

  Source: [apr_rmm.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-111) · [LMX adapter: os.lm2:4578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4578) · [apr_rmm.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-117) · [LMX adapter: os.lm2:4578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4578)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1c80865e12352976).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\rmm_attach`](../../docs/core_catalog/bindings/os.lm2#L4672)

  Attach to a relocatable memory block already managed by the apr_rmm API.

  **Call shape [`apr_rmm_attach`](../../docs/core_catalog/bindings/os.lm2#L4672):**

  ```lm2
  os\memory\apr_util\rmm_attach(input_rmm input_lock input_membuf input_cont)
  ```

  **C implementation:** [apr_rmm.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-281)

  Source: [apr_rmm.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-66) · [LMX adapter: os.lm2:4660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4660) · [apr_rmm.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-73) · [LMX adapter: os.lm2:4660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4660)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e3e9a267d77b5f92).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\rmm_detach`](../../docs/core_catalog/bindings/os.lm2#L4689)

  Detach from the managed block of memory.

  **Call shape [`apr_rmm_detach`](../../docs/core_catalog/bindings/os.lm2#L4689):**

  ```lm2
  os\memory\apr_util\rmm_detach(input_rmm)
  ```

  **C implementation:** [apr_rmm.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-301)

  Source: [apr_rmm.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-76) · [LMX adapter: os.lm2:4677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4677) · [apr_rmm.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-80) · [LMX adapter: os.lm2:4677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4677)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_648e56c36331dad3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\rmm_init`](../../docs/core_catalog/bindings/os.lm2#L4655)

  Initialize a relocatable memory block to be managed by the apr_rmm API. Both @param membuf and @param memsize must be aligned (for instance using APR_ALIGN_DEFAULT).

  **Call shape [`apr_rmm_init`](../../docs/core_catalog/bindings/os.lm2#L4655):**

  ```lm2
  os\memory\apr_util\rmm_init(input_rmm input_lock input_membuf input_memsize input_cont)
  ```

  **C implementation:** [apr_rmm.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-213)

  Source: [apr_rmm.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-45) · [LMX adapter: os.lm2:4640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4640) · [apr_rmm.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-56) · [LMX adapter: os.lm2:4640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4640)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b15de209146a276e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\arena_check`](../../docs/core_catalog/bindings/os.lm2#L5375)

  **Call shape [`gb_arena_check`](../../docs/core_catalog/bindings/os.lm2#L5375):**

  ```lm2
  os\memory\gb\arena_check(input_arena)
  ```

  **Implementation in header:** [gb.h:5354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5354) · [LMX adapter: os.lm2:5371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5371)

  Source: [gb.h:1173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1173) · [LMX adapter: os.lm2:5371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5371)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e3651ac62f58b712).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1173 (gb: gb_arena_check)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1173) · [LMX adapter: os.lm2:5371](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5371)

- [`os\memory\arena_init_from_memory`](../../docs/core_catalog/bindings/os.lm2#L5268)

  **Call shape [`gb_arena_init_from_memory`](../../docs/core_catalog/bindings/os.lm2#L5268):**

  ```lm2
  os\memory\gb\arena_init_from_memory(input_arena input_start input_size)
  ```

  **Implementation in header:** [gb.h:5308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5308) · [LMX adapter: os.lm2:5260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5260)

  Source: [gb.h:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1166) · [LMX adapter: os.lm2:5260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5260)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b72b7620e31681e0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1166 (gb: gb_arena_init_from_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1166) · [LMX adapter: os.lm2:5260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5260)

- [`os\memory\arena_init_sub`](../../docs/core_catalog/bindings/os.lm2#L5280)

  **Call shape [`gb_arena_init_sub`](../../docs/core_catalog/bindings/os.lm2#L5280):**

  ```lm2
  os\memory\gb\arena_init_sub(input_arena input_parent_arena input_size)
  ```

  **Implementation in header:** [gb.h:5325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5325) · [LMX adapter: os.lm2:5273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5273)

  Source: [gb.h:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1168) · [LMX adapter: os.lm2:5273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5273)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e0f877d3ef0b5d67).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1168 (gb: gb_arena_init_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1168) · [LMX adapter: os.lm2:5273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5273)

- [`os\memory\memchr`](../../docs/core_catalog/bindings/os.lm2#L4966)

  **Call shape [`gb_memchr`](../../docs/core_catalog/bindings/os.lm2#L4966):**

  ```lm2
  os\memory\gb\memchr(input_data input_byte_value input_size)
  ```

  **Implementation in header:** [gb.h:3994](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-3994) · [LMX adapter: os.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4957)

  Source: [gb.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-821) · [LMX adapter: os.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4957)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_4a1aef0335fe53ea).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:821 (gb: gb_memchr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-821) · [LMX adapter: os.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4957)

- [`os\memory\memrchr`](../../docs/core_catalog/bindings/os.lm2#L4973)

  **Call shape [`gb_memrchr`](../../docs/core_catalog/bindings/os.lm2#L4973):**

  ```lm2
  os\memory\gb\memrchr(input_data input_byte_value input_size)
  ```

  **Implementation in header:** [gb.h:4020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4020) · [LMX adapter: os.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4957)

  Source: [gb.h:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-822) · [LMX adapter: os.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4957)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_420b6e009dcbd52d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:822 (gb: gb_memrchr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-822) · [LMX adapter: os.lm2:4957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4957)

- [`os\memory\virtual_memory`](../../docs/core_catalog/bindings/os.lm2#L5185)

  /////////////////////////////////////////////////////////////

  **Call shape [`gb_virtual_memory`](../../docs/core_catalog/bindings/os.lm2#L5185):**

  ```lm2
  os\memory\gb\virtual_memory(input_data input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Virtual Memory

  </details>

  **Implementation in header:** [gb.h:5181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5181) · [LMX adapter: os.lm2:5177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5177)

  Source: [gb.h:5175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5175) · [LMX adapter: os.lm2:5177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5177) · [gb.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1068) · [LMX adapter: os.lm2:5177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5177)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_513f092ec8b81038).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1068 (gb: gb_virtual_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1068) · [LMX adapter: os.lm2:5177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5177)

- [`os\memory\lmx_ea_memchr`](../../docs/core_catalog/bindings/os.lm2#L4738)

  **Call shape [`lmx_ea_memchr`](../../docs/core_catalog/bindings/os.lm2#L4738):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memchr(input_src input_value input_n)
  ```

  **C implementation:** [memchr.c:13 (memchr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemchr.c&lang=en#line-13)

  Source: [lmx_ea_libc.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-38) · [LMX adapter: os.lm2:4729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4729)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_3b3ba37911e6f72b).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`os\memory\lmx_ea_memmem`](../../docs/core_catalog/bindings/os.lm2#L4761)

  **Call shape [`lmx_ea_memmem`](../../docs/core_catalog/bindings/os.lm2#L4761):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memmem(input_hay input_hay_n input_needle input_needle_n)
  ```

  **C implementation:** [memmem.c:34 (memmem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemmem.c&lang=en#line-34)

  Source: [lmx_ea_libc.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-40) · [LMX adapter: os.lm2:4750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4750)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_7d3aad6999a6938d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

- [`os\memory\lmx_ea_memrchr`](../../docs/core_catalog/bindings/os.lm2#L4745)

  **Call shape [`lmx_ea_memrchr`](../../docs/core_catalog/bindings/os.lm2#L4745):**

  ```lm2
  os\memory\ea_libc\lmx_ea_memrchr(input_src input_value input_n)
  ```

  **C implementation:** [memrchr.c:7 (__memrchr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fea_libc%2Fsrc%2Fstring%2Fmemrchr.c&lang=en#line-7)

  Source: [lmx_ea_libc.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fbundles_extra%2Finclude%2Flmx_ea_libc.h&lang=en#line-39) · [LMX adapter: os.lm2:4729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4729)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_ea_libc.md#method-capi_9aec3123261ce331).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: ea_libc](https://github.com/embeddedartistry/libc)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

| Arguments | Purpose and use |
| --- | --- |
| `rmm` | The APR RMM manager whose relocatable-region management structures are destroyed; the external buffer remains its owner’s responsibility. |

- [`os\memory\rmm_destroy`](../../docs/core_catalog/bindings/os.lm2#L4683)

  Destroy a managed memory block.

  **Call shape [`apr_rmm_destroy`](../../docs/core_catalog/bindings/os.lm2#L4683):**

  ```lm2
  os\memory\apr_util\rmm_destroy(input_rmm)
  ```

  <a id="worked-capi_4eee75ff7cdc2c0b"></a>
  **LMX example · `apr_rmm_destroy`**

  Call `rmm_destroy` once and compare the status with the one expected for this case.

  ```lm2
  os\memory\apr_util\apr_status_t: observed := os\memory\apr_util\rmm_destroy(rmm)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [apr_rmm.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-248)

  Source: [apr_rmm.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-60) · [LMX adapter: os.lm2:4677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4677) · [apr_rmm.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-64) · [LMX adapter: os.lm2:4677](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4677)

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

- [`os\memory\rmm_overhead_get`](../../docs/core_catalog/bindings/os.lm2#L4561)

  Compute the required overallocation of memory needed to fit n allocs

  **Call shape [`apr_rmm_overhead_get`](../../docs/core_catalog/bindings/os.lm2#L4561):**

  ```lm2
  os\memory\apr_util\rmm_overhead_get(input_n)
  ```

  **C implementation:** [apr_rmm.c:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-451)

  Source: [apr_rmm.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-126) · [LMX adapter: os.lm2:4555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4555) · [apr_rmm.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-130) · [LMX adapter: os.lm2:4555](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4555)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_eba4e2407d9643f6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`os\memory\arena_alignment_of`](../../docs/core_catalog/bindings/os.lm2#L5249)

  **Call shape [`gb_arena_alignment_of`](../../docs/core_catalog/bindings/os.lm2#L5249):**

  ```lm2
  os\memory\gb\arena_alignment_of(input_arena input_alignment)
  ```

  **Implementation in header:** [gb.h:5336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5336) · [LMX adapter: os.lm2:5242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5242)

  Source: [gb.h:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1171) · [LMX adapter: os.lm2:5242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5242)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7a5618cf5c23ab0d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1171 (gb: gb_arena_alignment_of)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1171) · [LMX adapter: os.lm2:5242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5242)

- [`os\memory\arena_size_remaining`](../../docs/core_catalog/bindings/os.lm2#L5255)

  **Call shape [`gb_arena_size_remaining`](../../docs/core_catalog/bindings/os.lm2#L5255):**

  ```lm2
  os\memory\gb\arena_size_remaining(input_arena input_alignment)
  ```

  **Implementation in header:** [gb.h:5349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5349) · [LMX adapter: os.lm2:5242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5242)

  Source: [gb.h:1172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1172) · [LMX adapter: os.lm2:5242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5242)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7c620084fbf34473).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1172 (gb: gb_arena_size_remaining)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1172) · [LMX adapter: os.lm2:5242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5242)

- [`os\memory\resize`](../../docs/core_catalog/bindings/os.lm2#L5081)

  **Call shape [`gb_resize`](../../docs/core_catalog/bindings/os.lm2#L5081):**

  ```lm2
  os\memory\gb\resize(input_a input_ptr input_old_size input_new_size)
  ```

  **Implementation in header:** [gb.h:4035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4035) · [LMX adapter: os.lm2:5071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5071)

  Source: [gb.h:1121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1121) · [LMX adapter: os.lm2:5071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5071)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_3883ebcaccc40bf7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1121 (gb: gb_resize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1121) · [LMX adapter: os.lm2:5071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5071)

- [`os\memory\resize_align`](../../docs/core_catalog/bindings/os.lm2#L5097)

  **Call shape [`gb_resize_align`](../../docs/core_catalog/bindings/os.lm2#L5097):**

  ```lm2
  os\memory\gb\resize_align(input_a input_ptr input_old_size input_new_size input_alignment)
  ```

  **Implementation in header:** [gb.h:4036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-4036) · [LMX adapter: os.lm2:5086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5086)

  Source: [gb.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1122) · [LMX adapter: os.lm2:5086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5086)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_388e80a633a374b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1122 (gb: gb_resize_align)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1122) · [LMX adapter: os.lm2:5086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5086)

- [`os\memory\virtual_memory_page_size`](../../docs/core_catalog/bindings/os.lm2#L5420)

  **Call shape [`gb_virtual_memory_page_size`](../../docs/core_catalog/bindings/os.lm2#L5420):**

  ```lm2
  os\memory\gb\virtual_memory_page_size(input_alignment_out)
  ```

  **Implementation in header — source variants:** [gb.h:5238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5238) · [LMX adapter: os.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5415) · [gb.h:5285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-5285) · [LMX adapter: os.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5415)

  Source: [gb.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1073) · [LMX adapter: os.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5415)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_61547321e61465d4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:1073 (gb: gb_virtual_memory_page_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-1073) · [LMX adapter: os.lm2:5415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5415)

- [`os\memory\tlsf_align_size`](../../docs/core_catalog/bindings/os.lm2#L5854)

  **LMX example:**

  ```lm2
  os\memory\tlsf\tlsf_align_size()
  ```

  Expected result — `8`.

  **Call shape [`tlsf_align_size`](../../docs/core_catalog/bindings/os.lm2#L5854):**

  ```lm2
  os\memory\tlsf\tlsf_align_size()
  ```

  **C implementation:** [tlsf.c:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-950)

  Source: [tlsf.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-73) · [LMX adapter: os.lm2:5849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5849)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_3fc7eeb5bb58776d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_memalign`](../../docs/core_catalog/bindings/os.lm2#L5845)

  **Call shape [`tlsf_memalign`](../../docs/core_catalog/bindings/os.lm2#L5845):**

  ```lm2
  os\memory\tlsf\tlsf_memalign(input_tlsf input_align input_bytes)
  ```

  **C implementation:** [tlsf.c:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1123)

  Source: [tlsf.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-64) · [LMX adapter: os.lm2:5837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5837)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_95e289a10228409f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_size`](../../docs/core_catalog/bindings/os.lm2#L5882)

  Overheads/limits of internal structures.

  **Call shape [`tlsf_size`](../../docs/core_catalog/bindings/os.lm2#L5882):**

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

  **C implementation:** [tlsf.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-945)

  Source: [tlsf.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-941) · [tlsf.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-71) · [LMX adapter: os.lm2:5849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5849)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_3d226a183b34852d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

<a id="example-capi_3fc7eeb5bb58776d"></a>
#### LMX example · `tlsf_align_size`

Ask TLSF how to align the address of a memory pool.

```lm2
PoolAlignment:
    return: size_t
    run:
        return: os\memory\tlsf\tlsf_align_size()
```

The required alignment is 4 or 8 bytes depending on word size. The starting address must be divisible by that value.

[`tlsf_align_size`](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_3fc7eeb5bb58776d) · [Reference inputs](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lm2#L47) · [Call check](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lm2#L60)

**Practical examples**

- [Resize an allocation inside a private pool](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#scenario-more_systems_tlsf_resize)

### Pools and block allocation

A pool gives memory a shared lifetime or allocates blocks from a supplied region.

| Arguments | Purpose and use |
| --- | --- |
| `mem` | External memory for the TLSF control structure: at least tlsf_size() bytes aligned to tlsf_align_size(). Tlsf_create initializes it in place; add allocation pools separately. |
| `tlsf` | An initialized TLSF manager. Check returns 0 when consistent. The bundled destroy implementation does not free external memory; its owner must finish using the pools and release that storage. |

- [`os\memory\tlsf_check`](../../docs/core_catalog/bindings/os.lm2#L5948)

  Returns nonzero if any internal consistency check fails.

  **Call shape [`tlsf_check`](../../docs/core_catalog/bindings/os.lm2#L5948):**

  ```lm2
  os\memory\tlsf\tlsf_check(input_tlsf)
  ```

  <a id="worked-capi_6cd6e0531a558856"></a>
  **LMX example · `tlsf_check`**

  Compare the result of `tlsf_check` with a reference value `expected` of the same type.

  ```lm2
  int: observed := os\memory\tlsf\tlsf_check(tlsf), matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [tlsf.c:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-844)

  Source: [tlsf.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-82) · [LMX adapter: os.lm2:5942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5942) · [tlsf.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-83) · [LMX adapter: os.lm2:5942](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5942)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_6cd6e0531a558856).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_create`](../../docs/core_catalog/bindings/os.lm2#L5915)

  Create/destroy a memory pool.

  **Call shape [`tlsf_create`](../../docs/core_catalog/bindings/os.lm2#L5915):**

  ```lm2
  os\memory\tlsf\tlsf_create(input_mem)
  ```

  **C implementation:** [tlsf.c:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1076)

  Source: [tlsf.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-52) · [LMX adapter: os.lm2:5909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5909) · [tlsf.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-53) · [LMX adapter: os.lm2:5909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5909)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_1ee0a5cb384c014b).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

- [`os\memory\tlsf_destroy`](../../docs/core_catalog/bindings/os.lm2#L5965)

  **Call shape [`tlsf_destroy`](../../docs/core_catalog/bindings/os.lm2#L5965):**

  ```lm2
  os\memory\tlsf\tlsf_destroy(input_tlsf)
  ```

  **C implementation:** [tlsf.c:1104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.c&lang=en#line-1104)

  Source: [tlsf.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftlsf%2Ftlsf.h&lang=en#line-55) · [LMX adapter: os.lm2:5961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-5961)

  [Full method reference](../../docs/core_catalog/bindings/help/core_helpers_tlsf.md#method-capi_7f5bb61fc008155c).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Repository: tlsf](https://github.com/mattconte/tlsf)

[All operator groups](../operators.en.md)
