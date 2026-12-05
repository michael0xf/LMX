# Memory

Memory — the Apache APR, Apache APR-util, Embedded Artistry libc, gb, SDL 3 and TLSF libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Purpose and use |
| --- | --- |
| `mm` | The APR file mapping to unmap with apr_mmap_delete. |
| `m` | The APR shared-memory segment: apr_shm_delete removes its named resource to prevent new attachments; it is not a general memory-block free. |

SDL_GetNumAllocations takes no arguments and returns the number of outstanding SDL allocations.

- [`os\memory\SDL_GetNumAllocations`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41695) — Get the number of outstanding (unfreed) allocations.
- [`os\memory\apr_mmap_delete`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7847) — Remove a mmap'ed.
- [`os\memory\apr_shm_delete`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10286) — Delete named resource associated with a shared memory segment, preventing attachments to the resource.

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

- [`os\memory\SDL_aligned_alloc`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57246) — Allocate memory aligned to a specific alignment.
- [`os\memory\SDL_aligned_free`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57259) — Free memory allocated by SDL_aligned_alloc().
- [`os\memory\apr_allocator_align`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5031) — Get the true size that would be allocated for the given size (including the header and alignment).
- [`os\memory\gb_alloc_align`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2745)
- [`os\memory\gb_alloc_copy_align`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2773)
- [`os\memory\gb_pool_init_align`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4977)
- [`os\memory\tlsf_alloc_overhead`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L142)
- [`os\memory\tlsf_pool_overhead`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L160)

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

- [`os\memory\SDL_calloc`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57342) — Allocate a zero-initialized array.
- [`os\memory\SDL_malloc`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57833)
- [`os\memory\SDL_realloc`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L58046) — Change the size of allocated memory.
- [`os\memory\apr_palloc`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8317) — Allocate a block of memory from a pool
- [`os\memory\apr_palloc_debug`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8330) — Debug version of apr_palloc
- [`os\memory\apr_pcalloc`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8374)
- [`os\memory\apr_pcalloc_debug`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8387) — Debug version of apr_pcalloc
- [`os\memory\apr_rmm_calloc`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6109) — Allocate memory from the block of relocatable memory and initialize it to zero.
- [`os\memory\apr_rmm_malloc`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6175) — Allocate memory from the block of relocatable memory.
- [`os\memory\apr_rmm_realloc`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6213) — Realloc memory from the block of relocatable memory.
- [`os\memory\gb_alloc`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2732)
- [`os\memory\gb_alloc_copy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2759)
- [`os\memory\gb_alloc_str`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2788)
- [`os\memory\gb_alloc_str_len`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2801)
- [`os\memory\gb_allocation_header`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2815)
- [`os\memory\gb_allocation_header_fill`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2827)
- [`os\memory\lmx_ea_calloc`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L723)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

| Arguments | Purpose and use |
| --- | --- |
| `mem` | An SDL allocation to release through SDL_free. |
| `rmm`, `entity` | Rmm owns the allocation; entity is the apr_rmm_off_t offset returned by an RMM allocation, not an address. |
| `a`, `ptr` | Gb_free passes ptr to the allocator a that created it. Gb_free_all requests release of all its allocations; support depends on that allocator. |
| `arena` | Gb_arena_free releases arena storage through its backing allocator when present; externally supplied arena memory does not acquire that owner automatically. |
| `fl`, `start`, `size` | Gb_free_list_init initializes free list fl over size bytes of external memory at start. |

- [`os\memory\SDL_free`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57383)
- [`os\memory\apr_rmm_free`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6146) — Free allocation returned by apr_rmm_malloc or apr_rmm_calloc.
- [`os\memory\gb_arena_free`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2896)
- [`os\memory\gb_free`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4104)
- [`os\memory\gb_free_all`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4117)
- [`os\memory\gb_free_list_init`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4159)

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

- [`os\memory\apr_allocator_alloc`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5044) — Allocate a block of mem from the allocator
- [`os\memory\apr_allocator_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5057) — Create a new allocator
- [`os\memory\apr_allocator_destroy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5069)
- [`os\memory\apr_allocator_free`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5081) — Free a list of blocks of mem, giving them back to the allocator.
- [`os\memory\apr_allocator_max_free_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5094) — Set the current threshold at which the allocator should start giving blocks back to the system.
- [`os\memory\apr_allocator_mutex_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5107) — Get the mutex currently set for the allocator
- [`os\memory\apr_allocator_mutex_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5119) — Set a mutex for the allocator to use
- [`os\memory\apr_allocator_owner_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5132) — Get the current owner of the allocator
- [`os\memory\apr_allocator_owner_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5144)
- [`os\memory\apr_pool_abort_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8948) — Get the abort function associated with the specified pool.
- [`os\memory\apr_pool_abort_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8960) — Set the function to be called when an allocation failure occurs. @remark If the program wants APR to exit on a memory allocation error, then this function can be called to set the callback to use (for performing cleanup and then exiting).
- [`os\memory\apr_pool_allocator_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8973) — Find the pool's allocator
- [`os\memory\apr_pool_child_cleanup_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L8985) — Replace the child cleanup function of a previously registered cleanup.
- [`os\memory\apr_pool_cleanup_for_exec`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9000) — Run all registered child cleanups, in preparation for an exec() call in a forked child -- close files, etc., but *don't* flush I/O buffers, *don't* wait for subprocesses, and *don't* free any memory.
- [`os\memory\apr_pool_cleanup_kill`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9011)
- [`os\memory\apr_pool_cleanup_null`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9025) — An empty cleanup function.
- [`os\memory\apr_pool_cleanup_register`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9037) — Register a function to be called when a pool is cleared or destroyed
- [`os\memory\apr_pool_cleanup_run`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9052)
- [`os\memory\apr_pool_clear`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9066) — Clear all memory in the pool and run all the cleanups.
- [`os\memory\apr_pool_clear_debug`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9078) — Debug version of apr_pool_clear.
- [`os\memory\apr_pool_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9091)
- [`os\memory\apr_pool_create_core`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9104)
- [`os\memory\apr_pool_create_core_ex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9116)
- [`os\memory\apr_pool_create_core_ex_debug`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9130)
- [`os\memory\apr_pool_create_ex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9145) — Create a new pool.
- [`os\memory\apr_pool_create_ex_debug`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9160) — Debug version of apr_pool_create_ex.
- [`os\memory\apr_pool_create_unmanaged`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9176)
- [`os\memory\apr_pool_create_unmanaged_ex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9188) — Create a new unmanaged pool.
- [`os\memory\apr_pool_create_unmanaged_ex_debug`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9202) — Debug version of apr_pool_create_unmanaged_ex.
- [`os\memory\apr_pool_destroy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9217)
- [`os\memory\apr_pool_destroy_debug`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9229) — Debug version of apr_pool_destroy.
- [`os\memory\apr_pool_find`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9242) — Find a pool from something allocated in it.
- [`os\memory\apr_pool_initialize`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9254) — Initialize the internal structures required to use pools.
- [`os\memory\apr_pool_is_ancestor`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9265) — Determine if pool a is an ancestor of pool b.
- [`os\memory\apr_pool_join`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9278) — Guarantee that a subpool has the same lifetime as the parent.
- [`os\memory\apr_pool_lock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9291)
- [`os\memory\apr_pool_num_bytes`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9318) — Report the number of bytes currently in the pool
- [`os\memory\apr_pool_parent_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9331) — Get the parent pool of the specified pool.
- [`os\memory\apr_pool_pre_cleanup_register`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9343) — Register a function to be called when a pool is cleared or destroyed.
- [`os\memory\apr_pool_tag`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9357) — Tag a pool (give it a name)
- [`os\memory\apr_pool_terminate`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9370) — Release the internal structures required to use pools.
- [`os\memory\apr_pool_userdata_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9381)
- [`os\memory\apr_pool_userdata_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9395) — Set the data associated with the current pool
- [`os\memory\apr_pool_userdata_setn`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9410) — Set the data associated with the current pool
- [`os\memory\gb_arena_allocator`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2854)
- [`os\memory\gb_arena_allocator_proc`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2866)
- [`os\memory\gb_arena_init_from_allocator`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2908)
- [`os\memory\gb_free_list_allocator`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4129)
- [`os\memory\gb_free_list_allocator_proc`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4141)
- [`os\memory\gb_free_list_init_from_allocator`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4173)
- [`os\memory\gb_heap_allocator`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4187)
- [`os\memory\gb_heap_allocator_proc`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4198)
- [`os\memory\gb_pool_allocator`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4920)
- [`os\memory\gb_pool_allocator_proc`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4932)
- [`os\memory\gb_pool_free`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4950)
- [`os\memory\gb_pool_init`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4962)
- [`os\memory\tlsf_add_pool`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L174)
- [`os\memory\tlsf_check_pool`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L212)
- [`os\memory\tlsf_create_with_pool`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L236)
- [`os\memory\tlsf_free`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L261)
- [`os\memory\tlsf_get_pool`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L274)
- [`os\memory\tlsf_malloc`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L286)
- [`os\memory\tlsf_realloc`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L313)
- [`os\memory\tlsf_remove_pool`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L327)
- [`os\memory\tlsf_walk_pool`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L340)

<a id="purpose-mapping"></a>
## Memory mapping and protection

Mapping associates a memory region with a resource; protection defines permitted accesses.

| Arguments | Purpose and use |
| --- | --- |
| `newmmap`, `file`, `offset`, `size`, `flag`, `cntxt`, `new_mmap`, `old_mmap`, `p`, `addr`, `mm` | Mmap_create writes a mapping through newmmap: file is open, offset/size are byte offset/length, flag sets access, and cntxt owns its record. Dup creates new_mmap from old_mmap in pool p. Mmap_offset writes the address offset bytes from mm’s start through addr. |
| `m`, `filename`, `pool`, `flags`, `reqsize` | Create/attach writes the segment record through m; other methods take an existing m. Reqsize is the new segment’s bytes, filename names it (NULL in create requests anonymous memory), pool owns the record, and flags is an APR_SHM_* mask. Detach detaches an attachment, destroy destroys a created segment, and remove removes a named resource. |
| `ptr` | A TLSF-allocated block: block_size returns its internal byte size, which may exceed the original request. |

Tlsf_block_size_min/max takes no arguments and returns internal block-size limits.

- [`os\memory\apr_mmap_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7830) — Create a new mmap'ed file out of an existing APR file.
- [`os\memory\apr_mmap_dup`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7859) — Duplicate the specified MMAP.
- [`os\memory\apr_mmap_offset`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7873) — Move the pointer into the mmap'ed file to the specified offset.
- [`os\memory\apr_shm_attach`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10214) — Attach to a shared memory segment that was created by another process.
- [`os\memory\apr_shm_attach_ex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10228) — Attach to a shared memory segment that was created by another process, with platform-specific processing.
- [`os\memory\apr_shm_baseaddr_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10243) — Retrieve the base address of the shared memory segment.
- [`os\memory\apr_shm_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10255) — Create and make accessible a shared memory segment with default properties.
- [`os\memory\apr_shm_create_ex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10270) — Create and make accessible a shared memory segment with platform- specific processing.
- [`os\memory\apr_shm_destroy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10298) — Destroy a shared memory segment and associated memory.
- [`os\memory\apr_shm_detach`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10310) — Detach from a shared memory segment without destroying it.
- [`os\memory\apr_shm_remove`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10322) — Remove named resource associated with a shared memory segment, preventing attachments to the resource, but not destroying it.
- [`os\memory\apr_shm_size_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10335) — Retrieve the length of a shared memory segment in bytes.
- [`os\memory\tlsf_block_size`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L188)
- [`os\memory\tlsf_block_size_max`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L148)
- [`os\memory\tlsf_block_size_min`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L154)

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

- [`os\memory\SDL_SetMemoryFunctions`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54793) — Replace SDL's memory allocation functions with a custom set.
- [`os\memory\SDL_memcmp`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57845) — Compare two buffers of memory.
- [`os\memory\SDL_memcpy`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57859)
- [`os\memory\SDL_memmove`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57873) — Copy memory ranges that might overlap.
- [`os\memory\SDL_memset`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57887) — Initialize all bytes of buffer of memory to a specific value.
- [`os\memory\SDL_memset4`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57901) — Initialize all 32-bit words of buffer of memory to a specific value.
- [`os\memory\apr_rmm_offset_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6188) — Compute the offset of a relocatable allocation of memory
- [`os\memory\gb_memcompare`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4332)
- [`os\memory\gb_memcopy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4346)
- [`os\memory\gb_memmove`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4360)
- [`os\memory\gb_memset`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4388)
- [`os\memory\gb_memswap`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4402)
- [`os\memory\lmx_ea_memcmp`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1037)
- [`os\memory\lmx_ea_memcpy`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1051)
- [`os\memory\lmx_ea_memmove`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1080)
- [`os\memory\lmx_ea_memset`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1108)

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

- [`os\memory\SDL_GetMemoryFunctions`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48683)
- [`os\memory\SDL_GetOriginalMemoryFunctions`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48868) — Get the original set of SDL memory functions.
- [`os\memory\apr_rmm_addr_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6081) — Retrieve the physical address of a relocatable allocation of memory
- [`os\memory\apr_rmm_attach`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6094) — Attach to a relocatable memory block already managed by the apr_rmm API.
- [`os\memory\apr_rmm_detach`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6134) — Detach from the managed block of memory.
- [`os\memory\apr_rmm_init`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6159) — Initialize a relocatable memory block to be managed by the apr_rmm API.
- [`os\memory\gb_arena_check`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2884)
- [`os\memory\gb_arena_init_from_memory`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2922)
- [`os\memory\gb_arena_init_sub`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2936)
- [`os\memory\gb_memchr`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4318)
- [`os\memory\gb_memrchr`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4374)
- [`os\memory\gb_virtual_memory`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6381)
- [`os\memory\lmx_ea_memchr`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1023)
- [`os\memory\lmx_ea_memmem`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1065)
- [`os\memory\lmx_ea_memrchr`](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3#L1094)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

| Arguments | Purpose and use |
| --- | --- |
| `rmm` | The APR RMM manager whose relocatable-region management structures are destroyed; the external buffer remains its owner’s responsibility. |

- [`os\memory\apr_rmm_destroy`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6122) — Destroy a managed memory block.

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

- [`os\memory\apr_rmm_overhead_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6201) — Compute the required overallocation of memory needed to fit n allocs
- [`os\memory\gb_arena_alignment_of`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2841)
- [`os\memory\gb_arena_size_remaining`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2950)
- [`os\memory\gb_resize`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5214)
- [`os\memory\gb_resize_align`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5229)
- [`os\memory\gb_virtual_memory_page_size`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6394)
- [`os\memory\tlsf_align_size`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L136)
- [`os\memory\tlsf_memalign`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L299)
- [`os\memory\tlsf_size`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L166)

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

| Arguments | Purpose and use |
| --- | --- |
| `mem` | External memory for the TLSF control structure: at least tlsf_size() bytes aligned to tlsf_align_size(). Tlsf_create initializes it in place; add allocation pools separately. |
| `tlsf` | An initialized TLSF manager. Check returns 0 when consistent. The bundled destroy implementation does not free external memory; its owner must finish using the pools and release that storage. |

- [`os\memory\tlsf_check`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L200)
- [`os\memory\tlsf_create`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L224)
- [`os\memory\tlsf_destroy`](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3#L249)

[All operator groups](../operators.en.md)
