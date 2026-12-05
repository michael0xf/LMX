# Memory

Memory — the Apache APR, Apache APR-util, Embedded Artistry libc, gb, SDL 3 and TLSF libraries.

[All operator groups](../operators.en.md)

Group: `os\memory`.

Specify the size and alignment before allocating memory. Use the returned block within its allocated bounds and release it with the mechanism that created it. Pools and mappings add their own lifetime rules.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) | Strings, memory and portable standard-library operations. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Memory, strings, containers, files and system services. |
| TLSF | [Help](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3) | Fast memory allocation and release within supplied pools. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- `os\memory\SDL_GetNumAllocations` — Get the number of outstanding (unfreed) allocations.
- `os\memory\apr_mmap_delete` — Remove a mmap'ed.
- `os\memory\apr_shm_delete` — Delete named resource associated with a shared memory segment, preventing attachments to the resource.

### Alignment and sizes

Size and alignment boundaries determine valid block placement.

- `os\memory\SDL_aligned_alloc` — Allocate memory aligned to a specific alignment.
- `os\memory\SDL_aligned_free` — Free memory allocated by SDL_aligned_alloc().
- `os\memory\apr_allocator_align` — Get the true size that would be allocated for the given size (including the header and alignment).
- `os\memory\gb_alloc_align`
- `os\memory\gb_alloc_copy_align`
- `os\memory\gb_pool_init_align`
- `os\memory\tlsf_alloc_overhead`
- `os\memory\tlsf_pool_overhead`

### Allocation and resizing

Allocation specifies block size; resizing follows the supported content-preservation rules.

- `os\memory\SDL_calloc` — Allocate a zero-initialized array.
- `os\memory\SDL_malloc`
- `os\memory\SDL_realloc` — Change the size of allocated memory.
- `os\memory\apr_palloc` — Allocate a block of memory from a pool
- `os\memory\apr_palloc_debug` — Debug version of apr_palloc
- `os\memory\apr_pcalloc`
- `os\memory\apr_pcalloc_debug` — Debug version of apr_pcalloc
- `os\memory\apr_rmm_calloc` — Allocate memory from the block of relocatable memory and initialize it to zero.
- `os\memory\apr_rmm_malloc` — Allocate memory from the block of relocatable memory.
- `os\memory\apr_rmm_realloc` — Realloc memory from the block of relocatable memory.
- `os\memory\gb_alloc`
- `os\memory\gb_alloc_copy`
- `os\memory\gb_alloc_str`
- `os\memory\gb_alloc_str_len`
- `os\memory\gb_allocation_header`
- `os\memory\gb_allocation_header_fill`
- `os\memory\lmx_ea_calloc`

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `os\memory\SDL_free`
- `os\memory\apr_rmm_free` — Free allocation returned by apr_rmm_malloc or apr_rmm_calloc.
- `os\memory\gb_arena_free`
- `os\memory\gb_free`
- `os\memory\gb_free_all`
- `os\memory\gb_free_list_init`

### Pools and block allocation

A pool gives memory a shared lifetime or allocates blocks from a supplied region.

- `os\memory\apr_allocator_alloc` — Allocate a block of mem from the allocator
- `os\memory\apr_allocator_create` — Create a new allocator
- `os\memory\apr_allocator_destroy`
- `os\memory\apr_allocator_free` — Free a list of blocks of mem, giving them back to the allocator.
- `os\memory\apr_allocator_max_free_set` — Set the current threshold at which the allocator should start giving blocks back to the system.
- `os\memory\apr_allocator_mutex_get` — Get the mutex currently set for the allocator
- `os\memory\apr_allocator_mutex_set` — Set a mutex for the allocator to use
- `os\memory\apr_allocator_owner_get` — Get the current owner of the allocator
- `os\memory\apr_allocator_owner_set`
- `os\memory\apr_pool_abort_get` — Get the abort function associated with the specified pool.
- `os\memory\apr_pool_abort_set` — Set the function to be called when an allocation failure occurs. @remark If the program wants APR to exit on a memory allocation error, then this function can be called to set the callback to use (for performing cleanup and then exiting).
- `os\memory\apr_pool_allocator_get` — Find the pool's allocator
- `os\memory\apr_pool_child_cleanup_set` — Replace the child cleanup function of a previously registered cleanup.
- `os\memory\apr_pool_cleanup_for_exec` — Run all registered child cleanups, in preparation for an exec() call in a forked child -- close files, etc., but *don't* flush I/O buffers, *don't* wait for subprocesses, and *don't* free any memory.
- `os\memory\apr_pool_cleanup_kill`
- `os\memory\apr_pool_cleanup_null` — An empty cleanup function.
- `os\memory\apr_pool_cleanup_register` — Register a function to be called when a pool is cleared or destroyed
- `os\memory\apr_pool_cleanup_run`
- `os\memory\apr_pool_clear` — Clear all memory in the pool and run all the cleanups.
- `os\memory\apr_pool_clear_debug` — Debug version of apr_pool_clear.
- `os\memory\apr_pool_create`
- `os\memory\apr_pool_create_core`
- `os\memory\apr_pool_create_core_ex`
- `os\memory\apr_pool_create_core_ex_debug`
- `os\memory\apr_pool_create_ex` — Create a new pool.
- `os\memory\apr_pool_create_ex_debug` — Debug version of apr_pool_create_ex.
- `os\memory\apr_pool_create_unmanaged`
- `os\memory\apr_pool_create_unmanaged_ex` — Create a new unmanaged pool.
- `os\memory\apr_pool_create_unmanaged_ex_debug` — Debug version of apr_pool_create_unmanaged_ex.
- `os\memory\apr_pool_destroy`
- `os\memory\apr_pool_destroy_debug` — Debug version of apr_pool_destroy.
- `os\memory\apr_pool_find` — Find a pool from something allocated in it.
- `os\memory\apr_pool_initialize` — Initialize the internal structures required to use pools.
- `os\memory\apr_pool_is_ancestor` — Determine if pool a is an ancestor of pool b.
- `os\memory\apr_pool_join` — Guarantee that a subpool has the same lifetime as the parent.
- `os\memory\apr_pool_lock`
- `os\memory\apr_pool_num_bytes` — Report the number of bytes currently in the pool
- `os\memory\apr_pool_parent_get` — Get the parent pool of the specified pool.
- `os\memory\apr_pool_pre_cleanup_register` — Register a function to be called when a pool is cleared or destroyed.
- `os\memory\apr_pool_tag` — Tag a pool (give it a name)
- `os\memory\apr_pool_terminate` — Release the internal structures required to use pools.
- `os\memory\apr_pool_userdata_get`
- `os\memory\apr_pool_userdata_set` — Set the data associated with the current pool
- `os\memory\apr_pool_userdata_setn` — Set the data associated with the current pool
- `os\memory\gb_arena_allocator`
- `os\memory\gb_arena_allocator_proc`
- `os\memory\gb_arena_init_from_allocator`
- `os\memory\gb_free_list_allocator`
- `os\memory\gb_free_list_allocator_proc`
- `os\memory\gb_free_list_init_from_allocator`
- `os\memory\gb_heap_allocator`
- `os\memory\gb_heap_allocator_proc`
- `os\memory\gb_pool_allocator`
- `os\memory\gb_pool_allocator_proc`
- `os\memory\gb_pool_free`
- `os\memory\gb_pool_init`
- `os\memory\tlsf_add_pool`
- `os\memory\tlsf_check_pool`
- `os\memory\tlsf_create_with_pool`
- `os\memory\tlsf_free`
- `os\memory\tlsf_get_pool`
- `os\memory\tlsf_malloc`
- `os\memory\tlsf_realloc`
- `os\memory\tlsf_remove_pool`
- `os\memory\tlsf_walk_pool`

<a id="purpose-mapping"></a>
## Memory mapping and protection

Mapping associates a memory region with a resource; protection defines permitted accesses.

- `os\memory\apr_mmap_create` — Create a new mmap'ed file out of an existing APR file.
- `os\memory\apr_mmap_dup` — Duplicate the specified MMAP.
- `os\memory\apr_mmap_offset` — Move the pointer into the mmap'ed file to the specified offset.
- `os\memory\apr_shm_attach` — Attach to a shared memory segment that was created by another process.
- `os\memory\apr_shm_attach_ex` — Attach to a shared memory segment that was created by another process, with platform-specific processing.
- `os\memory\apr_shm_baseaddr_get` — Retrieve the base address of the shared memory segment.
- `os\memory\apr_shm_create` — Create and make accessible a shared memory segment with default properties.
- `os\memory\apr_shm_create_ex` — Create and make accessible a shared memory segment with platform- specific processing.
- `os\memory\apr_shm_destroy` — Destroy a shared memory segment and associated memory.
- `os\memory\apr_shm_detach` — Detach from a shared memory segment without destroying it.
- `os\memory\apr_shm_remove` — Remove named resource associated with a shared memory segment, preventing attachments to the resource, but not destroying it.
- `os\memory\apr_shm_size_get` — Retrieve the length of a shared memory segment in bytes.
- `os\memory\tlsf_block_size`
- `os\memory\tlsf_block_size_max`
- `os\memory\tlsf_block_size_min`

<a id="purpose-bytes"></a>
## Byte copying and comparison

Operations use specified regions with explicitly supplied lengths.

- `os\memory\SDL_SetMemoryFunctions` — Replace SDL's memory allocation functions with a custom set.
- `os\memory\SDL_memcmp` — Compare two buffers of memory.
- `os\memory\SDL_memcpy`
- `os\memory\SDL_memmove` — Copy memory ranges that might overlap.
- `os\memory\SDL_memset` — Initialize all bytes of buffer of memory to a specific value.
- `os\memory\SDL_memset4` — Initialize all 32-bit words of buffer of memory to a specific value.
- `os\memory\apr_rmm_offset_get` — Compute the offset of a relocatable allocation of memory
- `os\memory\gb_memcompare`
- `os\memory\gb_memcopy`
- `os\memory\gb_memmove`
- `os\memory\gb_memset`
- `os\memory\gb_memswap`
- `os\memory\lmx_ea_memcmp`
- `os\memory\lmx_ea_memcpy`
- `os\memory\lmx_ea_memmove`
- `os\memory\lmx_ea_memset`

<a id="purpose-status"></a>
## Memory sizes and diagnostics

Queries report sizes, alignment and the state of the selected memory mechanism.

### Memory operations

Operations use an explicitly supplied memory range and size.

- `os\memory\SDL_GetMemoryFunctions`
- `os\memory\SDL_GetOriginalMemoryFunctions` — Get the original set of SDL memory functions.
- `os\memory\apr_rmm_addr_get` — Retrieve the physical address of a relocatable allocation of memory
- `os\memory\apr_rmm_attach` — Attach to a relocatable memory block already managed by the apr_rmm API.
- `os\memory\apr_rmm_detach` — Detach from the managed block of memory.
- `os\memory\apr_rmm_init` — Initialize a relocatable memory block to be managed by the apr_rmm API.
- `os\memory\gb_arena_check`
- `os\memory\gb_arena_init_from_memory`
- `os\memory\gb_arena_init_sub`
- `os\memory\gb_memchr`
- `os\memory\gb_memrchr`
- `os\memory\gb_virtual_memory`
- `os\memory\lmx_ea_memchr`
- `os\memory\lmx_ea_memmem`
- `os\memory\lmx_ea_memrchr`

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `os\memory\apr_rmm_destroy` — Destroy a managed memory block.

### Alignment and sizes

Size and alignment boundaries determine valid block placement.

- `os\memory\apr_rmm_overhead_get` — Compute the required overallocation of memory needed to fit n allocs
- `os\memory\gb_arena_alignment_of`
- `os\memory\gb_arena_size_remaining`
- `os\memory\gb_resize`
- `os\memory\gb_resize_align`
- `os\memory\gb_virtual_memory_page_size`
- `os\memory\tlsf_align_size`
- `os\memory\tlsf_memalign`
- `os\memory\tlsf_size`

<a id="example-capi_3fc7eeb5bb58776d"></a>
#### Example: `os\memory\tlsf_align_size`

Query the pool alignment selected by the target word size.

**Checked values**

| Inputs | Result |
| --- | --- |
| No arguments | `8` |

```lmx
Examples:
    usage:
        return: size_t
        run:
            return: C99Direct_capi_3fc7eeb5bb58776d\invoke()
```

Conditions of this example:

- The retained implementation uses alignment 4 for its 32-bit profile and 8 for its 64-bit profile. This portable check accepts exactly those two values; an ABI-specific harness may additionally require the one selected by its target.

The example check expects: `8`.

[LMX example](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lmx#L40) · [LMX test](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lmx#L53)


### Pools and block allocation

A pool gives memory a shared lifetime or allocates blocks from a supplied region.

- `os\memory\tlsf_check`
- `os\memory\tlsf_create`
- `os\memory\tlsf_destroy`

[All operator groups](../operators.en.md)
