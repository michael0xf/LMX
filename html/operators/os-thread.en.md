# Threads and synchronization

Threads and synchronization — the Apache APR, Apache APR-util, cute_sync, gb, SDL 3 and TinyCThread libraries.

[All operator groups](../operators.en.md)

Group: `os\thread`.

A thread runs work concurrently; a mutex protects shared data, a condition variable waits for changes, and a semaphore counts available permits. Atomic operations update individual values with defined guarantees; coordinate thread completion with its data lifetime.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sync | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3) | Native atomic, mutex, semaphore and thread-pool primitives for low-level integration. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Memory, strings, containers, files and system services. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |
| TinyCThread | [Help](../../docs/core_catalog/bindings/systems_tinycthread.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_tinycthread.lm3) | System threads, mutexes, condition variables and thread-local storage. |

## Contents

- [Threads](#purpose-threads)
- [Mutexes and critical sections](#purpose-mutex)
- [Conditions, events and semaphores](#purpose-conditions)
- [Atomic operations](#purpose-atomics)
- [Work queues and pools](#purpose-workers)
- [Processes and waiting](#purpose-utilities)

<a id="purpose-threads"></a>
## Threads

Create a thread with its input data and coordinate completion through join or detach.

### Thread-local storage

A value belongs to the current thread and a thread-local storage key.

- `os\thread\SDL_CleanupTLS` — Cleanup all TLS data for this thread.
- `os\thread\SDL_GetTLS` — Get the current thread's value associated with a thread local storage ID.
- `os\thread\SDL_SetTLS` — Set the current thread's value associated with a thread local storage ID.
- `os\thread\apr_threadkey_data_get`
- `os\thread\apr_threadkey_data_set`
- `os\thread\apr_threadkey_private_create`
- `os\thread\apr_threadkey_private_delete`
- `os\thread\apr_threadkey_private_get`
- `os\thread\apr_threadkey_private_set`
- `os\thread\tss_create` — Create a thread-specific storage.
- `os\thread\tss_delete` — Delete a thread-specific storage.
- `os\thread\tss_get` — Get the value for a thread-specific storage.
- `os\thread\tss_set` — Set the value for a thread-specific storage.

### Thread creation and state

A thread runs supplied work; join waits for completion, while detach allows independent cleanup.

- `os\thread\SDL_CreateThread` — Create a new thread with a default stack size.
- `os\thread\SDL_CreateThreadRuntime` — The actual entry point for SDL_CreateThread.
- `os\thread\SDL_CreateThreadWithProperties` — Create a new thread with with the specified properties.
- `os\thread\SDL_CreateThreadWithPropertiesRuntime` — The actual entry point for SDL_CreateThreadWithProperties.
- `os\thread\SDL_DetachThread` — Let a thread clean up on exit without intervention.
- `os\thread\SDL_GetCurrentThreadID` — Get the thread identifier for the current thread.
- `os\thread\SDL_GetThreadID` — Get the thread identifier for the specified thread.
- `os\thread\SDL_GetThreadName` — Get the thread name as it was specified in SDL_CreateThread().
- `os\thread\SDL_GetThreadState` — Get the current state of a thread.
- `os\thread\SDL_SetCurrentThreadPriority` — Set the priority for the current thread.
- `os\thread\SDL_WaitThread` — Wait for a thread to finish.
- `os\thread\apr_thread_create` — Create a new thread of execution
- `os\thread\apr_thread_data_get`
- `os\thread\apr_thread_data_set` — Set user data associated with the current thread.
- `os\thread\apr_thread_detach`
- `os\thread\apr_thread_exit` — stop the current thread
- `os\thread\apr_thread_join` — block until the desired thread stops executing.
- `os\thread\apr_thread_yield` — force the current thread to yield the processor
- `os\thread\apr_threadattr_create` — Create and initialize a new threadattr variable
- `os\thread\apr_threadattr_detach_get` — Get the detach state for this threadattr.
- `os\thread\apr_threadattr_detach_set` — Set if newly created threads should be created in detached state.
- `os\thread\cute_thread_create`
- `os\thread\cute_thread_detach` — An optimization, meaning the thread will never have `cute_thread_wait` called on it.
- `os\thread\cute_thread_get_id`
- `os\thread\cute_thread_id`
- `os\thread\cute_thread_wait` — Waits until the thread exits (unless it has already exited), and returns the thread's return code.
- `os\thread\gb_thread_current_id`
- `os\thread\gb_thread_destroy`
- `os\thread\gb_thread_init`
- `os\thread\gb_thread_is_running`
- `os\thread\gb_thread_join`
- `os\thread\gb_thread_set_name`
- `os\thread\gb_thread_start`
- `os\thread\gb_thread_start_with_stack`
- `os\thread\thrd_create` — Create a new thread.
- `os\thread\thrd_current` — Identify the calling thread.
- `os\thread\thrd_detach`
- `os\thread\thrd_equal` — Compare two thread identifiers.
- `os\thread\thrd_exit` — Terminate execution of the calling thread.
- `os\thread\thrd_join` — Wait for a thread to terminate.

<a id="example-capi_dd46ba538bf8ad27"></a>
#### Example: `os\thread\thrd_equal`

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
| `arg_thr0` | The native thrd_t of a fixture owner thread that remains alive. |
| `arg_thr1` | The thrd_t of a successfully created different worker that has not yet been joined or detached. |

Conditions of this example:

- The native worker can immediately return a fixed integer; its identifier remains valid until the fixture joins it.
- The fixture checks creation, keeps the identifiers valid, and joins the worker after the comparison. No LMX handler waits for a Message reply inside a native callback.
- The fixture owns and joins the worker; thrd_equal merely compares identifiers.

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/systems_tinycthread.help.lmx#L49) · [LMX test](../../docs/core_catalog/bindings/systems_tinycthread.help.lmx#L66)


### Signals and handlers

A signal can be routed to a handler or have its blocking changed in the current context.

- `os\thread\apr_setup_signal_thread` — Setup the process for a single thread to be used for all signal handling.
- `os\thread\apr_signal_thread`

### One-time initialization

These operations coordinate shared initialization among participants.

- `os\thread\apr_thread_once` — Run the specified function one time, regardless of how many threads call it.
- `os\thread\apr_thread_once_init` — Initialize the control variable for apr_thread_once.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `os\thread\apr_threadattr_guardsize_set` — Set the stack guard area size of newly created threads.
- `os\thread\apr_threadattr_stacksize_set` — Set the stack size of newly created threads.

### Timers and time

A timer schedules handling after an interval; time queries help determine the next step.

- `os\thread\thrd_sleep` — Put the calling thread to sleep.
- `os\thread\thrd_yield` — Yield execution to another thread.

<a id="purpose-mutex"></a>
## Mutexes and critical sections

Hold a lock while accessing shared data and release it on every exit from the protected region.

### Locks

A lock restricts concurrent access to shared data; release it after the protected region.

#### State preparation and reset

- `os\thread\SDL_CreateMutex` — Create a new mutex.
- `os\thread\SDL_CreateRWLock` — Create a new read/write lock.
- `os\thread\apr_global_mutex_child_init` — Re-open a mutex in a child process.
- `os\thread\apr_global_mutex_create` — Create and initialize a mutex that can be used to synchronize both processes and threads.
- `os\thread\cute_mutex_create` — Creates an unlocked mutex.
- `os\thread\gb_mutex_init`
- `os\thread\apr_thread_mutex_create` — Create and initialize a mutex that can be used to synchronize threads.
- `os\thread\apr_thread_rwlock_create` — Create and initialize a read-write lock that can be used to synchronize threads.
- `os\thread\mtx_init` — Create a mutex object.
- `os\thread\cute_rw_lock_create` — Constructs an unlocked mutual exclusion read/write lock.

#### Completion and release

- `os\thread\SDL_DestroyMutex` — Destroy a mutex created with SDL_CreateMutex().
- `os\thread\SDL_DestroyRWLock` — Destroy a read/write lock created with SDL_CreateRWLock().
- `os\thread\apr_global_mutex_destroy` — Destroy the mutex and free the memory associated with the lock.
- `os\thread\cute_mutex_destroy`
- `os\thread\gb_mutex_destroy`
- `os\thread\apr_thread_mutex_destroy` — Destroy the mutex and free the memory associated with the lock.
- `os\thread\apr_thread_rwlock_destroy` — Destroy the read-write lock and free the associated memory.
- `os\thread\mtx_destroy` — Release any resources used by the given mutex.
- `os\thread\cute_rw_lock_destroy` — Destroys the internal semaphores, and mutex.

#### Operations on working state

- `os\thread\SDL_LockMutex`
- `os\thread\SDL_LockRWLockForReading` — Lock the read/write lock for _read only_ operations.
- `os\thread\SDL_LockRWLockForWriting` — Lock the read/write lock for _write_ operations.
- `os\thread\SDL_LockSpinlock` — Lock a spin lock by setting it to a non-zero value.
- `os\thread\SDL_TryLockMutex` — Try to lock a mutex without blocking.
- `os\thread\SDL_TryLockRWLockForReading` — Try to lock a read/write lock _for reading_ without blocking.
- `os\thread\SDL_TryLockRWLockForWriting` — Try to lock a read/write lock _for writing_ without blocking.
- `os\thread\SDL_TryLockSpinlock` — Try to lock a spin lock by setting it to a non-zero value.
- `os\thread\SDL_UnlockMutex`
- `os\thread\SDL_UnlockRWLock` — Unlock the read/write lock.
- `os\thread\SDL_UnlockSpinlock` — Unlock a spin lock by setting it to 0.
- `os\thread\apr_global_mutex_lock` — Acquire the lock for the given mutex.
- `os\thread\apr_global_mutex_lockfile`
- `os\thread\apr_global_mutex_mech` — Get the mechanism of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.
- `os\thread\apr_global_mutex_timedlock` — Attempt to acquire the lock for the given mutex until timeout expires.
- `os\thread\apr_global_mutex_trylock` — Attempt to acquire the lock for the given mutex.
- `os\thread\apr_global_mutex_unlock` — Release the lock for the given mutex.
- `os\thread\gb_mutex_lock`
- `os\thread\gb_mutex_try_lock`
- `os\thread\gb_mutex_unlock`
- `os\thread\apr_thread_mutex_lock` — Acquire the lock for the given mutex.
- `os\thread\apr_thread_mutex_timedlock` — Attempt to acquire the lock for the given mutex until timeout expires.
- `os\thread\apr_thread_mutex_trylock` — Attempt to acquire the lock for the given mutex.
- `os\thread\apr_thread_mutex_unlock` — Release the lock for the given mutex.
- `os\thread\apr_thread_rwlock_rdlock` — Acquire a shared-read lock on the given read-write lock.
- `os\thread\apr_thread_rwlock_tryrdlock` — Attempt to acquire the shared-read lock on the given read-write lock.
- `os\thread\apr_thread_rwlock_trywrlock` — Attempt to acquire the exclusive-write lock on the given read-write lock.
- `os\thread\apr_thread_rwlock_unlock` — Release either the read or write lock currently held by the calling thread associated with the given read-write lock.
- `os\thread\apr_thread_rwlock_wrlock` — Acquire an exclusive-write lock on the given read-write lock.
- `os\thread\mtx_lock` — Lock the given mutex.
- `os\thread\mtx_timedlock`
- `os\thread\mtx_trylock` — Try to lock the given mutex.
- `os\thread\mtx_unlock` — Unlock the given mutex.
- `os\thread\gb_atomic32_spin_lock`
- `os\thread\gb_atomic32_spin_unlock`
- `os\thread\gb_atomic64_spin_lock`
- `os\thread\gb_atomic64_spin_unlock`
- `os\thread\gb_atomic_ptr_spin_lock`
- `os\thread\gb_atomic_ptr_spin_unlock`
- `os\thread\cute_lock`
- `os\thread\cute_read_lock`
- `os\thread\cute_read_unlock` — Undoes a single call to `cute_read_lock`.
- `os\thread\cute_trylock` — Attempts to lock the mutex without blocking.
- `os\thread\cute_unlock`
- `os\thread\cute_write_lock`
- `os\thread\cute_write_unlock` — Undoes a single call to `cute_write_lock`.

#### State and parameter queries

- `os\thread\apr_global_mutex_name` — Get the mechanism's name of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.

### One-time initialization

These operations coordinate shared initialization among participants.

- `os\thread\SDL_SetInitialized` — Finish an initialization state transition.
- `os\thread\SDL_ShouldInit`
- `os\thread\SDL_ShouldQuit`

<a id="purpose-conditions"></a>
## Conditions, events and semaphores

A condition variable waits for a state change, an event signals readiness, and a semaphore counts permits.

### Semaphores and permits

Waiting acquires a permit and post makes a permit available to a waiting participant.

- `os\thread\cute_semaphore_create` — Creates a semaphore with an initial internal value of `initial_count`.
- `os\thread\cute_semaphore_destroy`
- `os\thread\cute_semaphore_post` — Automically increments the semaphore's value and then wakes a sleeping thread.
- `os\thread\cute_semaphore_try` — Non-blocking version of `cute_semaphore_wait`.
- `os\thread\cute_semaphore_value`
- `os\thread\cute_semaphore_wait` — Suspends the calling thread's execution unless the semaphore's value is positive.
- `os\thread\gb_semaphore_destroy`
- `os\thread\gb_semaphore_init`
- `os\thread\gb_semaphore_post`
- `os\thread\gb_semaphore_release`
- `os\thread\gb_semaphore_wait`
- `os\thread\SDL_CreateSemaphore`
- `os\thread\SDL_DestroySemaphore`
- `os\thread\SDL_GetSemaphoreValue` — Get the current value of a semaphore.
- `os\thread\SDL_SignalSemaphore` — Atomically increment a semaphore's value and wake waiting threads.
- `os\thread\SDL_TryWaitSemaphore` — See if a semaphore has a positive value and decrement it if it does.
- `os\thread\SDL_WaitSemaphore` — Wait until a semaphore has a positive value and then decrements it.
- `os\thread\SDL_WaitSemaphoreTimeout` — Wait until a semaphore has a positive value and then decrements it.

### Condition variables

Waiting is associated with a mutex and a predicate; signaling wakes waiting threads.

- `os\thread\apr_thread_cond_broadcast` — Signals all threads blocking on the given condition variable.
- `os\thread\apr_thread_cond_create` — Create and initialize a condition variable that can be used to signal and schedule threads in a single process.
- `os\thread\apr_thread_cond_destroy` — Destroy the condition variable and free the associated memory.
- `os\thread\apr_thread_cond_signal` — Signals a single thread, if one exists, that is blocking on the given condition variable.
- `os\thread\apr_thread_cond_timedwait` — Put the active calling thread to sleep until signaled to wake up or the timeout is reached.
- `os\thread\apr_thread_cond_wait` — Put the active calling thread to sleep until signaled to wake up.
- `os\thread\cnd_broadcast` — Broadcast a condition variable.
- `os\thread\cnd_destroy` — Release any resources used by the given condition variable.
- `os\thread\cnd_init` — Create a condition variable object.
- `os\thread\cnd_signal` — Signal a condition variable.
- `os\thread\cnd_timedwait` — Wait for a condition variable to become signaled.
- `os\thread\cnd_wait` — Wait for a condition variable to become signaled.
- `os\thread\SDL_BroadcastCondition` — Restart all threads that are waiting on the condition variable.
- `os\thread\SDL_CreateCondition` — Create a condition variable.
- `os\thread\SDL_DestroyCondition` — Destroy a condition variable.
- `os\thread\SDL_SignalCondition` — Restart one of the threads that are waiting on the condition variable.
- `os\thread\SDL_WaitCondition` — Wait until a condition variable is signaled.
- `os\thread\SDL_WaitConditionTimeout` — Wait until a condition variable is signaled or a certain time has passed.
- `os\thread\cute_cv_wait` — Places a thread to wait on the condition variable.
- `os\thread\cute_cv_create` — Constructs a condition variable, used to sleep or wake threads.
- `os\thread\cute_cv_destroy`
- `os\thread\cute_cv_wake_all` — Signals all sleeping threads to wake that are waiting on the condition variable.
- `os\thread\cute_cv_wake_one` — Signals a single thread to wake that are waiting on the condition variable.

<a id="purpose-atomics"></a>
## Atomic operations

Reads, writes and compare-and-swap define indivisible actions on a selected variable.

### Atomic reads and updates

Each operation specifies one indivisible action on the selected variable.

- `os\thread\SDL_AddAtomicInt` — Add to an atomic variable.
- `os\thread\SDL_AddAtomicU32` — Add to an atomic variable.
- `os\thread\SDL_CompareAndSwapAtomicInt` — Set an atomic variable to a new value if it is currently an old value.
- `os\thread\SDL_CompareAndSwapAtomicPointer` — Set a pointer to a new value if it is currently an old value.
- `os\thread\SDL_CompareAndSwapAtomicU32` — Set an atomic variable to a new value if it is currently an old value.
- `os\thread\SDL_GetAtomicInt` — Get the value of an atomic variable.
- `os\thread\SDL_GetAtomicPointer` — Get the value of a pointer atomically.
- `os\thread\SDL_GetAtomicU32` — Get the value of an atomic variable.
- `os\thread\SDL_SetAtomicInt` — Set an atomic variable to a value.
- `os\thread\SDL_SetAtomicPointer` — Set a pointer to a value atomically.
- `os\thread\SDL_SetAtomicU32` — Set an atomic variable to a value.
- `os\thread\apr_atomic_add32` — atomically add 'val' to an apr_uint32_t
- `os\thread\apr_atomic_add64` — atomically add 'val' to an apr_uint64_t
- `os\thread\apr_atomic_cas32` — compare an apr_uint32_t's value with 'cmp'.
- `os\thread\apr_atomic_cas64` — compare an apr_uint64_t's value with 'cmp'.
- `os\thread\apr_atomic_casptr` — compare the pointer's value with cmp.
- `os\thread\apr_atomic_dec32` — atomically decrement an apr_uint32_t by 1
- `os\thread\apr_atomic_dec64` — atomically decrement an apr_uint64_t by 1
- `os\thread\apr_atomic_inc32` — atomically increment an apr_uint32_t by 1
- `os\thread\apr_atomic_inc64` — atomically increment an apr_uint64_t by 1
- `os\thread\apr_atomic_init` — this function is required on some platforms to initialize the atomic operation's internal structures
- `os\thread\apr_atomic_read32` — atomically read an apr_uint32_t from memory
- `os\thread\apr_atomic_read64` — atomically read an apr_uint64_t from memory
- `os\thread\apr_atomic_set32` — atomically set an apr_uint32_t in memory
- `os\thread\apr_atomic_set64` — atomically set an apr_uint64_t in memory
- `os\thread\apr_atomic_sub32` — atomically subtract 'val' from an apr_uint32_t
- `os\thread\apr_atomic_sub64` — atomically subtract 'val' from an apr_uint64_t
- `os\thread\apr_atomic_xchg32` — exchange an apr_uint32_t's value with 'val'.
- `os\thread\apr_atomic_xchg64` — exchange an apr_uint64_t's value with 'val'.
- `os\thread\apr_atomic_xchgptr` — exchange a pair of pointer values
- `os\thread\cute_atomic_add` — Atomically adds `addend` at `atomic` and returns the old value at `atomic`.
- `os\thread\cute_atomic_cas` — Atomically sets `atomic` to `value` if `expected` equals `atomic`.
- `os\thread\cute_atomic_get` — Atomically fetches the value at `atomic`.
- `os\thread\cute_atomic_ptr_cas` — Atomically sets `atomic` to `value` if `expected` equals `atomic`.
- `os\thread\cute_atomic_ptr_get` — Atomically fetches the value at `atomic`.
- `os\thread\cute_atomic_ptr_set` — Atomically sets `value` at `atomic` and returns the old value at `atomic`.
- `os\thread\cute_atomic_set` — Atomically sets `value` at `atomic` and returns the old value at `atomic`.
- `os\thread\gb_atomic32_compare_exchange`
- `os\thread\gb_atomic32_exchanged`
- `os\thread\gb_atomic32_fetch_add`
- `os\thread\gb_atomic32_fetch_and`
- `os\thread\gb_atomic32_fetch_or`
- `os\thread\gb_atomic32_load`
- `os\thread\gb_atomic32_store`
- `os\thread\gb_atomic32_try_acquire_lock`
- `os\thread\gb_atomic64_compare_exchange`
- `os\thread\gb_atomic64_exchanged`
- `os\thread\gb_atomic64_fetch_add`
- `os\thread\gb_atomic64_fetch_and`
- `os\thread\gb_atomic64_fetch_or`
- `os\thread\gb_atomic64_load`
- `os\thread\gb_atomic64_store`
- `os\thread\gb_atomic64_try_acquire_lock`
- `os\thread\gb_atomic_ptr_compare_exchange`
- `os\thread\gb_atomic_ptr_exchanged`
- `os\thread\gb_atomic_ptr_fetch_add`
- `os\thread\gb_atomic_ptr_fetch_and`
- `os\thread\gb_atomic_ptr_fetch_or`
- `os\thread\gb_atomic_ptr_load`
- `os\thread\gb_atomic_ptr_store`
- `os\thread\gb_atomic_ptr_try_acquire_lock`

<a id="example-capi_1485a27592554898"></a>
#### Example: `os\thread\cute_atomic_get`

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
| `atomic` | A correctly aligned cute_atomic_int_t initialized by cute_atomic_set to 42; no other thread changes it during this test. |

Conditions of this example:

- Use the selected platform atomic implementation; this value test intentionally starts no threads and acquires no locks.

The example check expects: `42`.

[LMX example](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lmx#L61)


### Memory and synchronization barriers

Barriers define operation-observation order or coordinate participant progress according to their contract.

- `os\thread\SDL_CPUPauseInstruction`
- `os\thread\SDL_CompilerBarrier`
- `os\thread\SDL_MemoryBarrierAcquireFunction` — Insert a memory acquire barrier (function version).
- `os\thread\SDL_MemoryBarrierReleaseFunction` — Insert a memory release barrier (function version).

<a id="purpose-workers"></a>
## Work queues and pools

A queue retains jobs that worker threads fetch and execute.

### Coordinating work phases

A synchronization object tracks participants and completion of the current phase.

- `os\thread\gb_sync_reach_and_wait`
- `os\thread\gb_sync_destroy`
- `os\thread\gb_sync_init`
- `os\thread\gb_sync_reach`
- `os\thread\gb_sync_release`
- `os\thread\gb_sync_set_target`

### Work queues

Work is queued and executed by worker threads; completion is coordinated with remaining jobs.

- `os\thread\apr_thread_pool_busy_count` — Get the current number of busy threads
- `os\thread\apr_thread_pool_create` — Create a thread pool
- `os\thread\apr_thread_pool_destroy` — Destroy the thread pool and stop all the threads
- `os\thread\apr_thread_pool_idle_count` — Get the current number of idle threads
- `os\thread\apr_thread_pool_idle_max_get` — Access function for the maximum number of idle threads
- `os\thread\apr_thread_pool_idle_max_set` — Access function for the maximum number of idle threads.
- `os\thread\apr_thread_pool_idle_wait_get` — Access function for the maximum wait time (in microseconds) of an idling thread that exceeds the maximum number of idling threads
- `os\thread\apr_thread_pool_idle_wait_set` — Access function for the maximum wait time (in microseconds) of an idling thread that exceeds the maximum number of idling threads.
- `os\thread\apr_thread_pool_push` — Schedule a task to the bottom of the tasks of same priority.
- `os\thread\apr_thread_pool_schedule` — Schedule a task to be run after a delay
- `os\thread\apr_thread_pool_scheduled_tasks_count` — Get the current number of scheduled tasks waiting in the queue
- `os\thread\apr_thread_pool_task_owner_get` — Get owner of the task currently been executed by the thread.
- `os\thread\apr_thread_pool_tasks_cancel` — Cancel tasks submitted by the owner.
- `os\thread\apr_thread_pool_tasks_count` — Get the current number of tasks waiting in the queue
- `os\thread\apr_thread_pool_tasks_high_count` — Get high water mark of the number of tasks waiting to run
- `os\thread\apr_thread_pool_tasks_run_count` — Get number of tasks that have run
- `os\thread\apr_thread_pool_thread_max_get` — Access function for the maximum number of threads
- `os\thread\apr_thread_pool_thread_max_set` — Access function for the maximum number of threads.
- `os\thread\apr_thread_pool_threads_count` — Get the current number of threads
- `os\thread\apr_thread_pool_threads_high_count` — Get high water mark of the number of threads
- `os\thread\apr_thread_pool_threads_idle_timeout_count` — Get the number of idle threads that were destroyed after timing out
- `os\thread\apr_thread_pool_threshold_get` — Access function for the threshold of tasks in queue to trigger a new thread.
- `os\thread\apr_thread_pool_threshold_set` — Access function for the threshold of tasks in queue to trigger a new thread.
- `os\thread\apr_thread_pool_top` — Schedule a task to the top of the tasks of same priority.
- `os\thread\cute_threadpool_add_task`
- `os\thread\cute_threadpool_create` — Constructs a threadpool containing `thread_count`, useful for implementing job/task systems. `mem_ctx` can be NULL, and is used for custom allocation purposes.
- `os\thread\cute_threadpool_destroy` — Cleans up all resources created from `cute_threadpool_create`.
- `os\thread\cute_threadpool_kick` — Wakes internal threads to perform tasks and immediately returns.
- `os\thread\cute_threadpool_kick_and_wait` — Wakes internal threads to perform tasks, and waits for all tasks to complete before returning.

<a id="purpose-utilities"></a>
## Processes and waiting

Shared operations start processes, configure state and control waiting.

### Process creation and completion

Start a process with arguments and an environment; separate methods access its streams and wait for completion.

- `os\thread\SDL_CreateProcess` — Create a new process.
- `os\thread\SDL_CreateProcessWithProperties` — Create a new process with the specified properties.
- `os\thread\SDL_DestroyProcess` — Destroy a previously created process object.
- `os\thread\SDL_GetProcessInput` — Get the SDL_IOStream associated with process standard input.
- `os\thread\SDL_GetProcessOutput` — Get the SDL_IOStream associated with process standard output.
- `os\thread\SDL_GetProcessProperties` — Get the properties associated with a process.
- `os\thread\SDL_KillProcess`
- `os\thread\SDL_ReadProcess` — Read all the output from a process.
- `os\thread\apr_pool_note_subprocess` — Register a process to be killed when a pool dies.
- `os\thread\apr_proc_create` — Create a new process and execute a new program within that process.
- `os\thread\apr_proc_detach` — Detach the process from the controlling terminal.
- `os\thread\apr_proc_fork`
- `os\thread\apr_proc_kill`
- `os\thread\apr_proc_other_child_alert` — Notify the maintenance callback of a registered other child process that application has detected an event, such as death.
- `os\thread\apr_proc_other_child_refresh` — Test one specific other child processes and invoke the maintenance callback with the appropriate reason code, if still running, or the appropriate reason code if the process is no longer healthy.
- `os\thread\apr_proc_other_child_refresh_all` — Test all registered other child processes and invoke the maintenance callback with the appropriate reason code, if still running, or the appropriate reason code if the process is no longer healthy.
- `os\thread\apr_proc_other_child_register` — Register an other_child -- a child associated to its registered maintence callback.
- `os\thread\apr_proc_other_child_unregister` — Stop watching the specified other child.
- `os\thread\apr_proc_wait` — Wait for a child process to die
- `os\thread\apr_proc_wait_all_procs` — Wait for any current child process to die and return information about that child.
- `os\thread\apr_procattr_addrspace_set` — Determine if the child should start in its own address space or using the current one from its parent
- `os\thread\apr_procattr_child_err_set` — Set the child_err and parent_err values to existing apr_file_t values.
- `os\thread\apr_procattr_child_errfn_set` — Specify an error function to be called in the child process if APR encounters an error in the child prior to running the specified program.
- `os\thread\apr_procattr_child_in_set` — Set the child_in and/or parent_in values to existing apr_file_t values.
- `os\thread\apr_procattr_child_out_set` — Set the child_out and parent_out values to existing apr_file_t values.
- `os\thread\apr_procattr_cmdtype_set` — Set what type of command the child process will call.
- `os\thread\apr_procattr_create` — Create and initialize a new procattr variable
- `os\thread\apr_procattr_detach_set` — Determine if the child should start in detached state.
- `os\thread\apr_procattr_dir_set` — Set which directory the child process should start executing in.
- `os\thread\apr_procattr_error_check_set` — Specify that apr_proc_create() should do whatever it can to report failures to the caller of apr_proc_create(), rather than find out in the child.
- `os\thread\apr_procattr_group_set` — Set the group used for running process
- `os\thread\apr_procattr_io_set` — Determine if any of stdin, stdout, or stderr should be linked to pipes when starting a child process.
- `os\thread\apr_procattr_limit_set` — Set the Resource Utilization limits when starting a new process.
- `os\thread\apr_procattr_perms_set_register` — Register permission set function
- `os\thread\apr_procattr_user_set` — Set the username used for running process
- `os\thread\apr_proc_mutex_child_init` — Re-open a mutex in a child process.
- `os\thread\apr_proc_mutex_cleanup` — Destroy the mutex and free the memory associated with the lock.
- `os\thread\apr_proc_mutex_create` — Create and initialize a mutex that can be used to synchronize processes.
- `os\thread\apr_proc_mutex_defname` — Display the name of the default mutex: APR_LOCK_DEFAULT
- `os\thread\apr_proc_mutex_destroy` — Destroy the mutex and free the memory associated with the lock.
- `os\thread\apr_proc_mutex_lock` — Acquire the lock for the given mutex.
- `os\thread\apr_proc_mutex_lockfile`
- `os\thread\apr_proc_mutex_mech` — Get the mechanism of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.
- `os\thread\apr_proc_mutex_name` — Get the mechanism's name of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.
- `os\thread\apr_proc_mutex_timedlock` — Attempt to acquire the lock for the given mutex until timeout expires.
- `os\thread\apr_proc_mutex_trylock` — Attempt to acquire the lock for the given mutex.
- `os\thread\apr_proc_mutex_unlock` — Release the lock for the given mutex.
- `os\thread\SDL_WaitProcess` — Wait for a process to finish.

### Signals and handlers

A signal can be routed to a handler or have its blocking changed in the current context.

- `os\thread\apr_signal` — Set the signal handler function for a given signal
- `os\thread\apr_signal_block` — Block the delivery of a particular signal
- `os\thread\apr_signal_description_get` — Get the description for a specific signal number
- `os\thread\apr_signal_init`
- `os\thread\apr_signal_unblock` — Enable the delivery of a particular signal

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `os\thread\cute_cacheline_size`
- `os\thread\cute_core_count`
- `os\thread\cute_ram_size`

<a id="base-synchronized"></a>
## L2 structural synchronization

| Form | Action |
| --- | --- |
| `synchronized: lock code` | Execute a mutual-exclusion region and release the monitor on exit. |

[Synchronized](../../docs/spec/L2_spec_en.md#lowlevel-sync)

[All operator groups](../operators.en.md)
