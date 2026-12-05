# Threads and synchronization

[All operator groups](../operators.en.md)

Group: `os\thread`.

## Libraries

- [cute_sync](#library-bundles-extra-cute-sync)
- [gb](#library-bundles-extra-gb)
- [APR](#library-platform-extra-apr)
- [APR-util](#library-platform-extra-apr-util)
- [SDL3](#library-platform-extra-sdl3)
- [tinycthread](#library-systems-tinycthread)

<a id="library-bundles-extra-cute-sync"></a>
## cute_sync

Native atomic, mutex, semaphore and thread-pool primitives for low-level integration. These C primitives are distinct from the LMX Message model.

[Library help](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3) · [Operation catalog](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx)

### Example

Read an isolated native atomic integer initialized to 42.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_bundles_extra_cute_sync\capi_1485a27592554898(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `atomic` | A correctly aligned cute\_atomic\_int\_t initialized by cute\_atomic\_set to 42; no other thread changes it during this test. |

Conditions of this example:

- Use the selected platform atomic implementation; this value test intentionally starts no threads and acquires no locks.

The example check expects: `42`.

[Example, result check and source references](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`os\thread\cute_atomic_add`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L190) | Atomically adds \`addend\` at \`atomic\` and returns the old value at \`atomic\`. `int cute_atomic_add ( cute_atomic_int_t * atomic , int addend )` |
| [`os\thread\cute_atomic_cas`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L206) | Atomically sets \`atomic\` to \`value\` if \`expected\` equals \`atomic\`. `int cute_atomic_cas ( cute_atomic_int_t * atomic , int expected , int value )` |
| [`os\thread\cute_atomic_get`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L200) | Atomically fetches the value at \`atomic\`. `int cute_atomic_get ( cute_atomic_int_t * atomic )` |
| [`os\thread\cute_atomic_ptr_cas`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L222) | Atomically sets \`atomic\` to \`value\` if \`expected\` equals \`atomic\`. `int cute_atomic_ptr_cas ( void * * atomic , void * expected , void * value )` |
| [`os\thread\cute_atomic_ptr_get`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L216) | Atomically fetches the value at \`atomic\`. `void * cute_atomic_ptr_get ( void * * atomic )` |
| [`os\thread\cute_atomic_ptr_set`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L211) | Atomically sets \`value\` at \`atomic\` and returns the old value at \`atomic\`. `void * cute_atomic_ptr_set ( void * * atomic , void * value )` |
| [`os\thread\cute_atomic_set`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L195) | Atomically sets \`value\` at \`atomic\` and returns the old value at \`atomic\`. `int cute_atomic_set ( cute_atomic_int_t * atomic , int value )` |
| [`os\thread\cute_cacheline_size`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L180) | `int cute_cacheline_size ( )` |
| [`os\thread\cute_core_count`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L175) | `int cute_core_count ( )` |
| [`os\thread\cute_cv_create`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L102) | Constructs a condition variable, used to sleep or wake threads. `cute_cv_t cute_cv_create ( )` |
| [`os\thread\cute_cv_destroy`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L121) | `void cute_cv_destroy ( cute_cv_t * cv )` |
| [`os\thread\cute_cv_wait`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L120) | Places a thread to wait on the condition variable. `int cute_cv_wait ( cute_cv_t * cv , cute_mutex_t * mutex )` |
| [`os\thread\cute_cv_wake_all`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L108) | Signals all sleeping threads to wake that are waiting on the condition variable. `int cute_cv_wake_all ( cute_cv_t * cv )` |
| [`os\thread\cute_cv_wake_one`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L114) | Signals a single thread to wake that are waiting on the condition variable. `int cute_cv_wake_one ( cute_cv_t * cv )` |
| [`os\thread\cute_lock`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L85) | `int cute_lock ( cute_mutex_t * mutex )` |
| [`os\thread\cute_mutex_create`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L80) | Creates an unlocked mutex. `cute_mutex_t cute_mutex_create ( )` |
| [`os\thread\cute_mutex_destroy`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L97) | `void cute_mutex_destroy ( cute_mutex_t * mutex )` |
| [`os\thread\cute_ram_size`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L185) | `int cute_ram_size ( )` |
| [`os\thread\cute_read_lock`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L242) | `void cute_read_lock ( cute_rw_lock_t * rw )` |
| [`os\thread\cute_read_unlock`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L247) | Undoes a single call to \`cute\_read\_lock\`. `void cute_read_unlock ( cute_rw_lock_t * rw )` |
| [`os\thread\cute_rw_lock_create`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L237) | Constructs an unlocked mutual exclusion read/write lock. `cute_rw_lock_t cute_rw_lock_create ( )` |
| [`os\thread\cute_rw_lock_destroy`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L265) | Destroys the internal semaphores, and mutex. `void cute_rw_lock_destroy ( cute_rw_lock_t * rw )` |
| [`os\thread\cute_semaphore_create`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L127) | Creates a semaphore with an initial internal value of \`initial\_count\`. `cute_semaphore_t cute_semaphore_create ( int initial_count )` |
| [`os\thread\cute_semaphore_destroy`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L148) | `void cute_semaphore_destroy ( cute_semaphore_t * semaphore )` |
| [`os\thread\cute_semaphore_post`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L133) | Automically increments the semaphore's value and then wakes a sleeping thread. `int cute_semaphore_post ( cute_semaphore_t * semaphore )` |
| [`os\thread\cute_semaphore_try`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L139) | Non-blocking version of \`cute\_semaphore\_wait\`. `int cute_semaphore_try ( cute_semaphore_t * semaphore )` |
| [`os\thread\cute_semaphore_value`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L147) | `int cute_semaphore_value ( cute_semaphore_t * semaphore )` |
| [`os\thread\cute_semaphore_wait`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L146) | Suspends the calling thread's execution unless the semaphore's value is positive. `int cute_semaphore_wait ( cute_semaphore_t * semaphore )` |
| [`os\thread\cute_thread_create`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L150) | `cute_thread_t * cute_thread_create ( cute_thread_fn func , const char * name , void * udata )` |
| [`os\thread\cute_thread_detach`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L159) | An optimization, meaning the thread will never have \`cute\_thread\_wait\` called on it. `void cute_thread_detach ( cute_thread_t * thread )` |
| [`os\thread\cute_thread_get_id`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L160) | `cute_thread_id_t cute_thread_get_id ( cute_thread_t * thread )` |
| [`os\thread\cute_thread_id`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L161) | `cute_thread_id_t cute_thread_id ( )` |
| [`os\thread\cute_thread_wait`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L169) | Waits until the thread exits (unless it has already exited), and returns the thread's return code. `int cute_thread_wait ( cute_thread_t * thread )` |
| [`os\thread\cute_threadpool_add_task`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L286) | `void cute_threadpool_add_task ( cute_threadpool_t * pool , void ( * func ) ( void * ) , void * param )` |
| [`os\thread\cute_threadpool_create`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L279) | Constructs a threadpool containing \`thread\_count\`, useful for implementing job/task systems. \`mem\_ctx\` can be NULL, and is used for custom allocation purposes. `cute_threadpool_t * cute_threadpool_create ( int thread_count , void * mem_ctx )` |
| [`os\thread\cute_threadpool_destroy`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L302) | Cleans up all resources created from \`cute\_threadpool\_create\`. `void cute_threadpool_destroy ( cute_threadpool_t * pool )` |
| [`os\thread\cute_threadpool_kick`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L297) | Wakes internal threads to perform tasks and immediately returns. `void cute_threadpool_kick ( cute_threadpool_t * pool )` |
| [`os\thread\cute_threadpool_kick_and_wait`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L292) | Wakes internal threads to perform tasks, and waits for all tasks to complete before returning. `void cute_threadpool_kick_and_wait ( cute_threadpool_t * pool )` |
| [`os\thread\cute_trylock`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L96) | Attempts to lock the mutex without blocking. `int cute_trylock ( cute_mutex_t * mutex )` |
| [`os\thread\cute_unlock`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L90) | `int cute_unlock ( cute_mutex_t * mutex )` |
| [`os\thread\cute_write_lock`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L255) | `void cute_write_lock ( cute_rw_lock_t * rw )` |
| [`os\thread\cute_write_unlock`](../../third_party/lmx_c99_compact/vendor/cute_headers/cute_sync.h#L260) | Undoes a single call to \`cute\_write\_lock\`. `void cute_write_unlock ( cute_rw_lock_t * rw )` |

<a id="library-bundles-extra-gb"></a>
## gb

C utilities covering memory, strings, containers and platform services. Use the exact platform profile and each returned allocation owner.

[Library help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) · [Operation catalog](../../docs/core_catalog/catalog/bundles_extra_gb.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`os\thread\gb_atomic32_compare_exchange`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L879) | `GB_DEF i32 gb_atomic32_compare_exchange ( gbAtomic32 volatile * a , i32 expected , i32 desired )` |
| [`os\thread\gb_atomic32_exchanged`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L880) | `GB_DEF i32 gb_atomic32_exchanged ( gbAtomic32 volatile * a , i32 desired )` |
| [`os\thread\gb_atomic32_fetch_add`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L881) | `GB_DEF i32 gb_atomic32_fetch_add ( gbAtomic32 volatile * a , i32 operand )` |
| [`os\thread\gb_atomic32_fetch_and`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L882) | `GB_DEF i32 gb_atomic32_fetch_and ( gbAtomic32 volatile * a , i32 operand )` |
| [`os\thread\gb_atomic32_fetch_or`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L883) | `GB_DEF i32 gb_atomic32_fetch_or ( gbAtomic32 volatile * a , i32 operand )` |
| [`os\thread\gb_atomic32_load`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L877) | `GB_DEF i32 gb_atomic32_load ( gbAtomic32 const volatile * a )` |
| [`os\thread\gb_atomic32_spin_lock`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L884) | `GB_DEF b32 gb_atomic32_spin_lock ( gbAtomic32 volatile * a , isize time_out )` |
| [`os\thread\gb_atomic32_spin_unlock`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L885) | `GB_DEF void gb_atomic32_spin_unlock ( gbAtomic32 volatile * a )` |
| [`os\thread\gb_atomic32_store`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L878) | `GB_DEF void gb_atomic32_store ( gbAtomic32 volatile * a , i32 value )` |
| [`os\thread\gb_atomic32_try_acquire_lock`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L886) | `GB_DEF b32 gb_atomic32_try_acquire_lock ( gbAtomic32 volatile * a )` |
| [`os\thread\gb_atomic64_compare_exchange`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L891) | `GB_DEF i64 gb_atomic64_compare_exchange ( gbAtomic64 volatile * a , i64 expected , i64 desired )` |
| [`os\thread\gb_atomic64_exchanged`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L892) | `GB_DEF i64 gb_atomic64_exchanged ( gbAtomic64 volatile * a , i64 desired )` |
| [`os\thread\gb_atomic64_fetch_add`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L893) | `GB_DEF i64 gb_atomic64_fetch_add ( gbAtomic64 volatile * a , i64 operand )` |
| [`os\thread\gb_atomic64_fetch_and`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L894) | `GB_DEF i64 gb_atomic64_fetch_and ( gbAtomic64 volatile * a , i64 operand )` |
| [`os\thread\gb_atomic64_fetch_or`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L895) | `GB_DEF i64 gb_atomic64_fetch_or ( gbAtomic64 volatile * a , i64 operand )` |
| [`os\thread\gb_atomic64_load`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L889) | `GB_DEF i64 gb_atomic64_load ( gbAtomic64 const volatile * a )` |
| [`os\thread\gb_atomic64_spin_lock`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L896) | `GB_DEF b32 gb_atomic64_spin_lock ( gbAtomic64 volatile * a , isize time_out )` |
| [`os\thread\gb_atomic64_spin_unlock`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L897) | `GB_DEF void gb_atomic64_spin_unlock ( gbAtomic64 volatile * a )` |
| [`os\thread\gb_atomic64_store`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L890) | `GB_DEF void gb_atomic64_store ( gbAtomic64 volatile * a , i64 value )` |
| [`os\thread\gb_atomic64_try_acquire_lock`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L898) | `GB_DEF b32 gb_atomic64_try_acquire_lock ( gbAtomic64 volatile * a )` |
| [`os\thread\gb_atomic_ptr_compare_exchange`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L903) | `GB_DEF void * gb_atomic_ptr_compare_exchange ( gbAtomicPtr volatile * a , void * expected , void * desired )` |
| [`os\thread\gb_atomic_ptr_exchanged`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L904) | `GB_DEF void * gb_atomic_ptr_exchanged ( gbAtomicPtr volatile * a , void * desired )` |
| [`os\thread\gb_atomic_ptr_fetch_add`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L905) | `GB_DEF void * gb_atomic_ptr_fetch_add ( gbAtomicPtr volatile * a , void * operand )` |
| [`os\thread\gb_atomic_ptr_fetch_and`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L906) | `GB_DEF void * gb_atomic_ptr_fetch_and ( gbAtomicPtr volatile * a , void * operand )` |
| [`os\thread\gb_atomic_ptr_fetch_or`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L907) | `GB_DEF void * gb_atomic_ptr_fetch_or ( gbAtomicPtr volatile * a , void * operand )` |
| [`os\thread\gb_atomic_ptr_load`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L901) | `GB_DEF void * gb_atomic_ptr_load ( gbAtomicPtr const volatile * a )` |
| [`os\thread\gb_atomic_ptr_spin_lock`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L908) | `GB_DEF b32 gb_atomic_ptr_spin_lock ( gbAtomicPtr volatile * a , isize time_out )` |
| [`os\thread\gb_atomic_ptr_spin_unlock`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L909) | `GB_DEF void gb_atomic_ptr_spin_unlock ( gbAtomicPtr volatile * a )` |
| [`os\thread\gb_atomic_ptr_store`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L902) | `GB_DEF void gb_atomic_ptr_store ( gbAtomicPtr volatile * a , void * value )` |
| [`os\thread\gb_atomic_ptr_try_acquire_lock`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L910) | `GB_DEF b32 gb_atomic_ptr_try_acquire_lock ( gbAtomicPtr volatile * a )` |
| [`os\thread\gb_mutex_destroy`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L948) | `GB_DEF void gb_mutex_destroy ( gbMutex * m )` |
| [`os\thread\gb_mutex_init`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L947) | `GB_DEF void gb_mutex_init ( gbMutex * m )` |
| [`os\thread\gb_mutex_lock`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L949) | `GB_DEF void gb_mutex_lock ( gbMutex * m )` |
| [`os\thread\gb_mutex_try_lock`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L950) | `GB_DEF b32 gb_mutex_try_lock ( gbMutex * m )` |
| [`os\thread\gb_mutex_unlock`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L951) | `GB_DEF void gb_mutex_unlock ( gbMutex * m )` |
| [`os\thread\gb_semaphore_destroy`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L931) | `GB_DEF void gb_semaphore_destroy ( gbSemaphore * s )` |
| [`os\thread\gb_semaphore_init`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L930) | `GB_DEF void gb_semaphore_init ( gbSemaphore * s )` |
| [`os\thread\gb_semaphore_post`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L932) | `GB_DEF void gb_semaphore_post ( gbSemaphore * s , i32 count )` |
| [`os\thread\gb_semaphore_release`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L933) | `GB_DEF void gb_semaphore_release ( gbSemaphore * s )` |
| [`os\thread\gb_semaphore_wait`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L934) | `GB_DEF void gb_semaphore_wait ( gbSemaphore * s )` |
| [`os\thread\gb_sync_destroy`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1011) | `GB_DEF void gb_sync_destroy ( gbSync * s )` |
| [`os\thread\gb_sync_init`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1010) | `GB_DEF void gb_sync_init ( gbSync * s )` |
| [`os\thread\gb_sync_reach`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1014) | `GB_DEF i32 gb_sync_reach ( gbSync * s )` |
| [`os\thread\gb_sync_reach_and_wait`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1015) | `GB_DEF void gb_sync_reach_and_wait ( gbSync * s )` |
| [`os\thread\gb_sync_release`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1013) | `GB_DEF void gb_sync_release ( gbSync * s )` |
| [`os\thread\gb_sync_set_target`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L1012) | `GB_DEF void gb_sync_set_target ( gbSync * s , i32 count )` |
| [`os\thread\gb_thread_current_id`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L994) | `GB_DEF u32 gb_thread_current_id ( void )` |
| [`os\thread\gb_thread_destroy`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L989) | `GB_DEF void gb_thread_destroy ( gbThread * t )` |
| [`os\thread\gb_thread_init`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L988) | `GB_DEF void gb_thread_init ( gbThread * t )` |
| [`os\thread\gb_thread_is_running`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L993) | `GB_DEF b32 gb_thread_is_running ( gbThread const * t )` |
| [`os\thread\gb_thread_join`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L992) | `GB_DEF void gb_thread_join ( gbThread * t )` |
| [`os\thread\gb_thread_set_name`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L995) | `GB_DEF void gb_thread_set_name ( gbThread * t , char const * name )` |
| [`os\thread\gb_thread_start`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L990) | `GB_DEF void gb_thread_start ( gbThread * t , gbThreadProc * proc , void * data )` |
| [`os\thread\gb_thread_start_with_stack`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L991) | `GB_DEF void gb_thread_start_with_stack ( gbThread * t , gbThreadProc * proc , void * data , isize stack_size )` |

<a id="library-platform-extra-apr"></a>
## APR

Apache Portable Runtime provides pools, collections and operating-system abstractions. Hash tables belong to a pool.

[Library help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_apr.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `apr_atomic.h`

| Operation | Reference and C signature |
| --- | --- |
| [`os\thread\apr_atomic_add32`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L74) | atomically add 'val' to an apr\_uint32\_t `APR_DECLARE ( apr_uint32_t ) apr_atomic_add32 ( volatile apr_uint32_t * mem , apr_uint32_t val )` |
| [`os\thread\apr_atomic_add64`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L141) | atomically add 'val' to an apr\_uint64\_t `APR_DECLARE ( apr_uint64_t ) apr_atomic_add64 ( volatile apr_uint64_t * mem , apr_uint64_t val )` |
| [`os\thread\apr_atomic_cas32`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L105) | compare an apr\_uint32\_t's value with 'cmp'. `APR_DECLARE ( apr_uint32_t ) apr_atomic_cas32 ( volatile apr_uint32_t * mem , apr_uint32_t with , apr_uint32_t cmp )` |
| [`os\thread\apr_atomic_cas64`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L172) | compare an apr\_uint64\_t's value with 'cmp'. `APR_DECLARE ( apr_uint64_t ) apr_atomic_cas64 ( volatile apr_uint64_t * mem , apr_uint64_t with , apr_uint64_t cmp )` |
| [`os\thread\apr_atomic_casptr`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L191) | compare the pointer's value with cmp. `APR_DECLARE ( void * ) apr_atomic_casptr ( volatile void * * mem , void * with , const void * cmp )` |
| [`os\thread\apr_atomic_dec32`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L95) | atomically decrement an apr\_uint32\_t by 1 `APR_DECLARE ( int ) apr_atomic_dec32 ( volatile apr_uint32_t * mem )` |
| [`os\thread\apr_atomic_dec64`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L162) | atomically decrement an apr\_uint64\_t by 1 `APR_DECLARE ( int ) apr_atomic_dec64 ( volatile apr_uint64_t * mem )` |
| [`os\thread\apr_atomic_inc32`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L88) | atomically increment an apr\_uint32\_t by 1 `APR_DECLARE ( apr_uint32_t ) apr_atomic_inc32 ( volatile apr_uint32_t * mem )` |
| [`os\thread\apr_atomic_inc64`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L155) | atomically increment an apr\_uint64\_t by 1 `APR_DECLARE ( apr_uint64_t ) apr_atomic_inc64 ( volatile apr_uint64_t * mem )` |
| [`os\thread\apr_atomic_init`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L47) | this function is required on some platforms to initialize the atomic operation's internal structures `APR_DECLARE ( apr_status_t ) apr_atomic_init ( apr_pool_t * p )` |
| [`os\thread\apr_atomic_read32`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L59) | atomically read an apr\_uint32\_t from memory `APR_DECLARE ( apr_uint32_t ) apr_atomic_read32 ( volatile apr_uint32_t * mem )` |
| [`os\thread\apr_atomic_read64`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L126) | atomically read an apr\_uint64\_t from memory `APR_DECLARE ( apr_uint64_t ) apr_atomic_read64 ( volatile apr_uint64_t * mem )` |
| [`os\thread\apr_atomic_set32`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L66) | atomically set an apr\_uint32\_t in memory `APR_DECLARE ( void ) apr_atomic_set32 ( volatile apr_uint32_t * mem , apr_uint32_t val )` |
| [`os\thread\apr_atomic_set64`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L133) | atomically set an apr\_uint64\_t in memory `APR_DECLARE ( void ) apr_atomic_set64 ( volatile apr_uint64_t * mem , apr_uint64_t val )` |
| [`os\thread\apr_atomic_sub32`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L81) | atomically subtract 'val' from an apr\_uint32\_t `APR_DECLARE ( void ) apr_atomic_sub32 ( volatile apr_uint32_t * mem , apr_uint32_t val )` |
| [`os\thread\apr_atomic_sub64`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L148) | atomically subtract 'val' from an apr\_uint64\_t `APR_DECLARE ( void ) apr_atomic_sub64 ( volatile apr_uint64_t * mem , apr_uint64_t val )` |
| [`os\thread\apr_atomic_xchg32`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L114) | exchange an apr\_uint32\_t's value with 'val'. `APR_DECLARE ( apr_uint32_t ) apr_atomic_xchg32 ( volatile apr_uint32_t * mem , apr_uint32_t val )` |
| [`os\thread\apr_atomic_xchg64`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L181) | exchange an apr\_uint64\_t's value with 'val'. `APR_DECLARE ( apr_uint64_t ) apr_atomic_xchg64 ( volatile apr_uint64_t * mem , apr_uint64_t val )` |
| [`os\thread\apr_atomic_xchgptr`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_atomic.h#L199) | exchange a pair of pointer values `APR_DECLARE ( void * ) apr_atomic_xchgptr ( volatile void * * mem , void * with )` |

#### `apr_global_mutex.h`

| Operation | Reference and C signature |
| --- | --- |
| [`os\thread\apr_global_mutex_child_init`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L92) | Re-open a mutex in a child process. `APR_DECLARE ( apr_status_t ) apr_global_mutex_child_init ( apr_global_mutex_t * * mutex , const char * fname , apr_pool_t * pool )` |
| [`os\thread\apr_global_mutex_create`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L76) | Create and initialize a mutex that can be used to synchronize both processes and threads. `APR_DECLARE ( apr_status_t ) apr_global_mutex_create ( apr_global_mutex_t * * mutex , const char * fname , apr_lockmech_e mech , apr_pool_t * pool )` |
| [`os\thread\apr_global_mutex_destroy`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L134) | Destroy the mutex and free the memory associated with the lock. `APR_DECLARE ( apr_status_t ) apr_global_mutex_destroy ( apr_global_mutex_t * mutex )` |
| [`os\thread\apr_global_mutex_lock`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L102) | Acquire the lock for the given mutex. `APR_DECLARE ( apr_status_t ) apr_global_mutex_lock ( apr_global_mutex_t * mutex )` |
| [`os\thread\apr_global_mutex_lockfile`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L140) | `APR_DECLARE ( const char * ) apr_global_mutex_lockfile ( apr_global_mutex_t * mutex )` |
| [`os\thread\apr_global_mutex_mech`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L147) | Get the mechanism of the mutex, as it relates to the actual method used for the underlying apr\_proc\_mutex\_t. `APR_DECLARE ( apr_lockmech_e ) apr_global_mutex_mech ( apr_global_mutex_t * mutex )` |
| [`os\thread\apr_global_mutex_name`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L154) | Get the mechanism's name of the mutex, as it relates to the actual method used for the underlying apr\_proc\_mutex\_t. `APR_DECLARE ( const char * ) apr_global_mutex_name ( apr_global_mutex_t * mutex )` |
| [`os\thread\apr_global_mutex_timedlock`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L121) | Attempt to acquire the lock for the given mutex until timeout expires. `APR_DECLARE ( apr_status_t ) apr_global_mutex_timedlock ( apr_global_mutex_t * mutex , apr_interval_time_t timeout )` |
| [`os\thread\apr_global_mutex_trylock`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L111) | Attempt to acquire the lock for the given mutex. `APR_DECLARE ( apr_status_t ) apr_global_mutex_trylock ( apr_global_mutex_t * mutex )` |
| [`os\thread\apr_global_mutex_unlock`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_global_mutex.h#L128) | Release the lock for the given mutex. `APR_DECLARE ( apr_status_t ) apr_global_mutex_unlock ( apr_global_mutex_t * mutex )` |

#### `apr_proc_mutex.h`

| Operation | Reference and C signature |
| --- | --- |
| [`os\thread\apr_proc_mutex_child_init`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L98) | Re-open a mutex in a child process. `APR_DECLARE ( apr_status_t ) apr_proc_mutex_child_init ( apr_proc_mutex_t * * mutex , const char * fname , apr_pool_t * pool )` |
| [`os\thread\apr_proc_mutex_cleanup`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L147) | Destroy the mutex and free the memory associated with the lock. `APR_DECLARE ( apr_status_t ) apr_proc_mutex_cleanup ( void * mutex )` |
| [`os\thread\apr_proc_mutex_create`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L82) | Create and initialize a mutex that can be used to synchronize processes. `APR_DECLARE ( apr_status_t ) apr_proc_mutex_create ( apr_proc_mutex_t * * mutex , const char * fname , apr_lockmech_e mech , apr_pool_t * pool )` |
| [`os\thread\apr_proc_mutex_defname`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L173) | Display the name of the default mutex: APR\_LOCK\_DEFAULT `APR_DECLARE ( const char * ) apr_proc_mutex_defname ( void )` |
| [`os\thread\apr_proc_mutex_destroy`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L139) | Destroy the mutex and free the memory associated with the lock. `APR_DECLARE ( apr_status_t ) apr_proc_mutex_destroy ( apr_proc_mutex_t * mutex )` |
| [`os\thread\apr_proc_mutex_lock`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L107) | Acquire the lock for the given mutex. `APR_DECLARE ( apr_status_t ) apr_proc_mutex_lock ( apr_proc_mutex_t * mutex )` |
| [`os\thread\apr_proc_mutex_lockfile`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L154) | `APR_DECLARE ( const char * ) apr_proc_mutex_lockfile ( apr_proc_mutex_t * mutex )` |
| [`os\thread\apr_proc_mutex_mech`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L161) | Get the mechanism of the mutex, as it relates to the actual method used for the underlying apr\_proc\_mutex\_t. `APR_DECLARE ( apr_lockmech_e ) apr_proc_mutex_mech ( apr_proc_mutex_t * mutex )` |
| [`os\thread\apr_proc_mutex_name`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L168) | Get the mechanism's name of the mutex, as it relates to the actual method used for the underlying apr\_proc\_mutex\_t. `APR_DECLARE ( const char * ) apr_proc_mutex_name ( apr_proc_mutex_t * mutex )` |
| [`os\thread\apr_proc_mutex_timedlock`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L126) | Attempt to acquire the lock for the given mutex until timeout expires. `APR_DECLARE ( apr_status_t ) apr_proc_mutex_timedlock ( apr_proc_mutex_t * mutex , apr_interval_time_t timeout )` |
| [`os\thread\apr_proc_mutex_trylock`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L116) | Attempt to acquire the lock for the given mutex. `APR_DECLARE ( apr_status_t ) apr_proc_mutex_trylock ( apr_proc_mutex_t * mutex )` |
| [`os\thread\apr_proc_mutex_unlock`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_proc_mutex.h#L133) | Release the lock for the given mutex. `APR_DECLARE ( apr_status_t ) apr_proc_mutex_unlock ( apr_proc_mutex_t * mutex )` |

#### `apr_signal.h`

| Operation | Reference and C signature |
| --- | --- |
| [`os\thread\apr_signal`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L64) | Set the signal handler function for a given signal `APR_DECLARE ( apr_sigfunc_t * ) apr_signal ( int signo , apr_sigfunc_t * func )` |
| [`os\thread\apr_signal_block`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L94) | Block the delivery of a particular signal `APR_DECLARE ( apr_status_t ) apr_signal_block ( int signum )` |
| [`os\thread\apr_signal_description_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L80) | Get the description for a specific signal number `APR_DECLARE ( const char * ) apr_signal_description_get ( int signum )` |
| [`os\thread\apr_signal_init`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L87) | `void apr_signal_init ( apr_pool_t * pglobal )` |
| [`os\thread\apr_signal_unblock`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_signal.h#L101) | Enable the delivery of a particular signal `APR_DECLARE ( apr_status_t ) apr_signal_unblock ( int signum )` |

#### `apr_thread_cond.h`

| Operation | Reference and C signature |
| --- | --- |
| [`os\thread\apr_thread_cond_broadcast`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L117) | Signals all threads blocking on the given condition variable. `APR_DECLARE ( apr_status_t ) apr_thread_cond_broadcast ( apr_thread_cond_t * cond )` |
| [`os\thread\apr_thread_cond_create`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L59) | Create and initialize a condition variable that can be used to signal and schedule threads in a single process. `APR_DECLARE ( apr_status_t ) apr_thread_cond_create ( apr_thread_cond_t * * cond , apr_pool_t * pool )` |
| [`os\thread\apr_thread_cond_destroy`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L123) | Destroy the condition variable and free the associated memory. `APR_DECLARE ( apr_status_t ) apr_thread_cond_destroy ( apr_thread_cond_t * cond )` |
| [`os\thread\apr_thread_cond_signal`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L108) | Signals a single thread, if one exists, that is blocking on the given condition variable. `APR_DECLARE ( apr_status_t ) apr_thread_cond_signal ( apr_thread_cond_t * cond )` |
| [`os\thread\apr_thread_cond_timedwait`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L96) | Put the active calling thread to sleep until signaled to wake up or the timeout is reached. `APR_DECLARE ( apr_status_t ) apr_thread_cond_timedwait ( apr_thread_cond_t * cond , apr_thread_mutex_t * mutex , apr_interval_time_t timeout )` |
| [`os\thread\apr_thread_cond_wait`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_cond.h#L77) | Put the active calling thread to sleep until signaled to wake up. `APR_DECLARE ( apr_status_t ) apr_thread_cond_wait ( apr_thread_cond_t * cond , apr_thread_mutex_t * mutex )` |

#### `apr_thread_mutex.h`

| Operation | Reference and C signature |
| --- | --- |
| [`os\thread\apr_thread_mutex_create`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L67) | Create and initialize a mutex that can be used to synchronize threads. `APR_DECLARE ( apr_status_t ) apr_thread_mutex_create ( apr_thread_mutex_t * * mutex , unsigned int flags , apr_pool_t * pool )` |
| [`os\thread\apr_thread_mutex_destroy`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L107) | Destroy the mutex and free the memory associated with the lock. `APR_DECLARE ( apr_status_t ) apr_thread_mutex_destroy ( apr_thread_mutex_t * mutex )` |
| [`os\thread\apr_thread_mutex_lock`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L75) | Acquire the lock for the given mutex. `APR_DECLARE ( apr_status_t ) apr_thread_mutex_lock ( apr_thread_mutex_t * mutex )` |
| [`os\thread\apr_thread_mutex_timedlock`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L94) | Attempt to acquire the lock for the given mutex until timeout expires. `APR_DECLARE ( apr_status_t ) apr_thread_mutex_timedlock ( apr_thread_mutex_t * mutex , apr_interval_time_t timeout )` |
| [`os\thread\apr_thread_mutex_trylock`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L84) | Attempt to acquire the lock for the given mutex. `APR_DECLARE ( apr_status_t ) apr_thread_mutex_trylock ( apr_thread_mutex_t * mutex )` |
| [`os\thread\apr_thread_mutex_unlock`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_mutex.h#L101) | Release the lock for the given mutex. `APR_DECLARE ( apr_status_t ) apr_thread_mutex_unlock ( apr_thread_mutex_t * mutex )` |

#### `apr_thread_proc.h`

| Operation | Reference and C signature |
| --- | --- |
| [`os\thread\apr_pool_note_subprocess`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L800) | Register a process to be killed when a pool dies. `APR_DECLARE ( void ) apr_pool_note_subprocess ( apr_pool_t * a , apr_proc_t * proc , apr_kill_conditions_e how )` |
| [`os\thread\apr_proc_create`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L623) | Create a new process and execute a new program within that process. `APR_DECLARE ( apr_status_t ) apr_proc_create ( apr_proc_t * new_proc , const char * progname , const char * const * args , const char * const * env , apr_procattr_t * attr , apr_pool_t * pool )` |
| [`os\thread\apr_proc_detach`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L701) | Detach the process from the controlling terminal. `APR_DECLARE ( apr_status_t ) apr_proc_detach ( int daemonize )` |
| [`os\thread\apr_proc_fork`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L604) | This is currently the only non-portable call in APR. `APR_DECLARE ( apr_status_t ) apr_proc_fork ( apr_proc_t * proc , apr_pool_t * cont )` |
| [`os\thread\apr_proc_kill`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L785) | `APR_DECLARE ( apr_status_t ) apr_proc_kill ( apr_proc_t * proc , int sig )` |
| [`os\thread\apr_proc_other_child_alert`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L758) | Notify the maintenance callback of a registered other child process that application has detected an event, such as death. `APR_DECLARE ( apr_status_t ) apr_proc_other_child_alert ( apr_proc_t * proc , int reason , int status )` |
| [`os\thread\apr_proc_other_child_refresh`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L769) | Test one specific other child processes and invoke the maintenance callback with the appropriate reason code, if still running, or the appropriate reason code if the process is no longer healthy. `APR_DECLARE ( void ) apr_proc_other_child_refresh ( apr_other_child_rec_t * ocr , int reason )` |
| [`os\thread\apr_proc_other_child_refresh_all`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L778) | Test all registered other child processes and invoke the maintenance callback with the appropriate reason code, if still running, or the appropriate reason code if the process is no longer healthy. `APR_DECLARE ( void ) apr_proc_other_child_refresh_all ( int reason )` |
| [`os\thread\apr_proc_other_child_register`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L720) | Register an other\_child -- a child associated to its registered maintence callback. `APR_DECLARE ( void ) apr_proc_other_child_register ( apr_proc_t * proc , void ( * maintenance ) ( int reason , void * , int status ) , void * data , apr_file_t * write_fd , apr_pool_t * p )` |
| [`os\thread\apr_proc_other_child_unregister`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L736) | Stop watching the specified other child. `APR_DECLARE ( void ) apr_proc_other_child_unregister ( void * data )` |
| [`os\thread\apr_proc_wait`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L656) | Wait for a child process to die `APR_DECLARE ( apr_status_t ) apr_proc_wait ( apr_proc_t * proc , int * exitcode , apr_exit_why_e * exitwhy , apr_wait_how_e waithow )` |
| [`os\thread\apr_proc_wait_all_procs`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L686) | Wait for any current child process to die and return information about that child. `APR_DECLARE ( apr_status_t ) apr_proc_wait_all_procs ( apr_proc_t * proc , int * exitcode , apr_exit_why_e * exitwhy , apr_wait_how_e waithow , apr_pool_t * p )` |
| [`os\thread\apr_procattr_addrspace_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L559) | Determine if the child should start in its own address space or using the current one from its parent `APR_DECLARE ( apr_status_t ) apr_procattr_addrspace_set ( apr_procattr_t * attr , apr_int32_t addrspace )` |
| [`os\thread\apr_procattr_child_err_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L469) | Set the child\_err and parent\_err values to existing apr\_file\_t values. `APR_DECLARE ( apr_status_t ) apr_procattr_child_err_set ( struct apr_procattr_t * attr , apr_file_t * child_err , apr_file_t * parent_err )` |
| [`os\thread\apr_procattr_child_errfn_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L534) | Specify an error function to be called in the child process if APR encounters an error in the child prior to running the specified program. `APR_DECLARE ( apr_status_t ) apr_procattr_child_errfn_set ( apr_procattr_t * attr , apr_child_errfn_t * errfn )` |
| [`os\thread\apr_procattr_child_in_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L435) | Set the child\_in and/or parent\_in values to existing apr\_file\_t values. `APR_DECLARE ( apr_status_t ) apr_procattr_child_in_set ( struct apr_procattr_t * attr , apr_file_t * child_in , apr_file_t * parent_in )` |
| [`os\thread\apr_procattr_child_out_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L452) | Set the child\_out and parent\_out values to existing apr\_file\_t values. `APR_DECLARE ( apr_status_t ) apr_procattr_child_out_set ( struct apr_procattr_t * attr , apr_file_t * child_out , apr_file_t * parent_out )` |
| [`os\thread\apr_procattr_cmdtype_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L494) | Set what type of command the child process will call. `APR_DECLARE ( apr_status_t ) apr_procattr_cmdtype_set ( apr_procattr_t * attr , apr_cmdtype_e cmd )` |
| [`os\thread\apr_procattr_create`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L399) | Create and initialize a new procattr variable `APR_DECLARE ( apr_status_t ) apr_procattr_create ( apr_procattr_t * * new_attr , apr_pool_t * cont )` |
| [`os\thread\apr_procattr_detach_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L502) | Determine if the child should start in detached state. `APR_DECLARE ( apr_status_t ) apr_procattr_detach_set ( apr_procattr_t * attr , apr_int32_t detach )` |
| [`os\thread\apr_procattr_dir_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L480) | Set which directory the child process should start executing in. `APR_DECLARE ( apr_status_t ) apr_procattr_dir_set ( apr_procattr_t * attr , const char * dir )` |
| [`os\thread\apr_procattr_error_check_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L549) | Specify that apr\_proc\_create() should do whatever it can to report failures to the caller of apr\_proc\_create(), rather than find out in the child. `APR_DECLARE ( apr_status_t ) apr_procattr_error_check_set ( apr_procattr_t * attr , apr_int32_t chk )` |
| [`os\thread\apr_procattr_group_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L579) | Set the group used for running process `APR_DECLARE ( apr_status_t ) apr_procattr_group_set ( apr_procattr_t * attr , const char * groupname )` |
| [`os\thread\apr_procattr_io_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L416) | Determine if any of stdin, stdout, or stderr should be linked to pipes when starting a child process. `APR_DECLARE ( apr_status_t ) apr_procattr_io_set ( apr_procattr_t * attr , apr_int32_t in , apr_int32_t out , apr_int32_t err )` |
| [`os\thread\apr_procattr_limit_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L518) | Set the Resource Utilization limits when starting a new process. `APR_DECLARE ( apr_status_t ) apr_procattr_limit_set ( apr_procattr_t * attr , apr_int32_t what , struct rlimit * limit )` |
| [`os\thread\apr_procattr_perms_set_register`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L590) | Register permission set function `APR_DECLARE ( apr_status_t ) apr_procattr_perms_set_register ( apr_procattr_t * attr , apr_perms_setfn_t * perms_set_fn , void * data , apr_fileperms_t perms )` |
| [`os\thread\apr_procattr_user_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L570) | Set the username used for running process `APR_DECLARE ( apr_status_t ) apr_procattr_user_set ( apr_procattr_t * attr , const char * username , const char * password )` |
| [`os\thread\apr_setup_signal_thread`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L811) | Setup the process for a single thread to be used for all signal handling. `APR_DECLARE ( apr_status_t ) apr_setup_signal_thread ( void )` |
| [`os\thread\apr_signal_thread`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L827) | `APR_DECLARE ( apr_status_t ) apr_signal_thread ( int ( * signal_handler ) ( int signum ) )` |
| [`os\thread\apr_thread_create`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L267) | Create a new thread of execution `APR_DECLARE ( apr_status_t ) apr_thread_create ( apr_thread_t * * new_thread , apr_threadattr_t * attr , apr_thread_start_t func , void * data , apr_pool_t * cont )` |
| [`os\thread\apr_thread_data_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L326) | `APR_DECLARE ( apr_status_t ) apr_thread_data_get ( void * * data , const char * key , apr_thread_t * thread )` |
| [`os\thread\apr_thread_data_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L336) | Set user data associated with the current thread. `APR_DECLARE ( apr_status_t ) apr_thread_data_set ( void * data , const char * key , apr_status_t ( * cleanup ) ( void * ) , apr_thread_t * thread )` |
| [`os\thread\apr_thread_detach`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L318) | `APR_DECLARE ( apr_status_t ) apr_thread_detach ( apr_thread_t * thd )` |
| [`os\thread\apr_thread_exit`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L277) | stop the current thread `APR_DECLARE ( apr_status_t ) apr_thread_exit ( apr_thread_t * thd , apr_status_t retval )` |
| [`os\thread\apr_thread_join`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L285) | block until the desired thread stops executing. `APR_DECLARE ( apr_status_t ) apr_thread_join ( apr_status_t * retval , apr_thread_t * thd )` |
| [`os\thread\apr_thread_once`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L311) | Run the specified function one time, regardless of how many threads call it. `APR_DECLARE ( apr_status_t ) apr_thread_once ( apr_thread_once_t * control , void ( * func ) ( void ) )` |
| [`os\thread\apr_thread_once_init`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L299) | Initialize the control variable for apr\_thread\_once. `APR_DECLARE ( apr_status_t ) apr_thread_once_init ( apr_thread_once_t * * control , apr_pool_t * p )` |
| [`os\thread\apr_thread_yield`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L291) | force the current thread to yield the processor `APR_DECLARE ( void ) apr_thread_yield ( void )` |
| [`os\thread\apr_threadattr_create`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L219) | Create and initialize a new threadattr variable `APR_DECLARE ( apr_status_t ) apr_threadattr_create ( apr_threadattr_t * * new_attr , apr_pool_t * cont )` |
| [`os\thread\apr_threadattr_detach_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L236) | Get the detach state for this threadattr. `APR_DECLARE ( apr_status_t ) apr_threadattr_detach_get ( apr_threadattr_t * attr )` |
| [`os\thread\apr_threadattr_detach_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L227) | Set if newly created threads should be created in detached state. `APR_DECLARE ( apr_status_t ) apr_threadattr_detach_set ( apr_threadattr_t * attr , apr_int32_t on )` |
| [`os\thread\apr_threadattr_guardsize_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L256) | Set the stack guard area size of newly created threads. `APR_DECLARE ( apr_status_t ) apr_threadattr_guardsize_set ( apr_threadattr_t * attr , apr_size_t guardsize )` |
| [`os\thread\apr_threadattr_stacksize_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L243) | Set the stack size of newly created threads. `APR_DECLARE ( apr_status_t ) apr_threadattr_stacksize_set ( apr_threadattr_t * attr , apr_size_t stacksize )` |
| [`os\thread\apr_threadkey_data_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L378) | `APR_DECLARE ( apr_status_t ) apr_threadkey_data_get ( void * * data , const char * key , apr_threadkey_t * threadkey )` |
| [`os\thread\apr_threadkey_data_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L388) | `APR_DECLARE ( apr_status_t ) apr_threadkey_data_set ( void * data , const char * key , apr_status_t ( * cleanup ) ( void * ) , apr_threadkey_t * threadkey )` |
| [`os\thread\apr_threadkey_private_create`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L346) | `APR_DECLARE ( apr_status_t ) apr_threadkey_private_create ( apr_threadkey_t * * key , void ( * dest ) ( void * ) , apr_pool_t * cont )` |
| [`os\thread\apr_threadkey_private_delete`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L370) | `APR_DECLARE ( apr_status_t ) apr_threadkey_private_delete ( apr_threadkey_t * key )` |
| [`os\thread\apr_threadkey_private_get`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L355) | `APR_DECLARE ( apr_status_t ) apr_threadkey_private_get ( void * * new_mem , apr_threadkey_t * key )` |
| [`os\thread\apr_threadkey_private_set`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_proc.h#L363) | `APR_DECLARE ( apr_status_t ) apr_threadkey_private_set ( void * priv , apr_threadkey_t * key )` |

#### `apr_thread_rwlock.h`

| Operation | Reference and C signature |
| --- | --- |
| [`os\thread\apr_thread_rwlock_create`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L60) | Create and initialize a read-write lock that can be used to synchronize threads. `APR_DECLARE ( apr_status_t ) apr_thread_rwlock_create ( apr_thread_rwlock_t * * rwlock , apr_pool_t * pool )` |
| [`os\thread\apr_thread_rwlock_destroy`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L113) | Destroy the read-write lock and free the associated memory. `APR_DECLARE ( apr_status_t ) apr_thread_rwlock_destroy ( apr_thread_rwlock_t * rwlock )` |
| [`os\thread\apr_thread_rwlock_rdlock`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L68) | Acquire a shared-read lock on the given read-write lock. `APR_DECLARE ( apr_status_t ) apr_thread_rwlock_rdlock ( apr_thread_rwlock_t * rwlock )` |
| [`os\thread\apr_thread_rwlock_tryrdlock`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L80) | Attempt to acquire the shared-read lock on the given read-write lock. `APR_DECLARE ( apr_status_t ) apr_thread_rwlock_tryrdlock ( apr_thread_rwlock_t * rwlock )` |
| [`os\thread\apr_thread_rwlock_trywrlock`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L100) | Attempt to acquire the exclusive-write lock on the given read-write lock. `APR_DECLARE ( apr_status_t ) apr_thread_rwlock_trywrlock ( apr_thread_rwlock_t * rwlock )` |
| [`os\thread\apr_thread_rwlock_unlock`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L107) | Release either the read or write lock currently held by the calling thread associated with the given read-write lock. `APR_DECLARE ( apr_status_t ) apr_thread_rwlock_unlock ( apr_thread_rwlock_t * rwlock )` |
| [`os\thread\apr_thread_rwlock_wrlock`](../../third_party/lmx_c99_compact/vendor/apr/include/apr_thread_rwlock.h#L89) | Acquire an exclusive-write lock on the given read-write lock. `APR_DECLARE ( apr_status_t ) apr_thread_rwlock_wrlock ( apr_thread_rwlock_t * rwlock )` |

<a id="library-platform-extra-apr-util"></a>
## APR-util

Companion utilities for APR include Base64 encoding with explicit destination sizing.

[Library help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`os\thread\apr_thread_pool_busy_count`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L170) | Get the current number of busy threads `APU_DECLARE ( apr_size_t ) apr_thread_pool_busy_count ( apr_thread_pool_t * me )` |
| [`os\thread\apr_thread_pool_create`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L77) | Create a thread pool `APU_DECLARE ( apr_status_t ) apr_thread_pool_create ( apr_thread_pool_t * * me , apr_size_t init_threads , apr_size_t max_threads , apr_pool_t * pool )` |
| [`os\thread\apr_thread_pool_destroy`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L86) | Destroy the thread pool and stop all the threads `APU_DECLARE ( apr_status_t ) apr_thread_pool_destroy ( apr_thread_pool_t * me )` |
| [`os\thread\apr_thread_pool_idle_count`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L177) | Get the current number of idle threads `APU_DECLARE ( apr_size_t ) apr_thread_pool_idle_count ( apr_thread_pool_t * me )` |
| [`os\thread\apr_thread_pool_idle_max_get`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L226) | Access function for the maximum number of idle threads `APU_DECLARE ( apr_size_t ) apr_thread_pool_idle_max_get ( apr_thread_pool_t * me )` |
| [`os\thread\apr_thread_pool_idle_max_set`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L186) | Access function for the maximum number of idle threads. `APU_DECLARE ( apr_size_t ) apr_thread_pool_idle_max_set ( apr_thread_pool_t * me , apr_size_t cnt )` |
| [`os\thread\apr_thread_pool_idle_wait_get`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L258) | Access function for the maximum wait time (in microseconds) of an idling thread that exceeds the maximum number of idling threads `APU_DECLARE ( apr_interval_time_t ) apr_thread_pool_idle_wait_get ( apr_thread_pool_t * me )` |
| [`os\thread\apr_thread_pool_idle_wait_set`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L248) | Access function for the maximum wait time (in microseconds) of an idling thread that exceeds the maximum number of idling threads. `APU_DECLARE ( apr_interval_time_t ) apr_thread_pool_idle_wait_set ( apr_thread_pool_t * me , apr_interval_time_t timeout )` |
| [`os\thread\apr_thread_pool_push`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L97) | Schedule a task to the bottom of the tasks of same priority. `APU_DECLARE ( apr_status_t ) apr_thread_pool_push ( apr_thread_pool_t * me , apr_thread_start_t func , void * param , apr_byte_t priority , void * owner )` |
| [`os\thread\apr_thread_pool_schedule`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L111) | Schedule a task to be run after a delay `APU_DECLARE ( apr_status_t ) apr_thread_pool_schedule ( apr_thread_pool_t * me , apr_thread_start_t func , void * param , apr_interval_time_t time , void * owner )` |
| [`os\thread\apr_thread_pool_scheduled_tasks_count`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L156) | Get the current number of scheduled tasks waiting in the queue `APU_DECLARE ( apr_size_t ) apr_thread_pool_scheduled_tasks_count ( apr_thread_pool_t * me )` |
| [`os\thread\apr_thread_pool_task_owner_get`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L289) | Get owner of the task currently been executed by the thread. `APU_DECLARE ( apr_status_t ) apr_thread_pool_task_owner_get ( apr_thread_t * thd , void * * owner )` |
| [`os\thread\apr_thread_pool_tasks_cancel`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L141) | Cancel tasks submitted by the owner. `APU_DECLARE ( apr_status_t ) apr_thread_pool_tasks_cancel ( apr_thread_pool_t * me , void * owner )` |
| [`os\thread\apr_thread_pool_tasks_count`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L149) | Get the current number of tasks waiting in the queue `APU_DECLARE ( apr_size_t ) apr_thread_pool_tasks_count ( apr_thread_pool_t * me )` |
| [`os\thread\apr_thread_pool_tasks_high_count`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L203) | Get high water mark of the number of tasks waiting to run `APU_DECLARE ( apr_size_t ) apr_thread_pool_tasks_high_count ( apr_thread_pool_t * me )` |
| [`os\thread\apr_thread_pool_tasks_run_count`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L195) | Get number of tasks that have run `APU_DECLARE ( apr_size_t ) apr_thread_pool_tasks_run_count ( apr_thread_pool_t * me )` |
| [`os\thread\apr_thread_pool_thread_max_get`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L265) | Access function for the maximum number of threads `APU_DECLARE ( apr_size_t ) apr_thread_pool_thread_max_get ( apr_thread_pool_t * me )` |
| [`os\thread\apr_thread_pool_thread_max_set`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L234) | Access function for the maximum number of threads. `APU_DECLARE ( apr_size_t ) apr_thread_pool_thread_max_set ( apr_thread_pool_t * me , apr_size_t cnt )` |
| [`os\thread\apr_thread_pool_threads_count`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L163) | Get the current number of threads `APU_DECLARE ( apr_size_t ) apr_thread_pool_threads_count ( apr_thread_pool_t * me )` |
| [`os\thread\apr_thread_pool_threads_high_count`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L211) | Get high water mark of the number of threads `APU_DECLARE ( apr_size_t ) apr_thread_pool_threads_high_count ( apr_thread_pool_t * me )` |
| [`os\thread\apr_thread_pool_threads_idle_timeout_count`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L219) | Get the number of idle threads that were destroyed after timing out `APU_DECLARE ( apr_size_t ) apr_thread_pool_threads_idle_timeout_count ( apr_thread_pool_t * me )` |
| [`os\thread\apr_thread_pool_threshold_get`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L281) | Access function for the threshold of tasks in queue to trigger a new thread. `APU_DECLARE ( apr_size_t ) apr_thread_pool_threshold_get ( apr_thread_pool_t * me )` |
| [`os\thread\apr_thread_pool_threshold_set`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L273) | Access function for the threshold of tasks in queue to trigger a new thread. `APU_DECLARE ( apr_size_t ) apr_thread_pool_threshold_set ( apr_thread_pool_t * me , apr_size_t val )` |
| [`os\thread\apr_thread_pool_top`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L126) | Schedule a task to the top of the tasks of same priority. `APU_DECLARE ( apr_status_t ) apr_thread_pool_top ( apr_thread_pool_t * me , apr_thread_start_t func , void * param , apr_byte_t priority , void * owner )` |

<a id="library-platform-extra-sdl3"></a>
## SDL3

SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities.

[Library help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `SDL3/SDL_atomic.h`

| Operation | Reference and C signature |
| --- | --- |
| [`os\thread\SDL_AddAtomicInt`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L483) | Add to an atomic variable. `extern SDL_DECLSPEC int SDLCALL SDL_AddAtomicInt ( SDL_AtomicInt * a , int v )` |
| [`os\thread\SDL_AddAtomicU32`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L625) | Add to an atomic variable. `extern SDL_DECLSPEC Uint32 SDLCALL SDL_AddAtomicU32 ( SDL_AtomicU32 * a , int v )` |
| [`os\thread\SDL_CPUPauseInstruction`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L371) | `extern __inline void SDL_CPUPauseInstruction ( void )` |
| [`os\thread\SDL_CompareAndSwapAtomicInt`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L425) | Set an atomic variable to a new value if it is currently an old value. `extern SDL_DECLSPEC bool SDLCALL SDL_CompareAndSwapAtomicInt ( SDL_AtomicInt * a , int oldval , int newval )` |
| [`os\thread\SDL_CompareAndSwapAtomicPointer`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L646) | Set a pointer to a new value if it is currently an old value. `extern SDL_DECLSPEC bool SDLCALL SDL_CompareAndSwapAtomicPointer ( void * * a , void * oldval , void * newval )` |
| [`os\thread\SDL_CompareAndSwapAtomicU32`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L570) | Set an atomic variable to a new value if it is currently an old value. `extern SDL_DECLSPEC bool SDLCALL SDL_CompareAndSwapAtomicU32 ( SDL_AtomicU32 * a , Uint32 oldval , Uint32 newval )` |
| [`os\thread\SDL_CompilerBarrier`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L169) | `extern __inline void SDL_CompilerBarrier ( void )` |
| [`os\thread\SDL_GetAtomicInt`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L462) | Get the value of an atomic variable. `extern SDL_DECLSPEC int SDLCALL SDL_GetAtomicInt ( SDL_AtomicInt * a )` |
| [`os\thread\SDL_GetAtomicPointer`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L683) | Get the value of a pointer atomically. `extern SDL_DECLSPEC void * SDLCALL SDL_GetAtomicPointer ( void * * a )` |
| [`os\thread\SDL_GetAtomicU32`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L607) | Get the value of an atomic variable. `extern SDL_DECLSPEC Uint32 SDLCALL SDL_GetAtomicU32 ( SDL_AtomicU32 * a )` |
| [`os\thread\SDL_LockSpinlock`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L117) | Lock a spin lock by setting it to a non-zero value. `extern SDL_DECLSPEC void SDLCALL SDL_LockSpinlock ( SDL_SpinLock * lock )` |
| [`os\thread\SDL_MemoryBarrierAcquireFunction`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L215) | Insert a memory acquire barrier (function version). `extern SDL_DECLSPEC void SDLCALL SDL_MemoryBarrierAcquireFunction ( void )` |
| [`os\thread\SDL_MemoryBarrierReleaseFunction`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L195) | Insert a memory release barrier (function version). `extern SDL_DECLSPEC void SDLCALL SDL_MemoryBarrierReleaseFunction ( void )` |
| [`os\thread\SDL_SetAtomicInt`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L445) | Set an atomic variable to a value. `extern SDL_DECLSPEC int SDLCALL SDL_SetAtomicInt ( SDL_AtomicInt * a , int v )` |
| [`os\thread\SDL_SetAtomicPointer`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L665) | Set a pointer to a value atomically. `extern SDL_DECLSPEC void * SDLCALL SDL_SetAtomicPointer ( void * * a , void * v )` |
| [`os\thread\SDL_SetAtomicU32`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L590) | Set an atomic variable to a value. `extern SDL_DECLSPEC Uint32 SDLCALL SDL_SetAtomicU32 ( SDL_AtomicU32 * a , Uint32 v )` |
| [`os\thread\SDL_TryLockSpinlock`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L100) | Try to lock a spin lock by setting it to a non-zero value. `extern SDL_DECLSPEC bool SDLCALL SDL_TryLockSpinlock ( SDL_SpinLock * lock )` |
| [`os\thread\SDL_UnlockSpinlock`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_atomic.h#L136) | Unlock a spin lock by setting it to 0. `extern SDL_DECLSPEC void SDLCALL SDL_UnlockSpinlock ( SDL_SpinLock * lock )` |

#### `SDL3/SDL_mutex.h`

| Operation | Reference and C signature |
| --- | --- |
| [`os\thread\SDL_BroadcastCondition`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L902) | Restart all threads that are waiting on the condition variable. `extern SDL_DECLSPEC void SDLCALL SDL_BroadcastCondition ( SDL_Condition * cond )` |
| [`os\thread\SDL_CreateCondition`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L859) | Create a condition variable. `extern SDL_DECLSPEC SDL_Condition * SDLCALL SDL_CreateCondition ( void )` |
| [`os\thread\SDL_CreateMutex`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L320) | Create a new mutex. `extern SDL_DECLSPEC SDL_Mutex * SDLCALL SDL_CreateMutex ( void )` |
| [`os\thread\SDL_CreateRWLock`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L482) | Create a new read/write lock. `extern SDL_DECLSPEC SDL_RWLock * SDLCALL SDL_CreateRWLock ( void )` |
| [`os\thread\SDL_CreateSemaphore`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L710) | `extern SDL_DECLSPEC SDL_Semaphore * SDLCALL SDL_CreateSemaphore ( Uint32 initial_value )` |
| [`os\thread\SDL_DestroyCondition`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L872) | Destroy a condition variable. `extern SDL_DECLSPEC void SDLCALL SDL_DestroyCondition ( SDL_Condition * cond )` |
| [`os\thread\SDL_DestroyMutex`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L410) | Destroy a mutex created with SDL\_CreateMutex(). `extern SDL_DECLSPEC void SDLCALL SDL_DestroyMutex ( SDL_Mutex * mutex )` |
| [`os\thread\SDL_DestroyRWLock`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L660) | Destroy a read/write lock created with SDL\_CreateRWLock(). `extern SDL_DECLSPEC void SDLCALL SDL_DestroyRWLock ( SDL_RWLock * rwlock )` |
| [`os\thread\SDL_DestroySemaphore`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L726) | `extern SDL_DECLSPEC void SDLCALL SDL_DestroySemaphore ( SDL_Semaphore * sem )` |
| [`os\thread\SDL_GetSemaphoreValue`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L818) | Get the current value of a semaphore. `extern SDL_DECLSPEC Uint32 SDLCALL SDL_GetSemaphoreValue ( SDL_Semaphore * sem )` |
| [`os\thread\SDL_LockMutex`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L346) | `extern SDL_DECLSPEC void SDLCALL SDL_LockMutex ( SDL_Mutex * mutex ) SDL_ACQUIRE ( mutex )` |
| [`os\thread\SDL_LockRWLockForReading`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L521) | Lock the read/write lock for \_read only\_ operations. `extern SDL_DECLSPEC void SDLCALL SDL_LockRWLockForReading ( SDL_RWLock * rwlock ) SDL_ACQUIRE_SHARED ( rwlock )` |
| [`os\thread\SDL_LockRWLockForWriting`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L554) | Lock the read/write lock for \_write\_ operations. `extern SDL_DECLSPEC void SDLCALL SDL_LockRWLockForWriting ( SDL_RWLock * rwlock ) SDL_ACQUIRE ( rwlock )` |
| [`os\thread\SDL_SetInitialized`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L1107) | Finish an initialization state transition. `extern SDL_DECLSPEC void SDLCALL SDL_SetInitialized ( SDL_InitState * state , bool initialized )` |
| [`os\thread\SDL_ShouldInit`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L1067) | `extern SDL_DECLSPEC bool SDLCALL SDL_ShouldInit ( SDL_InitState * state )` |
| [`os\thread\SDL_ShouldQuit`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L1088) | `extern SDL_DECLSPEC bool SDLCALL SDL_ShouldQuit ( SDL_InitState * state )` |
| [`os\thread\SDL_SignalCondition`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L887) | Restart one of the threads that are waiting on the condition variable. `extern SDL_DECLSPEC void SDLCALL SDL_SignalCondition ( SDL_Condition * cond )` |
| [`os\thread\SDL_SignalSemaphore`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L806) | Atomically increment a semaphore's value and wake waiting threads. `extern SDL_DECLSPEC void SDLCALL SDL_SignalSemaphore ( SDL_Semaphore * sem )` |
| [`os\thread\SDL_TryLockMutex`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L369) | Try to lock a mutex without blocking. `extern SDL_DECLSPEC bool SDLCALL SDL_TryLockMutex ( SDL_Mutex * mutex ) SDL_TRY_ACQUIRE ( true , mutex )` |
| [`os\thread\SDL_TryLockRWLockForReading`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L581) | Try to lock a read/write lock \_for reading\_ without blocking. `extern SDL_DECLSPEC bool SDLCALL SDL_TryLockRWLockForReading ( SDL_RWLock * rwlock ) SDL_TRY_ACQUIRE_SHARED ( true , rwlock )` |
| [`os\thread\SDL_TryLockRWLockForWriting`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L613) | Try to lock a read/write lock \_for writing\_ without blocking. `extern SDL_DECLSPEC bool SDLCALL SDL_TryLockRWLockForWriting ( SDL_RWLock * rwlock ) SDL_TRY_ACQUIRE ( true , rwlock )` |
| [`os\thread\SDL_TryWaitSemaphore`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L769) | See if a semaphore has a positive value and decrement it if it does. `extern SDL_DECLSPEC bool SDLCALL SDL_TryWaitSemaphore ( SDL_Semaphore * sem )` |
| [`os\thread\SDL_UnlockMutex`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L391) | `extern SDL_DECLSPEC void SDLCALL SDL_UnlockMutex ( SDL_Mutex * mutex ) SDL_RELEASE ( mutex )` |
| [`os\thread\SDL_UnlockRWLock`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L641) | Unlock the read/write lock. `extern SDL_DECLSPEC void SDLCALL SDL_UnlockRWLock ( SDL_RWLock * rwlock ) SDL_RELEASE_GENERIC ( rwlock )` |
| [`os\thread\SDL_WaitCondition`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L930) | Wait until a condition variable is signaled. `extern SDL_DECLSPEC void SDLCALL SDL_WaitCondition ( SDL_Condition * cond , SDL_Mutex * mutex )` |
| [`os\thread\SDL_WaitConditionTimeout`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L960) | Wait until a condition variable is signaled or a certain time has passed. `extern SDL_DECLSPEC bool SDLCALL SDL_WaitConditionTimeout ( SDL_Condition * cond , SDL_Mutex * mutex , Sint32 timeoutMS )` |
| [`os\thread\SDL_WaitSemaphore`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L748) | Wait until a semaphore has a positive value and then decrements it. `extern SDL_DECLSPEC void SDLCALL SDL_WaitSemaphore ( SDL_Semaphore * sem )` |
| [`os\thread\SDL_WaitSemaphoreTimeout`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_mutex.h#L791) | Wait until a semaphore has a positive value and then decrements it. `extern SDL_DECLSPEC bool SDLCALL SDL_WaitSemaphoreTimeout ( SDL_Semaphore * sem , Sint32 timeoutMS )` |

#### `SDL3/SDL_process.h`

| Operation | Reference and C signature |
| --- | --- |
| [`os\thread\SDL_CreateProcess`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L106) | Create a new process. `extern SDL_DECLSPEC SDL_Process * SDLCALL SDL_CreateProcess ( const char * const * args , bool pipe_stdio )` |
| [`os\thread\SDL_CreateProcessWithProperties`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L227) | Create a new process with the specified properties. `extern SDL_DECLSPEC SDL_Process * SDLCALL SDL_CreateProcessWithProperties ( SDL_PropertiesID props )` |
| [`os\thread\SDL_DestroyProcess`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L433) | Destroy a previously created process object. `extern SDL_DECLSPEC void SDLCALL SDL_DestroyProcess ( SDL_Process * process )` |
| [`os\thread\SDL_GetProcessInput`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L334) | Get the SDL\_IOStream associated with process standard input. `extern SDL_DECLSPEC SDL_IOStream * SDLCALL SDL_GetProcessInput ( SDL_Process * process )` |
| [`os\thread\SDL_GetProcessOutput`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L358) | Get the SDL\_IOStream associated with process standard output. `extern SDL_DECLSPEC SDL_IOStream * SDLCALL SDL_GetProcessOutput ( SDL_Process * process )` |
| [`os\thread\SDL_GetProcessProperties`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L271) | Get the properties associated with a process. `extern SDL_DECLSPEC SDL_PropertiesID SDLCALL SDL_GetProcessProperties ( SDL_Process * process )` |
| [`os\thread\SDL_KillProcess`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L381) | `extern SDL_DECLSPEC bool SDLCALL SDL_KillProcess ( SDL_Process * process , bool force )` |
| [`os\thread\SDL_ReadProcess`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L308) | Read all the output from a process. `extern SDL_DECLSPEC void * SDLCALL SDL_ReadProcess ( SDL_Process * process , size_t * datasize , int * exitcode )` |
| [`os\thread\SDL_WaitProcess`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_process.h#L414) | Wait for a process to finish. `extern SDL_DECLSPEC bool SDLCALL SDL_WaitProcess ( SDL_Process * process , bool block , int * exitcode )` |

#### `SDL3/SDL_thread.h`

| Operation | Reference and C signature |
| --- | --- |
| [`os\thread\SDL_CleanupTLS`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L594) | Cleanup all TLS data for this thread. `extern SDL_DECLSPEC void SDLCALL SDL_CleanupTLS ( void )` |
| [`os\thread\SDL_CreateThread`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L218) | Create a new thread with a default stack size. `extern SDL_DECLSPEC SDL_Thread * SDLCALL SDL_CreateThread ( SDL_ThreadFunction fn , const char * name , void * data )` |
| [`os\thread\SDL_CreateThreadRuntime`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L340) | The actual entry point for SDL\_CreateThread. `extern SDL_DECLSPEC SDL_Thread * SDLCALL SDL_CreateThreadRuntime ( SDL_ThreadFunction fn , const char * name , void * data , SDL_FunctionPointer pfnBeginThread , SDL_FunctionPointer pfnEndThread )` |
| [`os\thread\SDL_CreateThreadWithProperties`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L286) | Create a new thread with with the specified properties. `extern SDL_DECLSPEC SDL_Thread * SDLCALL SDL_CreateThreadWithProperties ( SDL_PropertiesID props )` |
| [`os\thread\SDL_CreateThreadWithPropertiesRuntime`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L356) | The actual entry point for SDL\_CreateThreadWithProperties. `extern SDL_DECLSPEC SDL_Thread * SDLCALL SDL_CreateThreadWithPropertiesRuntime ( SDL_PropertiesID props , SDL_FunctionPointer pfnBeginThread , SDL_FunctionPointer pfnEndThread )` |
| [`os\thread\SDL_DetachThread`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L525) | Let a thread clean up on exit without intervention. `extern SDL_DECLSPEC void SDLCALL SDL_DetachThread ( SDL_Thread * thread )` |
| [`os\thread\SDL_GetCurrentThreadID`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L398) | Get the thread identifier for the current thread. `extern SDL_DECLSPEC SDL_ThreadID SDLCALL SDL_GetCurrentThreadID ( void )` |
| [`os\thread\SDL_GetTLS`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L540) | Get the current thread's value associated with a thread local storage ID. `extern SDL_DECLSPEC void * SDLCALL SDL_GetTLS ( SDL_TLSID * id )` |
| [`os\thread\SDL_GetThreadID`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L417) | Get the thread identifier for the specified thread. `extern SDL_DECLSPEC SDL_ThreadID SDLCALL SDL_GetThreadID ( SDL_Thread * thread )` |
| [`os\thread\SDL_GetThreadName`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L378) | Get the thread name as it was specified in SDL\_CreateThread(). `extern SDL_DECLSPEC const char * SDLCALL SDL_GetThreadName ( SDL_Thread * thread )` |
| [`os\thread\SDL_GetThreadState`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L487) | Get the current state of a thread. `extern SDL_DECLSPEC SDL_ThreadState SDLCALL SDL_GetThreadState ( SDL_Thread * thread )` |
| [`os\thread\SDL_SetCurrentThreadPriority`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L434) | Set the priority for the current thread. `extern SDL_DECLSPEC bool SDLCALL SDL_SetCurrentThreadPriority ( SDL_ThreadPriority priority )` |
| [`os\thread\SDL_SetTLS`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L581) | Set the current thread's value associated with a thread local storage ID. `extern SDL_DECLSPEC bool SDLCALL SDL_SetTLS ( SDL_TLSID * id , const void * value , SDL_TLSDestructorCallback destructor )` |
| [`os\thread\SDL_WaitThread`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_thread.h#L472) | Wait for a thread to finish. `extern SDL_DECLSPEC void SDLCALL SDL_WaitThread ( SDL_Thread * thread , int * status )` |

<a id="library-systems-tinycthread"></a>
## tinycthread

A C11-style native threading layer for low-level interoperability; LMX Message coordination does not need to be rewritten with these primitives.

[Library help](../../docs/core_catalog/bindings/systems_tinycthread.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/systems_tinycthread.lm3) · [Operation catalog](../../docs/core_catalog/catalog/systems_tinycthread.lmx)

### Example

Compare the identities of two distinct live or still-joinable native threads.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_tinycthread\capi_dd46ba538bf8ad27(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_thr0` | The native thrd\_t of a fixture owner thread that remains alive. |
| `arg_thr1` | The thrd\_t of a successfully created different worker that has not yet been joined or detached. |

Conditions of this example:

- The native worker can immediately return a fixed integer; its identifier remains valid until the fixture joins it.
- The fixture checks creation, keeps the identifiers valid, and joins the worker after the comparison. No LMX handler waits for a Message reply inside a C callback.
- The fixture owns and joins the worker; thrd\_equal merely compares identifiers.

The example check expects: `0`.

[Example, result check and source references](../../docs/core_catalog/bindings/systems_tinycthread.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`os\thread\cnd_broadcast`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L279) | Broadcast a condition variable. `int cnd_broadcast ( cnd_t * cond )` |
| [`os\thread\cnd_destroy`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L259) | Release any resources used by the given condition variable. `void cnd_destroy ( cnd_t * cond )` |
| [`os\thread\cnd_init`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L254) | Create a condition variable object. `int cnd_init ( cnd_t * cond )` |
| [`os\thread\cnd_signal`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L269) | Signal a condition variable. `int cnd_signal ( cnd_t * cond )` |
| [`os\thread\cnd_timedwait`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L305) | Wait for a condition variable to become signaled. `int cnd_timedwait ( cnd_t * cond , mtx_t * mtx , const struct timespec * ts )` |
| [`os\thread\cnd_wait`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L291) | Wait for a condition variable to become signaled. `int cnd_wait ( cnd_t * cond , mtx_t * mtx )` |
| [`os\thread\mtx_destroy`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L205) | Release any resources used by the given mutex. `void mtx_destroy ( mtx_t * mtx )` |
| [`os\thread\mtx_init`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L200) | Create a mutex object. `int mtx_init ( mtx_t * mtx , int type )` |
| [`os\thread\mtx_lock`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L215) | Lock the given mutex. `int mtx_lock ( mtx_t * mtx )` |
| [`os\thread\mtx_timedlock`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L219) | `int mtx_timedlock ( mtx_t * mtx , const struct timespec * ts )` |
| [`os\thread\mtx_trylock`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L229) | Try to lock the given mutex. `int mtx_trylock ( mtx_t * mtx )` |
| [`os\thread\mtx_unlock`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L236) | Unlock the given mutex. `int mtx_unlock ( mtx_t * mtx )` |
| [`os\thread\thrd_create`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L336) | Create a new thread. `int thrd_create ( thrd_t * thr , thrd_start_t func , void * arg )` |
| [`os\thread\thrd_current`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L341) | Identify the calling thread. `thrd_t thrd_current ( void )` |
| [`os\thread\thrd_detach`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L345) | `int thrd_detach ( thrd_t thr )` |
| [`os\thread\thrd_equal`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L352) | Compare two thread identifiers. `int thrd_equal ( thrd_t thr0 , thrd_t thr1 )` |
| [`os\thread\thrd_exit`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L357) | Terminate execution of the calling thread. `void thrd_exit ( int res )` |
| [`os\thread\thrd_join`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L368) | Wait for a thread to terminate. `int thrd_join ( thrd_t thr , int * res )` |
| [`os\thread\thrd_sleep`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L380) | Put the calling thread to sleep. `int thrd_sleep ( const struct timespec * time_point , struct timespec * remaining )` |
| [`os\thread\thrd_yield`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L386) | Yield execution to another thread. `void thrd_yield ( void )` |
| [`os\thread\tss_create`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L410) | Create a thread-specific storage. `int tss_create ( tss_t * key , tss_dtor_t dtor )` |
| [`os\thread\tss_delete`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L417) | Delete a thread-specific storage. `void tss_delete ( tss_t key )` |
| [`os\thread\tss_get`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L424) | Get the value for a thread-specific storage. `void * tss_get ( tss_t key )` |
| [`os\thread\tss_set`](../../third_party/lmx_c99_compact/vendor/tinycthread/source/tinycthread.h#L433) | Set the value for a thread-specific storage. `int tss_set ( tss_t key , void * val )` |

[All operator groups](../operators.en.md)
