# Threads and synchronization

Threads and synchronization — the Apache APR, Apache APR-util, cute_sync, gb, SDL 3 and TinyCThread libraries.

[All operator groups](../operators.en.md)

Group: `os\thread`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| cute_sync | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_sync.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx) |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_gb.lmx) |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |
| TinyCThread | [Help](../../docs/core_catalog/bindings/systems_tinycthread.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_tinycthread.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_tinycthread.lmx) |

## Contents

- [Threads](#purpose-threads)
- [Mutexes and critical sections](#purpose-mutex)
- [Conditions, events and semaphores](#purpose-conditions)
- [Atomic operations](#purpose-atomics)
- [Work queues and pools](#purpose-workers)
- [Initialization and waiting](#purpose-utilities)

<a id="purpose-threads"></a>
## Threads

- [`os\thread\SDL_CleanupTLS`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4738) — Cleanup all TLS data for this thread.
- [`os\thread\SDL_CreateThread`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4821) — Create a new thread with a default stack size.
- [`os\thread\SDL_CreateThreadRuntime`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4823) — The actual entry point for SDL_CreateThread.
- [`os\thread\SDL_CreateThreadWithProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4824) — Create a new thread with with the specified properties.
- [`os\thread\SDL_CreateThreadWithPropertiesRuntime`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4826) — The actual entry point for SDL_CreateThreadWithProperties.
- [`os\thread\SDL_DetachThread`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4878) — Let a thread clean up on exit without intervention.
- [`os\thread\SDL_GetCurrentThreadID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5079) — Get the thread identifier for the current thread.
- [`os\thread\SDL_GetTLS`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5340) — Get the current thread's value associated with a thread local storage ID.
- [`os\thread\SDL_GetThreadID`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5351) — Get the thread identifier for the specified thread.
- [`os\thread\SDL_GetThreadName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5352) — Get the thread name as it was specified in SDL_CreateThread().
- [`os\thread\SDL_GetThreadState`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5353) — Get the current state of a thread.
- [`os\thread\SDL_SetCurrentThreadPriority`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5901) — Set the priority for the current thread.
- [`os\thread\SDL_SetTLS`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5974) — Set the current thread's value associated with a thread local storage ID.
- [`os\thread\SDL_WaitThread`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6154) — Wait for a thread to finish.
- [`os\thread\apr_pool_note_subprocess`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L605) — Register a process to be killed when a pool dies.
- [`os\thread\apr_proc_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L614) — Create a new process and execute a new program within that process.
- [`os\thread\apr_proc_detach`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L615) — Detach the process from the controlling terminal.
- [`os\thread\apr_proc_fork`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L616)
- [`os\thread\apr_proc_kill`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L617)
- [`os\thread\apr_proc_other_child_alert`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L630) — Notify the maintenance callback of a registered other child process that application has detected an event, such as death.
- [`os\thread\apr_proc_other_child_refresh`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L631) — Test one specific other child processes and invoke the maintenance callback with the appropriate reason code, if still running, or the appropriate reason code if the process is no longer healthy.
- [`os\thread\apr_proc_other_child_refresh_all`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L632) — Test all registered other child processes and invoke the maintenance callback with the appropriate reason code, if still running, or the appropriate reason code if the process is no longer healthy.
- [`os\thread\apr_proc_other_child_register`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L633) — Register an other_child -- a child associated to its registered maintence callback.
- [`os\thread\apr_proc_other_child_unregister`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L634) — Stop watching the specified other child.
- [`os\thread\apr_proc_wait`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L635) — Wait for a child process to die
- [`os\thread\apr_proc_wait_all_procs`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L636) — Wait for any current child process to die and return information about that child.
- [`os\thread\apr_procattr_addrspace_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L637) — Determine if the child should start in its own address space or using the current one from its parent
- [`os\thread\apr_procattr_child_err_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L638) — Set the child_err and parent_err values to existing apr_file_t values.
- [`os\thread\apr_procattr_child_errfn_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L639) — Specify an error function to be called in the child process if APR encounters an error in the child prior to running the specified program.
- [`os\thread\apr_procattr_child_in_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L640) — Set the child_in and/or parent_in values to existing apr_file_t values.
- [`os\thread\apr_procattr_child_out_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L641) — Set the child_out and parent_out values to existing apr_file_t values.
- [`os\thread\apr_procattr_cmdtype_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L642) — Set what type of command the child process will call.
- [`os\thread\apr_procattr_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L643) — Create and initialize a new procattr variable
- [`os\thread\apr_procattr_detach_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L644) — Determine if the child should start in detached state.
- [`os\thread\apr_procattr_dir_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L645) — Set which directory the child process should start executing in.
- [`os\thread\apr_procattr_error_check_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L646) — Specify that apr_proc_create() should do whatever it can to report failures to the caller of apr_proc_create(), rather than find out in the child.
- [`os\thread\apr_procattr_group_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L647) — Set the group used for running process
- [`os\thread\apr_procattr_io_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L648) — Determine if any of stdin, stdout, or stderr should be linked to pipes when starting a child process.
- [`os\thread\apr_procattr_limit_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L649) — Set the Resource Utilization limits when starting a new process.
- [`os\thread\apr_procattr_perms_set_register`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L650) — Register permission set function
- [`os\thread\apr_procattr_user_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L651) — Set the username used for running process
- [`os\thread\apr_setup_signal_thread`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L674) — Setup the process for a single thread to be used for all signal handling.
- [`os\thread\apr_signal_thread`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L691)
- [`os\thread\apr_thread_cond_broadcast`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L793) — Signals all threads blocking on the given condition variable.
- [`os\thread\apr_thread_cond_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L794) — Create and initialize a condition variable that can be used to signal and schedule threads in a single process.
- [`os\thread\apr_thread_cond_destroy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L795) — Destroy the condition variable and free the associated memory.
- [`os\thread\apr_thread_cond_signal`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L796) — Signals a single thread, if one exists, that is blocking on the given condition variable.
- [`os\thread\apr_thread_cond_timedwait`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L797) — Put the active calling thread to sleep until signaled to wake up or the timeout is reached.
- [`os\thread\apr_thread_cond_wait`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L798) — Put the active calling thread to sleep until signaled to wake up.
- [`os\thread\apr_thread_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L799) — Create a new thread of execution
- [`os\thread\apr_thread_data_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L800)
- [`os\thread\apr_thread_data_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L801) — Set user data associated with the current thread.
- [`os\thread\apr_thread_detach`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L802)
- [`os\thread\apr_thread_exit`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L803) — stop the current thread
- [`os\thread\apr_thread_join`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L804) — block until the desired thread stops executing.
- [`os\thread\apr_thread_mutex_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L805) — Create and initialize a mutex that can be used to synchronize threads.
- [`os\thread\apr_thread_mutex_destroy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L806) — Destroy the mutex and free the memory associated with the lock.
- [`os\thread\apr_thread_mutex_lock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L807) — Acquire the lock for the given mutex.
- [`os\thread\apr_thread_mutex_timedlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L808) — Attempt to acquire the lock for the given mutex until timeout expires.
- [`os\thread\apr_thread_mutex_trylock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L809) — Attempt to acquire the lock for the given mutex.
- [`os\thread\apr_thread_mutex_unlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L810) — Release the lock for the given mutex.
- [`os\thread\apr_thread_once`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L811) — Run the specified function one time, regardless of how many threads call it.
- [`os\thread\apr_thread_once_init`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L812) — Initialize the control variable for apr_thread_once.
- [`os\thread\apr_thread_pool_busy_count`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L426) — Get the current number of busy threads
- [`os\thread\apr_thread_pool_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L427) — Create a thread pool
- [`os\thread\apr_thread_pool_destroy`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L428) — Destroy the thread pool and stop all the threads
- [`os\thread\apr_thread_pool_idle_count`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L429) — Get the current number of idle threads
- [`os\thread\apr_thread_pool_idle_max_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L430) — Access function for the maximum number of idle threads
- [`os\thread\apr_thread_pool_idle_max_set`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L431) — Access function for the maximum number of idle threads.
- [`os\thread\apr_thread_pool_idle_wait_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L432) — Access function for the maximum wait time (in microseconds) of an idling thread that exceeds the maximum number of idling threads
- [`os\thread\apr_thread_pool_idle_wait_set`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L433) — Access function for the maximum wait time (in microseconds) of an idling thread that exceeds the maximum number of idling threads.
- [`os\thread\apr_thread_pool_push`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L434) — Schedule a task to the bottom of the tasks of same priority.
- [`os\thread\apr_thread_pool_schedule`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L435) — Schedule a task to be run after a delay
- [`os\thread\apr_thread_pool_scheduled_tasks_count`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L436) — Get the current number of scheduled tasks waiting in the queue
- [`os\thread\apr_thread_pool_task_owner_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L437) — Get owner of the task currently been executed by the thread.
- [`os\thread\apr_thread_pool_tasks_cancel`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L438) — Cancel tasks submitted by the owner.
- [`os\thread\apr_thread_pool_tasks_count`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L439) — Get the current number of tasks waiting in the queue
- [`os\thread\apr_thread_pool_tasks_high_count`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L440) — Get high water mark of the number of tasks waiting to run
- [`os\thread\apr_thread_pool_tasks_run_count`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L441) — Get number of tasks that have run
- [`os\thread\apr_thread_pool_thread_max_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L442) — Access function for the maximum number of threads
- [`os\thread\apr_thread_pool_thread_max_set`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L443) — Access function for the maximum number of threads.
- [`os\thread\apr_thread_pool_threads_count`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L444) — Get the current number of threads
- [`os\thread\apr_thread_pool_threads_high_count`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L445) — Get high water mark of the number of threads
- [`os\thread\apr_thread_pool_threads_idle_timeout_count`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L446) — Get the number of idle threads that were destroyed after timing out
- [`os\thread\apr_thread_pool_threshold_get`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L447) — Access function for the threshold of tasks in queue to trigger a new thread.
- [`os\thread\apr_thread_pool_threshold_set`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L448) — Access function for the threshold of tasks in queue to trigger a new thread.
- [`os\thread\apr_thread_pool_top`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L449) — Schedule a task to the top of the tasks of same priority.
- [`os\thread\apr_thread_rwlock_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L813) — Create and initialize a read-write lock that can be used to synchronize threads.
- [`os\thread\apr_thread_rwlock_destroy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L814) — Destroy the read-write lock and free the associated memory.
- [`os\thread\apr_thread_rwlock_rdlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L815) — Acquire a shared-read lock on the given read-write lock.
- [`os\thread\apr_thread_rwlock_tryrdlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L816) — Attempt to acquire the shared-read lock on the given read-write lock.
- [`os\thread\apr_thread_rwlock_trywrlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L817) — Attempt to acquire the exclusive-write lock on the given read-write lock.
- [`os\thread\apr_thread_rwlock_unlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L818) — Release either the read or write lock currently held by the calling thread associated with the given read-write lock.
- [`os\thread\apr_thread_rwlock_wrlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L819) — Acquire an exclusive-write lock on the given read-write lock.
- [`os\thread\apr_thread_yield`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L821) — force the current thread to yield the processor
- [`os\thread\apr_threadattr_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L822) — Create and initialize a new threadattr variable
- [`os\thread\apr_threadattr_detach_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L823) — Get the detach state for this threadattr.
- [`os\thread\apr_threadattr_detach_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L824) — Set if newly created threads should be created in detached state.
- [`os\thread\apr_threadattr_guardsize_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L825) — Set the stack guard area size of newly created threads.
- [`os\thread\apr_threadattr_stacksize_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L826) — Set the stack size of newly created threads.
- [`os\thread\apr_threadkey_data_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L827)
- [`os\thread\apr_threadkey_data_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L828)
- [`os\thread\apr_threadkey_private_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L829)
- [`os\thread\apr_threadkey_private_delete`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L830)
- [`os\thread\apr_threadkey_private_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L831)
- [`os\thread\apr_threadkey_private_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L832)
- [`os\thread\cnd_broadcast`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L44) — Broadcast a condition variable.
- [`os\thread\cnd_destroy`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L45) — Release any resources used by the given condition variable.
- [`os\thread\cnd_init`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L46) — Create a condition variable object.
- [`os\thread\cnd_signal`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L47) — Signal a condition variable.
- [`os\thread\cnd_timedwait`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L48) — Wait for a condition variable to become signaled.
- [`os\thread\cnd_wait`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L49) — Wait for a condition variable to become signaled.
- [`os\thread\cute_thread_create`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L82)
- [`os\thread\cute_thread_detach`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L83) — An optimization, meaning the thread will never have `cute_thread_wait` called on it.
- [`os\thread\cute_thread_get_id`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L85)
- [`os\thread\cute_thread_id`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L86)
- [`os\thread\cute_thread_wait`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L87) — Waits until the thread exits (unless it has already exited), and returns the thread's return code.
- [`os\thread\cute_threadpool_add_task`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L88)
- [`os\thread\cute_threadpool_create`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L89) — Constructs a threadpool containing `thread_count`, useful for implementing job/task systems. `mem_ctx` can be NULL, and is used for custom allocation purposes.
- [`os\thread\cute_threadpool_destroy`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L90) — Cleans up all resources created from `cute_threadpool_create`.
- [`os\thread\cute_threadpool_kick`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L91) — Wakes internal threads to perform tasks and immediately returns.
- [`os\thread\cute_threadpool_kick_and_wait`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L92) — Wakes internal threads to perform tasks, and waits for all tasks to complete before returning.
- [`os\thread\gb_thread_current_id`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L668)
- [`os\thread\gb_thread_destroy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L669)
- [`os\thread\gb_thread_init`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L670)
- [`os\thread\gb_thread_is_running`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L671)
- [`os\thread\gb_thread_join`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L672)
- [`os\thread\gb_thread_set_name`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L673)
- [`os\thread\gb_thread_start`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L674)
- [`os\thread\gb_thread_start_with_stack`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L675)
- [`os\thread\mtx_destroy`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L50) — Release any resources used by the given mutex.
- [`os\thread\mtx_init`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L51) — Create a mutex object.
- [`os\thread\mtx_lock`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L52) — Lock the given mutex.
- [`os\thread\mtx_timedlock`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L53)
- [`os\thread\mtx_trylock`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L54) — Try to lock the given mutex.
- [`os\thread\mtx_unlock`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L55) — Unlock the given mutex.
- [`os\thread\thrd_create`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L56) — Create a new thread.
- [`os\thread\thrd_current`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L57) — Identify the calling thread.
- [`os\thread\thrd_detach`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L58)
- [`os\thread\thrd_equal`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L59) — Compare two thread identifiers.
- [`os\thread\thrd_exit`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L60) — Terminate execution of the calling thread.
- [`os\thread\thrd_join`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L61) — Wait for a thread to terminate.
- [`os\thread\thrd_sleep`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L62) — Put the calling thread to sleep.
- [`os\thread\thrd_yield`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L64) — Yield execution to another thread.
- [`os\thread\tss_create`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L65) — Create a thread-specific storage.
- [`os\thread\tss_delete`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L66) — Delete a thread-specific storage.
- [`os\thread\tss_get`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L68) — Get the value for a thread-specific storage.
- [`os\thread\tss_set`](../../docs/core_catalog/catalog/systems_tinycthread.lmx#L69) — Set the value for a thread-specific storage.

<a id="example-capi_dd46ba538bf8ad27"></a>
### Example: `os\thread\thrd_equal`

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

[Example and result check](../../docs/core_catalog/bindings/systems_tinycthread.help.lmx)

<a id="purpose-mutex"></a>
## Mutexes and critical sections

- [`os\thread\SDL_BroadcastCondition`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4721) — Restart all threads that are waiting on the condition variable.
- [`os\thread\SDL_CreateCondition`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4786) — Create a condition variable.
- [`os\thread\SDL_CreateMutex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4802) — Create a new mutex.
- [`os\thread\SDL_CreateRWLock`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4808) — Create a new read/write lock.
- [`os\thread\SDL_CreateSemaphore`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4811)
- [`os\thread\SDL_DestroyCondition`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4860) — Destroy a condition variable.
- [`os\thread\SDL_DestroyMutex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4866) — Destroy a mutex created with SDL_CreateMutex().
- [`os\thread\SDL_DestroyRWLock`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4870) — Destroy a read/write lock created with SDL_CreateRWLock().
- [`os\thread\SDL_DestroySemaphore`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4872)
- [`os\thread\SDL_GetSemaphoreValue`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5311) — Get the current value of a semaphore.
- [`os\thread\SDL_LockMutex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5577)
- [`os\thread\SDL_LockRWLockForReading`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5579) — Lock the read/write lock for _read only_ operations.
- [`os\thread\SDL_LockRWLockForWriting`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5580) — Lock the read/write lock for _write_ operations.
- [`os\thread\SDL_LockSpinlock`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5581) — Lock a spin lock by setting it to a non-zero value.
- [`os\thread\SDL_SetInitialized`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5929) — Finish an initialization state transition.
- [`os\thread\SDL_ShouldInit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6021)
- [`os\thread\SDL_ShouldQuit`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6022)
- [`os\thread\SDL_SignalCondition`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6034) — Restart one of the threads that are waiting on the condition variable.
- [`os\thread\SDL_SignalSemaphore`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6035) — Atomically increment a semaphore's value and wake waiting threads.
- [`os\thread\SDL_TryLockMutex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6085) — Try to lock a mutex without blocking.
- [`os\thread\SDL_TryLockRWLockForReading`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6086) — Try to lock a read/write lock _for reading_ without blocking.
- [`os\thread\SDL_TryLockRWLockForWriting`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6087) — Try to lock a read/write lock _for writing_ without blocking.
- [`os\thread\SDL_TryLockSpinlock`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6088) — Try to lock a spin lock by setting it to a non-zero value.
- [`os\thread\SDL_TryWaitSemaphore`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6089) — See if a semaphore has a positive value and decrement it if it does.
- [`os\thread\SDL_UnlockMutex`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6100)
- [`os\thread\SDL_UnlockRWLock`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6102) — Unlock the read/write lock.
- [`os\thread\SDL_UnlockSpinlock`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6103) — Unlock a spin lock by setting it to 0.
- [`os\thread\SDL_WaitCondition`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6144) — Wait until a condition variable is signaled.
- [`os\thread\SDL_WaitConditionTimeout`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6145) — Wait until a condition variable is signaled or a certain time has passed.
- [`os\thread\SDL_WaitSemaphore`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6152) — Wait until a semaphore has a positive value and then decrements it.
- [`os\thread\SDL_WaitSemaphoreTimeout`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6153) — Wait until a semaphore has a positive value and then decrements it.
- [`os\thread\apr_global_mutex_child_init`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L420) — Re-open a mutex in a child process.
- [`os\thread\apr_global_mutex_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L422) — Create and initialize a mutex that can be used to synchronize both processes and threads.
- [`os\thread\apr_global_mutex_destroy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L424) — Destroy the mutex and free the memory associated with the lock.
- [`os\thread\apr_global_mutex_lock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L426) — Acquire the lock for the given mutex.
- [`os\thread\apr_global_mutex_lockfile`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L428)
- [`os\thread\apr_global_mutex_mech`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L430) — Get the mechanism of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.
- [`os\thread\apr_global_mutex_name`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L432) — Get the mechanism's name of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.
- [`os\thread\apr_global_mutex_timedlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L433) — Attempt to acquire the lock for the given mutex until timeout expires.
- [`os\thread\apr_global_mutex_trylock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L435) — Attempt to acquire the lock for the given mutex.
- [`os\thread\apr_global_mutex_unlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L437) — Release the lock for the given mutex.
- [`os\thread\apr_proc_mutex_child_init`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L618) — Re-open a mutex in a child process.
- [`os\thread\apr_proc_mutex_cleanup`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L619) — Destroy the mutex and free the memory associated with the lock.
- [`os\thread\apr_proc_mutex_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L620) — Create and initialize a mutex that can be used to synchronize processes.
- [`os\thread\apr_proc_mutex_defname`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L621) — Display the name of the default mutex: APR_LOCK_DEFAULT
- [`os\thread\apr_proc_mutex_destroy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L622) — Destroy the mutex and free the memory associated with the lock.
- [`os\thread\apr_proc_mutex_lock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L623) — Acquire the lock for the given mutex.
- [`os\thread\apr_proc_mutex_lockfile`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L624)
- [`os\thread\apr_proc_mutex_mech`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L625) — Get the mechanism of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.
- [`os\thread\apr_proc_mutex_name`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L626) — Get the mechanism's name of the mutex, as it relates to the actual method used for the underlying apr_proc_mutex_t.
- [`os\thread\apr_proc_mutex_timedlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L627) — Attempt to acquire the lock for the given mutex until timeout expires.
- [`os\thread\apr_proc_mutex_trylock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L628) — Attempt to acquire the lock for the given mutex.
- [`os\thread\apr_proc_mutex_unlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L629) — Release the lock for the given mutex.
- [`os\thread\cute_mutex_create`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L68) — Creates an unlocked mutex.
- [`os\thread\cute_mutex_destroy`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L69)
- [`os\thread\gb_mutex_destroy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L538)
- [`os\thread\gb_mutex_init`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L539)
- [`os\thread\gb_mutex_lock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L540)
- [`os\thread\gb_mutex_try_lock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L541)
- [`os\thread\gb_mutex_unlock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L542)

<a id="purpose-conditions"></a>
## Conditions, events and semaphores

- [`os\thread\cute_semaphore_create`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L76) — Creates a semaphore with an initial internal value of `initial_count`.
- [`os\thread\cute_semaphore_destroy`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L77)
- [`os\thread\cute_semaphore_post`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L78) — Automically increments the semaphore's value and then wakes a sleeping thread.
- [`os\thread\cute_semaphore_try`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L79) — Non-blocking version of `cute_semaphore_wait`.
- [`os\thread\cute_semaphore_value`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L80)
- [`os\thread\cute_semaphore_wait`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L81) — Suspends the calling thread's execution unless the semaphore's value is positive.
- [`os\thread\gb_semaphore_destroy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L604)
- [`os\thread\gb_semaphore_init`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L605)
- [`os\thread\gb_semaphore_post`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L606)
- [`os\thread\gb_semaphore_release`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L607)
- [`os\thread\gb_semaphore_wait`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L608)

<a id="purpose-atomics"></a>
## Atomic operations

- [`os\thread\SDL_AddAtomicInt`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4635) — Add to an atomic variable.
- [`os\thread\SDL_AddAtomicU32`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4636) — Add to an atomic variable.
- [`os\thread\SDL_CPUPauseInstruction`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4732)
- [`os\thread\SDL_CompareAndSwapAtomicInt`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4757) — Set an atomic variable to a new value if it is currently an old value.
- [`os\thread\SDL_CompareAndSwapAtomicPointer`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4758) — Set a pointer to a new value if it is currently an old value.
- [`os\thread\SDL_CompareAndSwapAtomicU32`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4759) — Set an atomic variable to a new value if it is currently an old value.
- [`os\thread\SDL_CompilerBarrier`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4763)
- [`os\thread\SDL_GetAtomicInt`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5032) — Get the value of an atomic variable.
- [`os\thread\SDL_GetAtomicPointer`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5033) — Get the value of a pointer atomically.
- [`os\thread\SDL_GetAtomicU32`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5034) — Get the value of an atomic variable.
- [`os\thread\SDL_MemoryBarrierAcquireFunction`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5615) — Insert a memory acquire barrier (function version).
- [`os\thread\SDL_MemoryBarrierReleaseFunction`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5617) — Insert a memory release barrier (function version).
- [`os\thread\SDL_SetAtomicInt`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5884) — Set an atomic variable to a value.
- [`os\thread\SDL_SetAtomicPointer`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5885) — Set a pointer to a value atomically.
- [`os\thread\SDL_SetAtomicU32`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5886) — Set an atomic variable to a value.
- [`os\thread\apr_atomic_add32`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L265) — atomically add 'val' to an apr_uint32_t
- [`os\thread\apr_atomic_add64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L266) — atomically add 'val' to an apr_uint64_t
- [`os\thread\apr_atomic_cas32`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L267) — compare an apr_uint32_t's value with 'cmp'.
- [`os\thread\apr_atomic_cas64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L268) — compare an apr_uint64_t's value with 'cmp'.
- [`os\thread\apr_atomic_casptr`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L269) — compare the pointer's value with cmp.
- [`os\thread\apr_atomic_dec32`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L270) — atomically decrement an apr_uint32_t by 1
- [`os\thread\apr_atomic_dec64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L271) — atomically decrement an apr_uint64_t by 1
- [`os\thread\apr_atomic_inc32`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L272) — atomically increment an apr_uint32_t by 1
- [`os\thread\apr_atomic_inc64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L273) — atomically increment an apr_uint64_t by 1
- [`os\thread\apr_atomic_init`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L274) — this function is required on some platforms to initialize the atomic operation's internal structures
- [`os\thread\apr_atomic_read32`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L275) — atomically read an apr_uint32_t from memory
- [`os\thread\apr_atomic_read64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L276) — atomically read an apr_uint64_t from memory
- [`os\thread\apr_atomic_set32`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L277) — atomically set an apr_uint32_t in memory
- [`os\thread\apr_atomic_set64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L278) — atomically set an apr_uint64_t in memory
- [`os\thread\apr_atomic_sub32`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L279) — atomically subtract 'val' from an apr_uint32_t
- [`os\thread\apr_atomic_sub64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L280) — atomically subtract 'val' from an apr_uint64_t
- [`os\thread\apr_atomic_xchg32`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L281) — exchange an apr_uint32_t's value with 'val'.
- [`os\thread\apr_atomic_xchg64`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L282) — exchange an apr_uint64_t's value with 'val'.
- [`os\thread\apr_atomic_xchgptr`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L283) — exchange a pair of pointer values
- [`os\thread\cute_atomic_add`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L51) — Atomically adds `addend` at `atomic` and returns the old value at `atomic`.
- [`os\thread\cute_atomic_cas`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L52) — Atomically sets `atomic` to `value` if `expected` equals `atomic`.
- [`os\thread\cute_atomic_get`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L53) — Atomically fetches the value at `atomic`.
- [`os\thread\cute_atomic_ptr_cas`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L54) — Atomically sets `atomic` to `value` if `expected` equals `atomic`.
- [`os\thread\cute_atomic_ptr_get`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L55) — Atomically fetches the value at `atomic`.
- [`os\thread\cute_atomic_ptr_set`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L56) — Atomically sets `value` at `atomic` and returns the old value at `atomic`.
- [`os\thread\cute_atomic_set`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L57) — Atomically sets `value` at `atomic` and returns the old value at `atomic`.
- [`os\thread\gb_atomic32_compare_exchange`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L392)
- [`os\thread\gb_atomic32_exchanged`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L393)
- [`os\thread\gb_atomic32_fetch_add`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L394)
- [`os\thread\gb_atomic32_fetch_and`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L395)
- [`os\thread\gb_atomic32_fetch_or`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L396)
- [`os\thread\gb_atomic32_load`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L397)
- [`os\thread\gb_atomic32_spin_lock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L398)
- [`os\thread\gb_atomic32_spin_unlock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L399)
- [`os\thread\gb_atomic32_store`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L400)
- [`os\thread\gb_atomic32_try_acquire_lock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L401)
- [`os\thread\gb_atomic64_compare_exchange`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L402)
- [`os\thread\gb_atomic64_exchanged`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L403)
- [`os\thread\gb_atomic64_fetch_add`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L404)
- [`os\thread\gb_atomic64_fetch_and`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L405)
- [`os\thread\gb_atomic64_fetch_or`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L406)
- [`os\thread\gb_atomic64_load`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L407)
- [`os\thread\gb_atomic64_spin_lock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L408)
- [`os\thread\gb_atomic64_spin_unlock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L409)
- [`os\thread\gb_atomic64_store`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L410)
- [`os\thread\gb_atomic64_try_acquire_lock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L411)
- [`os\thread\gb_atomic_ptr_compare_exchange`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L412)
- [`os\thread\gb_atomic_ptr_exchanged`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L413)
- [`os\thread\gb_atomic_ptr_fetch_add`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L414)
- [`os\thread\gb_atomic_ptr_fetch_and`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L415)
- [`os\thread\gb_atomic_ptr_fetch_or`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L416)
- [`os\thread\gb_atomic_ptr_load`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L417)
- [`os\thread\gb_atomic_ptr_spin_lock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L418)
- [`os\thread\gb_atomic_ptr_spin_unlock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L419)
- [`os\thread\gb_atomic_ptr_store`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L420)
- [`os\thread\gb_atomic_ptr_try_acquire_lock`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L421)

<a id="example-capi_1485a27592554898"></a>
### Example: `os\thread\cute_atomic_get`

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

[Example and result check](../../docs/core_catalog/bindings/bundles_extra_cute_sync.help.lmx)

<a id="purpose-workers"></a>
## Work queues and pools

- [`os\thread\SDL_WaitProcess`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6151) — Wait for a process to finish.
- [`os\thread\cute_cv_wait`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L62) — Places a thread to wait on the condition variable.
- [`os\thread\gb_sync_reach_and_wait`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L662)

<a id="purpose-utilities"></a>
## Initialization and waiting

- [`os\thread\SDL_CreateProcess`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4805) — Create a new process.
- [`os\thread\SDL_CreateProcessWithProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4806) — Create a new process with the specified properties.
- [`os\thread\SDL_DestroyProcess`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4868) — Destroy a previously created process object.
- [`os\thread\SDL_GetProcessInput`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5264) — Get the SDL_IOStream associated with process standard input.
- [`os\thread\SDL_GetProcessOutput`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5265) — Get the SDL_IOStream associated with process standard output.
- [`os\thread\SDL_GetProcessProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5266) — Get the properties associated with a process.
- [`os\thread\SDL_KillProcess`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5557)
- [`os\thread\SDL_ReadProcess`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5718) — Read all the output from a process.
- [`os\thread\apr_signal`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L686) — Set the signal handler function for a given signal
- [`os\thread\apr_signal_block`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L688) — Block the delivery of a particular signal
- [`os\thread\apr_signal_description_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L689) — Get the description for a specific signal number
- [`os\thread\apr_signal_init`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L690)
- [`os\thread\apr_signal_unblock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L692) — Enable the delivery of a particular signal
- [`os\thread\cute_cacheline_size`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L58)
- [`os\thread\cute_core_count`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L59)
- [`os\thread\cute_cv_create`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L60) — Constructs a condition variable, used to sleep or wake threads.
- [`os\thread\cute_cv_destroy`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L61)
- [`os\thread\cute_cv_wake_all`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L63) — Signals all sleeping threads to wake that are waiting on the condition variable.
- [`os\thread\cute_cv_wake_one`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L64) — Signals a single thread to wake that are waiting on the condition variable.
- [`os\thread\cute_lock`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L66)
- [`os\thread\cute_ram_size`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L71)
- [`os\thread\cute_read_lock`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L72)
- [`os\thread\cute_read_unlock`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L73) — Undoes a single call to `cute_read_lock`.
- [`os\thread\cute_rw_lock_create`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L74) — Constructs an unlocked mutual exclusion read/write lock.
- [`os\thread\cute_rw_lock_destroy`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L75) — Destroys the internal semaphores, and mutex.
- [`os\thread\cute_trylock`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L94) — Attempts to lock the mutex without blocking.
- [`os\thread\cute_unlock`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L95)
- [`os\thread\cute_write_lock`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L97)
- [`os\thread\cute_write_unlock`](../../docs/core_catalog/catalog/bundles_extra_cute_sync.lmx#L98) — Undoes a single call to `cute_write_lock`.
- [`os\thread\gb_sync_destroy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L659)
- [`os\thread\gb_sync_init`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L660)
- [`os\thread\gb_sync_reach`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L661)
- [`os\thread\gb_sync_release`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L663)
- [`os\thread\gb_sync_set_target`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L664)

<a id="base-synchronized"></a>
## L2 structural synchronization

| Form | Action |
| --- | --- |
| `synchronized: lock code` | Execute a mutual-exclusion region and release the monitor on exit. |

[Synchronized](../../docs/spec/L2_spec_en.md#lowlevel-sync)

[All operator groups](../operators.en.md)
