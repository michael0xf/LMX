# Threads and synchronization

Threads and synchronization — the Apache APR, Apache APR-util, cute_sync, gb, SDL 3 and TinyCThread libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `os\thread`.

A thread runs work concurrently; a mutex protects shared data, a condition variable waits for changes, and a semaphore counts available permits. Atomic operations update individual values with defined guarantees; coordinate thread completion with its data lifetime.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sync | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L11645) | Native atomic, mutex, semaphore and thread-pool primitives for low-level integration. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L12324) | Memory, strings, containers, files and system services. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L9252) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L11254) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L13163) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |
| TinyCThread | [Help](../../docs/core_catalog/bindings/systems_tinycthread.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L14261) | System threads, mutexes, condition variables and thread-local storage. |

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

- [`os\thread\CleanupTLS`](../../docs/core_catalog/bindings/os.lm2#L13697) — Cleanup all TLS data for this thread.
- [`os\thread\GetTLS`](../../docs/core_catalog/bindings/os.lm2#L13489) — Get the current thread's value associated with a thread local storage ID.
- [`os\thread\SetTLS`](../../docs/core_catalog/bindings/os.lm2#L13330) — Set the current thread's value associated with a thread local storage ID.
- [`os\thread\threadkey_data_get`](../../docs/core_catalog/bindings/os.lm2#L9929)
- [`os\thread\threadkey_data_set`](../../docs/core_catalog/bindings/os.lm2#L9683)
- [`os\thread\threadkey_private_create`](../../docs/core_catalog/bindings/os.lm2#L9412)
- [`os\thread\threadkey_private_delete`](../../docs/core_catalog/bindings/os.lm2#L9939)
- [`os\thread\threadkey_private_get`](../../docs/core_catalog/bindings/os.lm2#L10141)
- [`os\thread\threadkey_private_set`](../../docs/core_catalog/bindings/os.lm2#L10187)
- [`os\thread\tss_create`](../../docs/core_catalog/bindings/os.lm2#L14303) — Create a thread-specific storage.
- [`os\thread\tss_delete`](../../docs/core_catalog/bindings/os.lm2#L14337) — Delete a thread-specific storage.
- [`os\thread\tss_get`](../../docs/core_catalog/bindings/os.lm2#L14342) — Get the value for a thread-specific storage.
- [`os\thread\tss_set`](../../docs/core_catalog/bindings/os.lm2#L14268) — Set the value for a thread-specific storage.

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

- [`os\thread\CreateThread`](../../docs/core_catalog/bindings/os.lm2#L13186) — Create a new thread with a default stack size.
- [`os\thread\CreateThreadRuntime`](../../docs/core_catalog/bindings/os.lm2#L13173) — The actual entry point for SDL_CreateThread.
- [`os\thread\CreateThreadWithProperties`](../../docs/core_catalog/bindings/os.lm2#L13404) — Create a new thread with with the specified properties.
- [`os\thread\CreateThreadWithPropertiesRuntime`](../../docs/core_catalog/bindings/os.lm2#L13199) — The actual entry point for SDL_CreateThreadWithProperties.
- [`os\thread\DetachThread`](../../docs/core_catalog/bindings/os.lm2#L13661) — Let a thread clean up on exit without intervention.
- [`os\thread\GetCurrentThreadID`](../../docs/core_catalog/bindings/os.lm2#L13368) — Get the thread identifier for the current thread.
- [`os\thread\GetThreadID`](../../docs/core_catalog/bindings/os.lm2#L13666) — Get the thread identifier for the specified thread.
- [`os\thread\GetThreadName`](../../docs/core_catalog/bindings/os.lm2#L13671) — Get the thread name as it was specified in SDL_CreateThread().
- [`os\thread\GetThreadState`](../../docs/core_catalog/bindings/os.lm2#L13676) — Get the current state of a thread.
- [`os\thread\SetCurrentThreadPriority`](../../docs/core_catalog/bindings/os.lm2#L13389) — Set the priority for the current thread.
- [`os\thread\WaitThread`](../../docs/core_catalog/bindings/os.lm2#L13687) — Wait for a thread to finish.
- [`os\thread\thread_create`](../../docs/core_catalog/bindings/os.lm2#L9656) — Create a new thread of execution
- [`os\thread\thread_data_get`](../../docs/core_catalog/bindings/os.lm2#L9917)
- [`os\thread\thread_data_set`](../../docs/core_catalog/bindings/os.lm2#L9670) — Set user data associated with the current thread.
- [`os\thread\thread_detach`](../../docs/core_catalog/bindings/os.lm2#L10265)
- [`os\thread\thread_exit`](../../docs/core_catalog/bindings/os.lm2#L9334) — stop the current thread
- [`os\thread\thread_join`](../../docs/core_catalog/bindings/os.lm2#L10209) — block until the desired thread stops executing.
- [`os\thread\thread_yield`](../../docs/core_catalog/bindings/os.lm2#L9750) — force the current thread to yield the processor
- [`os\thread\threadattr_create`](../../docs/core_catalog/bindings/os.lm2#L10130) — Create and initialize a new threadattr variable
- [`os\thread\threadattr_detach_get`](../../docs/core_catalog/bindings/os.lm2#L9772) — Get the detach state for this threadattr.
- [`os\thread\threadattr_detach_set`](../../docs/core_catalog/bindings/os.lm2#L9479) — Set if newly created threads should be created in detached state.
- [`os\thread\cute_thread_create`](../../docs/core_catalog/bindings/os.lm2#L11676)
- [`os\thread\cute_thread_detach`](../../docs/core_catalog/bindings/os.lm2#L11950) — An optimization, meaning the thread will never have `cute_thread_wait` called on it.
- [`os\thread\cute_thread_get_id`](../../docs/core_catalog/bindings/os.lm2#L11955)
- [`os\thread\cute_thread_id`](../../docs/core_catalog/bindings/os.lm2#L11765)
- [`os\thread\cute_thread_wait`](../../docs/core_catalog/bindings/os.lm2#L11960) — Waits until the thread exits (unless it has already exited), and returns the thread's return code.
- [`os\thread\thread_current_id`](../../docs/core_catalog/bindings/os.lm2#L12481)
- [`os\thread\thread_destroy`](../../docs/core_catalog/bindings/os.lm2#L12677)
- [`os\thread\thread_init`](../../docs/core_catalog/bindings/os.lm2#L12682)
- [`os\thread\thread_is_running`](../../docs/core_catalog/bindings/os.lm2#L12687)
- [`os\thread\gb\thread_join`](../../docs/core_catalog/bindings/os.lm2#L12692)
- [`os\thread\thread_set_name`](../../docs/core_catalog/bindings/os.lm2#L12703)
- [`os\thread\thread_start`](../../docs/core_catalog/bindings/os.lm2#L12346)
- [`os\thread\thread_start_with_stack`](../../docs/core_catalog/bindings/os.lm2#L12333)
- [`os\thread\thrd_create`](../../docs/core_catalog/bindings/os.lm2#L14316) — Create a new thread.
- [`os\thread\thrd_current`](../../docs/core_catalog/bindings/os.lm2#L14326) — Identify the calling thread.
- [`os\thread\thrd_detach`](../../docs/core_catalog/bindings/os.lm2#L14352)
- [`os\thread\thrd_equal`](../../docs/core_catalog/bindings/os.lm2#L14363) — Compare two thread identifiers.
- [`os\thread\thrd_exit`](../../docs/core_catalog/bindings/os.lm2#L14468) — Terminate execution of the calling thread.
- [`os\thread\thrd_join`](../../docs/core_catalog/bindings/os.lm2#L14279) — Wait for a thread to terminate.

<a id="example-capi_dd46ba538bf8ad27"></a>
#### Example: `os\thread\thrd_equal`

Compare the identities of two distinct live or still-joinable native threads.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: os\thread\tinycthread\prepared\thrd_equal(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/systems_tinycthread.help.lmx#L51) · [LMX test](../../docs/core_catalog/bindings/systems_tinycthread.help.lmx#L67)


### Signals and handlers

A signal can be routed to a handler or have its blocking changed in the current context.

`signal_handler` is the callback to which APR passes a received signal number for handling in a dedicated signal thread.

- [`os\thread\setup_signal_thread`](../../docs/core_catalog/bindings/os.lm2#L9745) — Setup the process for a single thread to be used for all signal handling.
- [`os\thread\signal_thread`](../../docs/core_catalog/bindings/os.lm2#L9761)

### One-time initialization

These operations coordinate shared initialization among participants.

`control` is the once control shared by calling threads; `func` executes once. `apr_thread_once_init` creates the control in pool `p`.

- [`os\thread\thread_once`](../../docs/core_catalog/bindings/os.lm2#L9370) — Run the specified function one time, regardless of how many threads call it.
- [`os\thread\thread_once_init`](../../docs/core_catalog/bindings/os.lm2#L9895) — Initialize the control variable for apr_thread_once.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`attr` is the thread-attributes object; `guardsize` sets the guard area and `stacksize` the stack size. Both sizes are bytes.

- [`os\thread\threadattr_guardsize_set`](../../docs/core_catalog/bindings/os.lm2#L9468) — Set the stack guard area size of newly created threads.
- [`os\thread\threadattr_stacksize_set`](../../docs/core_catalog/bindings/os.lm2#L9490) — Set the stack size of newly created threads.

### Timers and time

A timer schedules handling after an interval; time queries help determine the next step.

`time_point` specifies a sleep duration as a timespec: seconds and nanoseconds; `remaining` receives the unused duration on interruption. Thrd_yield takes no arguments.

- [`os\thread\thrd_sleep`](../../docs/core_catalog/bindings/os.lm2#L14459) — Put the calling thread to sleep.
- [`os\thread\thrd_yield`](../../docs/core_catalog/bindings/os.lm2#L14473) — Yield execution to another thread.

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

- [`os\thread\CreateMutex`](../../docs/core_catalog/bindings/os.lm2#L13358) — Create a new mutex.
- [`os\thread\CreateRWLock`](../../docs/core_catalog/bindings/os.lm2#L13363) — Create a new read/write lock.
- [`os\thread\global_mutex_child_init`](../../docs/core_catalog/bindings/os.lm2#L10109) — Re-open a mutex in a child process.
- [`os\thread\global_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L9712) — Create and initialize a mutex that can be used to synchronize both processes and threads.
- [`os\thread\cute_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L11750) — Creates an unlocked mutex.
- [`os\thread\mutex_init`](../../docs/core_catalog/bindings/os.lm2#L12602)
- [`os\thread\thread_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L9730) — Create and initialize a mutex that can be used to synchronize threads.
- [`os\thread\thread_rwlock_create`](../../docs/core_catalog/bindings/os.lm2#L10255) — Create and initialize a read-write lock that can be used to synchronize threads.
- [`os\thread\mtx_init`](../../docs/core_catalog/bindings/os.lm2#L14291) — Create a mutex object.
- [`os\thread\cute_rw_lock_create`](../../docs/core_catalog/bindings/os.lm2#L11760) — Constructs an unlocked mutual exclusion read/write lock.

#### Completion and release

`mutex`, `rwlock`, `m`, `mtx` or `rw` selects a synchronization object to destroy. Use the destroy operation from the same API as create/init.

- [`os\thread\DestroyMutex`](../../docs/core_catalog/bindings/os.lm2#L13519) — Destroy a mutex created with SDL_CreateMutex().
- [`os\thread\DestroyRWLock`](../../docs/core_catalog/bindings/os.lm2#L13581) — Destroy a read/write lock created with SDL_CreateRWLock().
- [`os\thread\global_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L10007) — Destroy the mutex and free the memory associated with the lock.
- [`os\thread\cute_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L11850)
- [`os\thread\mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L12597)
- [`os\thread\thread_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L10082) — Destroy the mutex and free the memory associated with the lock.
- [`os\thread\thread_rwlock_destroy`](../../docs/core_catalog/bindings/os.lm2#L10219) — Destroy the read-write lock and free the associated memory.
- [`os\thread\mtx_destroy`](../../docs/core_catalog/bindings/os.lm2#L14422) — Release any resources used by the given mutex.
- [`os\thread\cute_rw_lock_destroy`](../../docs/core_catalog/bindings/os.lm2#L11900) — Destroys the internal semaphores, and mutex.

#### Operations on working state

| Arguments | Purpose and use |
| --- | --- |
| `mutex`, `rwlock`, `lock`, `m`, `mtx`, `rw` | A mutex/rwlock/spinlock object selects the synchronized resource; lock/trylock/unlock selects the action, and read/write selects the rwlock mode. |
| `timeout`, `ts` | APR timedlock takes a relative timeout in microseconds; mtx_timedlock takes an absolute UTC deadline as a timespec. |
| `a`, `time_out` | A GB atomic spin lock uses atomic a; time_out limits attempts, and a negative value leaves the wait without that limit. |

- [`os\thread\LockMutex`](../../docs/core_catalog/bindings/os.lm2#L13524)
- [`os\thread\LockRWLockForReading`](../../docs/core_catalog/bindings/os.lm2#L13586) — Lock the read/write lock for _read only_ operations.
- [`os\thread\LockRWLockForWriting`](../../docs/core_catalog/bindings/os.lm2#L13591) — Lock the read/write lock for _write_ operations.
- [`os\thread\LockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L13499) — Lock a spin lock by setting it to a non-zero value.
- [`os\thread\TryLockMutex`](../../docs/core_catalog/bindings/os.lm2#L13529) — Try to lock a mutex without blocking.
- [`os\thread\TryLockRWLockForReading`](../../docs/core_catalog/bindings/os.lm2#L13596) — Try to lock a read/write lock _for reading_ without blocking.
- [`os\thread\TryLockRWLockForWriting`](../../docs/core_catalog/bindings/os.lm2#L13601) — Try to lock a read/write lock _for writing_ without blocking.
- [`os\thread\TryLockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L13504) — Try to lock a spin lock by setting it to a non-zero value.
- [`os\thread\UnlockMutex`](../../docs/core_catalog/bindings/os.lm2#L13534)
- [`os\thread\UnlockRWLock`](../../docs/core_catalog/bindings/os.lm2#L13606) — Unlock the read/write lock.
- [`os\thread\UnlockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L13509) — Unlock a spin lock by setting it to 0.
- [`os\thread\global_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L10012) — Acquire the lock for the given mutex.
- [`os\thread\global_mutex_lockfile`](../../docs/core_catalog/bindings/os.lm2#L10017)
- [`os\thread\global_mutex_mech`](../../docs/core_catalog/bindings/os.lm2#L10022) — Get the mechanism of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.
- [`os\thread\global_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L9547) — Attempt to acquire the lock for the given mutex until timeout expires.
- [`os\thread\global_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L10032) — Attempt to acquire the lock for the given mutex.
- [`os\thread\global_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L10037) — Release the lock for the given mutex.
- [`os\thread\mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L12607)
- [`os\thread\mutex_try_lock`](../../docs/core_catalog/bindings/os.lm2#L12612)
- [`os\thread\mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L12617)
- [`os\thread\thread_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L10087) — Acquire the lock for the given mutex.
- [`os\thread\thread_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L9557) — Attempt to acquire the lock for the given mutex until timeout expires.
- [`os\thread\thread_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L10092) — Attempt to acquire the lock for the given mutex.
- [`os\thread\thread_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L10097) — Release the lock for the given mutex.
- [`os\thread\thread_rwlock_rdlock`](../../docs/core_catalog/bindings/os.lm2#L10224) — Acquire a shared-read lock on the given read-write lock.
- [`os\thread\thread_rwlock_tryrdlock`](../../docs/core_catalog/bindings/os.lm2#L10229) — Attempt to acquire the shared-read lock on the given read-write lock.
- [`os\thread\thread_rwlock_trywrlock`](../../docs/core_catalog/bindings/os.lm2#L10234) — Attempt to acquire the exclusive-write lock on the given read-write lock.
- [`os\thread\thread_rwlock_unlock`](../../docs/core_catalog/bindings/os.lm2#L10239) — Release either the read or write lock currently held by the calling thread associated with the given read-write lock.
- [`os\thread\thread_rwlock_wrlock`](../../docs/core_catalog/bindings/os.lm2#L10244) — Acquire an exclusive-write lock on the given read-write lock.
- [`os\thread\mtx_lock`](../../docs/core_catalog/bindings/os.lm2#L14427) — Lock the given mutex.
- [`os\thread\mtx_timedlock`](../../docs/core_catalog/bindings/os.lm2#L14448)
- [`os\thread\mtx_trylock`](../../docs/core_catalog/bindings/os.lm2#L14432) — Try to lock the given mutex.
- [`os\thread\mtx_unlock`](../../docs/core_catalog/bindings/os.lm2#L14437) — Unlock the given mutex.
- [`os\thread\atomic32_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L12358)
- [`os\thread\atomic32_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L12497)
- [`os\thread\atomic64_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L12363)
- [`os\thread\atomic64_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L12512)
- [`os\thread\atomic_ptr_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L12368)
- [`os\thread\atomic_ptr_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L12527)
- [`os\thread\cute_lock`](../../docs/core_catalog/bindings/os.lm2#L11845)
- [`os\thread\cute_read_lock`](../../docs/core_catalog/bindings/os.lm2#L11890)
- [`os\thread\cute_read_unlock`](../../docs/core_catalog/bindings/os.lm2#L11895) — Undoes a single call to `cute_read_lock`.
- [`os\thread\cute_trylock`](../../docs/core_catalog/bindings/os.lm2#L11855) — Attempts to lock the mutex without blocking.
- [`os\thread\cute_unlock`](../../docs/core_catalog/bindings/os.lm2#L11860)
- [`os\thread\cute_write_lock`](../../docs/core_catalog/bindings/os.lm2#L11905)
- [`os\thread\cute_write_unlock`](../../docs/core_catalog/bindings/os.lm2#L11910) — Undoes a single call to `cute_write_lock`.

#### State and parameter queries

`mutex` is an APR global mutex; the result names the mechanism it uses.

- [`os\thread\global_mutex_name`](../../docs/core_catalog/bindings/os.lm2#L10027) — Get the mechanism's name of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.

### One-time initialization

These operations coordinate shared initialization among participants.

`state` is an SDL_InitState shared between threads. ShouldInit/ShouldQuit selects a thread for the transition; SetInitialized records the outcome according to `initialized`.

- [`os\thread\SetInitialized`](../../docs/core_catalog/bindings/os.lm2#L13233) — Finish an initialization state transition.
- [`os\thread\ShouldInit`](../../docs/core_catalog/bindings/os.lm2#L13646)
- [`os\thread\ShouldQuit`](../../docs/core_catalog/bindings/os.lm2#L13651)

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

- [`os\thread\cute_semaphore_create`](../../docs/core_catalog/bindings/os.lm2#L11651) — Creates a semaphore with an initial internal value of `initial_count`.
- [`os\thread\cute_semaphore_destroy`](../../docs/core_catalog/bindings/os.lm2#L11920)
- [`os\thread\cute_semaphore_post`](../../docs/core_catalog/bindings/os.lm2#L11925) — Automically increments the semaphore's value and then wakes a sleeping thread.
- [`os\thread\cute_semaphore_try`](../../docs/core_catalog/bindings/os.lm2#L11930) — Non-blocking version of `cute_semaphore_wait`.
- [`os\thread\cute_semaphore_value`](../../docs/core_catalog/bindings/os.lm2#L11935)
- [`os\thread\cute_semaphore_wait`](../../docs/core_catalog/bindings/os.lm2#L11940) — Suspends the calling thread's execution unless the semaphore's value is positive.
- [`os\thread\semaphore_destroy`](../../docs/core_catalog/bindings/os.lm2#L12627)
- [`os\thread\semaphore_init`](../../docs/core_catalog/bindings/os.lm2#L12632)
- [`os\thread\semaphore_post`](../../docs/core_catalog/bindings/os.lm2#L12448)
- [`os\thread\semaphore_release`](../../docs/core_catalog/bindings/os.lm2#L12637)
- [`os\thread\semaphore_wait`](../../docs/core_catalog/bindings/os.lm2#L12642)
- [`os\thread\CreateSemaphore`](../../docs/core_catalog/bindings/os.lm2#L13379)
- [`os\thread\DestroySemaphore`](../../docs/core_catalog/bindings/os.lm2#L13616)
- [`os\thread\GetSemaphoreValue`](../../docs/core_catalog/bindings/os.lm2#L13621) — Get the current value of a semaphore.
- [`os\thread\SignalSemaphore`](../../docs/core_catalog/bindings/os.lm2#L13626) — Atomically increment a semaphore's value and wake waiting threads.
- [`os\thread\TryWaitSemaphore`](../../docs/core_catalog/bindings/os.lm2#L13631) — See if a semaphore has a positive value and decrement it if it does.
- [`os\thread\WaitSemaphore`](../../docs/core_catalog/bindings/os.lm2#L13636) — Wait until a semaphore has a positive value and then decrements it.
- [`os\thread\WaitSemaphoreTimeout`](../../docs/core_catalog/bindings/os.lm2#L13304) — Wait until a semaphore has a positive value and then decrements it.

### Condition variables

Waiting is associated with a mutex and a predicate; signaling wakes waiting threads.

| Arguments | Purpose and use |
| --- | --- |
| `cond`, `cv`, `mutex`, `mtx` | A condition is associated with state protected by a mutex. Wait is called with the mutex locked, releases it while waiting and reacquires it before returning. |
| `timeout`, `timeoutMS`, `ts`, `pool` | APR timeout is relative microseconds; SDL timeoutMS is milliseconds (-1 for unlimited); cnd_timedwait ts is an absolute UTC deadline. A pool owns the APR condition. |

- [`os\thread\thread_cond_broadcast`](../../docs/core_catalog/bindings/os.lm2#L9852) — Signals all threads blocking on the given condition variable.
- [`os\thread\thread_cond_create`](../../docs/core_catalog/bindings/os.lm2#L9884) — Create and initialize a condition variable that can be used to signal and schedule threads in a single process.
- [`os\thread\thread_cond_destroy`](../../docs/core_catalog/bindings/os.lm2#L9857) — Destroy the condition variable and free the associated memory.
- [`os\thread\thread_cond_signal`](../../docs/core_catalog/bindings/os.lm2#L9862) — Signals a single thread, if one exists, that is blocking on the given condition variable.
- [`os\thread\thread_cond_timedwait`](../../docs/core_catalog/bindings/os.lm2#L9627) — Put the active calling thread to sleep until signaled to wake up or the timeout is reached.
- [`os\thread\thread_cond_wait`](../../docs/core_catalog/bindings/os.lm2#L9873) — Put the active calling thread to sleep until signaled to wake up.
- [`os\thread\cnd_broadcast`](../../docs/core_catalog/bindings/os.lm2#L14374) — Broadcast a condition variable.
- [`os\thread\cnd_destroy`](../../docs/core_catalog/bindings/os.lm2#L14379) — Release any resources used by the given condition variable.
- [`os\thread\cnd_init`](../../docs/core_catalog/bindings/os.lm2#L14384) — Create a condition variable object.
- [`os\thread\cnd_signal`](../../docs/core_catalog/bindings/os.lm2#L14389) — Signal a condition variable.
- [`os\thread\cnd_timedwait`](../../docs/core_catalog/bindings/os.lm2#L14412) — Wait for a condition variable to become signaled.
- [`os\thread\cnd_wait`](../../docs/core_catalog/bindings/os.lm2#L14400) — Wait for a condition variable to become signaled.
- [`os\thread\BroadcastCondition`](../../docs/core_catalog/bindings/os.lm2#L13458) — Restart all threads that are waiting on the condition variable.
- [`os\thread\CreateCondition`](../../docs/core_catalog/bindings/os.lm2#L13353) — Create a condition variable.
- [`os\thread\DestroyCondition`](../../docs/core_catalog/bindings/os.lm2#L13463) — Destroy a condition variable.
- [`os\thread\SignalCondition`](../../docs/core_catalog/bindings/os.lm2#L13468) — Restart one of the threads that are waiting on the condition variable.
- [`os\thread\WaitCondition`](../../docs/core_catalog/bindings/os.lm2#L13479) — Wait until a condition variable is signaled.
- [`os\thread\WaitConditionTimeout`](../../docs/core_catalog/bindings/os.lm2#L13343) — Wait until a condition variable is signaled or a certain time has passed.
- [`os\thread\cute_cv_wait`](../../docs/core_catalog/bindings/os.lm2#L11835) — Places a thread to wait on the condition variable.
- [`os\thread\cute_cv_create`](../../docs/core_catalog/bindings/os.lm2#L11745) — Constructs a condition variable, used to sleep or wake threads.
- [`os\thread\cute_cv_destroy`](../../docs/core_catalog/bindings/os.lm2#L11814)
- [`os\thread\cute_cv_wake_all`](../../docs/core_catalog/bindings/os.lm2#L11819) — Signals all sleeping threads to wake that are waiting on the condition variable.
- [`os\thread\cute_cv_wake_one`](../../docs/core_catalog/bindings/os.lm2#L11824) — Signals a single thread to wake that are waiting on the condition variable.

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

- [`os\thread\AddAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L13258) — Add to an atomic variable.
- [`os\thread\AddAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L13263) — Add to an atomic variable.
- [`os\thread\CompareAndSwapAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L13281) — Set an atomic variable to a new value if it is currently an old value.
- [`os\thread\CompareAndSwapAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L13437) — Set a pointer to a new value if it is currently an old value.
- [`os\thread\CompareAndSwapAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L13317) — Set an atomic variable to a new value if it is currently an old value.
- [`os\thread\GetAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L13415) — Get the value of an atomic variable.
- [`os\thread\GetAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L13420) — Get the value of a pointer atomically.
- [`os\thread\GetAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L13425) — Get the value of an atomic variable.
- [`os\thread\SetAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L13268) — Set an atomic variable to a value.
- [`os\thread\SetAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L13448) — Set a pointer to a value atomically.
- [`os\thread\SetAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L13293) — Set an atomic variable to a value.
- [`os\thread\atomic_add32`](../../docs/core_catalog/bindings/os.lm2#L9501) — atomically add 'val' to an apr_uint32_t
- [`os\thread\atomic_add64`](../../docs/core_catalog/bindings/os.lm2#L9506) — atomically add 'val' to an apr_uint64_t
- [`os\thread\atomic_cas32`](../../docs/core_catalog/bindings/os.lm2#L9584) — compare an apr_uint32_t's value with 'cmp'.
- [`os\thread\atomic_cas64`](../../docs/core_catalog/bindings/os.lm2#L9589) — compare an apr_uint64_t's value with 'cmp'.
- [`os\thread\atomic_casptr`](../../docs/core_catalog/bindings/os.lm2#L9997) — compare the pointer's value with cmp.
- [`os\thread\atomic_dec32`](../../docs/core_catalog/bindings/os.lm2#L9949) — atomically decrement an apr_uint32_t by 1
- [`os\thread\atomic_dec64`](../../docs/core_catalog/bindings/os.lm2#L9954) — atomically decrement an apr_uint64_t by 1
- [`os\thread\atomic_inc32`](../../docs/core_catalog/bindings/os.lm2#L9959) — atomically increment an apr_uint32_t by 1
- [`os\thread\atomic_inc64`](../../docs/core_catalog/bindings/os.lm2#L9964) — atomically increment an apr_uint64_t by 1
- [`os\thread\atomic_init`](../../docs/core_catalog/bindings/os.lm2#L10166) — this function is required on some platforms to initialize the atomic operation's internal structures
- [`os\thread\atomic_read32`](../../docs/core_catalog/bindings/os.lm2#L9969) — atomically read an apr_uint32_t from memory
- [`os\thread\atomic_read64`](../../docs/core_catalog/bindings/os.lm2#L9974) — atomically read an apr_uint64_t from memory
- [`os\thread\atomic_set32`](../../docs/core_catalog/bindings/os.lm2#L9511) — atomically set an apr_uint32_t in memory
- [`os\thread\atomic_set64`](../../docs/core_catalog/bindings/os.lm2#L9516) — atomically set an apr_uint64_t in memory
- [`os\thread\atomic_sub32`](../../docs/core_catalog/bindings/os.lm2#L9521) — atomically subtract 'val' from an apr_uint32_t
- [`os\thread\atomic_sub64`](../../docs/core_catalog/bindings/os.lm2#L9526) — atomically subtract 'val' from an apr_uint64_t
- [`os\thread\atomic_xchg32`](../../docs/core_catalog/bindings/os.lm2#L9531) — exchange an apr_uint32_t's value with 'val'.
- [`os\thread\atomic_xchg64`](../../docs/core_catalog/bindings/os.lm2#L9536) — exchange an apr_uint64_t's value with 'val'.
- [`os\thread\atomic_xchgptr`](../../docs/core_catalog/bindings/os.lm2#L9985) — exchange a pair of pointer values
- [`os\thread\cute_atomic_add`](../../docs/core_catalog/bindings/os.lm2#L11688) — Atomically adds `addend` at `atomic` and returns the old value at `atomic`.
- [`os\thread\cute_atomic_cas`](../../docs/core_catalog/bindings/os.lm2#L11712) — Atomically sets `atomic` to `value` if `expected` equals `atomic`.
- [`os\thread\cute_atomic_get`](../../docs/core_catalog/bindings/os.lm2#L11776) — Atomically fetches the value at `atomic`.
- [`os\thread\cute_atomic_ptr_cas`](../../docs/core_catalog/bindings/os.lm2#L11793) — Atomically sets `atomic` to `value` if `expected` equals `atomic`.
- [`os\thread\cute_atomic_ptr_get`](../../docs/core_catalog/bindings/os.lm2#L11781) — Atomically fetches the value at `atomic`.
- [`os\thread\cute_atomic_ptr_set`](../../docs/core_catalog/bindings/os.lm2#L11804) — Atomically sets `value` at `atomic` and returns the old value at `atomic`.
- [`os\thread\cute_atomic_set`](../../docs/core_catalog/bindings/os.lm2#L11699) — Atomically sets `value` at `atomic` and returns the old value at `atomic`.
- [`os\thread\atomic32_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L12466)
- [`os\thread\atomic32_exchanged`](../../docs/core_catalog/bindings/os.lm2#L12380)
- [`os\thread\atomic32_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L12396)
- [`os\thread\atomic32_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L12401)
- [`os\thread\atomic32_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L12406)
- [`os\thread\atomic32_load`](../../docs/core_catalog/bindings/os.lm2#L12492)
- [`os\thread\atomic32_store`](../../docs/core_catalog/bindings/os.lm2#L12432)
- [`os\thread\atomic32_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L12502)
- [`os\thread\atomic64_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L12471)
- [`os\thread\atomic64_exchanged`](../../docs/core_catalog/bindings/os.lm2#L12385)
- [`os\thread\atomic64_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L12411)
- [`os\thread\atomic64_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L12416)
- [`os\thread\atomic64_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L12421)
- [`os\thread\atomic64_load`](../../docs/core_catalog/bindings/os.lm2#L12507)
- [`os\thread\atomic64_store`](../../docs/core_catalog/bindings/os.lm2#L12437)
- [`os\thread\atomic64_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L12517)
- [`os\thread\atomic_ptr_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L12555)
- [`os\thread\atomic_ptr_exchanged`](../../docs/core_catalog/bindings/os.lm2#L12543)
- [`os\thread\atomic_ptr_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L12566)
- [`os\thread\atomic_ptr_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L12571)
- [`os\thread\atomic_ptr_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L12576)
- [`os\thread\atomic_ptr_load`](../../docs/core_catalog/bindings/os.lm2#L12522)
- [`os\thread\atomic_ptr_store`](../../docs/core_catalog/bindings/os.lm2#L12587)
- [`os\thread\atomic_ptr_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L12532)

<a id="example-capi_1485a27592554898"></a>
#### Example: `os\thread\cute_atomic_get`

Read an isolated native atomic integer initialized to 42.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: os\thread\cute_sync\prepared\cute_atomic_get(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `atomic` | A correctly aligned cute_atomic_int_t initialized by cute_atomic_set to 42; no other thread changes it during this test. |

Conditions of this example:

- Use the selected platform atomic implementation; this value test intentionally starts no threads and acquires no locks.

The example check expects: `42`.

[LMX example](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lmx#L62)


### Memory and synchronization barriers

Barriers define operation-observation order or coordinate participant progress according to their contract.

There are no explicit arguments. Compiler/acquire/release barriers impose their respective memory-access ordering; CPU pause supplies a wait instruction for a spin loop.

- [`os\thread\CPUPauseInstruction`](../../docs/core_catalog/bindings/os.lm2#L13695)
- [`os\thread\CompilerBarrier`](../../docs/core_catalog/bindings/os.lm2#L13699)
- [`os\thread\MemoryBarrierAcquireFunction`](../../docs/core_catalog/bindings/os.lm2#L13701) — Insert a memory acquire barrier (function version).
- [`os\thread\MemoryBarrierReleaseFunction`](../../docs/core_catalog/bindings/os.lm2#L13703) — Insert a memory release barrier (function version).

<a id="purpose-workers"></a>
## Work queues and pools

A queue retains jobs that worker threads fetch and execute.

### Coordinating work phases

A synchronization object tracks participants and completion of the current phase.

`s` is a gbSync coordinating threads reaching a stage; `count` sets the number of participants needed to complete the stage.

- [`os\thread\sync_reach_and_wait`](../../docs/core_catalog/bindings/os.lm2#L12662)
- [`os\thread\sync_destroy`](../../docs/core_catalog/bindings/os.lm2#L12647)
- [`os\thread\sync_init`](../../docs/core_catalog/bindings/os.lm2#L12652)
- [`os\thread\sync_reach`](../../docs/core_catalog/bindings/os.lm2#L12657)
- [`os\thread\sync_release`](../../docs/core_catalog/bindings/os.lm2#L12667)
- [`os\thread\sync_set_target`](../../docs/core_catalog/bindings/os.lm2#L12453)

### Work queues

Work is queued and executed by worker threads; completion is coordinated with remaining jobs.

| Arguments | Purpose and use |
| --- | --- |
| `me`, `pool`, `init_threads`, `max_threads`, `thread_count`, `cnt`, `mem_ctx` | The pool selects a work queue; init/max/thread_count specifies worker counts, and an APR pool or mem_ctx owns its storage. |
| `func`, `param`, `priority`, `owner`, `time` | A task is callback func with param; priority selects order, and owner tags tasks for grouped cancellation. APR schedule time is a delay in microseconds. |
| `timeout`, `thd`, `val` | APR `timeout` is idle-thread wait time in microseconds. `thd` selects the thread whose task owner is written through `owner`. `val` is the queued-task threshold for creating another worker. |

- [`os\thread\thread_pool_busy_count`](../../docs/core_catalog/bindings/os.lm2#L11347) — Get the current number of busy threads
- [`os\thread\thread_pool_create`](../../docs/core_catalog/bindings/os.lm2#L11336) — Create a thread pool
- [`os\thread\thread_pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L11352) — Destroy the thread pool and stop all the threads
- [`os\thread\thread_pool_idle_count`](../../docs/core_catalog/bindings/os.lm2#L11357) — Get the current number of idle threads
- [`os\thread\thread_pool_idle_max_get`](../../docs/core_catalog/bindings/os.lm2#L11362) — Access function for the maximum number of idle threads
- [`os\thread\thread_pool_idle_max_set`](../../docs/core_catalog/bindings/os.lm2#L11261) — Access function for the maximum number of idle threads.
- [`os\thread\thread_pool_idle_wait_get`](../../docs/core_catalog/bindings/os.lm2#L11367) — Access function for the maximum wait time (in microseconds) of an idling thread that exceeds the maximum number of idling threads
- [`os\thread\thread_pool_idle_wait_set`](../../docs/core_catalog/bindings/os.lm2#L11277) — Access function for the maximum wait time (in microseconds) of an idling thread that exceeds the maximum number of idling threads.
- [`os\thread\thread_pool_push`](../../docs/core_catalog/bindings/os.lm2#L11303) — Schedule a task to the bottom of the tasks of same priority.
- [`os\thread\thread_pool_schedule`](../../docs/core_catalog/bindings/os.lm2#L11322) — Schedule a task to be run after a delay
- [`os\thread\thread_pool_scheduled_tasks_count`](../../docs/core_catalog/bindings/os.lm2#L11372) — Get the current number of scheduled tasks waiting in the queue
- [`os\thread\thread_pool_task_owner_get`](../../docs/core_catalog/bindings/os.lm2#L11434) — Get owner of the task currently been executed by the thread.
- [`os\thread\thread_pool_tasks_cancel`](../../docs/core_catalog/bindings/os.lm2#L11423) — Cancel tasks submitted by the owner.
- [`os\thread\thread_pool_tasks_count`](../../docs/core_catalog/bindings/os.lm2#L11377) — Get the current number of tasks waiting in the queue
- [`os\thread\thread_pool_tasks_high_count`](../../docs/core_catalog/bindings/os.lm2#L11382) — Get high water mark of the number of tasks waiting to run
- [`os\thread\thread_pool_tasks_run_count`](../../docs/core_catalog/bindings/os.lm2#L11387) — Get number of tasks that have run
- [`os\thread\thread_pool_thread_max_get`](../../docs/core_catalog/bindings/os.lm2#L11392) — Access function for the maximum number of threads
- [`os\thread\thread_pool_thread_max_set`](../../docs/core_catalog/bindings/os.lm2#L11266) — Access function for the maximum number of threads.
- [`os\thread\thread_pool_threads_count`](../../docs/core_catalog/bindings/os.lm2#L11397) — Get the current number of threads
- [`os\thread\thread_pool_threads_high_count`](../../docs/core_catalog/bindings/os.lm2#L11402) — Get high water mark of the number of threads
- [`os\thread\thread_pool_threads_idle_timeout_count`](../../docs/core_catalog/bindings/os.lm2#L11407) — Get the number of idle threads that were destroyed after timing out
- [`os\thread\thread_pool_threshold_get`](../../docs/core_catalog/bindings/os.lm2#L11412) — Access function for the threshold of tasks in queue to trigger a new thread.
- [`os\thread\thread_pool_threshold_set`](../../docs/core_catalog/bindings/os.lm2#L11288) — Access function for the threshold of tasks in queue to trigger a new thread.
- [`os\thread\thread_pool_top`](../../docs/core_catalog/bindings/os.lm2#L11308) — Schedule a task to the top of the tasks of same priority.
- [`os\thread\cute_threadpool_add_task`](../../docs/core_catalog/bindings/os.lm2#L11725)
- [`os\thread\cute_threadpool_create`](../../docs/core_catalog/bindings/os.lm2#L11663) — Constructs a threadpool containing `thread_count`, useful for implementing job/task systems. `mem_ctx` can be NULL, and is used for custom allocation purposes.
- [`os\thread\cute_threadpool_destroy`](../../docs/core_catalog/bindings/os.lm2#L11870) — Cleans up all resources created from `cute_threadpool_create`.
- [`os\thread\cute_threadpool_kick`](../../docs/core_catalog/bindings/os.lm2#L11875) — Wakes internal threads to perform tasks and immediately returns.
- [`os\thread\cute_threadpool_kick_and_wait`](../../docs/core_catalog/bindings/os.lm2#L11880) — Wakes internal threads to perform tasks, and waits for all tasks to complete before returning.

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

- [`os\thread\CreateProcess`](../../docs/core_catalog/bindings/os.lm2#L13211) — Create a new process.
- [`os\thread\CreateProcessWithProperties`](../../docs/core_catalog/bindings/os.lm2#L13399) — Create a new process with the specified properties.
- [`os\thread\DestroyProcess`](../../docs/core_catalog/bindings/os.lm2#L13544) — Destroy a previously created process object.
- [`os\thread\GetProcessInput`](../../docs/core_catalog/bindings/os.lm2#L13549) — Get the SDL_IOStream associated with process standard input.
- [`os\thread\GetProcessOutput`](../../docs/core_catalog/bindings/os.lm2#L13554) — Get the SDL_IOStream associated with process standard output.
- [`os\thread\GetProcessProperties`](../../docs/core_catalog/bindings/os.lm2#L13559) — Get the properties associated with a process.
- [`os\thread\KillProcess`](../../docs/core_catalog/bindings/os.lm2#L13222)
- [`os\thread\ReadProcess`](../../docs/core_catalog/bindings/os.lm2#L13571) — Read all the output from a process.
- [`os\thread\pool_note_subprocess`](../../docs/core_catalog/bindings/os.lm2#L9615) — Register a process to be killed when a pool dies.
- [`os\thread\proc_create`](../../docs/core_catalog/bindings/os.lm2#L10156) — Create a new process and execute a new program within that process.
- [`os\thread\proc_detach`](../../docs/core_catalog/bindings/os.lm2#L9258) — Detach the process from the controlling terminal.
- [`os\thread\proc_fork`](../../docs/core_catalog/bindings/os.lm2#L10198)
- [`os\thread\proc_kill`](../../docs/core_catalog/bindings/os.lm2#L9323)
- [`os\thread\proc_other_child_alert`](../../docs/core_catalog/bindings/os.lm2#L9347) — Notify the maintenance callback of a registered other child process that application has detected an event, such as death.
- [`os\thread\proc_other_child_refresh`](../../docs/core_catalog/bindings/os.lm2#L9312) — Test one specific other child processes and invoke the maintenance callback with the appropriate reason code, if still running, or the appropriate reason code if the process is no longer healthy.
- [`os\thread\proc_other_child_refresh_all`](../../docs/core_catalog/bindings/os.lm2#L9268) — Test all registered other child processes and invoke the maintenance callback with the appropriate reason code, if still running, or the appropriate reason code if the process is no longer healthy.
- [`os\thread\proc_other_child_register`](../../docs/core_catalog/bindings/os.lm2#L9385) — Register an other_child -- a child associated to its registered maintence callback.
- [`os\thread\proc_other_child_unregister`](../../docs/core_catalog/bindings/os.lm2#L9905) — Stop watching the specified other child.
- [`os\thread\proc_wait`](../../docs/core_catalog/bindings/os.lm2#L9641) — Wait for a child process to die
- [`os\thread\proc_wait_all_procs`](../../docs/core_catalog/bindings/os.lm2#L9698) — Wait for any current child process to die and return information about that child.
- [`os\thread\procattr_addrspace_set`](../../docs/core_catalog/bindings/os.lm2#L9424) — Determine if the child should start in its own address space or using the current one from its parent
- [`os\thread\procattr_child_err_set`](../../docs/core_catalog/bindings/os.lm2#L9784) — Set the child_err and parent_err values to existing apr_file_t values.
- [`os\thread\procattr_child_errfn_set`](../../docs/core_catalog/bindings/os.lm2#L9359) — Specify an error function to be called in the child process if APR encounters an error in the child prior to running the specified program.
- [`os\thread\procattr_child_in_set`](../../docs/core_catalog/bindings/os.lm2#L9796) — Set the child_in and/or parent_in values to existing apr_file_t values.
- [`os\thread\procattr_child_out_set`](../../docs/core_catalog/bindings/os.lm2#L9808) — Set the child_out and parent_out values to existing apr_file_t values.
- [`os\thread\procattr_cmdtype_set`](../../docs/core_catalog/bindings/os.lm2#L9446) — Set what type of command the child process will call.
- [`os\thread\procattr_create`](../../docs/core_catalog/bindings/os.lm2#L10125) — Create and initialize a new procattr variable
- [`os\thread\procattr_detach_set`](../../docs/core_catalog/bindings/os.lm2#L9457) — Determine if the child should start in detached state.
- [`os\thread\procattr_dir_set`](../../docs/core_catalog/bindings/os.lm2#L9819) — Set which directory the child process should start executing in.
- [`os\thread\procattr_error_check_set`](../../docs/core_catalog/bindings/os.lm2#L9435) — Specify that apr_proc_create() should do whatever it can to report failures to the caller of apr_proc_create(), rather than find out in the child.
- [`os\thread\procattr_group_set`](../../docs/core_catalog/bindings/os.lm2#L9830) — Set the group used for running process
- [`os\thread\procattr_io_set`](../../docs/core_catalog/bindings/os.lm2#L9571) — Determine if any of stdin, stdout, or stderr should be linked to pipes when starting a child process.
- [`os\thread\procattr_limit_set`](../../docs/core_catalog/bindings/os.lm2#L9602) — Set the Resource Utilization limits when starting a new process.
- [`os\thread\procattr_perms_set_register`](../../docs/core_catalog/bindings/os.lm2#L9399) — Register permission set function
- [`os\thread\procattr_user_set`](../../docs/core_catalog/bindings/os.lm2#L9842) — Set the username used for running process
- [`os\thread\proc_mutex_child_init`](../../docs/core_catalog/bindings/os.lm2#L10114) — Re-open a mutex in a child process.
- [`os\thread\proc_mutex_cleanup`](../../docs/core_catalog/bindings/os.lm2#L10042) — Destroy the mutex and free the memory associated with the lock.
- [`os\thread\proc_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L9717) — Create and initialize a mutex that can be used to synchronize processes.
- [`os\thread\proc_mutex_defname`](../../docs/core_catalog/bindings/os.lm2#L9740) — Display the name of the default mutex: APR_LOCK_DEFAULT
- [`os\thread\proc_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L10047) — Destroy the mutex and free the memory associated with the lock.
- [`os\thread\proc_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L10052) — Acquire the lock for the given mutex.
- [`os\thread\proc_mutex_lockfile`](../../docs/core_catalog/bindings/os.lm2#L10057)
- [`os\thread\proc_mutex_mech`](../../docs/core_catalog/bindings/os.lm2#L10062) — Get the mechanism of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.
- [`os\thread\proc_mutex_name`](../../docs/core_catalog/bindings/os.lm2#L10067) — Get the mechanism's name of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.
- [`os\thread\proc_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L9552) — Attempt to acquire the lock for the given mutex until timeout expires.
- [`os\thread\proc_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L10072) — Attempt to acquire the lock for the given mutex.
- [`os\thread\proc_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L10077) — Release the lock for the given mutex.
- [`os\thread\WaitProcess`](../../docs/core_catalog/bindings/os.lm2#L13246) — Wait for a process to finish.

### Signals and handlers

A signal can be routed to a handler or have its blocking changed in the current context.

`signo`/`signum` selects a signal; `func` is its handler. Block/unblock changes the signal mask, description_get returns its description, and init takes pool `pglobal`.

- [`os\thread\signal`](../../docs/core_catalog/bindings/os.lm2#L9300) — Set the signal handler function for a given signal
- [`os\thread\signal_block`](../../docs/core_catalog/bindings/os.lm2#L9278) — Block the delivery of a particular signal
- [`os\thread\signal_description_get`](../../docs/core_catalog/bindings/os.lm2#L9283) — Get the description for a specific signal number
- [`os\thread\signal_init`](../../docs/core_catalog/bindings/os.lm2#L10176)
- [`os\thread\signal_unblock`](../../docs/core_catalog/bindings/os.lm2#L9288) — Enable the delivery of a particular signal

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

There are no arguments; the results report cache-line size in bytes, CPU core count and RAM in megabytes.

- [`os\thread\cute_cacheline_size`](../../docs/core_catalog/bindings/os.lm2#L11735)
- [`os\thread\cute_core_count`](../../docs/core_catalog/bindings/os.lm2#L11740)
- [`os\thread\cute_ram_size`](../../docs/core_catalog/bindings/os.lm2#L11755)

<a id="base-synchronized"></a>
## L2 structural synchronization

| Form | Action |
| --- | --- |
| `synchronized: lock code` | Execute a mutual-exclusion region and release the monitor on exit. |

[Synchronized](../../docs/spec/L2_spec_en.md#lowlevel-sync)

[All operator groups](../operators.en.md)
