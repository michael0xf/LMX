# Memory

[All operator groups](../operators.en.md)

Group: `os\memory`.

## Libraries

- [Embedded Artistry libc](#library-bundles-extra-ea-libc)
- [gb](#library-bundles-extra-gb)
- [tlsf](#library-core-helpers-tlsf)
- [APR](#library-platform-extra-apr)
- [APR-util](#library-platform-extra-apr-util)
- [SDL3](#library-platform-extra-sdl3)

<a id="library-bundles-extra-ea-libc"></a>
## Embedded Artistry libc

Portable libc-style helpers behind the lmx_ea_ namespace, avoiding collisions with host libc exports. Each allocation, stream and formatting helper retains its specific ownership contract.

[Library help](../../docs/core_catalog/bindings/bundles_extra_ea_libc.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/bundles_extra_ea_libc.lm3) · [Operation catalog](../../docs/core_catalog/catalog/bundles_extra_ea_libc.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`os\memory\lmx_ea_calloc`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L58) | `void * lmx_ea_calloc ( size_t count , size_t size )` |
| [`os\memory\lmx_ea_memchr`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L38) | `void * lmx_ea_memchr ( const void * src , int value , size_t n )` |
| [`os\memory\lmx_ea_memcmp`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L37) | `int lmx_ea_memcmp ( const void * a , const void * b , size_t n )` |
| [`os\memory\lmx_ea_memcpy`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L34) | `void * lmx_ea_memcpy ( void * dst , const void * src , size_t n )` |
| [`os\memory\lmx_ea_memmem`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L40) | `void * lmx_ea_memmem ( const void * hay , size_t hay_n , const void * needle , size_t needle_n )` |
| [`os\memory\lmx_ea_memmove`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L35) | `void * lmx_ea_memmove ( void * dst , const void * src , size_t n )` |
| [`os\memory\lmx_ea_memrchr`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L39) | `void * lmx_ea_memrchr ( const void * src , int value , size_t n )` |
| [`os\memory\lmx_ea_memset`](../../third_party/lmx_c99_compact/extensions/bundles_extra/include/lmx_ea_libc.h#L36) | `void * lmx_ea_memset ( void * dst , int value , size_t n )` |

<a id="library-bundles-extra-gb"></a>
## gb

C utilities covering memory, strings, containers and platform services. Use the exact platform profile and each returned allocation owner.

[Library help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) · [Operation catalog](../../docs/core_catalog/catalog/bundles_extra_gb.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`os\memory\gb_alloc`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1118) | `GB_DEF void * gb_alloc ( gbAllocator a , isize size )` |
| [`os\memory\gb_alloc_align`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1117) | `GB_DEF void * gb_alloc_align ( gbAllocator a , isize size , isize alignment )` |
| [`os\memory\gb_alloc_copy`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1125) | `GB_DEF void * gb_alloc_copy ( gbAllocator a , void const * src , isize size )` |
| [`os\memory\gb_alloc_copy_align`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1126) | `GB_DEF void * gb_alloc_copy_align ( gbAllocator a , void const * src , isize size , isize alignment )` |
| [`os\memory\gb_alloc_str`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1127) | `GB_DEF char * gb_alloc_str ( gbAllocator a , char const * str )` |
| [`os\memory\gb_alloc_str_len`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1128) | `GB_DEF char * gb_alloc_str_len ( gbAllocator a , char const * str , isize len )` |
| [`os\memory\gb_allocation_header`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1225) | `GB_DEF gbAllocationHeader * gb_allocation_header ( void * data )` |
| [`os\memory\gb_allocation_header_fill`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1226) | `GB_DEF void gb_allocation_header_fill ( gbAllocationHeader * header , void * data , isize size )` |
| [`os\memory\gb_arena_alignment_of`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1171) | `GB_DEF isize gb_arena_alignment_of ( gbArena * arena , isize alignment )` |
| [`os\memory\gb_arena_allocator`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1177) | `GB_DEF gbAllocator gb_arena_allocator ( gbArena * arena )` |
| [`os\memory\gb_arena_allocator_proc`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1178) | `extern void * gb_arena_allocator_proc ( void * allocator_data , gbAllocationType type , isize size , isize alignment , void * old_memory , isize old_size , u64 flags )` |
| [`os\memory\gb_arena_check`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1173) | `GB_DEF void gb_arena_check ( gbArena * arena )` |
| [`os\memory\gb_arena_free`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1169) | `GB_DEF void gb_arena_free ( gbArena * arena )` |
| [`os\memory\gb_arena_init_from_allocator`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1167) | `GB_DEF void gb_arena_init_from_allocator ( gbArena * arena , gbAllocator backing , isize size )` |
| [`os\memory\gb_arena_init_from_memory`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1166) | `GB_DEF void gb_arena_init_from_memory ( gbArena * arena , void * start , isize size )` |
| [`os\memory\gb_arena_init_sub`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1168) | `GB_DEF void gb_arena_init_sub ( gbArena * arena , gbArena * parent_arena , isize size )` |
| [`os\memory\gb_arena_size_remaining`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1172) | `GB_DEF isize gb_arena_size_remaining ( gbArena * arena , isize alignment )` |
| [`os\memory\gb_free`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1119) | `GB_DEF void gb_free ( gbAllocator a , void * ptr )` |
| [`os\memory\gb_free_all`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1120) | `GB_DEF void gb_free_all ( gbAllocator a )` |
| [`os\memory\gb_free_list_allocator`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1267) | `GB_DEF gbAllocator gb_free_list_allocator ( gbFreeList * fl )` |
| [`os\memory\gb_free_list_allocator_proc`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1268) | `extern void * gb_free_list_allocator_proc ( void * allocator_data , gbAllocationType type , isize size , isize alignment , void * old_memory , isize old_size , u64 flags )` |
| [`os\memory\gb_free_list_init`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1263) | `GB_DEF void gb_free_list_init ( gbFreeList * fl , void * start , isize size )` |
| [`os\memory\gb_free_list_init_from_allocator`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1264) | `GB_DEF void gb_free_list_init_from_allocator ( gbFreeList * fl , gbAllocator backing , isize size )` |
| [`os\memory\gb_heap_allocator`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1144) | `GB_DEF gbAllocator gb_heap_allocator ( void )` |
| [`os\memory\gb_heap_allocator_proc`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1145) | `extern void * gb_heap_allocator_proc ( void * allocator_data , gbAllocationType type , isize size , isize alignment , void * old_memory , isize old_size , u64 flags )` |
| [`os\memory\gb_memchr`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L821) | `GB_DEF void const * gb_memchr ( void const * data , u8 byte_value , isize size )` |
| [`os\memory\gb_memcompare`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L819) | `GB_DEF i32 gb_memcompare ( void const * s1 , void const * s2 , isize size )` |
| [`os\memory\gb_memcopy`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L816) | `GB_DEF void * gb_memcopy ( void * dest , void const * source , isize size )` |
| [`os\memory\gb_memmove`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L817) | `GB_DEF void * gb_memmove ( void * dest , void const * source , isize size )` |
| [`os\memory\gb_memrchr`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L822) | `GB_DEF void const * gb_memrchr ( void const * data , u8 byte_value , isize size )` |
| [`os\memory\gb_memset`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L818) | `GB_DEF void * gb_memset ( void * data , u8 byte_value , isize size )` |
| [`os\memory\gb_memswap`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L820) | `GB_DEF void gb_memswap ( void * i , void * j , isize size )` |
| [`os\memory\gb_pool_allocator`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1215) | `GB_DEF gbAllocator gb_pool_allocator ( gbPool * pool )` |
| [`os\memory\gb_pool_allocator_proc`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1216) | `extern void * gb_pool_allocator_proc ( void * allocator_data , gbAllocationType type , isize size , isize alignment , void * old_memory , isize old_size , u64 flags )` |
| [`os\memory\gb_pool_free`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1212) | `GB_DEF void gb_pool_free ( gbPool * pool )` |
| [`os\memory\gb_pool_init`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1210) | `GB_DEF void gb_pool_init ( gbPool * pool , gbAllocator backing , isize num_blocks , isize block_size )` |
| [`os\memory\gb_pool_init_align`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1211) | `GB_DEF void gb_pool_init_align ( gbPool * pool , gbAllocator backing , isize num_blocks , isize block_size , isize block_align )` |
| [`os\memory\gb_resize`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1121) | `GB_DEF void * gb_resize ( gbAllocator a , void * ptr , isize old_size , isize new_size )` |
| [`os\memory\gb_resize_align`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1122) | `GB_DEF void * gb_resize_align ( gbAllocator a , void * ptr , isize old_size , isize new_size , isize alignment )` |
| [`os\memory\gb_virtual_memory`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1068) | `GB_DEF gbVirtualMemory gb_virtual_memory ( void * data , isize size )` |
| [`os\memory\gb_virtual_memory_page_size`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1073) | `GB_DEF isize gb_virtual_memory_page_size ( isize * alignment_out )` |

<a id="library-core-helpers-tlsf"></a>
## tlsf

Two-level segregated-fit allocation within caller-provided pools. Pool memory outlives the allocator and every outstanding block.

[Library help](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/core_helpers_tlsf.lm3) · [Operation catalog](../../docs/core_catalog/catalog/core_helpers_tlsf.lmx)

### Example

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

Expected value used by the example check: `8`.

[Example, result check and source references](../../docs/core_catalog/bindings/core_helpers_tlsf.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`os\memory\tlsf_add_pool`](../../third_party/lmx_c99_compact/vendor/tlsf/tlsf.h#L59) | `pool_t tlsf_add_pool ( tlsf_t tlsf , void * mem , size_t bytes )` |
| [`os\memory\tlsf_align_size`](../../third_party/lmx_c99_compact/vendor/tlsf/tlsf.h#L73) | `size_t tlsf_align_size ( void )` |
| [`os\memory\tlsf_alloc_overhead`](../../third_party/lmx_c99_compact/vendor/tlsf/tlsf.h#L77) | `size_t tlsf_alloc_overhead ( void )` |
| [`os\memory\tlsf_block_size`](../../third_party/lmx_c99_compact/vendor/tlsf/tlsf.h#L69) | `size_t tlsf_block_size ( void * ptr )` |
| [`os\memory\tlsf_block_size_max`](../../third_party/lmx_c99_compact/vendor/tlsf/tlsf.h#L75) | `size_t tlsf_block_size_max ( void )` |
| [`os\memory\tlsf_block_size_min`](../../third_party/lmx_c99_compact/vendor/tlsf/tlsf.h#L74) | `size_t tlsf_block_size_min ( void )` |
| [`os\memory\tlsf_check`](../../third_party/lmx_c99_compact/vendor/tlsf/tlsf.h#L83) | `int tlsf_check ( tlsf_t tlsf )` |
| [`os\memory\tlsf_check_pool`](../../third_party/lmx_c99_compact/vendor/tlsf/tlsf.h#L84) | `int tlsf_check_pool ( pool_t pool )` |
| [`os\memory\tlsf_create`](../../third_party/lmx_c99_compact/vendor/tlsf/tlsf.h#L53) | `tlsf_t tlsf_create ( void * mem )` |
| [`os\memory\tlsf_create_with_pool`](../../third_party/lmx_c99_compact/vendor/tlsf/tlsf.h#L54) | `tlsf_t tlsf_create_with_pool ( void * mem , size_t bytes )` |
| [`os\memory\tlsf_destroy`](../../third_party/lmx_c99_compact/vendor/tlsf/tlsf.h#L55) | `void tlsf_destroy ( tlsf_t tlsf )` |
| [`os\memory\tlsf_free`](../../third_party/lmx_c99_compact/vendor/tlsf/tlsf.h#L66) | `void tlsf_free ( tlsf_t tlsf , void * ptr )` |
| [`os\memory\tlsf_get_pool`](../../third_party/lmx_c99_compact/vendor/tlsf/tlsf.h#L56) | `pool_t tlsf_get_pool ( tlsf_t tlsf )` |
| [`os\memory\tlsf_malloc`](../../third_party/lmx_c99_compact/vendor/tlsf/tlsf.h#L63) | `void * tlsf_malloc ( tlsf_t tlsf , size_t bytes )` |
| [`os\memory\tlsf_memalign`](../../third_party/lmx_c99_compact/vendor/tlsf/tlsf.h#L64) | `void * tlsf_memalign ( tlsf_t tlsf , size_t align , size_t bytes )` |
| [`os\memory\tlsf_pool_overhead`](../../third_party/lmx_c99_compact/vendor/tlsf/tlsf.h#L76) | `size_t tlsf_pool_overhead ( void )` |
| [`os\memory\tlsf_realloc`](../../third_party/lmx_c99_compact/vendor/tlsf/tlsf.h#L65) | `void * tlsf_realloc ( tlsf_t tlsf , void * ptr , size_t size )` |
| [`os\memory\tlsf_remove_pool`](../../third_party/lmx_c99_compact/vendor/tlsf/tlsf.h#L60) | `void tlsf_remove_pool ( tlsf_t tlsf , pool_t pool )` |
| [`os\memory\tlsf_size`](../../third_party/lmx_c99_compact/vendor/tlsf/tlsf.h#L72) | `size_t tlsf_size ( void )` |
| [`os\memory\tlsf_walk_pool`](../../third_party/lmx_c99_compact/vendor/tlsf/tlsf.h#L81) | `void tlsf_walk_pool ( pool_t pool , tlsf_walker walker , void * user )` |

<a id="library-platform-extra-apr"></a>
## APR

Apache Portable Runtime provides pools, collections and operating-system abstractions. Hash tables belong to a pool.

[Library help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_apr.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `apr_allocator.h`

| Operation | Reference and C signature |
| --- | --- |
| [`os\memory\apr_allocator_align`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L114) | Get the true size that would be allocated for the given size (including the header and alignment). `APR_DECLARE ( apr_size_t ) apr_allocator_align ( apr_allocator_t * allocator , apr_size_t size )` |
| [`os\memory\apr_allocator_alloc`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L92) | Allocate a block of mem from the allocator `APR_DECLARE ( apr_memnode_t * ) apr_allocator_alloc ( apr_allocator_t * allocator , apr_size_t size ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_allocator_create`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L74) | Create a new allocator `APR_DECLARE ( apr_status_t ) apr_allocator_create ( apr_allocator_t * * allocator ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_allocator_destroy`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L83) | `APR_DECLARE ( void ) apr_allocator_destroy ( apr_allocator_t * allocator ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_allocator_free`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L103) | Free a list of blocks of mem, giving them back to the allocator. `APR_DECLARE ( void ) apr_allocator_free ( apr_allocator_t * allocator , apr_memnode_t * memnode ) __attribute__ ( ( nonnull ( 1 , 2 ) ) )` |
| [`os\memory\apr_allocator_max_free_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L147) | Set the current threshold at which the allocator should start giving blocks back to the system. `APR_DECLARE ( void ) apr_allocator_max_free_set ( apr_allocator_t * allocator , apr_size_t size ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_allocator_mutex_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L167) | Get the mutex currently set for the allocator `APR_DECLARE ( apr_thread_mutex_t * ) apr_allocator_mutex_get ( apr_allocator_t * allocator ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_allocator_mutex_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L159) | Set a mutex for the allocator to use `APR_DECLARE ( void ) apr_allocator_mutex_set ( apr_allocator_t * allocator , apr_thread_mutex_t * mutex ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_allocator_owner_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L138) | Get the current owner of the allocator `APR_DECLARE ( apr_pool_t * ) apr_allocator_owner_get ( apr_allocator_t * allocator ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_allocator_owner_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_allocator.h#L130) | `APR_DECLARE ( void ) apr_allocator_owner_set ( apr_allocator_t * allocator , apr_pool_t * pool ) __attribute__ ( ( nonnull ( 1 ) ) )` |

#### `apr_mmap.h`

| Operation | Reference and C signature |
| --- | --- |
| [`os\memory\apr_mmap_create`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L133) | Create a new mmap'ed file out of an existing APR file. `APR_DECLARE ( apr_status_t ) apr_mmap_create ( apr_mmap_t * * newmmap , apr_file_t * file , apr_off_t offset , apr_size_t size , apr_int32_t flag , apr_pool_t * cntxt )` |
| [`os\memory\apr_mmap_delete`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L152) | Remove a mmap'ed. `APR_DECLARE ( apr_status_t ) apr_mmap_delete ( apr_mmap_t * mm )` |
| [`os\memory\apr_mmap_dup`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L144) | Duplicate the specified MMAP. `APR_DECLARE ( apr_status_t ) apr_mmap_dup ( apr_mmap_t * * new_mmap , apr_mmap_t * old_mmap , apr_pool_t * p )` |
| [`os\memory\apr_mmap_offset`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_mmap.h#L160) | Move the pointer into the mmap'ed file to the specified offset. `APR_DECLARE ( apr_status_t ) apr_mmap_offset ( void * * addr , apr_mmap_t * mm , apr_off_t offset )` |

#### `apr_pools.h`

| Operation | Reference and C signature |
| --- | --- |
| [`os\memory\apr_palloc`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L430) | Allocate a block of memory from a pool `APR_DECLARE ( void * ) apr_palloc ( apr_pool_t * p , apr_size_t size ) __attribute__ ( ( alloc_size ( 2 ) ) ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_palloc_debug`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L444) | Debug version of apr\_palloc `APR_DECLARE ( void * ) apr_palloc_debug ( apr_pool_t * p , apr_size_t size , const char * file_line ) __attribute__ ( ( alloc_size ( 2 ) ) ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_pcalloc`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L463) | `APR_DECLARE ( void * ) apr_pcalloc ( apr_pool_t * p , apr_size_t size )` |
| [`os\memory\apr_pcalloc_debug`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L476) | Debug version of apr\_pcalloc `APR_DECLARE ( void * ) apr_pcalloc_debug ( apr_pool_t * p , apr_size_t size , const char * file_line ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_pool_abort_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L507) | Get the abort function associated with the specified pool. `APR_DECLARE ( apr_abortfunc_t ) apr_pool_abort_get ( apr_pool_t * pool ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_pool_abort_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L498) | Set the function to be called when an allocation failure occurs. @remark If the program wants APR to exit on a memory allocation error, then this function can be called to set the callback to use (for performing cleanup and then exiting). `APR_DECLARE ( void ) apr_pool_abort_set ( apr_abortfunc_t abortfunc , apr_pool_t * pool ) __attribute__ ( ( nonnull ( 2 ) ) )` |
| [`os\memory\apr_pool_allocator_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L354) | Find the pool's allocator `APR_DECLARE ( apr_allocator_t * ) apr_pool_allocator_get ( apr_pool_t * pool ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_pool_child_cleanup_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L679) | Replace the child cleanup function of a previously registered cleanup. `APR_DECLARE ( void ) apr_pool_child_cleanup_set ( apr_pool_t * p , const void * data , apr_status_t ( * plain_cleanup ) ( void * ) , apr_status_t ( * child_cleanup ) ( void * ) ) __attribute__ ( ( nonnull ( 3 , 4 ) ) )` |
| [`os\memory\apr_pool_cleanup_for_exec`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L715) | Run all registered child cleanups, in preparation for an exec() call in a forked child -- close files, etc., but \*don't\* flush I/O buffers, \*don't\* wait for subprocesses, and \*don't\* free any memory. `APR_DECLARE ( void ) apr_pool_cleanup_for_exec ( void )` |
| [`os\memory\apr_pool_cleanup_kill`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L663) | `APR_DECLARE ( void ) apr_pool_cleanup_kill ( apr_pool_t * p , const void * data , apr_status_t ( * cleanup ) ( void * ) ) __attribute__ ( ( nonnull ( 3 ) ) )` |
| [`os\memory\apr_pool_cleanup_null`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L707) | An empty cleanup function. `APR_DECLARE_NONSTD ( apr_status_t ) apr_pool_cleanup_null ( void * data )` |
| [`os\memory\apr_pool_cleanup_register`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L628) | Register a function to be called when a pool is cleared or destroyed `APR_DECLARE ( void ) apr_pool_cleanup_register ( apr_pool_t * p , const void * data , apr_status_t ( * plain_cleanup ) ( void * ) , apr_status_t ( * child_cleanup ) ( void * ) ) __attribute__ ( ( nonnull ( 3 , 4 ) ) )` |
| [`os\memory\apr_pool_cleanup_run`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L696) | `APR_DECLARE ( apr_status_t ) apr_pool_cleanup_run ( apr_pool_t * p , void * data , apr_status_t ( * cleanup ) ( void * ) ) __attribute__ ( ( nonnull ( 3 ) ) )` |
| [`os\memory\apr_pool_clear`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L365) | Clear all memory in the pool and run all the cleanups. `APR_DECLARE ( void ) apr_pool_clear ( apr_pool_t * p ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_pool_clear_debug`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L380) | Debug version of apr\_pool\_clear. `APR_DECLARE ( void ) apr_pool_clear_debug ( apr_pool_t * p , const char * file_line ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_pool_create`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L314) | `APR_DECLARE ( apr_status_t ) apr_pool_create ( apr_pool_t * * newpool , apr_pool_t * parent )` |
| [`os\memory\apr_pool_create_core`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L332) | `APR_DECLARE ( apr_status_t ) apr_pool_create_core ( apr_pool_t * * newpool )` |
| [`os\memory\apr_pool_create_core_ex`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L206) | `APR_DECLARE ( apr_status_t ) apr_pool_create_core_ex ( apr_pool_t * * newpool , apr_abortfunc_t abort_fn , apr_allocator_t * allocator )` |
| [`os\memory\apr_pool_create_core_ex_debug`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L264) | `APR_DECLARE ( apr_status_t ) apr_pool_create_core_ex_debug ( apr_pool_t * * newpool , apr_abortfunc_t abort_fn , apr_allocator_t * allocator , const char * file_line )` |
| [`os\memory\apr_pool_create_ex`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L196) | Create a new pool. `APR_DECLARE ( apr_status_t ) apr_pool_create_ex ( apr_pool_t * * newpool , apr_pool_t * parent , apr_abortfunc_t abort_fn , apr_allocator_t * allocator ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_pool_create_ex_debug`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L247) | Debug version of apr\_pool\_create\_ex. `APR_DECLARE ( apr_status_t ) apr_pool_create_ex_debug ( apr_pool_t * * newpool , apr_pool_t * parent , apr_abortfunc_t abort_fn , apr_allocator_t * allocator , const char * file_line ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_pool_create_unmanaged`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L333) | `APR_DECLARE ( apr_status_t ) apr_pool_create_unmanaged ( apr_pool_t * * newpool )` |
| [`os\memory\apr_pool_create_unmanaged_ex`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L226) | Create a new unmanaged pool. `APR_DECLARE ( apr_status_t ) apr_pool_create_unmanaged_ex ( apr_pool_t * * newpool , apr_abortfunc_t abort_fn , apr_allocator_t * allocator ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_pool_create_unmanaged_ex_debug`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L284) | Debug version of apr\_pool\_create\_unmanaged\_ex. `APR_DECLARE ( apr_status_t ) apr_pool_create_unmanaged_ex_debug ( apr_pool_t * * newpool , apr_abortfunc_t abort_fn , apr_allocator_t * allocator , const char * file_line ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_pool_destroy`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L395) | `APR_DECLARE ( void ) apr_pool_destroy ( apr_pool_t * p ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_pool_destroy_debug`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L410) | Debug version of apr\_pool\_destroy. `APR_DECLARE ( void ) apr_pool_destroy_debug ( apr_pool_t * p , const char * file_line ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_pool_find`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L775) | Find a pool from something allocated in it. `APR_DECLARE ( apr_pool_t * ) apr_pool_find ( const void * mem )` |
| [`os\memory\apr_pool_initialize`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L164) | Setup all of the internal structures required to use pools @remark Programs do NOT need to call this directly. `APR_DECLARE ( apr_status_t ) apr_pool_initialize ( void )` |
| [`os\memory\apr_pool_is_ancestor`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L529) | Determine if pool a is an ancestor of pool b. `APR_DECLARE ( int ) apr_pool_is_ancestor ( apr_pool_t * a , apr_pool_t * b )` |
| [`os\memory\apr_pool_join`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L767) | Guarantee that a subpool has the same lifetime as the parent. `APR_DECLARE ( void ) apr_pool_join ( apr_pool_t * p , apr_pool_t * sub ) __attribute__ ( ( nonnull ( 2 ) ) )` |
| [`os\memory\apr_pool_lock`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L791) | `APR_DECLARE ( void ) apr_pool_lock ( apr_pool_t * pool , int flag )` |
| [`os\memory\apr_pool_num_bytes`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L783) | Report the number of bytes currently in the pool `APR_DECLARE ( apr_size_t ) apr_pool_num_bytes ( apr_pool_t * p , int recurse ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_pool_parent_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L515) | Get the parent pool of the specified pool. `APR_DECLARE ( apr_pool_t * ) apr_pool_parent_get ( apr_pool_t * pool ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_pool_pre_cleanup_register`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L646) | Register a function to be called when a pool is cleared or destroyed. `APR_DECLARE ( void ) apr_pool_pre_cleanup_register ( apr_pool_t * p , const void * data , apr_status_t ( * plain_cleanup ) ( void * ) ) __attribute__ ( ( nonnull ( 3 ) ) )` |
| [`os\memory\apr_pool_tag`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L536) | Tag a pool (give it a name) `APR_DECLARE ( void ) apr_pool_tag ( apr_pool_t * pool , const char * tag ) __attribute__ ( ( nonnull ( 1 ) ) )` |
| [`os\memory\apr_pool_terminate`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L172) | Tear down all of the internal structures required to use pools @remark Programs do NOT need to call this directly. `APR_DECLARE ( void ) apr_pool_terminate ( void )` |
| [`os\memory\apr_pool_userdata_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L600) | `APR_DECLARE ( apr_status_t ) apr_pool_userdata_get ( void * * data , const char * key , apr_pool_t * pool ) __attribute__ ( ( nonnull ( 1 , 2 , 3 ) ) )` |
| [`os\memory\apr_pool_userdata_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L563) | Set the data associated with the current pool `APR_DECLARE ( apr_status_t ) apr_pool_userdata_set ( const void * data , const char * key , apr_status_t ( * cleanup ) ( void * ) , apr_pool_t * pool ) __attribute__ ( ( nonnull ( 2 , 4 ) ) )` |
| [`os\memory\apr_pool_userdata_setn`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_pools.h#L588) | Set the data associated with the current pool `APR_DECLARE ( apr_status_t ) apr_pool_userdata_setn ( const void * data , const char * key , apr_status_t ( * cleanup ) ( void * ) , apr_pool_t * pool ) __attribute__ ( ( nonnull ( 2 , 4 ) ) )` |

#### `apr_shm.h`

| Operation | Reference and C signature |
| --- | --- |
| [`os\memory\apr_shm_attach`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L169) | Attach to a shared memory segment that was created by another process. `APR_DECLARE ( apr_status_t ) apr_shm_attach ( apr_shm_t * * m , const char * filename , apr_pool_t * pool )` |
| [`os\memory\apr_shm_attach_ex`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L183) | Attach to a shared memory segment that was created by another process, with platform-specific processing. `APR_DECLARE ( apr_status_t ) apr_shm_attach_ex ( apr_shm_t * * m , const char * filename , apr_pool_t * pool , apr_int32_t flags )` |
| [`os\memory\apr_shm_baseaddr_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L204) | Retrieve the base address of the shared memory segment. `APR_DECLARE ( void * ) apr_shm_baseaddr_get ( const apr_shm_t * m )` |
| [`os\memory\apr_shm_create`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L70) | Create and make accessible a shared memory segment with default properties. `APR_DECLARE ( apr_status_t ) apr_shm_create ( apr_shm_t * * m , apr_size_t reqsize , const char * filename , apr_pool_t * pool )` |
| [`os\memory\apr_shm_create_ex`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L115) | Create and make accessible a shared memory segment with platform- specific processing. `APR_DECLARE ( apr_status_t ) apr_shm_create_ex ( apr_shm_t * * m , apr_size_t reqsize , const char * filename , apr_pool_t * pool , apr_int32_t flags )` |
| [`os\memory\apr_shm_delete`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L152) | Delete named resource associated with a shared memory segment, preventing attachments to the resource. `APR_DECLARE ( apr_status_t ) apr_shm_delete ( apr_shm_t * m )` |
| [`os\memory\apr_shm_destroy`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L158) | Destroy a shared memory segment and associated memory. `APR_DECLARE ( apr_status_t ) apr_shm_destroy ( apr_shm_t * m )` |
| [`os\memory\apr_shm_detach`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L193) | Detach from a shared memory segment without destroying it. `APR_DECLARE ( apr_status_t ) apr_shm_detach ( apr_shm_t * m )` |
| [`os\memory\apr_shm_remove`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L136) | Remove named resource associated with a shared memory segment, preventing attachments to the resource, but not destroying it. `APR_DECLARE ( apr_status_t ) apr_shm_remove ( const char * filename , apr_pool_t * pool )` |
| [`os\memory\apr_shm_size_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_shm.h#L211) | Retrieve the length of a shared memory segment in bytes. `APR_DECLARE ( apr_size_t ) apr_shm_size_get ( const apr_shm_t * m )` |

<a id="library-platform-extra-apr-util"></a>
## APR-util

Companion utilities for APR include Base64 encoding with explicit destination sizing.

[Library help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`os\memory\apr_rmm_addr_get`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L117) | Retrieve the physical address of a relocatable allocation of memory `APU_DECLARE ( void * ) apr_rmm_addr_get ( apr_rmm_t * rmm , apr_rmm_off_t entity )` |
| [`os\memory\apr_rmm_attach`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L73) | Attach to a relocatable memory block already managed by the apr\_rmm API. `APU_DECLARE ( apr_status_t ) apr_rmm_attach ( apr_rmm_t * * rmm , apr_anylock_t * lock , void * membuf , apr_pool_t * cont )` |
| [`os\memory\apr_rmm_calloc`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L102) | Allocate memory from the block of relocatable memory and initialize it to zero. `APU_DECLARE ( apr_rmm_off_t ) apr_rmm_calloc ( apr_rmm_t * rmm , apr_size_t reqsize )` |
| [`os\memory\apr_rmm_destroy`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L64) | Destroy a managed memory block. `APU_DECLARE ( apr_status_t ) apr_rmm_destroy ( apr_rmm_t * rmm )` |
| [`os\memory\apr_rmm_detach`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L80) | Detach from the managed block of memory. `APU_DECLARE ( apr_status_t ) apr_rmm_detach ( apr_rmm_t * rmm )` |
| [`os\memory\apr_rmm_free`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L109) | Free allocation returned by apr\_rmm\_malloc or apr\_rmm\_calloc. `APU_DECLARE ( apr_status_t ) apr_rmm_free ( apr_rmm_t * rmm , apr_rmm_off_t entity )` |
| [`os\memory\apr_rmm_init`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L56) | Initialize a relocatable memory block to be managed by the apr\_rmm API. `APU_DECLARE ( apr_status_t ) apr_rmm_init ( apr_rmm_t * * rmm , apr_anylock_t * lock , void * membuf , apr_size_t memsize , apr_pool_t * cont )` |
| [`os\memory\apr_rmm_malloc`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L87) | Allocate memory from the block of relocatable memory. `APU_DECLARE ( apr_rmm_off_t ) apr_rmm_malloc ( apr_rmm_t * rmm , apr_size_t reqsize )` |
| [`os\memory\apr_rmm_offset_get`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L124) | Compute the offset of a relocatable allocation of memory `APU_DECLARE ( apr_rmm_off_t ) apr_rmm_offset_get ( apr_rmm_t * rmm , void * entity )` |
| [`os\memory\apr_rmm_overhead_get`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L130) | Compute the required overallocation of memory needed to fit n allocs `APU_DECLARE ( apr_size_t ) apr_rmm_overhead_get ( int n )` |
| [`os\memory\apr_rmm_realloc`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L95) | Realloc memory from the block of relocatable memory. `APU_DECLARE ( apr_rmm_off_t ) apr_rmm_realloc ( apr_rmm_t * rmm , void * entity , apr_size_t reqsize )` |

<a id="library-platform-extra-sdl3"></a>
## SDL3

SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities.

[Library help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`os\memory\SDL_GetMemoryFunctions`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1547) | `extern SDL_DECLSPEC void SDLCALL SDL_GetMemoryFunctions ( SDL_malloc_func * malloc_func , SDL_calloc_func * calloc_func , SDL_realloc_func * realloc_func , SDL_free_func * free_func )` |
| [`os\memory\SDL_GetNumAllocations`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1635) | Get the number of outstanding (unfreed) allocations. `extern SDL_DECLSPEC int SDLCALL SDL_GetNumAllocations ( void )` |
| [`os\memory\SDL_GetOriginalMemoryFunctions`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1525) | Get the original set of SDL memory functions. `extern SDL_DECLSPEC void SDLCALL SDL_GetOriginalMemoryFunctions ( SDL_malloc_func * malloc_func , SDL_calloc_func * calloc_func , SDL_realloc_func * realloc_func , SDL_free_func * free_func )` |
| [`os\memory\SDL_SetMemoryFunctions`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1578) | Replace SDL's memory allocation functions with a custom set. `extern SDL_DECLSPEC bool SDLCALL SDL_SetMemoryFunctions ( SDL_malloc_func malloc_func , SDL_calloc_func calloc_func , SDL_realloc_func realloc_func , SDL_free_func free_func )` |
| [`os\memory\SDL_aligned_alloc`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1605) | Allocate memory aligned to a specific alignment. `extern SDL_DECLSPEC SDL_MALLOC void * SDLCALL SDL_aligned_alloc ( size_t alignment , size_t size )` |
| [`os\memory\SDL_aligned_free`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1623) | Free memory allocated by SDL\_aligned\_alloc(). `extern SDL_DECLSPEC void SDLCALL SDL_aligned_free ( void * mem )` |
| [`os\memory\SDL_calloc`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1367) | Allocate a zero-initialized array. `extern SDL_DECLSPEC SDL_MALLOC SDL_ALLOC_SIZE2 ( 1 , 2 ) void * SDLCALL SDL_calloc ( size_t nmemb , size_t size )` |
| [`os\memory\SDL_free`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1427) | `extern SDL_DECLSPEC void SDLCALL SDL_free ( void * mem )` |
| [`os\memory\SDL_malloc`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1342) | `extern SDL_DECLSPEC SDL_MALLOC void * SDLCALL SDL_malloc ( size_t size )` |
| [`os\memory\SDL_memcmp`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2691) | Compare two buffers of memory. `extern SDL_DECLSPEC int SDLCALL SDL_memcmp ( const void * s1 , const void * s2 , size_t len )` |
| [`os\memory\SDL_memcpy`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2505) | `extern SDL_DECLSPEC void * SDLCALL SDL_memcpy ( SDL_OUT_BYTECAP ( len ) void * dst , SDL_IN_BYTECAP ( len ) const void * src , size_t len )` |
| [`os\memory\SDL_memmove`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2561) | Copy memory ranges that might overlap. `extern SDL_DECLSPEC void * SDLCALL SDL_memmove ( SDL_OUT_BYTECAP ( len ) void * dst , SDL_IN_BYTECAP ( len ) const void * src , size_t len )` |
| [`os\memory\SDL_memset`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2589) | Initialize all bytes of buffer of memory to a specific value. `extern SDL_DECLSPEC void * SDLCALL SDL_memset ( SDL_OUT_BYTECAP ( len ) void * dst , int c , size_t len )` |
| [`os\memory\SDL_memset4`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L2609) | Initialize all 32-bit words of buffer of memory to a specific value. `extern SDL_DECLSPEC void * SDLCALL SDL_memset4 ( void * dst , Uint32 val , size_t dwords )` |
| [`os\memory\SDL_realloc`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_stdinc.h#L1407) | Change the size of allocated memory. `extern SDL_DECLSPEC SDL_ALLOC_SIZE ( 2 ) void * SDLCALL SDL_realloc ( void * mem , size_t size )` |

[All operator groups](../operators.en.md)
