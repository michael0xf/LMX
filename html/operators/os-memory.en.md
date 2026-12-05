# Memory

Memory — the Apache APR, Apache APR-util, Embedded Artistry libc, gb, SDL 3 and TLSF libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `os\memory`.

Specify the size and alignment before allocating memory. Use the returned block within its allocated bounds and release it with the mechanism that created it. Pools and mappings add their own lifetime rules.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Embedded Artistry libc | [Help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L4968) | Strings, memory and portable standard-library operations. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L5129) | Memory, strings, containers, files and system services. |
| TLSF | [Help](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L6207) | Fast memory allocation and release within supplied pools. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L3614) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L4755) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L5921) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`os\memory\GetNumAllocations`](../../docs/core_catalog/bindings/os.lm2#L6075) — Get the number of outstanding (unfreed) allocations.
- [`os\memory\mmap_delete`](../../docs/core_catalog/bindings/os.lm2#L4090) — Remove a mmap'ed.
- [`os\memory\shm_delete`](../../docs/core_catalog/bindings/os.lm2#L4043) — Delete named resource associated with a shared memory segment, preventing attachments to the resource.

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

- [`os\memory\aligned_alloc`](../../docs/core_catalog/bindings/os.lm2#L6045) — Allocate memory aligned to a specific alignment.
- [`os\memory\aligned_free`](../../docs/core_catalog/bindings/os.lm2#L6028) — Free memory allocated by SDL_aligned_alloc().
- [`os\memory\allocator_align`](../../docs/core_catalog/bindings/os.lm2#L3693) — Get the true size that would be allocated for the given size (including the header and alignment).
- [`os\memory\alloc_align`](../../docs/core_catalog/bindings/os.lm2#L5149)
- [`os\memory\alloc_copy_align`](../../docs/core_catalog/bindings/os.lm2#L5214)
- [`os\memory\pool_init_align`](../../docs/core_catalog/bindings/os.lm2#L5296)
- [`os\memory\tlsf_alloc_overhead`](../../docs/core_catalog/bindings/os.lm2#L6363)
- [`os\memory\tlsf_pool_overhead`](../../docs/core_catalog/bindings/os.lm2#L6369)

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

- [`os\memory\calloc`](../../docs/core_catalog/bindings/os.lm2#L6056) — Allocate a zero-initialized array.
- [`os\memory\malloc`](../../docs/core_catalog/bindings/os.lm2#L6066)
- [`os\memory\realloc`](../../docs/core_catalog/bindings/os.lm2#L5985) — Change the size of allocated memory.
- [`os\memory\palloc`](../../docs/core_catalog/bindings/os.lm2#L3714) — Allocate a block of memory from a pool
- [`os\memory\palloc_debug`](../../docs/core_catalog/bindings/os.lm2#L3761) — Debug version of apr_palloc
- [`os\memory\pcalloc`](../../docs/core_catalog/bindings/os.lm2#L3719)
- [`os\memory\pcalloc_debug`](../../docs/core_catalog/bindings/os.lm2#L3766) — Debug version of apr_pcalloc
- [`os\memory\rmm_calloc`](../../docs/core_catalog/bindings/os.lm2#L4789) — Allocate memory from the block of relocatable memory and initialize it to zero.
- [`os\memory\rmm_malloc`](../../docs/core_catalog/bindings/os.lm2#L4794) — Allocate memory from the block of relocatable memory.
- [`os\memory\rmm_realloc`](../../docs/core_catalog/bindings/os.lm2#L4807) — Realloc memory from the block of relocatable memory.
- [`os\memory\alloc`](../../docs/core_catalog/bindings/os.lm2#L5136)
- [`os\memory\alloc_copy`](../../docs/core_catalog/bindings/os.lm2#L5227)
- [`os\memory\alloc_str`](../../docs/core_catalog/bindings/os.lm2#L5172)
- [`os\memory\alloc_str_len`](../../docs/core_catalog/bindings/os.lm2#L5239)
- [`os\memory\allocation_header`](../../docs/core_catalog/bindings/os.lm2#L5527)
- [`os\memory\allocation_header_fill`](../../docs/core_catalog/bindings/os.lm2#L5441)
- [`os\memory\lmx_ea_calloc`](../../docs/core_catalog/bindings/os.lm2#L5049)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

| Arguments | Purpose and use |
| --- | --- |
| `mem` | An SDL allocation to release through SDL_free. |
| `rmm`, `entity` | Rmm owns the allocation; entity is the apr_rmm_off_t offset returned by an RMM allocation, not an address. |
| `a`, `ptr` | Gb_free passes ptr to the allocator a that created it. Gb_free_all requests release of all its allocations; support depends on that allocator. |
| `arena` | Gb_arena_free releases arena storage through its backing allocator when present; externally supplied arena memory does not acquire that owner automatically. |
| `fl`, `start`, `size` | Gb_free_list_init initializes free list fl over size bytes of external memory at start. |

- [`os\memory\sdl\free`](../../docs/core_catalog/bindings/os.lm2#L6033)
- [`os\memory\rmm_free`](../../docs/core_catalog/bindings/os.lm2#L4778) — Free allocation returned by apr_rmm_malloc or apr_rmm_calloc.
- [`os\memory\arena_free`](../../docs/core_catalog/bindings/os.lm2#L5517)
- [`os\memory\free`](../../docs/core_catalog/bindings/os.lm2#L5161)
- [`os\memory\free_all`](../../docs/core_catalog/bindings/os.lm2#L5486)
- [`os\memory\free_list_init`](../../docs/core_catalog/bindings/os.lm2#L5429)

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

- [`os\memory\allocator_alloc`](../../docs/core_catalog/bindings/os.lm2#L3698) — Allocate a block of mem from the allocator
- [`os\memory\allocator_create`](../../docs/core_catalog/bindings/os.lm2#L3947) — Create a new allocator
- [`os\memory\allocator_destroy`](../../docs/core_catalog/bindings/os.lm2#L3952)
- [`os\memory\allocator_free`](../../docs/core_catalog/bindings/os.lm2#L3973) — Free a list of blocks of mem, giving them back to the allocator.
- [`os\memory\allocator_max_free_set`](../../docs/core_catalog/bindings/os.lm2#L3703) — Set the current threshold at which the allocator should start giving blocks back to the system.
- [`os\memory\allocator_mutex_get`](../../docs/core_catalog/bindings/os.lm2#L3957) — Get the mutex currently set for the allocator
- [`os\memory\allocator_mutex_set`](../../docs/core_catalog/bindings/os.lm2#L3984) — Set a mutex for the allocator to use
- [`os\memory\allocator_owner_get`](../../docs/core_catalog/bindings/os.lm2#L3962) — Get the current owner of the allocator
- [`os\memory\allocator_owner_set`](../../docs/core_catalog/bindings/os.lm2#L3995)
- [`os\memory\pool_abort_get`](../../docs/core_catalog/bindings/os.lm2#L4180) — Get the abort function associated with the specified pool.
- [`os\memory\pool_abort_set`](../../docs/core_catalog/bindings/os.lm2#L3621) — Set the function to be called when an allocation failure occurs. @remark If the program wants APR to exit on a memory allocation error, then this function can be called to set the callback to use (for performing cleanup and then exiting).
- [`os\memory\pool_allocator_get`](../../docs/core_catalog/bindings/os.lm2#L4185) — Find the pool's allocator
- [`os\memory\pool_child_cleanup_set`](../../docs/core_catalog/bindings/os.lm2#L3868) — Replace the child cleanup function of a previously registered cleanup.
- [`os\memory\pool_cleanup_for_exec`](../../docs/core_catalog/bindings/os.lm2#L3915) — Run all registered child cleanups, in preparation for an exec() call in a forked child -- close files, etc., but *don't* flush I/O buffers, *don't* wait for subprocesses, and *don't* free any memory.
- [`os\memory\pool_cleanup_kill`](../../docs/core_catalog/bindings/os.lm2#L3779)
- [`os\memory\pool_cleanup_null`](../../docs/core_catalog/bindings/os.lm2#L4005) — An empty cleanup function.
- [`os\memory\pool_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L3873) — Register a function to be called when a pool is cleared or destroyed
- [`os\memory\pool_cleanup_run`](../../docs/core_catalog/bindings/os.lm2#L3784)
- [`os\memory\pool_clear`](../../docs/core_catalog/bindings/os.lm2#L4138) — Clear all memory in the pool and run all the cleanups.
- [`os\memory\pool_clear_debug`](../../docs/core_catalog/bindings/os.lm2#L4154) — Debug version of apr_pool_clear.
- [`os\memory\pool_create`](../../docs/core_catalog/bindings/os.lm2#L4128)
- [`os\memory\pool_create_core`](../../docs/core_catalog/bindings/os.lm2#L4112)
- [`os\memory\pool_create_core_ex`](../../docs/core_catalog/bindings/os.lm2#L3676)
- [`os\memory\pool_create_core_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3658)
- [`os\memory\pool_create_ex`](../../docs/core_catalog/bindings/os.lm2#L3905) — Create a new pool.
- [`os\memory\pool_create_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3854) — Debug version of apr_pool_create_ex.
- [`os\memory\pool_create_unmanaged`](../../docs/core_catalog/bindings/os.lm2#L4117)
- [`os\memory\pool_create_unmanaged_ex`](../../docs/core_catalog/bindings/os.lm2#L3681) — Create a new unmanaged pool.
- [`os\memory\pool_create_unmanaged_ex_debug`](../../docs/core_catalog/bindings/os.lm2#L3663) — Debug version of apr_pool_create_unmanaged_ex.
- [`os\memory\pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L4143)
- [`os\memory\pool_destroy_debug`](../../docs/core_catalog/bindings/os.lm2#L4159) — Debug version of apr_pool_destroy.
- [`os\memory\pool_find`](../../docs/core_catalog/bindings/os.lm2#L4080) — Find a pool from something allocated in it.
- [`os\memory\pool_initialize`](../../docs/core_catalog/bindings/os.lm2#L3920) — Initialize the internal structures required to use pools.
- [`os\memory\pool_is_ancestor`](../../docs/core_catalog/bindings/os.lm2#L3937) — Determine if pool a is an ancestor of pool b.
- [`os\memory\pool_join`](../../docs/core_catalog/bindings/os.lm2#L4170) — Guarantee that a subpool has the same lifetime as the parent.
- [`os\memory\pool_lock`](../../docs/core_catalog/bindings/os.lm2#L3644)
- [`os\memory\pool_num_bytes`](../../docs/core_catalog/bindings/os.lm2#L3633) — Report the number of bytes currently in the pool
- [`os\memory\pool_parent_get`](../../docs/core_catalog/bindings/os.lm2#L4190) — Get the parent pool of the specified pool.
- [`os\memory\pool_pre_cleanup_register`](../../docs/core_catalog/bindings/os.lm2#L3796) — Register a function to be called when a pool is cleared or destroyed.
- [`os\memory\pool_tag`](../../docs/core_catalog/bindings/os.lm2#L4201) — Tag a pool (give it a name)
- [`os\memory\pool_terminate`](../../docs/core_catalog/bindings/os.lm2#L3925) — Release the internal structures required to use pools.
- [`os\memory\pool_userdata_get`](../../docs/core_catalog/bindings/os.lm2#L4017)
- [`os\memory\pool_userdata_set`](../../docs/core_catalog/bindings/os.lm2#L3887) — Set the data associated with the current pool
- [`os\memory\pool_userdata_setn`](../../docs/core_catalog/bindings/os.lm2#L3892) — Set the data associated with the current pool
- [`os\memory\arena_allocator`](../../docs/core_catalog/bindings/os.lm2#L5507)
- [`os\memory\arena_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5313)
- [`os\memory\arena_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L5341)
- [`os\memory\free_list_allocator`](../../docs/core_catalog/bindings/os.lm2#L5537)
- [`os\memory\free_list_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5318)
- [`os\memory\free_list_init_from_allocator`](../../docs/core_catalog/bindings/os.lm2#L5375)
- [`os\memory\heap_allocator`](../../docs/core_catalog/bindings/os.lm2#L5475)
- [`os\memory\heap_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5323)
- [`os\memory\pool_allocator`](../../docs/core_catalog/bindings/os.lm2#L5547)
- [`os\memory\pool_allocator_proc`](../../docs/core_catalog/bindings/os.lm2#L5328)
- [`os\memory\pool_free`](../../docs/core_catalog/bindings/os.lm2#L5552)
- [`os\memory\pool_init`](../../docs/core_catalog/bindings/os.lm2#L5281)
- [`os\memory\tlsf_add_pool`](../../docs/core_catalog/bindings/os.lm2#L6240)
- [`os\memory\tlsf_check_pool`](../../docs/core_catalog/bindings/os.lm2#L6300)
- [`os\memory\tlsf_create_with_pool`](../../docs/core_catalog/bindings/os.lm2#L6289)
- [`os\memory\tlsf_free`](../../docs/core_catalog/bindings/os.lm2#L6227)
- [`os\memory\tlsf_get_pool`](../../docs/core_catalog/bindings/os.lm2#L6320)
- [`os\memory\tlsf_malloc`](../../docs/core_catalog/bindings/os.lm2#L6264)
- [`os\memory\tlsf_realloc`](../../docs/core_catalog/bindings/os.lm2#L6252)
- [`os\memory\tlsf_remove_pool`](../../docs/core_catalog/bindings/os.lm2#L6331)
- [`os\memory\tlsf_walk_pool`](../../docs/core_catalog/bindings/os.lm2#L6215)

<a id="purpose-mapping"></a>
## Memory mapping and protection

Mapping associates a memory region with a resource; protection defines permitted accesses.

| Arguments | Purpose and use |
| --- | --- |
| `newmmap`, `file`, `offset`, `size`, `flag`, `cntxt`, `new_mmap`, `old_mmap`, `p`, `addr`, `mm` | Mmap_create writes a mapping through newmmap: file is open, offset/size are byte offset/length, flag sets access, and cntxt owns its record. Dup creates new_mmap from old_mmap in pool p. Mmap_offset writes the address offset bytes from mm’s start through addr. |
| `m`, `filename`, `pool`, `flags`, `reqsize` | Create/attach writes the segment record through m; other methods take an existing m. Reqsize is the new segment’s bytes, filename names it (NULL in create requests anonymous memory), pool owns the record, and flags is an APR_SHM_* mask. Detach detaches an attachment, destroy destroys a created segment, and remove removes a named resource. |
| `ptr` | A TLSF-allocated block: block_size returns its internal byte size, which may exceed the original request. |

Tlsf_block_size_min/max takes no arguments and returns internal block-size limits.

- [`os\memory\mmap_create`](../../docs/core_catalog/bindings/os.lm2#L3839) — Create a new mmap'ed file out of an existing APR file.
- [`os\memory\mmap_dup`](../../docs/core_catalog/bindings/os.lm2#L4102) — Duplicate the specified MMAP.
- [`os\memory\mmap_offset`](../../docs/core_catalog/bindings/os.lm2#L3809) — Move the pointer into the mmap'ed file to the specified offset.
- [`os\memory\shm_attach`](../../docs/core_catalog/bindings/os.lm2#L4070) — Attach to a shared memory segment that was created by another process.
- [`os\memory\shm_attach_ex`](../../docs/core_catalog/bindings/os.lm2#L3823) — Attach to a shared memory segment that was created by another process, with platform-specific processing.
- [`os\memory\shm_baseaddr_get`](../../docs/core_catalog/bindings/os.lm2#L4038) — Retrieve the base address of the shared memory segment.
- [`os\memory\shm_create`](../../docs/core_catalog/bindings/os.lm2#L3733) — Create and make accessible a shared memory segment with default properties.
- [`os\memory\shm_create_ex`](../../docs/core_catalog/bindings/os.lm2#L3748) — Create and make accessible a shared memory segment with platform- specific processing.
- [`os\memory\shm_destroy`](../../docs/core_catalog/bindings/os.lm2#L4048) — Destroy a shared memory segment and associated memory.
- [`os\memory\shm_detach`](../../docs/core_catalog/bindings/os.lm2#L4053) — Detach from a shared memory segment without destroying it.
- [`os\memory\shm_remove`](../../docs/core_catalog/bindings/os.lm2#L4028) — Remove named resource associated with a shared memory segment, preventing attachments to the resource, but not destroying it.
- [`os\memory\shm_size_get`](../../docs/core_catalog/bindings/os.lm2#L4058) — Retrieve the length of a shared memory segment in bytes.
- [`os\memory\tlsf_block_size`](../../docs/core_catalog/bindings/os.lm2#L6352)
- [`os\memory\tlsf_block_size_max`](../../docs/core_catalog/bindings/os.lm2#L6365)
- [`os\memory\tlsf_block_size_min`](../../docs/core_catalog/bindings/os.lm2#L6367)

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

- [`os\memory\SetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L5999) — Replace SDL's memory allocation functions with a custom set.
- [`os\memory\memcmp`](../../docs/core_catalog/bindings/os.lm2#L5973) — Compare two buffers of memory.
- [`os\memory\memcpy`](../../docs/core_catalog/bindings/os.lm2#L5942)
- [`os\memory\sdl\memmove`](../../docs/core_catalog/bindings/os.lm2#L5947) — Copy memory ranges that might overlap.
- [`os\memory\sdl\memset`](../../docs/core_catalog/bindings/os.lm2#L5929) — Initialize all bytes of buffer of memory to a specific value.
- [`os\memory\memset4`](../../docs/core_catalog/bindings/os.lm2#L5960) — Initialize all 32-bit words of buffer of memory to a specific value.
- [`os\memory\rmm_offset_get`](../../docs/core_catalog/bindings/os.lm2#L4849) — Compute the offset of a relocatable allocation of memory
- [`os\memory\memcompare`](../../docs/core_catalog/bindings/os.lm2#L5465)
- [`os\memory\memcopy`](../../docs/core_catalog/bindings/os.lm2#L5412)
- [`os\memory\memmove`](../../docs/core_catalog/bindings/os.lm2#L5417)
- [`os\memory\memset`](../../docs/core_catalog/bindings/os.lm2#L5363)
- [`os\memory\memswap`](../../docs/core_catalog/bindings/os.lm2#L5453)
- [`os\memory\lmx_ea_memcmp`](../../docs/core_catalog/bindings/os.lm2#L5006)
- [`os\memory\lmx_ea_memcpy`](../../docs/core_catalog/bindings/os.lm2#L5018)
- [`os\memory\lmx_ea_memmove`](../../docs/core_catalog/bindings/os.lm2#L5023)
- [`os\memory\lmx_ea_memset`](../../docs/core_catalog/bindings/os.lm2#L4976)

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

- [`os\memory\GetMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L6013)
- [`os\memory\GetOriginalMemoryFunctions`](../../docs/core_catalog/bindings/os.lm2#L6018) — Get the original set of SDL memory functions.
- [`os\memory\rmm_addr_get`](../../docs/core_catalog/bindings/os.lm2#L4773) — Retrieve the physical address of a relocatable allocation of memory
- [`os\memory\rmm_attach`](../../docs/core_catalog/bindings/os.lm2#L4862) — Attach to a relocatable memory block already managed by the apr_rmm API.
- [`os\memory\rmm_detach`](../../docs/core_catalog/bindings/os.lm2#L4838) — Detach from the managed block of memory.
- [`os\memory\rmm_init`](../../docs/core_catalog/bindings/os.lm2#L4822) — Initialize a relocatable memory block to be managed by the apr_rmm API.
- [`os\memory\arena_check`](../../docs/core_catalog/bindings/os.lm2#L5512)
- [`os\memory\arena_init_from_memory`](../../docs/core_catalog/bindings/os.lm2#L5400)
- [`os\memory\arena_init_sub`](../../docs/core_catalog/bindings/os.lm2#L5388)
- [`os\memory\memchr`](../../docs/core_catalog/bindings/os.lm2#L5353)
- [`os\memory\memrchr`](../../docs/core_catalog/bindings/os.lm2#L5358)
- [`os\memory\virtual_memory`](../../docs/core_catalog/bindings/os.lm2#L5267)
- [`os\memory\lmx_ea_memchr`](../../docs/core_catalog/bindings/os.lm2#L4988)
- [`os\memory\lmx_ea_memmem`](../../docs/core_catalog/bindings/os.lm2#L5037)
- [`os\memory\lmx_ea_memrchr`](../../docs/core_catalog/bindings/os.lm2#L4993)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

| Arguments | Purpose and use |
| --- | --- |
| `rmm` | The APR RMM manager whose relocatable-region management structures are destroyed; the external buffer remains its owner’s responsibility. |

- [`os\memory\rmm_destroy`](../../docs/core_catalog/bindings/os.lm2#L4833) — Destroy a managed memory block.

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

- [`os\memory\rmm_overhead_get`](../../docs/core_catalog/bindings/os.lm2#L4761) — Compute the required overallocation of memory needed to fit n allocs
- [`os\memory\arena_alignment_of`](../../docs/core_catalog/bindings/os.lm2#L5251)
- [`os\memory\arena_size_remaining`](../../docs/core_catalog/bindings/os.lm2#L5256)
- [`os\memory\resize`](../../docs/core_catalog/bindings/os.lm2#L5201)
- [`os\memory\resize_align`](../../docs/core_catalog/bindings/os.lm2#L5187)
- [`os\memory\virtual_memory_page_size`](../../docs/core_catalog/bindings/os.lm2#L5497)
- [`os\memory\tlsf_align_size`](../../docs/core_catalog/bindings/os.lm2#L6361)
- [`os\memory\tlsf_memalign`](../../docs/core_catalog/bindings/os.lm2#L6277)
- [`os\memory\tlsf_size`](../../docs/core_catalog/bindings/os.lm2#L6371)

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
            return: os\memory\tlsf_align_size()
```

Conditions of this example:

- The retained implementation uses alignment 4 for its 32-bit profile and 8 for its 64-bit profile. This portable check accepts exactly those two values; an ABI-specific harness may additionally require the one selected by its target.

The example check expects: `8`.

[LMX example](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lmx#L42) · [LMX test](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lmx#L55)


### Pools and block allocation

A pool gives memory a shared lifetime or allocates blocks from a supplied region.

| Arguments | Purpose and use |
| --- | --- |
| `mem` | External memory for the TLSF control structure: at least tlsf_size() bytes aligned to tlsf_align_size(). Tlsf_create initializes it in place; add allocation pools separately. |
| `tlsf` | An initialized TLSF manager. Check returns 0 when consistent. The bundled destroy implementation does not free external memory; its owner must finish using the pools and release that storage. |

- [`os\memory\tlsf_check`](../../docs/core_catalog/bindings/os.lm2#L6310)
- [`os\memory\tlsf_create`](../../docs/core_catalog/bindings/os.lm2#L6342)
- [`os\memory\tlsf_destroy`](../../docs/core_catalog/bindings/os.lm2#L6315)

[All operator groups](../operators.en.md)
