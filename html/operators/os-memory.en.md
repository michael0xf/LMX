# Memory

Memory — the Apache APR, Apache APR-util, Embedded Artistry libc, gb, SDL 3 and TLSF libraries.

[All operator groups](../operators.en.md)

Group: `os\memory`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx) |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_gb.lmx) |
| TLSF | [Help](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3) | [Catalog](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx) |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

## Contents

- [Memory allocation and release](#purpose-allocation)
- [Memory mapping and protection](#purpose-mapping)
- [Byte copying and comparison](#purpose-bytes)
- [Memory sizes and diagnostics](#purpose-status)

<a id="purpose-allocation"></a>
## Memory allocation and release

- [`os\memory\SDL_GetNumAllocations`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5232) — Get the number of outstanding (unfreed) allocations.
- [`os\memory\SDL_aligned_alloc`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6191) — Allocate memory aligned to a specific alignment.
- [`os\memory\SDL_aligned_free`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6192) — Free memory allocated by SDL_aligned_alloc().
- [`os\memory\SDL_calloc`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6209) — Allocate a zero-initialized array.
- [`os\memory\SDL_free`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6232)
- [`os\memory\SDL_malloc`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6299)
- [`os\memory\SDL_realloc`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6321) — Change the size of allocated memory.
- [`os\memory\apr_allocator_align`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L244) — Get the true size that would be allocated for the given size (including the header and alignment).
- [`os\memory\apr_allocator_alloc`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L245) — Allocate a block of mem from the allocator
- [`os\memory\apr_allocator_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L246) — Create a new allocator
- [`os\memory\apr_allocator_destroy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L247)
- [`os\memory\apr_allocator_free`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L248) — Free a list of blocks of mem, giving them back to the allocator.
- [`os\memory\apr_allocator_max_free_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L249) — Set the current threshold at which the allocator should start giving blocks back to the system.
- [`os\memory\apr_allocator_mutex_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L250) — Get the mutex currently set for the allocator
- [`os\memory\apr_allocator_mutex_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L251) — Set a mutex for the allocator to use
- [`os\memory\apr_allocator_owner_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L252) — Get the current owner of the allocator
- [`os\memory\apr_allocator_owner_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L253)
- [`os\memory\apr_mmap_delete`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L484) — Remove a mmap'ed.
- [`os\memory\apr_palloc`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L520) — Allocate a block of memory from a pool
- [`os\memory\apr_palloc_debug`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L522) — Debug version of apr_palloc
- [`os\memory\apr_pcalloc`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L525)
- [`os\memory\apr_pcalloc_debug`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L527) — Debug version of apr_pcalloc
- [`os\memory\apr_pool_abort_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L568) — Get the abort function associated with the specified pool.
- [`os\memory\apr_pool_abort_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L569) — Set the function to be called when an allocation failure occurs. @remark If the program wants APR to exit on a memory allocation error, then this function can be called to set the callback to use (for performing cleanup and then exiting).
- [`os\memory\apr_pool_allocator_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L570) — Find the pool's allocator
- [`os\memory\apr_pool_child_cleanup_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L571) — Replace the child cleanup function of a previously registered cleanup.
- [`os\memory\apr_pool_cleanup_for_exec`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L572) — Run all registered child cleanups, in preparation for an exec() call in a forked child -- close files, etc., but *don't* flush I/O buffers, *don't* wait for subprocesses, and *don't* free any memory.
- [`os\memory\apr_pool_cleanup_kill`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L573)
- [`os\memory\apr_pool_cleanup_null`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L574) — An empty cleanup function.
- [`os\memory\apr_pool_cleanup_register`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L575) — Register a function to be called when a pool is cleared or destroyed
- [`os\memory\apr_pool_cleanup_run`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L576)
- [`os\memory\apr_pool_clear`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L577) — Clear all memory in the pool and run all the cleanups.
- [`os\memory\apr_pool_clear_debug`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L579) — Debug version of apr_pool_clear.
- [`os\memory\apr_pool_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L580)
- [`os\memory\apr_pool_create_core`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L582)
- [`os\memory\apr_pool_create_core_ex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L584)
- [`os\memory\apr_pool_create_core_ex_debug`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L586)
- [`os\memory\apr_pool_create_ex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L587) — Create a new pool.
- [`os\memory\apr_pool_create_ex_debug`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L589) — Debug version of apr_pool_create_ex.
- [`os\memory\apr_pool_create_unmanaged`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L590)
- [`os\memory\apr_pool_create_unmanaged_ex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L592) — Create a new unmanaged pool.
- [`os\memory\apr_pool_create_unmanaged_ex_debug`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L594) — Debug version of apr_pool_create_unmanaged_ex.
- [`os\memory\apr_pool_destroy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L595)
- [`os\memory\apr_pool_destroy_debug`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L597) — Debug version of apr_pool_destroy.
- [`os\memory\apr_pool_find`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L598) — Find a pool from something allocated in it.
- [`os\memory\apr_pool_initialize`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L599) — Initialize the internal structures required to use pools.
- [`os\memory\apr_pool_is_ancestor`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L600) — Determine if pool a is an ancestor of pool b.
- [`os\memory\apr_pool_join`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L601) — Guarantee that a subpool has the same lifetime as the parent.
- [`os\memory\apr_pool_lock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L603)
- [`os\memory\apr_pool_num_bytes`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L606) — Report the number of bytes currently in the pool
- [`os\memory\apr_pool_parent_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L607) — Get the parent pool of the specified pool.
- [`os\memory\apr_pool_pre_cleanup_register`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L608) — Register a function to be called when a pool is cleared or destroyed.
- [`os\memory\apr_pool_tag`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L609) — Tag a pool (give it a name)
- [`os\memory\apr_pool_terminate`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L610) — Release the internal structures required to use pools.
- [`os\memory\apr_pool_userdata_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L611)
- [`os\memory\apr_pool_userdata_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L612) — Set the data associated with the current pool
- [`os\memory\apr_pool_userdata_setn`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L613) — Set the data associated with the current pool
- [`os\memory\apr_rmm_calloc`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L392) — Allocate memory from the block of relocatable memory and initialize it to zero.
- [`os\memory\apr_rmm_free`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L395) — Free allocation returned by apr_rmm_malloc or apr_rmm_calloc.
- [`os\memory\apr_rmm_malloc`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L397) — Allocate memory from the block of relocatable memory.
- [`os\memory\apr_rmm_realloc`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L400) — Realloc memory from the block of relocatable memory.
- [`os\memory\apr_shm_delete`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L680) — Delete named resource associated with a shared memory segment, preventing attachments to the resource.
- [`os\memory\gb_alloc`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L358)
- [`os\memory\gb_alloc_align`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L359)
- [`os\memory\gb_alloc_copy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L361)
- [`os\memory\gb_alloc_copy_align`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L362)
- [`os\memory\gb_alloc_str`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L364)
- [`os\memory\gb_alloc_str_len`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L365)
- [`os\memory\gb_allocation_header`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L366)
- [`os\memory\gb_allocation_header_fill`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L367)
- [`os\memory\gb_arena_allocator`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L369)
- [`os\memory\gb_arena_allocator_proc`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L370)
- [`os\memory\gb_arena_free`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L372)
- [`os\memory\gb_arena_init_from_allocator`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L373)
- [`os\memory\gb_free`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L494)
- [`os\memory\gb_free_all`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L495)
- [`os\memory\gb_free_list_allocator`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L496)
- [`os\memory\gb_free_list_allocator_proc`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L497)
- [`os\memory\gb_free_list_init`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L498)
- [`os\memory\gb_free_list_init_from_allocator`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L499)
- [`os\memory\gb_heap_allocator`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L501)
- [`os\memory\gb_heap_allocator_proc`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L502)
- [`os\memory\gb_pool_allocator`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L573)
- [`os\memory\gb_pool_allocator_proc`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L574)
- [`os\memory\gb_pool_free`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L575)
- [`os\memory\gb_pool_init`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L576)
- [`os\memory\gb_pool_init_align`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L577)
- [`os\memory\lmx_ea_calloc`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L46)
- [`os\memory\tlsf_add_pool`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L41)
- [`os\memory\tlsf_alloc_overhead`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L43)
- [`os\memory\tlsf_check_pool`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L48)
- [`os\memory\tlsf_create_with_pool`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L50)
- [`os\memory\tlsf_free`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L52)
- [`os\memory\tlsf_get_pool`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L53)
- [`os\memory\tlsf_malloc`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L54)
- [`os\memory\tlsf_pool_overhead`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L56)
- [`os\memory\tlsf_realloc`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L57)
- [`os\memory\tlsf_remove_pool`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L58)
- [`os\memory\tlsf_walk_pool`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L60)

<a id="purpose-mapping"></a>
## Memory mapping and protection

- [`os\memory\apr_mmap_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L483) — Create a new mmap'ed file out of an existing APR file.
- [`os\memory\apr_mmap_dup`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L485) — Duplicate the specified MMAP.
- [`os\memory\apr_mmap_offset`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L486) — Move the pointer into the mmap'ed file to the specified offset.
- [`os\memory\apr_shm_attach`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L675) — Attach to a shared memory segment that was created by another process.
- [`os\memory\apr_shm_attach_ex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L676) — Attach to a shared memory segment that was created by another process, with platform-specific processing.
- [`os\memory\apr_shm_baseaddr_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L677) — Retrieve the base address of the shared memory segment.
- [`os\memory\apr_shm_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L678) — Create and make accessible a shared memory segment with default properties.
- [`os\memory\apr_shm_create_ex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L679) — Create and make accessible a shared memory segment with platform- specific processing.
- [`os\memory\apr_shm_destroy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L681) — Destroy a shared memory segment and associated memory.
- [`os\memory\apr_shm_detach`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L682) — Detach from a shared memory segment without destroying it.
- [`os\memory\apr_shm_remove`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L683) — Remove named resource associated with a shared memory segment, preventing attachments to the resource, but not destroying it.
- [`os\memory\apr_shm_size_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L684) — Retrieve the length of a shared memory segment in bytes.
- [`os\memory\tlsf_block_size`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L44)
- [`os\memory\tlsf_block_size_max`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L45)
- [`os\memory\tlsf_block_size_min`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L46)

<a id="purpose-bytes"></a>
## Byte copying and comparison

- [`os\memory\SDL_SetMemoryFunctions`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5945) — Replace SDL's memory allocation functions with a custom set.
- [`os\memory\SDL_memcmp`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6302) — Compare two buffers of memory.
- [`os\memory\SDL_memcpy`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6303)
- [`os\memory\SDL_memmove`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6304) — Copy memory ranges that might overlap.
- [`os\memory\SDL_memset`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6305) — Initialize all bytes of buffer of memory to a specific value.
- [`os\memory\SDL_memset4`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6306) — Initialize all 32-bit words of buffer of memory to a specific value.
- [`os\memory\apr_rmm_offset_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L398) — Compute the offset of a relocatable allocation of memory
- [`os\memory\gb_memcompare`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L522)
- [`os\memory\gb_memcopy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L523)
- [`os\memory\gb_memmove`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L525)
- [`os\memory\gb_memset`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L528)
- [`os\memory\gb_memswap`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L529)
- [`os\memory\lmx_ea_memcmp`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L87)
- [`os\memory\lmx_ea_memcpy`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L88)
- [`os\memory\lmx_ea_memmove`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L90)
- [`os\memory\lmx_ea_memset`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L92)

<a id="purpose-status"></a>
## Memory sizes and diagnostics

- [`os\memory\SDL_GetMemoryFunctions`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5225)
- [`os\memory\SDL_GetOriginalMemoryFunctions`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5247) — Get the original set of SDL memory functions.
- [`os\memory\apr_rmm_addr_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L390) — Retrieve the physical address of a relocatable allocation of memory
- [`os\memory\apr_rmm_attach`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L391) — Attach to a relocatable memory block already managed by the apr_rmm API.
- [`os\memory\apr_rmm_destroy`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L393) — Destroy a managed memory block.
- [`os\memory\apr_rmm_detach`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L394) — Detach from the managed block of memory.
- [`os\memory\apr_rmm_init`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L396) — Initialize a relocatable memory block to be managed by the apr_rmm API.
- [`os\memory\apr_rmm_overhead_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L399) — Compute the required overallocation of memory needed to fit n allocs
- [`os\memory\gb_arena_alignment_of`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L368)
- [`os\memory\gb_arena_check`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L371)
- [`os\memory\gb_arena_init_from_memory`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L374)
- [`os\memory\gb_arena_init_sub`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L375)
- [`os\memory\gb_arena_size_remaining`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L376)
- [`os\memory\gb_memchr`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L521)
- [`os\memory\gb_memrchr`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L527)
- [`os\memory\gb_resize`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L596)
- [`os\memory\gb_resize_align`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L597)
- [`os\memory\gb_virtual_memory`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L694)
- [`os\memory\gb_virtual_memory_page_size`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L695)
- [`os\memory\lmx_ea_memchr`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L86)
- [`os\memory\lmx_ea_memmem`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L89)
- [`os\memory\lmx_ea_memrchr`](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx#L91)
- [`os\memory\tlsf_align_size`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L42)
- [`os\memory\tlsf_check`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L47)
- [`os\memory\tlsf_create`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L49)
- [`os\memory\tlsf_destroy`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L51)
- [`os\memory\tlsf_memalign`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L55)
- [`os\memory\tlsf_size`](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx#L59)

<a id="example-capi_3fc7eeb5bb58776d"></a>
### Example: `os\memory\tlsf_align_size`

Query the pool alignment selected by the target word size.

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

[Example and result check](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lmx)

[All operator groups](../operators.en.md)
