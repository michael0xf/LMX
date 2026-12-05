# Threads and synchronization

Threads and synchronization — the Apache APR, Apache APR-util, cute_sync, gb, SDL 3 and TinyCThread libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `os\thread`.

A thread runs work concurrently; a mutex protects shared data, a condition variable waits for changes, and a semaphore counts available permits. Atomic operations update individual values with defined guarantees; coordinate thread completion with its data lifetime.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_sync | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L12928) | Native atomic, mutex, semaphore and thread-pool primitives for low-level integration. |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L13691) | Memory, strings, containers, files and system services. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L10259) | Apache Portable Runtime provides pools, collections and operating-system abstractions. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L12489) | Additional APR services: encoding, containers, XML and data access. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L14638) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |
| TinyCThread | [Help](../../docs/core_catalog/bindings/systems_tinycthread.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L15869) | System threads, mutexes, condition variables and thread-local storage. |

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

- [`os\thread\CleanupTLS`](../../docs/core_catalog/bindings/os.lm2#L16333) — Cleanup all TLS data for this thread.
- [`os\thread\GetTLS`](../../docs/core_catalog/bindings/os.lm2#L16362) — Get the current thread's value associated with a thread local storage ID.
- [`os\thread\SetTLS`](../../docs/core_catalog/bindings/os.lm2#L16379) — Set the current thread's value associated with a thread local storage ID.
- [`os\thread\threadkey_data_get`](../../docs/core_catalog/bindings/os.lm2#L16645)
- [`os\thread\threadkey_data_set`](../../docs/core_catalog/bindings/os.lm2#L16646)
- [`os\thread\threadkey_private_create`](../../docs/core_catalog/bindings/os.lm2#L16647)
- [`os\thread\threadkey_private_delete`](../../docs/core_catalog/bindings/os.lm2#L16648)
- [`os\thread\threadkey_private_get`](../../docs/core_catalog/bindings/os.lm2#L16649)
- [`os\thread\threadkey_private_set`](../../docs/core_catalog/bindings/os.lm2#L16650)
- [`os\thread\tss_create`](../../docs/core_catalog/bindings/os.lm2#L16651) — Create a thread-specific storage.
- [`os\thread\tss_delete`](../../docs/core_catalog/bindings/os.lm2#L16652) — Delete a thread-specific storage.
- [`os\thread\tss_get`](../../docs/core_catalog/bindings/os.lm2#L16653) — Get the value for a thread-specific storage.
- [`os\thread\tss_set`](../../docs/core_catalog/bindings/os.lm2#L16654) — Set the value for a thread-specific storage.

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

- [`os\thread\CreateThread`](../../docs/core_catalog/bindings/os.lm2#L16344) — Create a new thread with a default stack size.
- [`os\thread\CreateThreadRuntime`](../../docs/core_catalog/bindings/os.lm2#L16345) — The actual entry point for SDL_CreateThread.
- [`os\thread\CreateThreadWithProperties`](../../docs/core_catalog/bindings/os.lm2#L16346) — Create a new thread with with the specified properties.
- [`os\thread\CreateThreadWithPropertiesRuntime`](../../docs/core_catalog/bindings/os.lm2#L16347) — The actual entry point for SDL_CreateThreadWithProperties.
- [`os\thread\DetachThread`](../../docs/core_catalog/bindings/os.lm2#L16353) — Let a thread clean up on exit without intervention.
- [`os\thread\GetCurrentThreadID`](../../docs/core_catalog/bindings/os.lm2#L16357) — Get the thread identifier for the current thread.
- [`os\thread\GetThreadID`](../../docs/core_catalog/bindings/os.lm2#L16363) — Get the thread identifier for the specified thread.
- [`os\thread\GetThreadName`](../../docs/core_catalog/bindings/os.lm2#L16364) — Get the thread name as it was specified in SDL_CreateThread().
- [`os\thread\GetThreadState`](../../docs/core_catalog/bindings/os.lm2#L16365) — Get the current state of a thread.
- [`os\thread\SetCurrentThreadPriority`](../../docs/core_catalog/bindings/os.lm2#L16377) — Set the priority for the current thread.
- [`os\thread\WaitThread`](../../docs/core_catalog/bindings/os.lm2#L16397) — Wait for a thread to finish.
- [`os\thread\thread_create`](../../docs/core_catalog/bindings/os.lm2#L16587) — Create a new thread of execution
- [`os\thread\thread_data_get`](../../docs/core_catalog/bindings/os.lm2#L16589)
- [`os\thread\thread_data_set`](../../docs/core_catalog/bindings/os.lm2#L16590) — Set user data associated with the current thread.
- [`os\thread\thread_detach`](../../docs/core_catalog/bindings/os.lm2#L16592)
- [`os\thread\thread_exit`](../../docs/core_catalog/bindings/os.lm2#L16593) — stop the current thread
- [`os\thread\thread_join`](../../docs/core_catalog/bindings/os.lm2#L16596) — block until the desired thread stops executing.
- [`os\thread\thread_yield`](../../docs/core_catalog/bindings/os.lm2#L16639) — force the current thread to yield the processor
- [`os\thread\threadattr_create`](../../docs/core_catalog/bindings/os.lm2#L16640) — Create and initialize a new threadattr variable
- [`os\thread\threadattr_detach_get`](../../docs/core_catalog/bindings/os.lm2#L16641) — Get the detach state for this threadattr.
- [`os\thread\threadattr_detach_set`](../../docs/core_catalog/bindings/os.lm2#L16642) — Set if newly created threads should be created in detached state.
- [`os\thread\cute_thread_create`](../../docs/core_catalog/bindings/os.lm2#L16481)
- [`os\thread\cute_thread_detach`](../../docs/core_catalog/bindings/os.lm2#L16482) — An optimization, meaning the thread will never have `cute_thread_wait` called on it.
- [`os\thread\cute_thread_get_id`](../../docs/core_catalog/bindings/os.lm2#L16483)
- [`os\thread\cute_thread_id`](../../docs/core_catalog/bindings/os.lm2#L16484)
- [`os\thread\cute_thread_wait`](../../docs/core_catalog/bindings/os.lm2#L16485) — Waits until the thread exits (unless it has already exited), and returns the thread's return code.
- [`os\thread\thread_current_id`](../../docs/core_catalog/bindings/os.lm2#L16588)
- [`os\thread\thread_destroy`](../../docs/core_catalog/bindings/os.lm2#L16591)
- [`os\thread\thread_init`](../../docs/core_catalog/bindings/os.lm2#L16594)
- [`os\thread\thread_is_running`](../../docs/core_catalog/bindings/os.lm2#L16595)
- [`os\thread\gb\thread_join`](../../docs/core_catalog/bindings/os.lm2#L14634)
- [`os\thread\thread_set_name`](../../docs/core_catalog/bindings/os.lm2#L16636)
- [`os\thread\thread_start`](../../docs/core_catalog/bindings/os.lm2#L16637)
- [`os\thread\thread_start_with_stack`](../../docs/core_catalog/bindings/os.lm2#L16638)
- [`os\thread\thrd_create`](../../docs/core_catalog/bindings/os.lm2#L16573) — Create a new thread.
- [`os\thread\thrd_current`](../../docs/core_catalog/bindings/os.lm2#L16574) — Identify the calling thread.
- [`os\thread\thrd_detach`](../../docs/core_catalog/bindings/os.lm2#L16575)
- [`os\thread\thrd_equal`](../../docs/core_catalog/bindings/os.lm2#L16576) — Compare two thread identifiers.
- [`os\thread\thrd_exit`](../../docs/core_catalog/bindings/os.lm2#L16577) — Terminate execution of the calling thread.
- [`os\thread\thrd_join`](../../docs/core_catalog/bindings/os.lm2#L16578) — Wait for a thread to terminate.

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

- [`os\thread\setup_signal_thread`](../../docs/core_catalog/bindings/os.lm2#L16560) — Setup the process for a single thread to be used for all signal handling.
- [`os\thread\signal_thread`](../../docs/core_catalog/bindings/os.lm2#L16565)

### One-time initialization

These operations coordinate shared initialization among participants.

`control` is the once control shared by calling threads; `func` executes once. `apr_thread_once_init` creates the control in pool `p`.

- [`os\thread\thread_once`](../../docs/core_catalog/bindings/os.lm2#L16603) — Run the specified function one time, regardless of how many threads call it.
- [`os\thread\thread_once_init`](../../docs/core_catalog/bindings/os.lm2#L16604) — Initialize the control variable for apr_thread_once.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`attr` is the thread-attributes object; `guardsize` sets the guard area and `stacksize` the stack size. Both sizes are bytes.

- [`os\thread\threadattr_guardsize_set`](../../docs/core_catalog/bindings/os.lm2#L16643) — Set the stack guard area size of newly created threads.
- [`os\thread\threadattr_stacksize_set`](../../docs/core_catalog/bindings/os.lm2#L16644) — Set the stack size of newly created threads.

### Timers and time

A timer schedules handling after an interval; time queries help determine the next step.

`time_point` specifies a sleep duration as a timespec: seconds and nanoseconds; `remaining` receives the unused duration on interruption. Thrd_yield takes no arguments.

- [`os\thread\thrd_sleep`](../../docs/core_catalog/bindings/os.lm2#L16579) — Put the calling thread to sleep.
- [`os\thread\thrd_yield`](../../docs/core_catalog/bindings/os.lm2#L16580) — Yield execution to another thread.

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

- [`os\thread\CreateMutex`](../../docs/core_catalog/bindings/os.lm2#L16339) — Create a new mutex.
- [`os\thread\CreateRWLock`](../../docs/core_catalog/bindings/os.lm2#L16342) — Create a new read/write lock.
- [`os\thread\global_mutex_child_init`](../../docs/core_catalog/bindings/os.lm2#L16495) — Re-open a mutex in a child process.
- [`os\thread\global_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L16496) — Create and initialize a mutex that can be used to synchronize both processes and threads.
- [`os\thread\cute_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L16468) — Creates an unlocked mutex.
- [`os\thread\mutex_init`](../../docs/core_catalog/bindings/os.lm2#L16512)
- [`os\thread\thread_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L16597) — Create and initialize a mutex that can be used to synchronize threads.
- [`os\thread\thread_rwlock_create`](../../docs/core_catalog/bindings/os.lm2#L16629) — Create and initialize a read-write lock that can be used to synchronize threads.
- [`os\thread\mtx_init`](../../docs/core_catalog/bindings/os.lm2#L16506) — Create a mutex object.
- [`os\thread\cute_rw_lock_create`](../../docs/core_catalog/bindings/os.lm2#L16473) — Constructs an unlocked mutual exclusion read/write lock.

#### Completion and release

`mutex`, `rwlock`, `m`, `mtx` or `rw` selects a synchronization object to destroy. Use the destroy operation from the same API as create/init.

- [`os\thread\DestroyMutex`](../../docs/core_catalog/bindings/os.lm2#L16349) — Destroy a mutex created with SDL_CreateMutex().
- [`os\thread\DestroyRWLock`](../../docs/core_catalog/bindings/os.lm2#L16351) — Destroy a read/write lock created with SDL_CreateRWLock().
- [`os\thread\global_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L16497) — Destroy the mutex and free the memory associated with the lock.
- [`os\thread\cute_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L16469)
- [`os\thread\mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L16511)
- [`os\thread\thread_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L16598) — Destroy the mutex and free the memory associated with the lock.
- [`os\thread\thread_rwlock_destroy`](../../docs/core_catalog/bindings/os.lm2#L16630) — Destroy the read-write lock and free the associated memory.
- [`os\thread\mtx_destroy`](../../docs/core_catalog/bindings/os.lm2#L16505) — Release any resources used by the given mutex.
- [`os\thread\cute_rw_lock_destroy`](../../docs/core_catalog/bindings/os.lm2#L16474) — Destroys the internal semaphores, and mutex.

#### Operations on working state

| Arguments | Purpose and use |
| --- | --- |
| `mutex`, `rwlock`, `lock`, `m`, `mtx`, `rw` | A mutex/rwlock/spinlock object selects the synchronized resource; lock/trylock/unlock selects the action, and read/write selects the rwlock mode. |
| `timeout`, `ts` | APR timedlock takes a relative timeout in microseconds; mtx_timedlock takes an absolute UTC deadline as a timespec. |
| `a`, `time_out` | A GB atomic spin lock uses atomic a; time_out limits attempts, and a negative value leaves the wait without that limit. |

- [`os\thread\LockMutex`](../../docs/core_catalog/bindings/os.lm2#L16367)
- [`os\thread\LockRWLockForReading`](../../docs/core_catalog/bindings/os.lm2#L16368) — Lock the read/write lock for _read only_ operations.
- [`os\thread\LockRWLockForWriting`](../../docs/core_catalog/bindings/os.lm2#L16369) — Lock the read/write lock for _write_ operations.
- [`os\thread\LockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L16370) — Lock a spin lock by setting it to a non-zero value.
- [`os\thread\TryLockMutex`](../../docs/core_catalog/bindings/os.lm2#L16384) — Try to lock a mutex without blocking.
- [`os\thread\TryLockRWLockForReading`](../../docs/core_catalog/bindings/os.lm2#L16385) — Try to lock a read/write lock _for reading_ without blocking.
- [`os\thread\TryLockRWLockForWriting`](../../docs/core_catalog/bindings/os.lm2#L16386) — Try to lock a read/write lock _for writing_ without blocking.
- [`os\thread\TryLockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L16387) — Try to lock a spin lock by setting it to a non-zero value.
- [`os\thread\UnlockMutex`](../../docs/core_catalog/bindings/os.lm2#L16389)
- [`os\thread\UnlockRWLock`](../../docs/core_catalog/bindings/os.lm2#L16390) — Unlock the read/write lock.
- [`os\thread\UnlockSpinlock`](../../docs/core_catalog/bindings/os.lm2#L16391) — Unlock a spin lock by setting it to 0.
- [`os\thread\global_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L16498) — Acquire the lock for the given mutex.
- [`os\thread\global_mutex_lockfile`](../../docs/core_catalog/bindings/os.lm2#L16499)
- [`os\thread\global_mutex_mech`](../../docs/core_catalog/bindings/os.lm2#L16500) — Get the mechanism of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.
- [`os\thread\global_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L16502) — Attempt to acquire the lock for the given mutex until timeout expires.
- [`os\thread\global_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L16503) — Attempt to acquire the lock for the given mutex.
- [`os\thread\global_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L16504) — Release the lock for the given mutex.
- [`os\thread\mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L16513)
- [`os\thread\mutex_try_lock`](../../docs/core_catalog/bindings/os.lm2#L16514)
- [`os\thread\mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L16515)
- [`os\thread\thread_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L16599) — Acquire the lock for the given mutex.
- [`os\thread\thread_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L16600) — Attempt to acquire the lock for the given mutex until timeout expires.
- [`os\thread\thread_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L16601) — Attempt to acquire the lock for the given mutex.
- [`os\thread\thread_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L16602) — Release the lock for the given mutex.
- [`os\thread\thread_rwlock_rdlock`](../../docs/core_catalog/bindings/os.lm2#L16631) — Acquire a shared-read lock on the given read-write lock.
- [`os\thread\thread_rwlock_tryrdlock`](../../docs/core_catalog/bindings/os.lm2#L16632) — Attempt to acquire the shared-read lock on the given read-write lock.
- [`os\thread\thread_rwlock_trywrlock`](../../docs/core_catalog/bindings/os.lm2#L16633) — Attempt to acquire the exclusive-write lock on the given read-write lock.
- [`os\thread\thread_rwlock_unlock`](../../docs/core_catalog/bindings/os.lm2#L16634) — Release either the read or write lock currently held by the calling thread associated with the given read-write lock.
- [`os\thread\thread_rwlock_wrlock`](../../docs/core_catalog/bindings/os.lm2#L16635) — Acquire an exclusive-write lock on the given read-write lock.
- [`os\thread\mtx_lock`](../../docs/core_catalog/bindings/os.lm2#L16507) — Lock the given mutex.
- [`os\thread\mtx_timedlock`](../../docs/core_catalog/bindings/os.lm2#L16508)
- [`os\thread\mtx_trylock`](../../docs/core_catalog/bindings/os.lm2#L16509) — Try to lock the given mutex.
- [`os\thread\mtx_unlock`](../../docs/core_catalog/bindings/os.lm2#L16510) — Unlock the given mutex.
- [`os\thread\atomic32_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L16404)
- [`os\thread\atomic32_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L16405)
- [`os\thread\atomic64_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L16414)
- [`os\thread\atomic64_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L16415)
- [`os\thread\atomic_ptr_spin_lock`](../../docs/core_catalog/bindings/os.lm2#L16434)
- [`os\thread\atomic_ptr_spin_unlock`](../../docs/core_catalog/bindings/os.lm2#L16435)
- [`os\thread\cute_lock`](../../docs/core_catalog/bindings/os.lm2#L16467)
- [`os\thread\cute_read_lock`](../../docs/core_catalog/bindings/os.lm2#L16471)
- [`os\thread\cute_read_unlock`](../../docs/core_catalog/bindings/os.lm2#L16472) — Undoes a single call to `cute_read_lock`.
- [`os\thread\cute_trylock`](../../docs/core_catalog/bindings/os.lm2#L16491) — Attempts to lock the mutex without blocking.
- [`os\thread\cute_unlock`](../../docs/core_catalog/bindings/os.lm2#L16492)
- [`os\thread\cute_write_lock`](../../docs/core_catalog/bindings/os.lm2#L16493)
- [`os\thread\cute_write_unlock`](../../docs/core_catalog/bindings/os.lm2#L16494) — Undoes a single call to `cute_write_lock`.

#### State and parameter queries

`mutex` is an APR global mutex; the result names the mechanism it uses.

- [`os\thread\global_mutex_name`](../../docs/core_catalog/bindings/os.lm2#L16501) — Get the mechanism's name of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.

### One-time initialization

These operations coordinate shared initialization among participants.

`state` is an SDL_InitState shared between threads. ShouldInit/ShouldQuit selects a thread for the transition; SetInitialized records the outcome according to `initialized`.

- [`os\thread\SetInitialized`](../../docs/core_catalog/bindings/os.lm2#L16378) — Finish an initialization state transition.
- [`os\thread\ShouldInit`](../../docs/core_catalog/bindings/os.lm2#L16380)
- [`os\thread\ShouldQuit`](../../docs/core_catalog/bindings/os.lm2#L16381)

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

- [`os\thread\cute_semaphore_create`](../../docs/core_catalog/bindings/os.lm2#L16475) — Creates a semaphore with an initial internal value of `initial_count`.
- [`os\thread\cute_semaphore_destroy`](../../docs/core_catalog/bindings/os.lm2#L16476)
- [`os\thread\cute_semaphore_post`](../../docs/core_catalog/bindings/os.lm2#L16477) — Automically increments the semaphore's value and then wakes a sleeping thread.
- [`os\thread\cute_semaphore_try`](../../docs/core_catalog/bindings/os.lm2#L16478) — Non-blocking version of `cute_semaphore_wait`.
- [`os\thread\cute_semaphore_value`](../../docs/core_catalog/bindings/os.lm2#L16479)
- [`os\thread\cute_semaphore_wait`](../../docs/core_catalog/bindings/os.lm2#L16480) — Suspends the calling thread's execution unless the semaphore's value is positive.
- [`os\thread\semaphore_destroy`](../../docs/core_catalog/bindings/os.lm2#L16555)
- [`os\thread\semaphore_init`](../../docs/core_catalog/bindings/os.lm2#L16556)
- [`os\thread\semaphore_post`](../../docs/core_catalog/bindings/os.lm2#L16557)
- [`os\thread\semaphore_release`](../../docs/core_catalog/bindings/os.lm2#L16558)
- [`os\thread\semaphore_wait`](../../docs/core_catalog/bindings/os.lm2#L16559)
- [`os\thread\CreateSemaphore`](../../docs/core_catalog/bindings/os.lm2#L16343)
- [`os\thread\DestroySemaphore`](../../docs/core_catalog/bindings/os.lm2#L16352)
- [`os\thread\GetSemaphoreValue`](../../docs/core_catalog/bindings/os.lm2#L16361) — Get the current value of a semaphore.
- [`os\thread\SignalSemaphore`](../../docs/core_catalog/bindings/os.lm2#L16383) — Atomically increment a semaphore's value and wake waiting threads.
- [`os\thread\TryWaitSemaphore`](../../docs/core_catalog/bindings/os.lm2#L16388) — See if a semaphore has a positive value and decrement it if it does.
- [`os\thread\WaitSemaphore`](../../docs/core_catalog/bindings/os.lm2#L16395) — Wait until a semaphore has a positive value and then decrements it.
- [`os\thread\WaitSemaphoreTimeout`](../../docs/core_catalog/bindings/os.lm2#L16396) — Wait until a semaphore has a positive value and then decrements it.

### Condition variables

Waiting is associated with a mutex and a predicate; signaling wakes waiting threads.

| Arguments | Purpose and use |
| --- | --- |
| `cond`, `cv`, `mutex`, `mtx` | A condition is associated with state protected by a mutex. Wait is called with the mutex locked, releases it while waiting and reacquires it before returning. |
| `timeout`, `timeoutMS`, `ts`, `pool` | APR timeout is relative microseconds; SDL timeoutMS is milliseconds (-1 for unlimited); cnd_timedwait ts is an absolute UTC deadline. A pool owns the APR condition. |

- [`os\thread\thread_cond_broadcast`](../../docs/core_catalog/bindings/os.lm2#L16581) — Signals all threads blocking on the given condition variable.
- [`os\thread\thread_cond_create`](../../docs/core_catalog/bindings/os.lm2#L16582) — Create and initialize a condition variable that can be used to signal and schedule threads in a single process.
- [`os\thread\thread_cond_destroy`](../../docs/core_catalog/bindings/os.lm2#L16583) — Destroy the condition variable and free the associated memory.
- [`os\thread\thread_cond_signal`](../../docs/core_catalog/bindings/os.lm2#L16584) — Signals a single thread, if one exists, that is blocking on the given condition variable.
- [`os\thread\thread_cond_timedwait`](../../docs/core_catalog/bindings/os.lm2#L16585) — Put the active calling thread to sleep until signaled to wake up or the timeout is reached.
- [`os\thread\thread_cond_wait`](../../docs/core_catalog/bindings/os.lm2#L16586) — Put the active calling thread to sleep until signaled to wake up.
- [`os\thread\cnd_broadcast`](../../docs/core_catalog/bindings/os.lm2#L16447) — Broadcast a condition variable.
- [`os\thread\cnd_destroy`](../../docs/core_catalog/bindings/os.lm2#L16448) — Release any resources used by the given condition variable.
- [`os\thread\cnd_init`](../../docs/core_catalog/bindings/os.lm2#L16449) — Create a condition variable object.
- [`os\thread\cnd_signal`](../../docs/core_catalog/bindings/os.lm2#L16450) — Signal a condition variable.
- [`os\thread\cnd_timedwait`](../../docs/core_catalog/bindings/os.lm2#L16451) — Wait for a condition variable to become signaled.
- [`os\thread\cnd_wait`](../../docs/core_catalog/bindings/os.lm2#L16452) — Wait for a condition variable to become signaled.
- [`os\thread\BroadcastCondition`](../../docs/core_catalog/bindings/os.lm2#L16331) — Restart all threads that are waiting on the condition variable.
- [`os\thread\CreateCondition`](../../docs/core_catalog/bindings/os.lm2#L16338) — Create a condition variable.
- [`os\thread\DestroyCondition`](../../docs/core_catalog/bindings/os.lm2#L16348) — Destroy a condition variable.
- [`os\thread\SignalCondition`](../../docs/core_catalog/bindings/os.lm2#L16382) — Restart one of the threads that are waiting on the condition variable.
- [`os\thread\WaitCondition`](../../docs/core_catalog/bindings/os.lm2#L16392) — Wait until a condition variable is signaled.
- [`os\thread\WaitConditionTimeout`](../../docs/core_catalog/bindings/os.lm2#L16393) — Wait until a condition variable is signaled or a certain time has passed.
- [`os\thread\cute_cv_wait`](../../docs/core_catalog/bindings/os.lm2#L16464) — Places a thread to wait on the condition variable.
- [`os\thread\cute_cv_create`](../../docs/core_catalog/bindings/os.lm2#L16462) — Constructs a condition variable, used to sleep or wake threads.
- [`os\thread\cute_cv_destroy`](../../docs/core_catalog/bindings/os.lm2#L16463)
- [`os\thread\cute_cv_wake_all`](../../docs/core_catalog/bindings/os.lm2#L16465) — Signals all sleeping threads to wake that are waiting on the condition variable.
- [`os\thread\cute_cv_wake_one`](../../docs/core_catalog/bindings/os.lm2#L16466) — Signals a single thread to wake that are waiting on the condition variable.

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

- [`os\thread\AddAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L16329) — Add to an atomic variable.
- [`os\thread\AddAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L16330) — Add to an atomic variable.
- [`os\thread\CompareAndSwapAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L16334) — Set an atomic variable to a new value if it is currently an old value.
- [`os\thread\CompareAndSwapAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L16335) — Set a pointer to a new value if it is currently an old value.
- [`os\thread\CompareAndSwapAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L16336) — Set an atomic variable to a new value if it is currently an old value.
- [`os\thread\GetAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L16354) — Get the value of an atomic variable.
- [`os\thread\GetAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L16355) — Get the value of a pointer atomically.
- [`os\thread\GetAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L16356) — Get the value of an atomic variable.
- [`os\thread\SetAtomicInt`](../../docs/core_catalog/bindings/os.lm2#L16374) — Set an atomic variable to a value.
- [`os\thread\SetAtomicPointer`](../../docs/core_catalog/bindings/os.lm2#L16375) — Set a pointer to a value atomically.
- [`os\thread\SetAtomicU32`](../../docs/core_catalog/bindings/os.lm2#L16376) — Set an atomic variable to a value.
- [`os\thread\atomic_add32`](../../docs/core_catalog/bindings/os.lm2#L16418) — atomically add 'val' to an apr_uint32_t
- [`os\thread\atomic_add64`](../../docs/core_catalog/bindings/os.lm2#L16419) — atomically add 'val' to an apr_uint64_t
- [`os\thread\atomic_cas32`](../../docs/core_catalog/bindings/os.lm2#L16420) — compare an apr_uint32_t's value with 'cmp'.
- [`os\thread\atomic_cas64`](../../docs/core_catalog/bindings/os.lm2#L16421) — compare an apr_uint64_t's value with 'cmp'.
- [`os\thread\atomic_casptr`](../../docs/core_catalog/bindings/os.lm2#L16422) — compare the pointer's value with cmp.
- [`os\thread\atomic_dec32`](../../docs/core_catalog/bindings/os.lm2#L16423) — atomically decrement an apr_uint32_t by 1
- [`os\thread\atomic_dec64`](../../docs/core_catalog/bindings/os.lm2#L16424) — atomically decrement an apr_uint64_t by 1
- [`os\thread\atomic_inc32`](../../docs/core_catalog/bindings/os.lm2#L16425) — atomically increment an apr_uint32_t by 1
- [`os\thread\atomic_inc64`](../../docs/core_catalog/bindings/os.lm2#L16426) — atomically increment an apr_uint64_t by 1
- [`os\thread\atomic_init`](../../docs/core_catalog/bindings/os.lm2#L16427) — this function is required on some platforms to initialize the atomic operation's internal structures
- [`os\thread\atomic_read32`](../../docs/core_catalog/bindings/os.lm2#L16438) — atomically read an apr_uint32_t from memory
- [`os\thread\atomic_read64`](../../docs/core_catalog/bindings/os.lm2#L16439) — atomically read an apr_uint64_t from memory
- [`os\thread\atomic_set32`](../../docs/core_catalog/bindings/os.lm2#L16440) — atomically set an apr_uint32_t in memory
- [`os\thread\atomic_set64`](../../docs/core_catalog/bindings/os.lm2#L16441) — atomically set an apr_uint64_t in memory
- [`os\thread\atomic_sub32`](../../docs/core_catalog/bindings/os.lm2#L16442) — atomically subtract 'val' from an apr_uint32_t
- [`os\thread\atomic_sub64`](../../docs/core_catalog/bindings/os.lm2#L16443) — atomically subtract 'val' from an apr_uint64_t
- [`os\thread\atomic_xchg32`](../../docs/core_catalog/bindings/os.lm2#L16444) — exchange an apr_uint32_t's value with 'val'.
- [`os\thread\atomic_xchg64`](../../docs/core_catalog/bindings/os.lm2#L16445) — exchange an apr_uint64_t's value with 'val'.
- [`os\thread\atomic_xchgptr`](../../docs/core_catalog/bindings/os.lm2#L16446) — exchange a pair of pointer values
- [`os\thread\cute_atomic_add`](../../docs/core_catalog/bindings/os.lm2#L16453) — Atomically adds `addend` at `atomic` and returns the old value at `atomic`.
- [`os\thread\cute_atomic_cas`](../../docs/core_catalog/bindings/os.lm2#L16454) — Atomically sets `atomic` to `value` if `expected` equals `atomic`.
- [`os\thread\cute_atomic_get`](../../docs/core_catalog/bindings/os.lm2#L16455) — Atomically fetches the value at `atomic`.
- [`os\thread\cute_atomic_ptr_cas`](../../docs/core_catalog/bindings/os.lm2#L16456) — Atomically sets `atomic` to `value` if `expected` equals `atomic`.
- [`os\thread\cute_atomic_ptr_get`](../../docs/core_catalog/bindings/os.lm2#L16457) — Atomically fetches the value at `atomic`.
- [`os\thread\cute_atomic_ptr_set`](../../docs/core_catalog/bindings/os.lm2#L16458) — Atomically sets `value` at `atomic` and returns the old value at `atomic`.
- [`os\thread\cute_atomic_set`](../../docs/core_catalog/bindings/os.lm2#L16459) — Atomically sets `value` at `atomic` and returns the old value at `atomic`.
- [`os\thread\atomic32_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L16398)
- [`os\thread\atomic32_exchanged`](../../docs/core_catalog/bindings/os.lm2#L16399)
- [`os\thread\atomic32_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L16400)
- [`os\thread\atomic32_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L16401)
- [`os\thread\atomic32_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L16402)
- [`os\thread\atomic32_load`](../../docs/core_catalog/bindings/os.lm2#L16403)
- [`os\thread\atomic32_store`](../../docs/core_catalog/bindings/os.lm2#L16406)
- [`os\thread\atomic32_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L16407)
- [`os\thread\atomic64_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L16408)
- [`os\thread\atomic64_exchanged`](../../docs/core_catalog/bindings/os.lm2#L16409)
- [`os\thread\atomic64_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L16410)
- [`os\thread\atomic64_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L16411)
- [`os\thread\atomic64_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L16412)
- [`os\thread\atomic64_load`](../../docs/core_catalog/bindings/os.lm2#L16413)
- [`os\thread\atomic64_store`](../../docs/core_catalog/bindings/os.lm2#L16416)
- [`os\thread\atomic64_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L16417)
- [`os\thread\atomic_ptr_compare_exchange`](../../docs/core_catalog/bindings/os.lm2#L16428)
- [`os\thread\atomic_ptr_exchanged`](../../docs/core_catalog/bindings/os.lm2#L16429)
- [`os\thread\atomic_ptr_fetch_add`](../../docs/core_catalog/bindings/os.lm2#L16430)
- [`os\thread\atomic_ptr_fetch_and`](../../docs/core_catalog/bindings/os.lm2#L16431)
- [`os\thread\atomic_ptr_fetch_or`](../../docs/core_catalog/bindings/os.lm2#L16432)
- [`os\thread\atomic_ptr_load`](../../docs/core_catalog/bindings/os.lm2#L16433)
- [`os\thread\atomic_ptr_store`](../../docs/core_catalog/bindings/os.lm2#L16436)
- [`os\thread\atomic_ptr_try_acquire_lock`](../../docs/core_catalog/bindings/os.lm2#L16437)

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

- [`os\thread\CPUPauseInstruction`](../../docs/core_catalog/bindings/os.lm2#L16332)
- [`os\thread\CompilerBarrier`](../../docs/core_catalog/bindings/os.lm2#L16337)
- [`os\thread\MemoryBarrierAcquireFunction`](../../docs/core_catalog/bindings/os.lm2#L16371) — Insert a memory acquire barrier (function version).
- [`os\thread\MemoryBarrierReleaseFunction`](../../docs/core_catalog/bindings/os.lm2#L16372) — Insert a memory release barrier (function version).

<a id="purpose-workers"></a>
## Work queues and pools

A queue retains jobs that worker threads fetch and execute.

### Coordinating work phases

A synchronization object tracks participants and completion of the current phase.

`s` is a gbSync coordinating threads reaching a stage; `count` sets the number of participants needed to complete the stage.

- [`os\thread\sync_reach_and_wait`](../../docs/core_catalog/bindings/os.lm2#L16570)
- [`os\thread\sync_destroy`](../../docs/core_catalog/bindings/os.lm2#L16567)
- [`os\thread\sync_init`](../../docs/core_catalog/bindings/os.lm2#L16568)
- [`os\thread\sync_reach`](../../docs/core_catalog/bindings/os.lm2#L16569)
- [`os\thread\sync_release`](../../docs/core_catalog/bindings/os.lm2#L16571)
- [`os\thread\sync_set_target`](../../docs/core_catalog/bindings/os.lm2#L16572)

### Work queues

Work is queued and executed by worker threads; completion is coordinated with remaining jobs.

| Arguments | Purpose and use |
| --- | --- |
| `me`, `pool`, `init_threads`, `max_threads`, `thread_count`, `cnt`, `mem_ctx` | The pool selects a work queue; init/max/thread_count specifies worker counts, and an APR pool or mem_ctx owns its storage. |
| `func`, `param`, `priority`, `owner`, `time` | A task is callback func with param; priority selects order, and owner tags tasks for grouped cancellation. APR schedule time is a delay in microseconds. |
| `timeout`, `thd`, `val` | APR `timeout` is idle-thread wait time in microseconds. `thd` selects the thread whose task owner is written through `owner`. `val` is the queued-task threshold for creating another worker. |

- [`os\thread\thread_pool_busy_count`](../../docs/core_catalog/bindings/os.lm2#L16605) — Get the current number of busy threads
- [`os\thread\thread_pool_create`](../../docs/core_catalog/bindings/os.lm2#L16606) — Create a thread pool
- [`os\thread\thread_pool_destroy`](../../docs/core_catalog/bindings/os.lm2#L16607) — Destroy the thread pool and stop all the threads
- [`os\thread\thread_pool_idle_count`](../../docs/core_catalog/bindings/os.lm2#L16608) — Get the current number of idle threads
- [`os\thread\thread_pool_idle_max_get`](../../docs/core_catalog/bindings/os.lm2#L16609) — Access function for the maximum number of idle threads
- [`os\thread\thread_pool_idle_max_set`](../../docs/core_catalog/bindings/os.lm2#L16610) — Access function for the maximum number of idle threads.
- [`os\thread\thread_pool_idle_wait_get`](../../docs/core_catalog/bindings/os.lm2#L16611) — Access function for the maximum wait time (in microseconds) of an idling thread that exceeds the maximum number of idling threads
- [`os\thread\thread_pool_idle_wait_set`](../../docs/core_catalog/bindings/os.lm2#L16612) — Access function for the maximum wait time (in microseconds) of an idling thread that exceeds the maximum number of idling threads.
- [`os\thread\thread_pool_push`](../../docs/core_catalog/bindings/os.lm2#L16613) — Schedule a task to the bottom of the tasks of same priority.
- [`os\thread\thread_pool_schedule`](../../docs/core_catalog/bindings/os.lm2#L16614) — Schedule a task to be run after a delay
- [`os\thread\thread_pool_scheduled_tasks_count`](../../docs/core_catalog/bindings/os.lm2#L16615) — Get the current number of scheduled tasks waiting in the queue
- [`os\thread\thread_pool_task_owner_get`](../../docs/core_catalog/bindings/os.lm2#L16616) — Get owner of the task currently been executed by the thread.
- [`os\thread\thread_pool_tasks_cancel`](../../docs/core_catalog/bindings/os.lm2#L16617) — Cancel tasks submitted by the owner.
- [`os\thread\thread_pool_tasks_count`](../../docs/core_catalog/bindings/os.lm2#L16618) — Get the current number of tasks waiting in the queue
- [`os\thread\thread_pool_tasks_high_count`](../../docs/core_catalog/bindings/os.lm2#L16619) — Get high water mark of the number of tasks waiting to run
- [`os\thread\thread_pool_tasks_run_count`](../../docs/core_catalog/bindings/os.lm2#L16620) — Get number of tasks that have run
- [`os\thread\thread_pool_thread_max_get`](../../docs/core_catalog/bindings/os.lm2#L16621) — Access function for the maximum number of threads
- [`os\thread\thread_pool_thread_max_set`](../../docs/core_catalog/bindings/os.lm2#L16622) — Access function for the maximum number of threads.
- [`os\thread\thread_pool_threads_count`](../../docs/core_catalog/bindings/os.lm2#L16623) — Get the current number of threads
- [`os\thread\thread_pool_threads_high_count`](../../docs/core_catalog/bindings/os.lm2#L16624) — Get high water mark of the number of threads
- [`os\thread\thread_pool_threads_idle_timeout_count`](../../docs/core_catalog/bindings/os.lm2#L16625) — Get the number of idle threads that were destroyed after timing out
- [`os\thread\thread_pool_threshold_get`](../../docs/core_catalog/bindings/os.lm2#L16626) — Access function for the threshold of tasks in queue to trigger a new thread.
- [`os\thread\thread_pool_threshold_set`](../../docs/core_catalog/bindings/os.lm2#L16627) — Access function for the threshold of tasks in queue to trigger a new thread.
- [`os\thread\thread_pool_top`](../../docs/core_catalog/bindings/os.lm2#L16628) — Schedule a task to the top of the tasks of same priority.
- [`os\thread\cute_threadpool_add_task`](../../docs/core_catalog/bindings/os.lm2#L16486)
- [`os\thread\cute_threadpool_create`](../../docs/core_catalog/bindings/os.lm2#L16487) — Constructs a threadpool containing `thread_count`, useful for implementing job/task systems. `mem_ctx` can be NULL, and is used for custom allocation purposes.
- [`os\thread\cute_threadpool_destroy`](../../docs/core_catalog/bindings/os.lm2#L16488) — Cleans up all resources created from `cute_threadpool_create`.
- [`os\thread\cute_threadpool_kick`](../../docs/core_catalog/bindings/os.lm2#L16489) — Wakes internal threads to perform tasks and immediately returns.
- [`os\thread\cute_threadpool_kick_and_wait`](../../docs/core_catalog/bindings/os.lm2#L16490) — Wakes internal threads to perform tasks, and waits for all tasks to complete before returning.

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

- [`os\thread\CreateProcess`](../../docs/core_catalog/bindings/os.lm2#L16340) — Create a new process.
- [`os\thread\CreateProcessWithProperties`](../../docs/core_catalog/bindings/os.lm2#L16341) — Create a new process with the specified properties.
- [`os\thread\DestroyProcess`](../../docs/core_catalog/bindings/os.lm2#L16350) — Destroy a previously created process object.
- [`os\thread\GetProcessInput`](../../docs/core_catalog/bindings/os.lm2#L16358) — Get the SDL_IOStream associated with process standard input.
- [`os\thread\GetProcessOutput`](../../docs/core_catalog/bindings/os.lm2#L16359) — Get the SDL_IOStream associated with process standard output.
- [`os\thread\GetProcessProperties`](../../docs/core_catalog/bindings/os.lm2#L16360) — Get the properties associated with a process.
- [`os\thread\KillProcess`](../../docs/core_catalog/bindings/os.lm2#L16366)
- [`os\thread\ReadProcess`](../../docs/core_catalog/bindings/os.lm2#L16373) — Read all the output from a process.
- [`os\thread\pool_note_subprocess`](../../docs/core_catalog/bindings/os.lm2#L16516) — Register a process to be killed when a pool dies.
- [`os\thread\proc_create`](../../docs/core_catalog/bindings/os.lm2#L16517) — Create a new process and execute a new program within that process.
- [`os\thread\proc_detach`](../../docs/core_catalog/bindings/os.lm2#L16518) — Detach the process from the controlling terminal.
- [`os\thread\proc_fork`](../../docs/core_catalog/bindings/os.lm2#L16519)
- [`os\thread\proc_kill`](../../docs/core_catalog/bindings/os.lm2#L16520)
- [`os\thread\proc_other_child_alert`](../../docs/core_catalog/bindings/os.lm2#L16533) — Notify the maintenance callback of a registered other child process that application has detected an event, such as death.
- [`os\thread\proc_other_child_refresh`](../../docs/core_catalog/bindings/os.lm2#L16534) — Test one specific other child processes and invoke the maintenance callback with the appropriate reason code, if still running, or the appropriate reason code if the process is no longer healthy.
- [`os\thread\proc_other_child_refresh_all`](../../docs/core_catalog/bindings/os.lm2#L16535) — Test all registered other child processes and invoke the maintenance callback with the appropriate reason code, if still running, or the appropriate reason code if the process is no longer healthy.
- [`os\thread\proc_other_child_register`](../../docs/core_catalog/bindings/os.lm2#L16536) — Register an other_child -- a child associated to its registered maintence callback.
- [`os\thread\proc_other_child_unregister`](../../docs/core_catalog/bindings/os.lm2#L16537) — Stop watching the specified other child.
- [`os\thread\proc_wait`](../../docs/core_catalog/bindings/os.lm2#L16538) — Wait for a child process to die
- [`os\thread\proc_wait_all_procs`](../../docs/core_catalog/bindings/os.lm2#L16539) — Wait for any current child process to die and return information about that child.
- [`os\thread\procattr_addrspace_set`](../../docs/core_catalog/bindings/os.lm2#L16540) — Determine if the child should start in its own address space or using the current one from its parent
- [`os\thread\procattr_child_err_set`](../../docs/core_catalog/bindings/os.lm2#L16541) — Set the child_err and parent_err values to existing apr_file_t values.
- [`os\thread\procattr_child_errfn_set`](../../docs/core_catalog/bindings/os.lm2#L16542) — Specify an error function to be called in the child process if APR encounters an error in the child prior to running the specified program.
- [`os\thread\procattr_child_in_set`](../../docs/core_catalog/bindings/os.lm2#L16543) — Set the child_in and/or parent_in values to existing apr_file_t values.
- [`os\thread\procattr_child_out_set`](../../docs/core_catalog/bindings/os.lm2#L16544) — Set the child_out and parent_out values to existing apr_file_t values.
- [`os\thread\procattr_cmdtype_set`](../../docs/core_catalog/bindings/os.lm2#L16545) — Set what type of command the child process will call.
- [`os\thread\procattr_create`](../../docs/core_catalog/bindings/os.lm2#L16546) — Create and initialize a new procattr variable
- [`os\thread\procattr_detach_set`](../../docs/core_catalog/bindings/os.lm2#L16547) — Determine if the child should start in detached state.
- [`os\thread\procattr_dir_set`](../../docs/core_catalog/bindings/os.lm2#L16548) — Set which directory the child process should start executing in.
- [`os\thread\procattr_error_check_set`](../../docs/core_catalog/bindings/os.lm2#L16549) — Specify that apr_proc_create() should do whatever it can to report failures to the caller of apr_proc_create(), rather than find out in the child.
- [`os\thread\procattr_group_set`](../../docs/core_catalog/bindings/os.lm2#L16550) — Set the group used for running process
- [`os\thread\procattr_io_set`](../../docs/core_catalog/bindings/os.lm2#L16551) — Determine if any of stdin, stdout, or stderr should be linked to pipes when starting a child process.
- [`os\thread\procattr_limit_set`](../../docs/core_catalog/bindings/os.lm2#L16552) — Set the Resource Utilization limits when starting a new process.
- [`os\thread\procattr_perms_set_register`](../../docs/core_catalog/bindings/os.lm2#L16553) — Register permission set function
- [`os\thread\procattr_user_set`](../../docs/core_catalog/bindings/os.lm2#L16554) — Set the username used for running process
- [`os\thread\proc_mutex_child_init`](../../docs/core_catalog/bindings/os.lm2#L16521) — Re-open a mutex in a child process.
- [`os\thread\proc_mutex_cleanup`](../../docs/core_catalog/bindings/os.lm2#L16522) — Destroy the mutex and free the memory associated with the lock.
- [`os\thread\proc_mutex_create`](../../docs/core_catalog/bindings/os.lm2#L16523) — Create and initialize a mutex that can be used to synchronize processes.
- [`os\thread\proc_mutex_defname`](../../docs/core_catalog/bindings/os.lm2#L16524) — Display the name of the default mutex: APR_LOCK_DEFAULT
- [`os\thread\proc_mutex_destroy`](../../docs/core_catalog/bindings/os.lm2#L16525) — Destroy the mutex and free the memory associated with the lock.
- [`os\thread\proc_mutex_lock`](../../docs/core_catalog/bindings/os.lm2#L16526) — Acquire the lock for the given mutex.
- [`os\thread\proc_mutex_lockfile`](../../docs/core_catalog/bindings/os.lm2#L16527)
- [`os\thread\proc_mutex_mech`](../../docs/core_catalog/bindings/os.lm2#L16528) — Get the mechanism of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.
- [`os\thread\proc_mutex_name`](../../docs/core_catalog/bindings/os.lm2#L16529) — Get the mechanism's name of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.
- [`os\thread\proc_mutex_timedlock`](../../docs/core_catalog/bindings/os.lm2#L16530) — Attempt to acquire the lock for the given mutex until timeout expires.
- [`os\thread\proc_mutex_trylock`](../../docs/core_catalog/bindings/os.lm2#L16531) — Attempt to acquire the lock for the given mutex.
- [`os\thread\proc_mutex_unlock`](../../docs/core_catalog/bindings/os.lm2#L16532) — Release the lock for the given mutex.
- [`os\thread\WaitProcess`](../../docs/core_catalog/bindings/os.lm2#L16394) — Wait for a process to finish.

### Signals and handlers

A signal can be routed to a handler or have its blocking changed in the current context.

`signo`/`signum` selects a signal; `func` is its handler. Block/unblock changes the signal mask, description_get returns its description, and init takes pool `pglobal`.

- [`os\thread\signal`](../../docs/core_catalog/bindings/os.lm2#L16561) — Set the signal handler function for a given signal
- [`os\thread\signal_block`](../../docs/core_catalog/bindings/os.lm2#L16562) — Block the delivery of a particular signal
- [`os\thread\signal_description_get`](../../docs/core_catalog/bindings/os.lm2#L16563) — Get the description for a specific signal number
- [`os\thread\signal_init`](../../docs/core_catalog/bindings/os.lm2#L16564)
- [`os\thread\signal_unblock`](../../docs/core_catalog/bindings/os.lm2#L16566) — Enable the delivery of a particular signal

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

There are no arguments; the results report cache-line size in bytes, CPU core count and RAM in megabytes.

- [`os\thread\cute_cacheline_size`](../../docs/core_catalog/bindings/os.lm2#L16460)
- [`os\thread\cute_core_count`](../../docs/core_catalog/bindings/os.lm2#L16461)
- [`os\thread\cute_ram_size`](../../docs/core_catalog/bindings/os.lm2#L16470)

<a id="base-synchronized"></a>
## L2 structural synchronization

| Form | Action |
| --- | --- |
| `synchronized: lock code` | Execute a mutual-exclusion region and release the monitor on exit. |

[Synchronized](../../docs/spec/L2_spec_en.md#lowlevel-sync)

[All operator groups](../operators.en.md)
