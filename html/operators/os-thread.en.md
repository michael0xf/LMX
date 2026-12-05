# Threads and synchronization

Threads and synchronization — the Apache APR, Apache APR-util, cute_sync, gb, SDL 3 and TinyCThread libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Purpose and use |
| --- | --- |
| `id`, `key`, `threadkey` | A thread-local slot identifier; get/set accesses the current thread’s value. |
| `value`, `val`, `data`, `priv`, `new_mem` | A setter stores the supplied user pointer; a getter returns it or writes it through an output pointer. |
| `destructor`, `dtor`, `cleanup`, `dest`, `cont` | A destructor/cleanup releases slot data; APR cont selects the pool owning the key. |

- [`os\thread\SDL_CleanupTLS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41629) — Cleanup all TLS data for this thread.
- [`os\thread\SDL_GetTLS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49992) — Get the current thread's value associated with a thread local storage ID.
- [`os\thread\SDL_SetTLS`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55191) — Set the current thread's value associated with a thread local storage ID.
- [`os\thread\apr_threadkey_data_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12161)
- [`os\thread\apr_threadkey_data_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12175)
- [`os\thread\apr_threadkey_private_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12190)
- [`os\thread\apr_threadkey_private_delete`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12204)
- [`os\thread\apr_threadkey_private_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12216)
- [`os\thread\apr_threadkey_private_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12229)
- [`os\thread\tss_create`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L447) — Create a thread-specific storage.
- [`os\thread\tss_delete`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L460) — Delete a thread-specific storage.
- [`os\thread\tss_get`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L472) — Get the value for a thread-specific storage.
- [`os\thread\tss_set`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L484) — Set the value for a thread-specific storage.

### Thread creation and state

A thread runs supplied work; join waits for completion, while detach allows independent cleanup.

| Arguments | Meaning and use |
| --- | --- |
| `fn`, `func`, `proc`, `data`, `arg`, `udata` | Thread function and its data. APR `thread_data_set/get` separately stores/reads data identified by `key`. |
| `thread`, `thd`, `t`, `thr`, `new_thread` | Thread handle or state. APR create writes `new_thread`, thrd_create writes `thr`; subsequent operations take the created thread. |
| `name`, `props`, `priority`, `stack_size` | Name, SDL property set, current-thread priority and gb stack size in bytes. |
| `attr`, `new_attr`, `on`, `cont` | APR attributes and their creation output; `on` selects detached mode. `cont` is the pool for thread/attribute resources. |
| `status`, `retval`, `res` | Exit takes a completion code; wait/join writes the completed thread’s code through the output pointer. |
| `key`, `cleanup` | APR stored-data key and cleanup callback. `thread_data_get` writes the found address through `data`. |
| `pfnBeginThread`, `pfnEndThread` | Thread start/end functions from the selected Windows runtime for SDL Runtime variants. |
| `thr0`, `thr1` | Two input handles to test whether they identify the same thread. |

- [`os\thread\SDL_CreateThread`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45025) — Create a new thread with a default stack size.
- [`os\thread\SDL_CreateThreadRuntime`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45039) — The actual entry point for SDL_CreateThread.
- [`os\thread\SDL_CreateThreadWithProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45055) — Create a new thread with with the specified properties.
- [`os\thread\SDL_CreateThreadWithPropertiesRuntime`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45067) — The actual entry point for SDL_CreateThreadWithProperties.
- [`os\thread\SDL_DetachThread`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45463) — Let a thread clean up on exit without intervention.
- [`os\thread\SDL_GetCurrentThreadID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46934) — Get the thread identifier for the current thread.
- [`os\thread\SDL_GetThreadID`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50138) — Get the thread identifier for the specified thread.
- [`os\thread\SDL_GetThreadName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50150) — Get the thread name as it was specified in SDL_CreateThread().
- [`os\thread\SDL_GetThreadState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50162) — Get the current state of a thread.
- [`os\thread\SDL_SetCurrentThreadPriority`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54213) — Set the priority for the current thread.
- [`os\thread\SDL_WaitThread`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56890) — Wait for a thread to finish.
- [`os\thread\apr_thread_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11817) — Create a new thread of execution
- [`os\thread\apr_thread_data_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11833)
- [`os\thread\apr_thread_data_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11847) — Set user data associated with the current thread.
- [`os\thread\apr_thread_detach`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11862)
- [`os\thread\apr_thread_exit`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11874) — stop the current thread
- [`os\thread\apr_thread_join`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11887) — block until the desired thread stops executing.
- [`os\thread\apr_thread_yield`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12086) — force the current thread to yield the processor
- [`os\thread\apr_threadattr_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12097) — Create and initialize a new threadattr variable
- [`os\thread\apr_threadattr_detach_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12110) — Get the detach state for this threadattr.
- [`os\thread\apr_threadattr_detach_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12122) — Set if newly created threads should be created in detached state.
- [`os\thread\cute_thread_create`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L725)
- [`os\thread\cute_thread_detach`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L739) — An optimization, meaning the thread will never have `cute_thread_wait` called on it.
- [`os\thread\cute_thread_get_id`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L751)
- [`os\thread\cute_thread_id`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L763)
- [`os\thread\cute_thread_wait`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L774) — Waits until the thread exits (unless it has already exited), and returns the thread's return code.
- [`os\thread\gb_thread_current_id`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6065)
- [`os\thread\gb_thread_destroy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6076)
- [`os\thread\gb_thread_init`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6088)
- [`os\thread\gb_thread_is_running`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6100)
- [`os\thread\gb_thread_join`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6112)
- [`os\thread\gb_thread_set_name`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6124)
- [`os\thread\gb_thread_start`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6137)
- [`os\thread\gb_thread_start_with_stack`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6151)
- [`os\thread\thrd_create`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L371) — Create a new thread.
- [`os\thread\thrd_current`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L385) — Identify the calling thread.
- [`os\thread\thrd_detach`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L396)
- [`os\thread\thrd_equal`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L408) — Compare two thread identifiers.
- [`os\thread\thrd_exit`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L208) — Terminate execution of the calling thread.
- [`os\thread\thrd_join`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L421) — Wait for a thread to terminate.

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

`signal_handler` is the callback to which APR passes a received signal number for handling in a dedicated signal thread.

- [`os\thread\apr_setup_signal_thread`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10203) — Setup the process for a single thread to be used for all signal handling.
- [`os\thread\apr_signal_thread`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10396)

### One-time initialization

These operations coordinate shared initialization among participants.

`control` is the once control shared by calling threads; `func` executes once. `apr_thread_once_init` creates the control in pool `p`.

- [`os\thread\apr_thread_once`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11975) — Run the specified function one time, regardless of how many threads call it.
- [`os\thread\apr_thread_once_init`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11988) — Initialize the control variable for apr_thread_once.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`attr` is the thread-attributes object; `guardsize` sets the guard area and `stacksize` the stack size. Both sizes are bytes.

- [`os\thread\apr_threadattr_guardsize_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12135) — Set the stack guard area size of newly created threads.
- [`os\thread\apr_threadattr_stacksize_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12148) — Set the stack size of newly created threads.

### Timers and time

A timer schedules handling after an interval; time queries help determine the next step.

`time_point` specifies a sleep duration as a timespec: seconds and nanoseconds; `remaining` receives the unused duration on interruption. Thrd_yield takes no arguments.

- [`os\thread\thrd_sleep`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L434) — Put the calling thread to sleep.
- [`os\thread\thrd_yield`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L215) — Yield execution to another thread.

<a id="purpose-mutex"></a>
## Mutexes and critical sections

Hold a lock while accessing shared data and release it on every exit from the protected region.

### Locks

A lock restricts concurrent access to shared data; release it after the protected region.

#### State preparation and reset

| Arguments | Purpose and use |
| --- | --- |
| `mutex`, `m`, `mtx`, `rwlock` | An output handle or storage for a mutex/rwlock object, as specified by the selected create/init signature. |
| `flags`, `type`, `mech`, `fname`, `pool` | Flags select the mutex type; APR mech/fname selects an interprocess mechanism and optional lock file, and pool owns the object. |

- [`os\thread\SDL_CreateMutex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44780) — Create a new mutex.
- [`os\thread\SDL_CreateRWLock`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44856) — Create a new read/write lock.
- [`os\thread\apr_global_mutex_child_init`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7308) — Re-open a mutex in a child process.
- [`os\thread\apr_global_mutex_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7322) — Create and initialize a mutex that can be used to synchronize both processes and threads.
- [`os\thread\cute_mutex_create`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L572) — Creates an unlocked mutex.
- [`os\thread\gb_mutex_init`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4493)
- [`os\thread\apr_thread_mutex_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11900) — Create and initialize a mutex that can be used to synchronize threads.
- [`os\thread\apr_thread_rwlock_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12001) — Create and initialize a read-write lock that can be used to synchronize threads.
- [`os\thread\mtx_init`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L309) — Create a mutex object.
- [`os\thread\cute_rw_lock_create`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L630) — Constructs an unlocked mutual exclusion read/write lock.

#### Completion and release

`mutex`, `rwlock`, `m`, `mtx` or `rw` selects a synchronization object to destroy. Use the destroy operation from the same API as create/init.

- [`os\thread\SDL_DestroyMutex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45319) — Destroy a mutex created with SDL_CreateMutex().
- [`os\thread\SDL_DestroyRWLock`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45367) — Destroy a read/write lock created with SDL_CreateRWLock().
- [`os\thread\apr_global_mutex_destroy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7337) — Destroy the mutex and free the memory associated with the lock.
- [`os\thread\cute_mutex_destroy`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L583)
- [`os\thread\gb_mutex_destroy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4481)
- [`os\thread\apr_thread_mutex_destroy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11914) — Destroy the mutex and free the memory associated with the lock.
- [`os\thread\apr_thread_rwlock_destroy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12014) — Destroy the read-write lock and free the associated memory.
- [`os\thread\mtx_destroy`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L297) — Release any resources used by the given mutex.
- [`os\thread\cute_rw_lock_destroy`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L641) — Destroys the internal semaphores, and mutex.

#### Operations on working state

| Arguments | Purpose and use |
| --- | --- |
| `mutex`, `rwlock`, `lock`, `m`, `mtx`, `rw` | A mutex/rwlock/spinlock object selects the synchronized resource; lock/trylock/unlock selects the action, and read/write selects the rwlock mode. |
| `timeout`, `ts` | APR timedlock takes a relative timeout in microseconds; mtx_timedlock takes an absolute UTC deadline as a timespec. |
| `a`, `time_out` | A GB atomic spin lock uses atomic a; time_out limits attempts, and a negative value leaves the wait without that limit. |

- [`os\thread\SDL_LockMutex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51643)
- [`os\thread\SDL_LockRWLockForReading`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51667) — Lock the read/write lock for _read only_ operations.
- [`os\thread\SDL_LockRWLockForWriting`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51679) — Lock the read/write lock for _write_ operations.
- [`os\thread\SDL_LockSpinlock`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51691) — Lock a spin lock by setting it to a non-zero value.
- [`os\thread\SDL_TryLockMutex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56310) — Try to lock a mutex without blocking.
- [`os\thread\SDL_TryLockRWLockForReading`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56322) — Try to lock a read/write lock _for reading_ without blocking.
- [`os\thread\SDL_TryLockRWLockForWriting`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56334) — Try to lock a read/write lock _for writing_ without blocking.
- [`os\thread\SDL_TryLockSpinlock`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56346) — Try to lock a spin lock by setting it to a non-zero value.
- [`os\thread\SDL_UnlockMutex`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56432)
- [`os\thread\SDL_UnlockRWLock`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56456) — Unlock the read/write lock.
- [`os\thread\SDL_UnlockSpinlock`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56468) — Unlock a spin lock by setting it to 0.
- [`os\thread\apr_global_mutex_lock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7349) — Acquire the lock for the given mutex.
- [`os\thread\apr_global_mutex_lockfile`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7361)
- [`os\thread\apr_global_mutex_mech`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7373) — Get the mechanism of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.
- [`os\thread\apr_global_mutex_timedlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7397) — Attempt to acquire the lock for the given mutex until timeout expires.
- [`os\thread\apr_global_mutex_trylock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7410) — Attempt to acquire the lock for the given mutex.
- [`os\thread\apr_global_mutex_unlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7422) — Release the lock for the given mutex.
- [`os\thread\gb_mutex_lock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4505)
- [`os\thread\gb_mutex_try_lock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4517)
- [`os\thread\gb_mutex_unlock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4529)
- [`os\thread\apr_thread_mutex_lock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11926) — Acquire the lock for the given mutex.
- [`os\thread\apr_thread_mutex_timedlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11938) — Attempt to acquire the lock for the given mutex until timeout expires.
- [`os\thread\apr_thread_mutex_trylock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11951) — Attempt to acquire the lock for the given mutex.
- [`os\thread\apr_thread_mutex_unlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11963) — Release the lock for the given mutex.
- [`os\thread\apr_thread_rwlock_rdlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12026) — Acquire a shared-read lock on the given read-write lock.
- [`os\thread\apr_thread_rwlock_tryrdlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12038) — Attempt to acquire the shared-read lock on the given read-write lock.
- [`os\thread\apr_thread_rwlock_trywrlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12050) — Attempt to acquire the exclusive-write lock on the given read-write lock.
- [`os\thread\apr_thread_rwlock_unlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12062) — Release either the read or write lock currently held by the calling thread associated with the given read-write lock.
- [`os\thread\apr_thread_rwlock_wrlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L12074) — Acquire an exclusive-write lock on the given read-write lock.
- [`os\thread\mtx_lock`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L322) — Lock the given mutex.
- [`os\thread\mtx_timedlock`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L334)
- [`os\thread\mtx_trylock`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L347) — Try to lock the given mutex.
- [`os\thread\mtx_unlock`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L359) — Unlock the given mutex.
- [`os\thread\gb_atomic32_spin_lock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3058)
- [`os\thread\gb_atomic32_spin_unlock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3071)
- [`os\thread\gb_atomic64_spin_lock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3186)
- [`os\thread\gb_atomic64_spin_unlock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3199)
- [`os\thread\gb_atomic_ptr_spin_lock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3314)
- [`os\thread\gb_atomic_ptr_spin_unlock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3327)
- [`os\thread\cute_lock`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L560)
- [`os\thread\cute_read_lock`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L606)
- [`os\thread\cute_read_unlock`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L618) — Undoes a single call to `cute_read_lock`.
- [`os\thread\cute_trylock`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L849) — Attempts to lock the mutex without blocking.
- [`os\thread\cute_unlock`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L861)
- [`os\thread\cute_write_lock`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L873)
- [`os\thread\cute_write_unlock`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L885) — Undoes a single call to `cute_write_lock`.

#### State and parameter queries

`mutex` is an APR global mutex; the result names the mechanism it uses.

- [`os\thread\apr_global_mutex_name`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7385) — Get the mechanism's name of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.

### One-time initialization

These operations coordinate shared initialization among participants.

`state` is an SDL_InitState shared between threads. ShouldInit/ShouldQuit selects a thread for the transition; SetInitialized records the outcome according to `initialized`.

- [`os\thread\SDL_SetInitialized`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54587) — Finish an initialization state transition.
- [`os\thread\SDL_ShouldInit`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55790)
- [`os\thread\SDL_ShouldQuit`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55802)

<a id="purpose-conditions"></a>
## Conditions, events and semaphores

A condition variable waits for a state change, an event signals readiness, and a semaphore counts permits.

### Semaphores and permits

Waiting acquires a permit and post makes a permit available to a waiting participant.

| Arguments | Purpose and use |
| --- | --- |
| `semaphore`, `sem`, `s` | A semaphore holds available permits; wait takes one, and post/signal adds permits. |
| `initial_count`, `initial_value`, `count` | Initial permit count and the number added by multi-post. |
| `timeoutMS` | An SDL wait limit in milliseconds; -1 means an unlimited wait. |

- [`os\thread\cute_semaphore_create`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L653) — Creates a semaphore with an initial internal value of `initial_count`.
- [`os\thread\cute_semaphore_destroy`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L665)
- [`os\thread\cute_semaphore_post`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L677) — Automically increments the semaphore's value and then wakes a sleeping thread.
- [`os\thread\cute_semaphore_try`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L689) — Non-blocking version of `cute_semaphore_wait`.
- [`os\thread\cute_semaphore_value`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L701)
- [`os\thread\cute_semaphore_wait`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L713) — Suspends the calling thread's execution unless the semaphore's value is positive.
- [`os\thread\gb_semaphore_destroy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5316)
- [`os\thread\gb_semaphore_init`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5328)
- [`os\thread\gb_semaphore_post`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5340)
- [`os\thread\gb_semaphore_release`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5353)
- [`os\thread\gb_semaphore_wait`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5365)
- [`os\thread\SDL_CreateSemaphore`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44892)
- [`os\thread\SDL_DestroySemaphore`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45391)
- [`os\thread\SDL_GetSemaphoreValue`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49653) — Get the current value of a semaphore.
- [`os\thread\SDL_SignalSemaphore`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55985) — Atomically increment a semaphore's value and wake waiting threads.
- [`os\thread\SDL_TryWaitSemaphore`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56358) — See if a semaphore has a positive value and decrement it if it does.
- [`os\thread\SDL_WaitSemaphore`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56865) — Wait until a semaphore has a positive value and then decrements it.
- [`os\thread\SDL_WaitSemaphoreTimeout`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56877) — Wait until a semaphore has a positive value and then decrements it.

### Condition variables

Waiting is associated with a mutex and a predicate; signaling wakes waiting threads.

| Arguments | Purpose and use |
| --- | --- |
| `cond`, `cv`, `mutex`, `mtx` | A condition is associated with state protected by a mutex. Wait is called with the mutex locked, releases it while waiting and reacquires it before returning. |
| `timeout`, `timeoutMS`, `ts`, `pool` | APR timeout is relative microseconds; SDL timeoutMS is milliseconds (-1 for unlimited); cnd_timedwait ts is an absolute UTC deadline. A pool owns the APR condition. |

- [`os\thread\apr_thread_cond_broadcast`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11741) — Signals all threads blocking on the given condition variable.
- [`os\thread\apr_thread_cond_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11753) — Create and initialize a condition variable that can be used to signal and schedule threads in a single process.
- [`os\thread\apr_thread_cond_destroy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11766) — Destroy the condition variable and free the associated memory.
- [`os\thread\apr_thread_cond_signal`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11778) — Signals a single thread, if one exists, that is blocking on the given condition variable.
- [`os\thread\apr_thread_cond_timedwait`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11790) — Put the active calling thread to sleep until signaled to wake up or the timeout is reached.
- [`os\thread\apr_thread_cond_wait`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11804) — Put the active calling thread to sleep until signaled to wake up.
- [`os\thread\cnd_broadcast`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L222) — Broadcast a condition variable.
- [`os\thread\cnd_destroy`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L234) — Release any resources used by the given condition variable.
- [`os\thread\cnd_init`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L246) — Create a condition variable object.
- [`os\thread\cnd_signal`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L258) — Signal a condition variable.
- [`os\thread\cnd_timedwait`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L270) — Wait for a condition variable to become signaled.
- [`os\thread\cnd_wait`](../../docs/core_catalog/bindings/systems_tinycthread.lm3#L284) — Wait for a condition variable to become signaled.
- [`os\thread\SDL_BroadcastCondition`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44023) — Restart all threads that are waiting on the condition variable.
- [`os\thread\SDL_CreateCondition`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44572) — Create a condition variable.
- [`os\thread\SDL_DestroyCondition`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45246) — Destroy a condition variable.
- [`os\thread\SDL_SignalCondition`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55973) — Restart one of the threads that are waiting on the condition variable.
- [`os\thread\SDL_WaitCondition`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56759) — Wait until a condition variable is signaled.
- [`os\thread\SDL_WaitConditionTimeout`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56772) — Wait until a condition variable is signaled or a certain time has passed.
- [`os\thread\cute_cv_wait`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L523) — Places a thread to wait on the condition variable.
- [`os\thread\cute_cv_create`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L500) — Constructs a condition variable, used to sleep or wake threads.
- [`os\thread\cute_cv_destroy`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L511)
- [`os\thread\cute_cv_wake_all`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L536) — Signals all sleeping threads to wake that are waiting on the condition variable.
- [`os\thread\cute_cv_wake_one`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L548) — Signals a single thread to wake that are waiting on the condition variable.

<a id="purpose-atomics"></a>
## Atomic operations

Reads, writes and compare-and-swap define indivisible actions on a selected variable.

### Atomic reads and updates

Each operation specifies one indivisible action on the selected variable.

| Arguments | Purpose and use |
| --- | --- |
| `a`, `mem`, `p`, `atomic` | The address of an atomic value: an integer of the corresponding width or a pointer. |
| `v`, `val`, `value`, `addend`, `operand` | A new value for store/exchange or an operand for add/bitwise operations. |
| `oldval`, `newval`, `with`, `cmp`, `expected`, `desired` | Compare-exchange compares the current value with expected/cmp/oldval and, on a match, writes desired/with/newval; the particular function determines the return form. |

- [`os\thread\SDL_AddAtomicInt`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43388) — Add to an atomic variable.
- [`os\thread\SDL_AddAtomicU32`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43401) — Add to an atomic variable.
- [`os\thread\SDL_CompareAndSwapAtomicInt`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44285) — Set an atomic variable to a new value if it is currently an old value.
- [`os\thread\SDL_CompareAndSwapAtomicPointer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44299) — Set a pointer to a new value if it is currently an old value.
- [`os\thread\SDL_CompareAndSwapAtomicU32`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44313) — Set an atomic variable to a new value if it is currently an old value.
- [`os\thread\SDL_GetAtomicInt`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46414) — Get the value of an atomic variable.
- [`os\thread\SDL_GetAtomicPointer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46426) — Get the value of a pointer atomically.
- [`os\thread\SDL_GetAtomicU32`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46438) — Get the value of an atomic variable.
- [`os\thread\SDL_SetAtomicInt`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54009) — Set an atomic variable to a value.
- [`os\thread\SDL_SetAtomicPointer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54022) — Set a pointer to a value atomically.
- [`os\thread\SDL_SetAtomicU32`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54035) — Set an atomic variable to a value.
- [`os\thread\apr_atomic_add32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5300) — atomically add 'val' to an apr_uint32_t
- [`os\thread\apr_atomic_add64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5313) — atomically add 'val' to an apr_uint64_t
- [`os\thread\apr_atomic_cas32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5326) — compare an apr_uint32_t's value with 'cmp'.
- [`os\thread\apr_atomic_cas64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5340) — compare an apr_uint64_t's value with 'cmp'.
- [`os\thread\apr_atomic_casptr`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5354) — compare the pointer's value with cmp.
- [`os\thread\apr_atomic_dec32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5368) — atomically decrement an apr_uint32_t by 1
- [`os\thread\apr_atomic_dec64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5380) — atomically decrement an apr_uint64_t by 1
- [`os\thread\apr_atomic_inc32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5392) — atomically increment an apr_uint32_t by 1
- [`os\thread\apr_atomic_inc64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5404) — atomically increment an apr_uint64_t by 1
- [`os\thread\apr_atomic_init`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5416) — this function is required on some platforms to initialize the atomic operation's internal structures
- [`os\thread\apr_atomic_read32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5428) — atomically read an apr_uint32_t from memory
- [`os\thread\apr_atomic_read64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5440) — atomically read an apr_uint64_t from memory
- [`os\thread\apr_atomic_set32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5452) — atomically set an apr_uint32_t in memory
- [`os\thread\apr_atomic_set64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5465) — atomically set an apr_uint64_t in memory
- [`os\thread\apr_atomic_sub32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5478) — atomically subtract 'val' from an apr_uint32_t
- [`os\thread\apr_atomic_sub64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5491) — atomically subtract 'val' from an apr_uint64_t
- [`os\thread\apr_atomic_xchg32`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5504) — exchange an apr_uint32_t's value with 'val'.
- [`os\thread\apr_atomic_xchg64`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5517) — exchange an apr_uint64_t's value with 'val'.
- [`os\thread\apr_atomic_xchgptr`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5530) — exchange a pair of pointer values
- [`os\thread\cute_atomic_add`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L387) — Atomically adds `addend` at `atomic` and returns the old value at `atomic`.
- [`os\thread\cute_atomic_cas`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L400) — Atomically sets `atomic` to `value` if `expected` equals `atomic`.
- [`os\thread\cute_atomic_get`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L414) — Atomically fetches the value at `atomic`.
- [`os\thread\cute_atomic_ptr_cas`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L426) — Atomically sets `atomic` to `value` if `expected` equals `atomic`.
- [`os\thread\cute_atomic_ptr_get`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L440) — Atomically fetches the value at `atomic`.
- [`os\thread\cute_atomic_ptr_set`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L452) — Atomically sets `value` at `atomic` and returns the old value at `atomic`.
- [`os\thread\cute_atomic_set`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L465) — Atomically sets `value` at `atomic` and returns the old value at `atomic`.
- [`os\thread\gb_atomic32_compare_exchange`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2980)
- [`os\thread\gb_atomic32_exchanged`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L2994)
- [`os\thread\gb_atomic32_fetch_add`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3007)
- [`os\thread\gb_atomic32_fetch_and`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3020)
- [`os\thread\gb_atomic32_fetch_or`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3033)
- [`os\thread\gb_atomic32_load`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3046)
- [`os\thread\gb_atomic32_store`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3083)
- [`os\thread\gb_atomic32_try_acquire_lock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3096)
- [`os\thread\gb_atomic64_compare_exchange`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3108)
- [`os\thread\gb_atomic64_exchanged`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3122)
- [`os\thread\gb_atomic64_fetch_add`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3135)
- [`os\thread\gb_atomic64_fetch_and`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3148)
- [`os\thread\gb_atomic64_fetch_or`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3161)
- [`os\thread\gb_atomic64_load`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3174)
- [`os\thread\gb_atomic64_store`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3211)
- [`os\thread\gb_atomic64_try_acquire_lock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3224)
- [`os\thread\gb_atomic_ptr_compare_exchange`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3236)
- [`os\thread\gb_atomic_ptr_exchanged`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3250)
- [`os\thread\gb_atomic_ptr_fetch_add`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3263)
- [`os\thread\gb_atomic_ptr_fetch_and`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3276)
- [`os\thread\gb_atomic_ptr_fetch_or`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3289)
- [`os\thread\gb_atomic_ptr_load`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3302)
- [`os\thread\gb_atomic_ptr_store`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3339)
- [`os\thread\gb_atomic_ptr_try_acquire_lock`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3352)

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

There are no explicit arguments. Compiler/acquire/release barriers impose their respective memory-access ordering; CPU pause supplies a wait instruction for a spin loop.

- [`os\thread\SDL_CPUPauseInstruction`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41624)
- [`os\thread\SDL_CompilerBarrier`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41634)
- [`os\thread\SDL_MemoryBarrierAcquireFunction`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41766) — Insert a memory acquire barrier (function version).
- [`os\thread\SDL_MemoryBarrierReleaseFunction`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41771) — Insert a memory release barrier (function version).

<a id="purpose-workers"></a>
## Work queues and pools

A queue retains jobs that worker threads fetch and execute.

### Coordinating work phases

A synchronization object tracks participants and completion of the current phase.

`s` is a gbSync coordinating threads reaching a stage; `count` sets the number of participants needed to complete the stage.

- [`os\thread\gb_sync_reach_and_wait`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6004)
- [`os\thread\gb_sync_destroy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5968)
- [`os\thread\gb_sync_init`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5980)
- [`os\thread\gb_sync_reach`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L5992)
- [`os\thread\gb_sync_release`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6016)
- [`os\thread\gb_sync_set_target`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L6028)

### Work queues

Work is queued and executed by worker threads; completion is coordinated with remaining jobs.

| Arguments | Purpose and use |
| --- | --- |
| `me`, `pool`, `init_threads`, `max_threads`, `thread_count`, `cnt`, `mem_ctx` | The pool selects a work queue; init/max/thread_count specifies worker counts, and an APR pool or mem_ctx owns its storage. |
| `func`, `param`, `priority`, `owner`, `time` | A task is callback func with param; priority selects order, and owner tags tasks for grouped cancellation. APR schedule time is a delay in microseconds. |
| `timeout`, `thd`, `val` | APR `timeout` is idle-thread wait time in microseconds. `thd` selects the thread whose task owner is written through `owner`. `val` is the queued-task threshold for creating another worker. |

- [`os\thread\apr_thread_pool_busy_count`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6560) — Get the current number of busy threads
- [`os\thread\apr_thread_pool_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6572) — Create a thread pool
- [`os\thread\apr_thread_pool_destroy`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6587) — Destroy the thread pool and stop all the threads
- [`os\thread\apr_thread_pool_idle_count`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6599) — Get the current number of idle threads
- [`os\thread\apr_thread_pool_idle_max_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6611) — Access function for the maximum number of idle threads
- [`os\thread\apr_thread_pool_idle_max_set`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6623) — Access function for the maximum number of idle threads.
- [`os\thread\apr_thread_pool_idle_wait_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6636) — Access function for the maximum wait time (in microseconds) of an idling thread that exceeds the maximum number of idling threads
- [`os\thread\apr_thread_pool_idle_wait_set`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6648) — Access function for the maximum wait time (in microseconds) of an idling thread that exceeds the maximum number of idling threads.
- [`os\thread\apr_thread_pool_push`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6661) — Schedule a task to the bottom of the tasks of same priority.
- [`os\thread\apr_thread_pool_schedule`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6677) — Schedule a task to be run after a delay
- [`os\thread\apr_thread_pool_scheduled_tasks_count`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6693) — Get the current number of scheduled tasks waiting in the queue
- [`os\thread\apr_thread_pool_task_owner_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6705) — Get owner of the task currently been executed by the thread.
- [`os\thread\apr_thread_pool_tasks_cancel`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6718) — Cancel tasks submitted by the owner.
- [`os\thread\apr_thread_pool_tasks_count`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6731) — Get the current number of tasks waiting in the queue
- [`os\thread\apr_thread_pool_tasks_high_count`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6743) — Get high water mark of the number of tasks waiting to run
- [`os\thread\apr_thread_pool_tasks_run_count`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6755) — Get number of tasks that have run
- [`os\thread\apr_thread_pool_thread_max_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6767) — Access function for the maximum number of threads
- [`os\thread\apr_thread_pool_thread_max_set`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6779) — Access function for the maximum number of threads.
- [`os\thread\apr_thread_pool_threads_count`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6792) — Get the current number of threads
- [`os\thread\apr_thread_pool_threads_high_count`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6804) — Get high water mark of the number of threads
- [`os\thread\apr_thread_pool_threads_idle_timeout_count`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6816) — Get the number of idle threads that were destroyed after timing out
- [`os\thread\apr_thread_pool_threshold_get`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6828) — Access function for the threshold of tasks in queue to trigger a new thread.
- [`os\thread\apr_thread_pool_threshold_set`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6840) — Access function for the threshold of tasks in queue to trigger a new thread.
- [`os\thread\apr_thread_pool_top`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L6853) — Schedule a task to the top of the tasks of same priority.
- [`os\thread\cute_threadpool_add_task`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L786)
- [`os\thread\cute_threadpool_create`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L800) — Constructs a threadpool containing `thread_count`, useful for implementing job/task systems. `mem_ctx` can be NULL, and is used for custom allocation purposes.
- [`os\thread\cute_threadpool_destroy`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L813) — Cleans up all resources created from `cute_threadpool_create`.
- [`os\thread\cute_threadpool_kick`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L825) — Wakes internal threads to perform tasks and immediately returns.
- [`os\thread\cute_threadpool_kick_and_wait`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L837) — Wakes internal threads to perform tasks, and waits for all tasks to complete before returning.

<a id="purpose-utilities"></a>
## Processes and waiting

Shared operations start processes, configure state and control waiting.

### Process creation and completion

Start a process with arguments and an environment; separate methods access its streams and wait for completion.

| Arguments | Purpose and use |
| --- | --- |
| `args`, `progname`, `env`, `props`, `attr`, `pipe_stdio` | A program and argv/environment specify the process to launch; properties/attributes configure creation and standard streams. |
| `process`, `proc`, `new_proc`, `pool`, `cont` | A handle/descriptor selects a process; create/fork fills a new descriptor, and an APR pool owns it. |
| `in`, `out`, `err`, `child_in`, `parent_in`, `child_out`, `parent_out`, `child_err`, `parent_err`, `write_fd` | Both pipe ends are separate: child descriptors become the child’s standard streams, while parent descriptors remain with the caller. |
| `exitcode`, `status`, `exitwhy`, `reason`, `waithow`, `how`, `force`, `sig` | Wait receives exit status and termination reason; its mode selects blocking/nonblocking behavior. Kill takes force in SDL or a signal number in APR. |
| `dir`, `username`, `groupname`, `limit`, `what`, `detach`, `daemonize`, `cmd` | Attributes set the working directory, account, resource limits, detach behavior and command-launch mode. |
| `maintenance`, `data`, `ocr`, `errfn`, `perms_set_fn` | Callbacks receive child-process lifecycle/errors or set permissions; data links a callback to the application. |
| `new_attr`, `a`, `p`, `addrspace`, `chk`, `password`, `perms` | `new_attr` receives new process attributes; `a`/`p` are APR pools. `addrspace` selects a separate address space, and `chk` enables extra launch checks. `password` supports the selected user account on platforms that require it; `perms` supplies permissions for the access-setting callback. |
| `datasize`, `block` | `SDL_ReadProcess` writes its captured output length in bytes to `datasize`. `block` selects blocking behavior in `SDL_WaitProcess`. |
| `mutex`, `fname`, `mech`, `timeout` | The separate APR process-mutex family takes `mutex`, an optional lock file `fname` and mechanism `mech`. `timeout` is relative microseconds; zero or a negative value requests an immediate attempt. |

- [`os\thread\SDL_CreateProcess`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44820) — Create a new process.
- [`os\thread\SDL_CreateProcessWithProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44833) — Create a new process with the specified properties.
- [`os\thread\SDL_DestroyProcess`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45343) — Destroy a previously created process object.
- [`os\thread\SDL_GetProcessInput`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49067) — Get the SDL_IOStream associated with process standard input.
- [`os\thread\SDL_GetProcessOutput`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49079) — Get the SDL_IOStream associated with process standard output.
- [`os\thread\SDL_GetProcessProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49091) — Get the properties associated with a process.
- [`os\thread\SDL_KillProcess`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51446)
- [`os\thread\SDL_ReadProcess`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52583) — Read all the output from a process.
- [`os\thread\apr_pool_note_subprocess`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9304) — Register a process to be killed when a pool dies.
- [`os\thread\apr_proc_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9425) — Create a new process and execute a new program within that process.
- [`os\thread\apr_proc_detach`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9442) — Detach the process from the controlling terminal.
- [`os\thread\apr_proc_fork`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9454)
- [`os\thread\apr_proc_kill`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9467)
- [`os\thread\apr_proc_other_child_alert`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9629) — Notify the maintenance callback of a registered other child process that application has detected an event, such as death.
- [`os\thread\apr_proc_other_child_refresh`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9643) — Test one specific other child processes and invoke the maintenance callback with the appropriate reason code, if still running, or the appropriate reason code if the process is no longer healthy.
- [`os\thread\apr_proc_other_child_refresh_all`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9656) — Test all registered other child processes and invoke the maintenance callback with the appropriate reason code, if still running, or the appropriate reason code if the process is no longer healthy.
- [`os\thread\apr_proc_other_child_register`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9668) — Register an other_child -- a child associated to its registered maintence callback.
- [`os\thread\apr_proc_other_child_unregister`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9684) — Stop watching the specified other child.
- [`os\thread\apr_proc_wait`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9696) — Wait for a child process to die
- [`os\thread\apr_proc_wait_all_procs`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9711) — Wait for any current child process to die and return information about that child.
- [`os\thread\apr_procattr_addrspace_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9727) — Determine if the child should start in its own address space or using the current one from its parent
- [`os\thread\apr_procattr_child_err_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9740) — Set the child_err and parent_err values to existing apr_file_t values.
- [`os\thread\apr_procattr_child_errfn_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9754) — Specify an error function to be called in the child process if APR encounters an error in the child prior to running the specified program.
- [`os\thread\apr_procattr_child_in_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9767) — Set the child_in and/or parent_in values to existing apr_file_t values.
- [`os\thread\apr_procattr_child_out_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9781) — Set the child_out and parent_out values to existing apr_file_t values.
- [`os\thread\apr_procattr_cmdtype_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9795) — Set what type of command the child process will call.
- [`os\thread\apr_procattr_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9808) — Create and initialize a new procattr variable
- [`os\thread\apr_procattr_detach_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9821) — Determine if the child should start in detached state.
- [`os\thread\apr_procattr_dir_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9834) — Set which directory the child process should start executing in.
- [`os\thread\apr_procattr_error_check_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9847) — Specify that apr_proc_create() should do whatever it can to report failures to the caller of apr_proc_create(), rather than find out in the child.
- [`os\thread\apr_procattr_group_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9860) — Set the group used for running process
- [`os\thread\apr_procattr_io_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9873) — Determine if any of stdin, stdout, or stderr should be linked to pipes when starting a child process.
- [`os\thread\apr_procattr_limit_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9888) — Set the Resource Utilization limits when starting a new process.
- [`os\thread\apr_procattr_perms_set_register`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9902) — Register permission set function
- [`os\thread\apr_procattr_user_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9917) — Set the username used for running process
- [`os\thread\apr_proc_mutex_child_init`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9480) — Re-open a mutex in a child process.
- [`os\thread\apr_proc_mutex_cleanup`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9494) — Destroy the mutex and free the memory associated with the lock.
- [`os\thread\apr_proc_mutex_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9506) — Create and initialize a mutex that can be used to synchronize processes.
- [`os\thread\apr_proc_mutex_defname`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9521) — Display the name of the default mutex: APR_LOCK_DEFAULT
- [`os\thread\apr_proc_mutex_destroy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9532) — Destroy the mutex and free the memory associated with the lock.
- [`os\thread\apr_proc_mutex_lock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9544) — Acquire the lock for the given mutex.
- [`os\thread\apr_proc_mutex_lockfile`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9556)
- [`os\thread\apr_proc_mutex_mech`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9568) — Get the mechanism of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.
- [`os\thread\apr_proc_mutex_name`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9580) — Get the mechanism's name of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.
- [`os\thread\apr_proc_mutex_timedlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9592) — Attempt to acquire the lock for the given mutex until timeout expires.
- [`os\thread\apr_proc_mutex_trylock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9605) — Attempt to acquire the lock for the given mutex.
- [`os\thread\apr_proc_mutex_unlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L9617) — Release the lock for the given mutex.
- [`os\thread\SDL_WaitProcess`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56851) — Wait for a process to finish.

### Signals and handlers

A signal can be routed to a handler or have its blocking changed in the current context.

`signo`/`signum` selects a signal; `func` is its handler. Block/unblock changes the signal mask, description_get returns its description, and init takes pool `pglobal`.

- [`os\thread\apr_signal`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10347) — Set the signal handler function for a given signal
- [`os\thread\apr_signal_block`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10360) — Block the delivery of a particular signal
- [`os\thread\apr_signal_description_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10372) — Get the description for a specific signal number
- [`os\thread\apr_signal_init`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10384)
- [`os\thread\apr_signal_unblock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L10408) — Enable the delivery of a particular signal

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

There are no arguments; the results report cache-line size in bytes, CPU core count and RAM in megabytes.

- [`os\thread\cute_cacheline_size`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L478)
- [`os\thread\cute_core_count`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L489)
- [`os\thread\cute_ram_size`](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3#L595)

<a id="base-synchronized"></a>
## L2 structural synchronization

| Form | Action |
| --- | --- |
| `synchronized: lock code` | Execute a mutual-exclusion region and release the monitor on exit. |

[Synchronized](../../docs/spec/L2_spec_en.md#lowlevel-sync)

[All operator groups](../operators.en.md)
